#!/usr/bin/env python3
"""Write the error lines of a failed GitHub Actions run to docs/LAST-RED-RUN.md, so free Claude can read
them from a raw link and Robert never has to copy logs on his phone. Run by the shared workflow
.github/workflows/red-log-reusable.yml (each repo calls it when one of its workflows fails).
Usage: red_log.py RUN_ID   (needs GH_TOKEN and GITHUB_REPOSITORY; uses the gh command)."""
import json, os, re, subprocess, sys, datetime

def gh(*args):
    return subprocess.run(['gh', 'api', *args], capture_output=True, text=True).stdout

def main():
    run_id, repo = sys.argv[1], os.environ['GITHUB_REPOSITORY']
    run = json.loads(gh(f'repos/{repo}/actions/runs/{run_id}') or '{}')
    jobs = json.loads(gh(f'repos/{repo}/actions/runs/{run_id}/jobs?per_page=100') or '{}').get('jobs', [])
    out = [f'# Last red run in {repo}', '',
           'Written automatically when a workflow fails (shared robot: aiwithrobert-root scripts/red_log.py).',
           'Free Claude: find the workflow in docs/WORKFLOW-ERRORS.md (aiwithrobert-root), match the error lines below, and answer',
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
        log = gh(f'repos/{repo}/actions/jobs/{job["id"]}/logs')
        lines = [re.sub(r'\x1b\[[0-9;]*m', '', re.sub(r'^\d{4}-\d\d-\d\dT[\d:.]+Z ?', '', l)) for l in log.splitlines()]
        lines = [l for l in lines if l.strip() and not l.startswith(('##[group]', '##[endgroup]', 'Post job cleanup', '[command]', 'shell: ', 'env:', '  GH_TOKEN', '  GITHUB_TOKEN'))]
        # keep the lines before the first "Process completed with exit code" (the red step's own output)
        end = next((i for i, l in enumerate(lines) if 'Process completed with exit code' in l), len(lines) - 1)
        keep = lines[max(0, end - 40): end + 1]
        out += ['```', *(l[:300] for l in keep), '```', '']
    os.makedirs('docs', exist_ok=True)
    with open('docs/LAST-RED-RUN.md', 'w', encoding='utf-8') as f:
        f.write('\n'.join(out) + '\n')
    print('\n'.join(out))

if __name__ == '__main__':
    main()
