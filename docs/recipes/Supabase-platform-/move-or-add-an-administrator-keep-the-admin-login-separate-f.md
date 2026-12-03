<!-- Recipe from imetrobert/Supabase-platform- COMMON-EDITS.md. Generated daily from https://raw.githubusercontent.com/imetrobert/Supabase-platform-/main/COMMON-EDITS.md ; edit the source, not this page. -->
Repo: imetrobert/Supabase-platform- (Access page access.imetrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/Supabase-platform-/main/CLAUDE.md
Answer with ONE change file for imetrobert/Supabase-platform- (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Move or add an administrator (keep the admin login separate from the everyday login)
Admin = the "Access Rights" row on a person's card (app `platform`, role Admin). No code or SQL.
1. Invite or pick the account that will only administer. Set its Access Rights row to Admin and every app to None. Do NOT use "Lock out" on it (that also removes admin).
2. Sign in as that account in a private browser tab (the page refuses to remove your OWN admin rights, so you must be signed in as the other admin).
3. On the everyday account's card set Access Rights to None; keep its apps.
4. Check: the everyday login reaches its apps but is refused on the access page; the admin login reaches only the access page. Give the admin login its own unique password and two-step verification on its mailbox.
