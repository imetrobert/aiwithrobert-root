<!-- Recipe from imetrobert/tsx-etf-signal-notifier docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/tsx-etf-signal-notifier/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/tsx-etf-signal-notifier (ETF tracker invest.imetrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/tsx-etf-signal-notifier/main/CLAUDE.md
Answer with ONE change file for imetrobert/tsx-etf-signal-notifier (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## 10. Add a database table or column
Add it to `supabase/schema.sql` (idempotent: `create table if not exists`, `add column if not
exists`). Table names start `etf_`. In the same block: `enable row level security`, a policy using
`has_app_access('etf')`, and explicit grants to `authenticated`. Pushing to main applies it
(apply-schema.yml, needs secret `SUPABASE_DB_URL`). Check the run is green.
