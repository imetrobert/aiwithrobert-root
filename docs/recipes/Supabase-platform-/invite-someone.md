<!-- Recipe from imetrobert/Supabase-platform- COMMON-EDITS.md. Generated daily from https://raw.githubusercontent.com/imetrobert/Supabase-platform-/main/COMMON-EDITS.md ; edit the source, not this page. -->
Repo: imetrobert/Supabase-platform- (Access page access.imetrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/Supabase-platform-/main/CLAUDE.md
Answer with ONE change file for imetrobert/Supabase-platform- (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## 4. Invite someone
On the page: **Invite**, enter email, choose apps. If it fails, the one-time setup in the header
of `migration/invite_user.sql` (vault secret, URL fields, password rules) is missing.
Optional **Note for this invitation** box: free text (500 characters) shown in a grey box above the apps in the email. Sent as `invite_note` (3rd argument of `invite_app_user`, default null); stored in the account's metadata, so a resend keeps it. Needs the updated function AND the updated email template (`email/invite.html`, `{{ if .Data.invite_note }}` block) in Supabase; until then the box is harmless. Notes are sent only when filled in.
Custom SMTP should be set before inviting real clients (built-in sender is rate limited).
