<!-- Recipe from imetrobert/jobs docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/jobs/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/jobs (Job Match jobs.imetrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/jobs/main/CLAUDE.md
Answer with ONE change file for imetrobert/jobs (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## 3. Change how jobs are scored or what counts as a fit
`scripts/scoring.js`: the `SYSTEM` prompt (the recruiter instructions, including the location
tiers `remote_montreal`, `onsite_close`, `onsite_far`, `remote_unclear`, `not_montreal`) and the
`ASSESSMENT` object. Change wording only; keep the JSON field names the UI reads
(`score`, `location_fit`, `ats_keywords_covered`, `ats_keywords_missing`).
