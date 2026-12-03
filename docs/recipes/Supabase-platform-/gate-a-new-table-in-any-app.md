<!-- Recipe from imetrobert/Supabase-platform- COMMON-EDITS.md. Generated daily from https://raw.githubusercontent.com/imetrobert/Supabase-platform-/main/COMMON-EDITS.md ; edit the source, not this page. -->
Repo: imetrobert/Supabase-platform- (Access page access.imetrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/Supabase-platform-/main/CLAUDE.md
Answer with ONE change file for imetrobert/Supabase-platform- (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## 5. Gate a new table in any app
In that app's migration, in the SAME file:
```sql
alter table public.<t> enable row level security;
create policy "<t> app access" on public.<t> for all to authenticated
  using (public.has_app_access('<app>')) with check (public.has_app_access('<app>'));
grant select, insert, update, delete on public.<t> to authenticated;
```
For one person's own rows use the `personal` shape in `migration/app_access_pattern.sql`
(adds `and user_id = auth.uid()`). Then run `migration/audit.sql`: no rows expected.
