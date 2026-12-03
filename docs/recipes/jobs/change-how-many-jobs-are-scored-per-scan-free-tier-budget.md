<!-- Recipe from imetrobert/jobs docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/jobs/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/jobs (Job Match jobs.imetrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/jobs/main/CLAUDE.md
Answer with ONE change file for imetrobert/jobs (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## 5. Change how many jobs are scored per scan (free-tier budget)
`.github/workflows/job-scan.yml`: `MAX_SCORES_PER_RUN` (default 120) and `SCORE_BATCH_SIZE`
(default 5) near the `env:` block. Requests = max / batch, so keep it at or below 24. Also settable
when you press Run workflow.
