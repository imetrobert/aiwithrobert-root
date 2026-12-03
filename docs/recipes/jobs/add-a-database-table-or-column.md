<!-- Recipe from imetrobert/jobs docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/jobs/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/jobs (Job Match jobs.imetrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/jobs/main/CLAUDE.md
Answer with ONE change file for imetrobert/jobs (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## 9. Add a database table or column
A new migration file in `supabase/migrations/` (name `YYYYMMDDHHMMSS_what.sql`) AND mirror it in
`supabase/schema.sql`. Tables start with `job_`. In the same file: `enable row level security`, a
policy using `has_app_access('job')` and explicit grants to `authenticated`. Run it in the Supabase
SQL editor. Never apply a destructive change without exporting first.
