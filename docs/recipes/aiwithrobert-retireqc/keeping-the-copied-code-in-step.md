<!-- Recipe from imetrobert/aiwithrobert-retireqc docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireqc/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert-retireqc (Quebec retirement planner retireqc.aiwithrobert.com (EN/FR)). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireqc/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert-retireqc (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Keeping the copied code in step
`account.js` is a copy in the Quebec, Ontario and personal repos, and `statements.js` is shared by Quebec and personal. `python3 scripts/check_drift.py` (in the Checks workflow) fetches the siblings and fails if `statements.js` differs from the personal copy or if `account.js` has different functions. A red run means: make the same change in the other repos.
