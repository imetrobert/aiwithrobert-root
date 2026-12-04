# Red runs in imetrobert/tsx-etf-signal-notifier: workflows only this repo has
Last changed: 2026-12-03. Read steps 1 and 2 of https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/WORKFLOW-ERRORS.md first (common errors); this page is step 3 for this repo.

### tsx-etf-signal-notifier (invest.imetrobert.com)
| Workflow | Usual cause | Read | Fix |
|---|---|---|---|
| Daily ETF signals (hourly on weekdays) | `Supabase rejected the secret key` (renew `SUPABASE_SERVICE_ROLE_KEY`); `Yahoo 429/5xx` or `No chart data` (temporary, next hour retries); `Insufficient history` (a newly added ticker, under 210 days of prices); `EmailJS 4xx` (EmailJS keys or monthly quota) | `RUNBOOK.md`, `docs/KEYS.md` | One red run among hourly runs: ignore. Several in a row: follow the cause; for a new ticker, remove it from the watchlist in the app |
| Apply Supabase schema | `supabase/schema.sql` has an error, or `SUPABASE_DB_URL` changed | `CLAUDE.md` rules (schema must stay idempotent) | Fix the SQL line named (use `if not exists` / `create or replace`) |

Links for the files named above (open these exact links; never build a link yourself):
- CLAUDE.md: https://raw.githubusercontent.com/imetrobert/tsx-etf-signal-notifier/main/CLAUDE.md
- RUNBOOK.md: https://raw.githubusercontent.com/imetrobert/tsx-etf-signal-notifier/main/RUNBOOK.md
- docs/KEYS.md (keys and secrets): https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/KEYS.md
- docs/CHANGE-FILES.md: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/CHANGE-FILES.md

Another file of this repo: open its CLAUDE.md, https://raw.githubusercontent.com/imetrobert/tsx-etf-signal-notifier/main/CLAUDE.md
