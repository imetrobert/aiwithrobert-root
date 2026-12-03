<!-- Recipe from imetrobert/imetrobert-retire docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/imetrobert-retire/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/imetrobert-retire (Personal retirement planner retire.imetrobert.com (Quebec)). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/imetrobert-retire/main/CLAUDE.md
Answer with ONE change file for imetrobert/imetrobert-retire (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Menu and saved copies (wording)
- Planner menu rows are in `#toolMenu` in `index.html` (Life events, Expenses, Load scenario, ...); `account.js` adds only Documentation and Sign out (`refreshMenu`). Cloud copies open from the Load scenario page ("Manage cloud copies"), not from the menu.
- "Saved on this device" = scenarios in this browser's localStorage (`showProfileManager`); "My plans (cloud)" = encrypted copies in the user's account. Keep these two names distinct everywhere.
