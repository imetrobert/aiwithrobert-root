#!/usr/bin/env python3
"""Splits every repo's recipe file (docs/common-edits.md or COMMON-EDITS.md) into one small page per recipe,
so free Claude reads ~1-4 KB for a task instead of a 40 KB file it cannot read whole.

Writes, in THIS repo (aiwithrobert-root):
  docs/recipes/INDEX.md               list of repos, each with its recipe index link
  docs/recipes/<repo>/INDEX.md        one line per recipe: title + raw link
  docs/recipes/<repo>/<slug>.md       the recipe text, with a header naming the repo and the change-file rule
Also writes, for the two bilingual sites (Seniors, Business), a text map from js/i18n.js and index.html:
  docs/text/<repo>/INDEX.md and docs/text/<repo>/<prefix>.md   every wording key with its exact English and
  French lines, ready to copy as FIND text (so a wording change needs no code reading).
Run daily by .github/workflows/recipes.yml (and by hand). Sources are fetched from GitHub; --local DIR reads
sibling clones instead (for testing). Never edit docs/recipes/ by hand: edit the repo's recipe file.
"""
import argparse, datetime, os, re, shutil, sys, urllib.request

RAW = 'https://raw.githubusercontent.com/imetrobert/{repo}/main/{path}'
HUB_RAW = 'https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/'
RULES = HUB_RAW + 'docs/FREE-CLAUDE-RULES.md'

# repo, recipe file, what the app is (shown in the index)
REPOS = [
    ('aiwithrobert', 'docs/common-edits.md', 'Seniors site seniors.aiwithrobert.com'),
    ('aiwithrobert-biz', 'docs/common-edits.md', 'Business site biz.aiwithrobert.com'),
    ('imetrobert.github.io', 'docs/common-edits.md', 'Blog and personal site www.imetrobert.com'),
    ('aiwithrobert-toolkit', 'docs/common-edits.md', 'Toolkit (admin) toolkit.aiwithrobert.com'),
    ('ai-with-robert-invoicing-system', 'docs/common-edits.md', 'Invoicing invoices.aiwithrobert.com'),
    ('tsx-etf-signal-notifier', 'docs/common-edits.md', 'ETF tracker invest.imetrobert.com'),
    ('jobs', 'docs/common-edits.md', 'Job Match jobs.imetrobert.com'),
    ('Supabase-platform-', 'COMMON-EDITS.md', 'Access page access.imetrobert.com'),
    ('claims-tracker', 'docs/common-edits.md', 'Claims tracker tax.imetrobert.com'),
    ('Facebook-marketplace-generator', 'docs/common-edits.md', 'Marketplace listings fbmarket.imetrobert.com'),
    ('aiwithrobert-retireqc', 'docs/common-edits.md', 'Quebec retirement planner retireqc.aiwithrobert.com (EN/FR)'),
    ('aiwithrobert-retireon', 'docs/common-edits.md', 'Ontario retirement planner retireon.aiwithrobert.com'),
    ('imetrobert-retire', 'docs/common-edits.md', 'Personal retirement planner retire.imetrobert.com (Quebec)'),
]


def slug(title):
    s = re.sub(r'^\s*(recipe\s*)?\d+[a-z]?[.)]?\s*', '', title, flags=re.I)
    s = re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')
    return (s[:60].rstrip('-')) or 'recipe'


def split(text):
    """Returns (intro, [(title, body)]) split at level-2 headings; ### stays inside its recipe.
    Headings inside ``` code fences are ignored."""
    intro, parts, cur, title, fence = [], [], None, None, False
    for line in text.split('\n'):
        if line.strip().startswith('```'):
            fence = not fence
        if not fence and line.startswith('## '):
            if title is not None:
                parts.append((title, '\n'.join(cur).strip('\n')))
            title, cur = line[3:].strip(), [line]
            continue
        (cur if title is not None else intro).append(line)
    if title is not None:
        parts.append((title, '\n'.join(cur).strip('\n')))
    return '\n'.join(intro).strip('\n'), parts


TEXT_SITES = [('aiwithrobert', 'Seniors site'), ('aiwithrobert-biz', 'Business site')]
KEY_LINE = re.compile(r"^\s*'([A-Za-z0-9_-]+)'\s*:\s*(['\"])(.*)\2\s*,?\s*$")


def text_map(i18n, html):
    """Returns {key: {'en': line, 'fr': line, 'html': snippet}} from js/i18n.js and index.html."""
    keys, lang = {}, None
    for line in i18n.split('\n'):
        st = line.strip()
        if re.match(r'^en\s*:\s*\{', st):
            lang = 'en'; continue
        if re.match(r'^fr\s*:\s*\{', st):
            lang = 'fr'; continue
        m = KEY_LINE.match(line)
        if m and lang:
            keys.setdefault(m.group(1), {})[lang] = st
    for key in keys:
        m = re.search(r'data-i18n="' + re.escape(key) + r'"[^>]*>([^<]{0,140})', html)
        if m:
            keys[key]['html'] = m.group(0)
    return keys


def write_text_maps(out_root, local):
    top = ['# Wording maps (generated daily, do not edit)', '',
           'Every piece of wording on the bilingual sites, with the exact lines to copy as FIND text.', '']
    for repo, what in TEXT_SITES:
        try:
            i18n, html = fetch(repo, 'js/i18n.js', local), fetch(repo, 'index.html', local)
        except Exception as e:
            print(f'COULD NOT READ text for {repo}: {e}')
            continue
        keys = text_map(i18n, html)
        d = os.path.join(out_root, repo)
        os.makedirs(d, exist_ok=True)
        groups = {}
        for k in keys:
            groups.setdefault(k.split('-')[0], []).append(k)
        idx = [f'# {what} wording (imetrobert/{repo}): pick the section, open its page', '']
        head = (f'<!-- Generated daily from imetrobert/{repo} js/i18n.js and index.html; never edit. -->\n'
                f'Wording for the {what} (imetrobert/{repo}). To reword one key, make ONE change file with:\n'
                f'- `@@@ FILE: js/i18n.js` + FIND the English line + REPLACE it, and FIND the French line + REPLACE it\n'
                f'  (copy each line exactly as shown, keep the quotes and the comma);\n'
                f'- `@@@ FILE: index.html` + FIND the "index.html" snippet + REPLACE with the new English (only when one is shown);\n'
                f'- if the same sentence also sits in a meta tag or the search-engine data, the robot check says so: add it.\n'
                f'Rules: {RULES}\n\n')
        for g in sorted(groups):
            lines = [head, f'## {g}- keys', '']
            for k in groups[g]:
                v = keys[k]
                lines.append(f'### {k}')
                for label in ('en', 'fr', 'html'):
                    if label in v:
                        name = {'en': 'js/i18n.js, English', 'fr': 'js/i18n.js, French', 'html': 'index.html'}[label]
                        lines.append(f'{name}:\n```\n{v[label]}\n```')
                lines.append('')
            with open(os.path.join(d, g + '.md'), 'w', encoding='utf-8') as f:
                f.write('\n'.join(lines) + '\n')
            idx.append(f'- {g}- ({len(groups[g])} keys: {", ".join(groups[g][:4])}{", ..." if len(groups[g]) > 4 else ""}): {HUB_RAW}{out_root}/{repo}/{g}.md')
        with open(os.path.join(d, 'INDEX.md'), 'w', encoding='utf-8') as f:
            f.write('\n'.join(idx) + '\n')
        top.append(f'- {what}: {HUB_RAW}{out_root}/{repo}/INDEX.md ({len(keys)} keys)')
    try:
        n = write_planner_french(out_root, local)
        top.append(f'- Quebec planner, English to French: {HUB_RAW}{out_root}/aiwithrobert-retireqc/INDEX.md ({n} entries)')
    except Exception as e:
        print(f'COULD NOT READ Quebec planner French: {e}')
    with open(os.path.join(out_root, 'INDEX.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(top) + '\n')


def planner_pairs(html):
    """English -> French pairs of the Quebec planner's EXACT table (var EXACT = {...} and Object.assign(EXACT, {...}))."""
    pairs = {}
    for m in re.finditer(r'(?:EXACT\s*=\s*\{|Object\.assign\(EXACT,\s*\{)', html):
        i = j = m.end(); depth, q = 1, None
        while depth and j < len(html):
            c = html[j]
            if q:
                if c == '\\': j += 1
                elif c == q: q = None
            elif c in '"\'': q = c
            elif c == '{': depth += 1
            elif c == '}': depth -= 1
            j += 1
        body = html[i:j - 1]
        for en, fr in re.findall(r'"((?:[^"\\]|\\.)*)"\s*:\s*"((?:[^"\\]|\\.)*)"', body):
            pairs[en] = fr
    return pairs


def write_planner_french(out_root, local):
    repo = 'aiwithrobert-retireqc'
    pairs = planner_pairs(fetch(repo, 'index.html', local))
    d = os.path.join(out_root, repo); os.makedirs(d, exist_ok=True)
    groups = {}
    for en in sorted(pairs, key=str.lower):
        c = en[:1].upper()
        groups.setdefault(c if c.isalpha() else '0-9', []).append(en)
    head = (f'<!-- Generated daily from imetrobert/{repo} index.html (the EXACT table); never edit. -->\n'
            'Quebec planner screen text: English as it shows on screen, then the French shown on the French screen.\n'
            'Use it to fill in the French for a wording change (recipe "Change wording of a label or note"): FIND the French\n'
            'text exactly as here. Text built from a pattern (numbers, ages, names) is in the P.push list instead and is not here.\n'
            f'Rules: {RULES}\n\n')
    idx = ['# Quebec planner: English to French screen text, by first letter of the English', '',
           'Open the page for the first letter of the English ("Show my plan" is on S). Accented letters have their own page;',
           'text starting with a digit, quote or symbol is on 0-9. No page for a letter, or not on the page: the text is built',
           'from a pattern (numbers, ages) and is not in this table.', '']
    for g in sorted(groups):
        lines = [head, f'## English starting with {g}', '']
        for en in groups[g]:
            lines += [f'- EN: {en}', f'  FR: {pairs[en]}']
        name = g.lower() + '.md'
        with open(os.path.join(d, name), 'w', encoding='utf-8') as f:
            f.write('\n'.join(lines) + '\n')
        idx.append(f'- {g} ({len(groups[g])}): {HUB_RAW}{out_root}/{repo}/{name}')
    with open(os.path.join(d, 'INDEX.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(idx) + '\n')
    return len(pairs)


def fetch(repo, path, local):
    if local:
        with open(os.path.join(local, repo, path), encoding='utf-8') as f:
            return f.read()
    with urllib.request.urlopen(RAW.format(repo=repo, path=path), timeout=30) as r:
        return r.read().decode('utf-8')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default='docs/recipes')
    ap.add_argument('--local', default='', help='folder holding clones of the repos (testing)')
    a = ap.parse_args()
    if os.path.isdir(a.out):
        shutil.rmtree(a.out)
    os.makedirs(a.out)
    top = ['# Recipes, one page each (generated daily, do not edit)', '',
           'Pick the app, open its index, then open ONLY the one recipe page that fits the task.',
           f'Rules for free Claude: {RULES}', '']
    errors = []
    for repo, path, what in REPOS:
        try:
            text = fetch(repo, path, a.local)
        except Exception as e:  # keep going: one missing repo must not blank the others
            errors.append(f'{repo}: {e}')
            continue
        intro, parts = split(text)
        d = os.path.join(a.out, repo)
        os.makedirs(d)
        source = RAW.format(repo=repo, path=path)
        guide = RAW.format(repo=repo, path='CLAUDE.md')
        head = lambda title: (f'<!-- Recipe from imetrobert/{repo} {path}. Generated daily from {source} ; edit the source, not this page. -->\n'
                              f'Repo: imetrobert/{repo} ({what}). Repo guide if needed: {guide}\n'
                              f'Answer with ONE change file for imetrobert/{repo} (format: {RULES}).\n\n')
        index = [f'# Recipes for {what} (imetrobert/{repo})', '', f'Source: {source}', '']
        used = set()
        if intro.strip():
            with open(os.path.join(d, 'about.md'), 'w', encoding='utf-8') as f:
                f.write(head('about') + intro + '\n')
            index.append(f'- Before any recipe (general rules for this repo): {HUB_RAW}{a.out}/{repo}/about.md')
        for title, body in parts:
            s = slug(title)
            n, base = 2, s
            while s in used:
                s = f'{base}-{n}'; n += 1
            used.add(s)
            with open(os.path.join(d, s + '.md'), 'w', encoding='utf-8') as f:
                f.write(head(title) + body + '\n')
            index.append(f'- {title}: {HUB_RAW}{a.out}/{repo}/{s}.md')
        with open(os.path.join(d, 'INDEX.md'), 'w', encoding='utf-8') as f:
            f.write('\n'.join(index) + '\n')
        top.append(f'- {what}: {HUB_RAW}{a.out}/{repo}/INDEX.md ({len(parts)} recipes)')
    with open(os.path.join(a.out, 'INDEX.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(top) + '\n')
    text_root = os.path.join(os.path.dirname(a.out), 'text')
    if os.path.isdir(text_root):
        shutil.rmtree(text_root)
    os.makedirs(text_root)
    write_text_maps(text_root, a.local)
    print('\n'.join(top))
    if errors:
        print('COULD NOT READ:\n  ' + '\n  '.join(errors))
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
