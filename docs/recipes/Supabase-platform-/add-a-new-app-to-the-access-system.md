<!-- Recipe from imetrobert/Supabase-platform- COMMON-EDITS.md. Generated daily from https://raw.githubusercontent.com/imetrobert/Supabase-platform-/main/COMMON-EDITS.md ; edit the source, not this page. -->
Repo: imetrobert/Supabase-platform- (Access page access.imetrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/Supabase-platform-/main/CLAUDE.md
Answer with ONE change file for imetrobert/Supabase-platform- (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## 1. Add a new app to the access system
An app is just a text id in `app_access.app`. Pick the id (lowercase, e.g. `planners`).
1. **The page:** `docs/index.html`, add a line to the `APPS` array:
   `{ id: 'planners', name: 'Retirement Planners', url: 'https://planners.aiwithrobert.com' },`
2. **The invite landing page:** `docs/invite.html`, add the same id/name/url to its `APPS` map.
3. **The invitation function:** `migration/invite_user.sql`, add one `jsonb_build_object` line to
   `catalog`. Then run the WHOLE file's `create or replace function` block in the Supabase SQL
   editor (editing the file alone changes nothing live).
   Do the same for `migration/resend_invite.sql` (its own `catalog` copy).
4. **The test:** `tests/admin.test.mjs`, raise `APPS_WITH_URLS` by one.
5. **The README table** ("The apps") — add a row.
6. In the new app's own repo: tables use `has_app_access('planners')` (see recipe 5).
The id must be identical everywhere, including in the app's own policies.
