<!-- Recipe from imetrobert/Supabase-platform- COMMON-EDITS.md. Generated daily from https://raw.githubusercontent.com/imetrobert/Supabase-platform-/main/COMMON-EDITS.md ; edit the source, not this page. -->
Repo: imetrobert/Supabase-platform- (Access page access.imetrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/Supabase-platform-/main/CLAUDE.md
Answer with ONE change file for imetrobert/Supabase-platform- (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Private app (only one named account may ever hold it)
Today: `retire-personal` (the personal retirement planner). Two layers: the page (`PRIVATE_APPS` in `docs/index.html`) never
offers it on anyone else's row or on the invitation form, and the database (`migration/private_apps.sql`: table
`private_app_owner` + trigger `guard_private_app` on `app_access`) refuses any grant to a different user, even from the API or the invite function.
To make another app private: add its id to `PRIVATE_APPS`, then in the Supabase AI assistant insert `(app, owner user_id)` into
`public.private_app_owner`. To change the owner, update that row (use the assistant). Run `migration/audit.sql` afterwards.
