<!-- Recipe from imetrobert/jobs docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/jobs/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/jobs (Job Match jobs.imetrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/jobs/main/CLAUDE.md
Answer with ONE change file for imetrobert/jobs (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## 7. Add a new job source type
`scripts/sources.js` (one fetcher per kind, returns postings in the common shape). Then register the
kind where the Sources tab lists types (`src/components/Sources.jsx`) and in the database check
constraint if one exists (see how `20261025000000_add_workday_source_kind.sql` did it).
Do NOT scrape LinkedIn or Indeed.
