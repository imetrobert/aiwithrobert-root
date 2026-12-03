<!-- Recipe from imetrobert/Supabase-platform- COMMON-EDITS.md. Generated daily from https://raw.githubusercontent.com/imetrobert/Supabase-platform-/main/COMMON-EDITS.md ; edit the source, not this page. -->
Repo: imetrobert/Supabase-platform- (Access page access.imetrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/Supabase-platform-/main/CLAUDE.md
Answer with ONE change file for imetrobert/Supabase-platform- (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## 3. Grant, change or remove someone's access by hand
Normally use the page: access.imetrobert.com, tap the person, set each app (None locks them out). App ids: `claims-tracker`, `invoicing`, `etf`, `job`, `fb-marketplace`, `toolkit`, `blog-review`, `retire-qc`, `retire-on`, `retire-personal`. Only if the page cannot do it, use SQL, and give Robert the request as a prompt to paste into the Supabase AI assistant (he does not run raw SQL himself); the statements below are what that prompt should ask for:
```sql
-- grant
insert into public.app_access (user_id, app, role)
select id, 'job', 'member' from auth.users where email = 'someone@example.com'
on conflict (user_id, app) do update set role = excluded.role;
-- revoke one app
delete from public.app_access
where app = 'job' and user_id = (select id from auth.users where email = 'someone@example.com');
```
To lock someone out completely but keep their data, remove all their `app_access` rows (do not
delete the account). `migration/list_app_users.sql` lists who holds what.
