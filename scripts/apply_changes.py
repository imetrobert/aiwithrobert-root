#!/usr/bin/env python3
"""Change-file robot: applies the edits described in changes/*.txt, so Robert never edits code by hand.

Used by .github/workflows/apply-changes-reusable.yml (in imetrobert/aiwithrobert-root), which every repo
calls from its own small .github/workflows/apply-changes.yml. Full guide: docs/CHANGE-FILES.md (hub repo).

A change file is plain text. Lines starting with @@@ are instructions; everything else is content.

    @@@ FILE: index.html
    @@@ FIND
    <p>Old sentence.</p>
    @@@ REPLACE
    <p>New sentence.</p>
    @@@ END

    @@@ NEW FILE: docs/notes.md          (creates the file, or replaces the WHOLE file)
    ...the whole file...
    @@@ END

    @@@ APPEND: docs/HISTORY.md          (adds the lines at the end of the file)
    - 2026-12-02: what changed
    @@@ END

    @@@ REPLACE ALL IN: index.html, js/i18n.js, llms.txt   (every whole occurrence in those files)
    @@@ FIND
    $65
    @@@ REPLACE
    $70
    @@@ END

REPLACE ALL matches whole values only ($65 never matches inside $650 or 1$65) and must find at least one
occurrence in total; the count per file is reported. Use it for prices, phone numbers and email addresses.

Several FIND/REPLACE pairs can follow one FILE line; several FILE / NEW FILE / APPEND blocks can be in one
change file. A change file is all-or-nothing: if any FIND is missing or appears more than once, or the
repo's checks fail afterwards, NOTHING from that change file is kept. It is moved to changes/failed/ with
a .why.txt note explaining exactly what to fix. Applied files move to changes/applied/.

Run:  python3 apply_changes.py [--check "command"] [--repo-root .]
Exit code 1 if any change file failed (after moving it), so the workflow turns red and GitHub emails him.
"""
import argparse, datetime, difflib, glob, os, re, shutil, subprocess, sys

MARK = '@@@'
FORBIDDEN = ('.git/', '.github/workflows/')  # the robot's token may not change workflow files


class ChangeError(Exception):
    pass


REPORT = []  # per-file counts from REPLACE ALL, shown in the run summary


def parse(text):
    """Returns a list of operations: ('replace', path, find, replace), ('new', path, body), ('append', path, body)."""
    text = text.replace('\r\n', '\n').replace('\r', '\n').lstrip('﻿')
    lines = text.split('\n')
    ops, current_file, i = [], None, 0

    def block(start):
        """Collect lines until the next @@@ line; returns (content, index of that @@@ line)."""
        out, j = [], start
        while j < len(lines) and not lines[j].startswith(MARK):
            out.append(lines[j]); j += 1
        return '\n'.join(out), j

    while i < len(lines):
        line = lines[i]
        s = line.strip()
        if not s.startswith(MARK):
            # Text outside the blocks (an AI's "Here is your fix:", or ``` fences) is ignored on purpose:
            # only what sits between @@@ lines is ever written.
            i += 1; continue
        cmd = s[len(MARK):].strip()
        up = cmd.upper()
        if up.startswith('FILE:'):
            current_file = cmd.split(':', 1)[1].strip(); i += 1
        elif up.startswith('NEW FILE:') or up.startswith('APPEND:'):
            path = cmd.split(':', 1)[1].strip()
            body, j = block(i + 1)
            if j >= len(lines) or lines[j].strip().upper() != MARK + ' END':
                raise ChangeError(f'"{cmd}" (line {i + 1}) must end with a line "@@@ END".')
            ops.append(('new' if up.startswith('NEW') else 'append', path, body))
            i = j + 1
        elif up.startswith('REPLACE ALL IN:'):
            paths = [p.strip() for p in re.split(r'[,\s]+', cmd.split(':', 1)[1]) if p.strip()]
            if not paths:
                raise ChangeError(f'"@@@ REPLACE ALL IN:" on line {i + 1} lists no files.')
            if i + 1 >= len(lines) or lines[i + 1].strip().upper() != MARK + ' FIND':
                raise ChangeError(f'"@@@ REPLACE ALL IN:" on line {i + 1} must be followed by "@@@ FIND".')
            find, j = block(i + 2)
            if j >= len(lines) or lines[j].strip().upper() != MARK + ' REPLACE':
                raise ChangeError(f'The FIND after "@@@ REPLACE ALL IN:" (line {i + 2}) must be followed by "@@@ REPLACE".')
            repl, k = block(j + 1)
            if k >= len(lines) or lines[k].strip().upper() != MARK + ' END':
                raise ChangeError(f'"@@@ REPLACE" on line {j + 1} must end with a line "@@@ END".')
            if not find.strip() or '\n' in find.strip():
                raise ChangeError(f'REPLACE ALL needs one short value on one line (line {i + 3}), like $65 or 514-250-8491.')
            ops.append(('all', paths, find.strip(), repl.strip()))
            i = k + 1
        elif up == 'FIND':
            if not current_file:
                raise ChangeError(f'"@@@ FIND" on line {i + 1} comes before any "@@@ FILE: path" line.')
            find, j = block(i + 1)
            if j >= len(lines) or lines[j].strip().upper() != MARK + ' REPLACE':
                raise ChangeError(f'"@@@ FIND" on line {i + 1} must be followed by "@@@ REPLACE".')
            repl, k = block(j + 1)
            if k >= len(lines) or lines[k].strip().upper() != MARK + ' END':
                raise ChangeError(f'"@@@ REPLACE" on line {j + 1} must end with a line "@@@ END".')
            if not find.strip():
                raise ChangeError(f'The FIND text starting on line {i + 2} is empty.')
            ops.append(('replace', current_file, find, repl))
            i = k + 1
        else:
            raise ChangeError(f'Unknown instruction on line {i + 1}: "{s}". Allowed: @@@ FILE:, @@@ FIND, @@@ REPLACE, @@@ END, @@@ NEW FILE:, @@@ APPEND:')
    if not ops:
        raise ChangeError('No instructions found. A change file needs at least one @@@ FILE / FIND / REPLACE / END block (or NEW FILE / APPEND).')
    return ops


def safe_path(root, path):
    p = path.strip()
    if p.startswith('./'):
        p = p[2:]
    if not p or p.startswith('/') or '..' in p.split('/'):
        raise ChangeError(f'"{path}" is not a valid path inside the repo (no leading /, no ..).')
    if any(p.startswith(f) for f in FORBIDDEN) or p.startswith('changes/'):
        raise ChangeError(f'"{path}" cannot be changed by the robot (workflow files and the changes folder are edited by hand).')
    return os.path.join(root, p), p


def locate(content, find):
    """Exact match first; then one that ignores spaces at line ends; then one that ignores lost indentation.
    Returns (start, end, extra indentation to add to the REPLACE lines) or raises."""
    n = content.count(find)
    if n == 1:
        i = content.index(find); return i, i + len(find), ''
    if n > 1:
        raise ChangeError(f'found {n} times. Add one or two more surrounding lines to the FIND text so it is unique.')
    # Tolerant match: compare line by line with trailing spaces removed.
    flines = [l.rstrip() for l in find.split('\n')]
    clines = content.split('\n')
    hits = []
    for s in range(len(clines) - len(flines) + 1):
        if all(clines[s + k].rstrip() == flines[k] for k in range(len(flines))):
            hits.append(s)
    if len(hits) == 1:
        s = hits[0]
        start = sum(len(l) + 1 for l in clines[:s])
        end = start + sum(len(l) + 1 for l in clines[s:s + len(flines)]) - 1
        return start, end, ''
    if len(hits) > 1:
        raise ChangeError(f'found {len(hits)} times. Add one or two more surrounding lines to the FIND text so it is unique.')
    # Third try: the indentation was lost when the FIND text was copied (common with chat answers). Match on the
    # text without leading spaces; accepted only when it is unique and the file indents every line by the same
    # extra amount, which is then added to the REPLACE lines too (see indent_by).
    loose = [l.strip() for l in flines]
    hits = [s for s in range(len(clines) - len(flines) + 1)
            if all(clines[s + k].strip() == loose[k] for k in range(len(flines)))]
    if len(hits) == 1:
        s = hits[0]
        extras = set()
        for k, fl in enumerate(flines):
            if not fl.strip():
                continue
            cl = clines[s + k]
            lead_c, lead_f = cl[:len(cl) - len(cl.lstrip())], fl[:len(fl) - len(fl.lstrip())]
            if not lead_c.endswith(lead_f):
                extras.add(None); break
            extras.add(lead_c[:len(lead_c) - len(lead_f)])
        if len(extras) == 1 and None not in extras:
            start = sum(len(l) + 1 for l in clines[:s])
            end = start + sum(len(l) + 1 for l in clines[s:s + len(flines)]) - 1
            return start, end, extras.pop()
    first = next((l for l in flines if l.strip()), '')
    close = difflib.get_close_matches(first, [l.rstrip() for l in clines], n=1, cutoff=0.6)
    hint = f' The closest line in the file is: "{close[0].strip()[:120]}"' if close else ''
    raise ChangeError(f'not found. The file may have changed since the fix was written; ask free Claude to re-read the file and write the change again.{hint}')


def apply_ops(root, ops):
    """Applies in memory first; writes only if every operation succeeds. Returns {path: original or None}."""
    new_content, originals = {}, {}
    expanded = []
    for op in ops:
        if op[0] == 'all':
            total = 0
            pattern = ('(?<![A-Za-z0-9])' if op[2][0].isalnum() else '') + re.escape(op[2]) + ('(?![A-Za-z0-9])' if op[2][-1].isalnum() else '')
            paths = []
            for path in op[1]:
                if any(c in path for c in '*?['):  # wildcard, e.g. scripts/*.py or docs/guide/*.md
                    hits = sorted(os.path.relpath(h, root) for h in glob.glob(os.path.join(root, path)) if os.path.isfile(h))
                    if not hits:
                        raise ChangeError(f'REPLACE ALL IN: "{path}" matches no file in this repo.')
                    paths.extend(h.replace(os.sep, '/') for h in hits)
                else:
                    paths.append(path)
            missing = []
            for path in paths:
                full, rel = safe_path(root, path)
                if rel not in new_content and not os.path.exists(full):
                    missing.append(rel)
            if missing and len(missing) == len(paths):
                raise ChangeError(f'REPLACE ALL IN: {", ".join(missing)} does not exist in this repo. Check the path (it is case-sensitive).')
            for rel in missing:  # e.g. a planner recipe used in a sibling planner that has no guide file
                REPORT.append(f'  skipped {rel}: not in this repo')
            for path in paths:
                full, rel = safe_path(root, path)
                if rel in missing:
                    continue
                if rel not in new_content:
                    with open(full, encoding='utf-8', newline='') as f:
                        originals[rel] = new_content[rel] = f.read()
                new_content[rel], n = re.subn(pattern, lambda m: op[3], new_content[rel])
                total += n
                if n or not any(c in p for p in op[1] for c in '*?['):
                    REPORT.append(f'  {n} x "{op[2]}" -> "{op[3]}" in {rel}')
            if total == 0:
                raise ChangeError(f'REPLACE ALL found "{op[2]}" nowhere in {", ".join(op[1])}. Check the exact form (for example $65 vs 65 $).')
            continue
        expanded.append(op)
    for op in expanded:
        full, rel = safe_path(root, op[1])
        if rel not in new_content:
            if os.path.exists(full):
                with open(full, encoding='utf-8', newline='') as f:
                    originals[rel] = f.read()
            else:
                originals[rel] = None
            new_content[rel] = originals[rel]
        cur = new_content[rel]
        if op[0] == 'replace':
            if cur is None:
                raise ChangeError(f'FILE: {rel} does not exist in this repo. Check the path (it is case-sensitive).')
            crlf = '\r\n' in cur
            work = cur.replace('\r\n', '\n')
            try:
                s, e, extra = locate(work, op[2])
            except ChangeError as err:
                raise ChangeError(f'In {rel}, the FIND text beginning "{op[2].strip().splitlines()[0][:80]}" was {err}')
            repl = op[3]
            if extra:
                repl = '\n'.join(extra + l if l.strip() else l for l in repl.split('\n'))
                REPORT.append(f'  {rel}: the FIND text had lost its indentation; matched anyway and re-indented the REPLACE lines')
            work = work[:s] + repl + work[e:]
            new_content[rel] = work.replace('\n', '\r\n') if crlf else work
        elif op[0] == 'new':
            new_content[rel] = op[2] if op[2].endswith('\n') else op[2] + '\n'
        else:  # append
            if cur is None:
                raise ChangeError(f'APPEND: {rel} does not exist in this repo. Use NEW FILE to create it.')
            sep = '' if cur.endswith('\n') or not cur else '\n'
            new_content[rel] = cur + sep + (op[2] if op[2].endswith('\n') else op[2] + '\n')
    for rel in [r for r in new_content if new_content[r] == originals.get(r)]:
        del new_content[rel], originals[rel]  # untouched (e.g. a wildcard file without the text)
    for rel, text in new_content.items():
        full = os.path.join(root, rel)
        os.makedirs(os.path.dirname(full) or '.', exist_ok=True)
        with open(full, 'w', encoding='utf-8', newline='') as f:
            f.write(text)
    return originals


def restore(root, originals):
    for rel, text in originals.items():
        full = os.path.join(root, rel)
        if text is None:
            if os.path.exists(full):
                os.remove(full)
        else:
            with open(full, 'w', encoding='utf-8', newline='') as f:
                f.write(text)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', default='', help='shell command that must succeed after applying (the repo checks)')
    ap.add_argument('--repo-root', default='.')
    a = ap.parse_args()
    root = os.path.abspath(a.repo_root)
    cdir = os.path.join(root, 'changes')
    files = sorted(f for f in os.listdir(cdir) if f.lower().endswith('.txt') and os.path.isfile(os.path.join(cdir, f))) if os.path.isdir(cdir) else []
    today = datetime.date.today().isoformat()
    summary, changed, failed = [], [], 0
    if not files:
        print('No change files waiting in changes/.')
    for name in files:
        src = os.path.join(cdir, name)
        with open(src, encoding='utf-8', errors='replace') as f:
            text = f.read()
        originals = {}
        REPORT.clear()
        try:
            ops = parse(text)
            originals = apply_ops(root, ops)
            if a.check:
                r = subprocess.run(a.check, shell=True, cwd=root, capture_output=True, text=True, timeout=1500)
                if r.returncode != 0:
                    out = (r.stdout + r.stderr).strip().splitlines()[-25:]
                    raise ChangeError('the repo checks failed after the edit, so it was undone. Check output:\n' + '\n'.join(out))
            dest = os.path.join(cdir, 'applied', f'{today}-{name}')
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            shutil.move(src, dest)
            touched = sorted(originals)
            changed.extend(touched)
            summary.append(f'APPLIED {name}: ' + ', '.join(touched))
            summary.extend(REPORT)
        except (ChangeError, subprocess.TimeoutExpired) as err:
            restore(root, originals)
            failed += 1
            dest = os.path.join(cdir, 'failed', f'{today}-{name}')
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            shutil.move(src, dest)
            why = (f'NOT APPLIED ({today}): {err}\n\nNothing in the repo was changed by this file.\n'
                   'What to do: paste this note and the change file into free Claude and ask for a corrected change file.\n')
            with open(dest[:-4] + '.why.txt', 'w', encoding='utf-8') as f:
                f.write(why)
            summary.append(f'FAILED {name}: {err}')
    report = '\n'.join(summary) or 'Nothing to do.'
    print(report)
    with open(os.path.join(root, '.robot-changed'), 'w') as f:
        f.write('\n'.join(sorted(set(changed))))
    if os.environ.get('GITHUB_STEP_SUMMARY'):
        with open(os.environ['GITHUB_STEP_SUMMARY'], 'a') as f:
            f.write('## Change files\n\n```\n' + report + '\n```\n')
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
