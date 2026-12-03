<!-- Recipe from imetrobert/jobs docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/jobs/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/jobs (Job Match jobs.imetrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/jobs/main/CLAUDE.md
Answer with ONE change file for imetrobert/jobs (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## 6. Turn the weekly scan back on (or change when it runs)
`.github/workflows/job-scan.yml`: it has no schedule (removed 2026-12-01 to save the shared Gemini quota). To restore Mondays 11:00 UTC, add under `on:` above `workflow_dispatch:`:
```
  schedule:
    - cron: '0 11 * * 1'
```
Cron is in UTC. A scan costs at most 24 Gemini requests.
