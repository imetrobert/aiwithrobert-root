<!-- Recipe from imetrobert/Supabase-platform- COMMON-EDITS.md. Generated daily from https://raw.githubusercontent.com/imetrobert/Supabase-platform-/main/COMMON-EDITS.md ; edit the source, not this page. -->
Repo: imetrobert/Supabase-platform- (Access page access.imetrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/Supabase-platform-/main/CLAUDE.md
Answer with ONE change file for imetrobert/Supabase-platform- (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Invitation link language (Quebec planner)
The invite form shows "Link to send for the Quebec planner: English link / French link" once Quebec Retirement Planner is given a role. The choice travels as `lang` on that grant (`{app:'retire-qc', role, lang:'fr'}`); `invite_app_user` swaps the email link to retraiteqc.aiwithrobert.com when `lang` is `fr`. The function in the Supabase project must be updated for this (paste-ready prompt in the pull request that added it); until then every email carries the English link, harmlessly. `invite.html` always shows both links for this app.
In the grid, anyone holding the Quebec planner has "Copy a link to send" with English and French buttons (copies retireqc / retraiteqc.aiwithrobert.com).
