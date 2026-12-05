#!/usr/bin/env python3
"""Write the error lines of a failed GitHub Actions run to docs/LAST-RED-RUN.md, so free Claude can read
them from a raw link and Robert never has to copy logs on his phone. Run by the shared workflow
.github/workflows/red-log-reusable.yml (each repo calls it when one of its workflows fails).
Usage: red_log.py RUN_ID   (needs GH_TOKEN and GITHUB_REPOSITORY; uses the gh command)."""
import json, os, re, subprocess, sys, datetime, time

def gh(*args):
    r = subprocess.run(['gh', 'api', *args], capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ''

def usable(log):
    return 'Process completed' in log or '##[error]' in log


def job_log(repo, run_id, job):
    """The job's log text. Tries the job log endpoint, then the run's failed-step log (gh run view --log-failed),
    a few times because logs can take a minute to be ready. Prints what it got to the Actions log (not to the page)
    so a problem here is visible in the run."""
    log = ''
    for attempt in range(6):
        log = gh(f'repos/{repo}/actions/jobs/{job["id"]}/logs')
        if usable(log):
            print(f'[red_log] job log: {len(log)} chars (try {attempt + 1})', file=sys.stderr)
            return log
        r = subprocess.run(['gh', 'run', 'view', str(run_id), '-R', repo, '--log-failed'], capture_output=True, text=True)
        alt = '\n'.join(l.split('\t', 2)[-1] for l in r.stdout.splitlines() if l.split('\t', 1)[0] == job['name'] or '\t' not in l)
        if usable(alt):
            print(f'[red_log] run log (--log-failed): {len(alt)} chars (try {attempt + 1})', file=sys.stderr)
            return alt
        print(f'[red_log] no log yet (try {attempt + 1}): job endpoint {len(log)} chars {log[:150]!r}; '
              f'--log-failed {len(r.stdout)} chars, error {r.stderr.strip()[:150]!r}', file=sys.stderr)
        time.sleep(20)
    return log


def newest_notes(k=2):
    """The robot notes added most recently. File times are useless after a fresh checkout (all equal), so ask git
    which .why.txt files the latest commits added; fall back to the date in the file name (YYYY-MM-DD-name)."""
    import glob
    got = subprocess.run(['git', 'log', '-20', '--diff-filter=A', '--name-only', '--format=', '--',
                          'changes/failed/'], capture_output=True, text=True).stdout.split()
    picked = [n for n in dict.fromkeys(got) if n.endswith('.why.txt') and os.path.exists(n)][:k]
    return picked or sorted(glob.glob('changes/failed/*.why.txt'))[-k:]


def main():
    run_id, repo = sys.argv[1], os.environ['GITHUB_REPOSITORY']
    run = json.loads(gh(f'repos/{repo}/actions/runs/{run_id}') or '{}')
    jobs = json.loads(gh(f'repos/{repo}/actions/runs/{run_id}/jobs?per_page=100') or '{}').get('jobs', [])
    out = [f'# Last red run in {repo}', '',
           'Written automatically when a workflow fails (shared robot: aiwithrobert-root scripts/red_log.py).',
           'Free Claude: match the error lines below in https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/WORKFLOW-ERRORS.md (common errors) and docs/errors/<this repo, lower case>.md there, then answer',
           'with ONE change file or the button to press. If the run below is older than the email Robert got, ask him to paste the lines.', '',
           f'- Workflow: {run.get("name", "?")} ({run.get("path", "?").split("/")[-1]})',
           f'- When: {run.get("created_at", "?")}  (written {datetime.datetime.now(datetime.timezone.utc):%Y-%m-%d %H:%M} UTC)',
           f'- Commit: {(run.get("head_commit") or {}).get("message", "").splitlines()[0][:120] if run.get("head_commit") else "?"}',
           f'- Run page: {run.get("html_url", "?")}', '']
    for job in jobs:
        if job.get('conclusion') not in ('failure', 'timed_out'):
            continue
        steps = [s['name'] for s in job.get('steps', []) if s.get('conclusion') == 'failure']
        out.append(f'## Job "{job["name"]}" failed at step: {", ".join(steps) or "?"}')
        log = job_log(repo, run_id, job)
        lines = []
        for l in log.splitlines():
            l = re.sub(r'^\d{4}-\d\d-\d\dT[\d:.]+Z ?', '', l)
            if '\x1b[36;1m' in l or '^[[36;1m' in l:  # the step's own script text, not its output (gh prints ESC as ^[)
                continue
            l = re.sub(r'(\x1b|\^\[)\[[0-9;]*m', '', l)
            if l.strip() and not l.startswith(('##[group]', '##[endgroup]', 'Post job cleanup', '[command]', 'shell: ', 'env:', '  GH_TOKEN', '  GITHUB_TOKEN', '  CHECK:', '  DISPATCH:')):
                lines.append(l)
        ends = [i for i, l in enumerate(lines) if 'Process completed with exit code' in l] or [len(lines) - 1]
        picked, prev = [], -1
        for e in ends[-3:]:  # the output before each of the last few errors
            picked += lines[max(prev + 1, e - 15): e + 1] + ['...']
            prev = e
        ann = json.loads(gh(f'repos/{repo}/check-runs/{job["id"]}/annotations') or '[]')
        msgs = [x.get('message', '').strip() for x in ann if x.get('annotation_level') == 'failure' and x.get('message')]
        if msgs:  # GitHub's own error summary for the job: the most reliable lines
            out += ['Errors reported by GitHub:', '```', *dict.fromkeys(m[:500] for m in msgs), '```']
        flagged = [l for l in lines if re.search(r'\bFAIL\b|\*\*FAIL|Error:|error:|ERROR|Traceback|AssertionError|not found', l)
                   and 'Process completed with exit code' not in l]
        if flagged:
            out += ['Lines that mention a failure or error:', '```', *dict.fromkeys(l[:300] for l in flagged[:25]), '```']
        out += ['Output before the error:', '```', *(l[:300] for l in picked[:-1]), '```', '']
    if (run.get('path') or '').endswith('apply-changes.yml'):
        notes = newest_notes()
        for n in notes:
            out += [f'## Robot note {n}',
                    f'The refused change file itself: https://raw.githubusercontent.com/{repo}/main/{n[:-len(".why.txt")]}.txt',
                    '```', open(n, encoding='utf-8', errors='replace').read().strip()[:3000], '```', '']
    os.makedirs('docs', exist_ok=True)
    with open('docs/LAST-RED-RUN.md', 'w', encoding='utf-8') as f:
        f.write('\n'.join(out) + '\n')
    print('\n'.join(out))

if __name__ == '__main__':
    main()
