<!-- Recipe from imetrobert/aiwithrobert-retireon docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireon/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert-retireon (Ontario retirement planner retireon.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireon/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert-retireon (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## 12. The tax check (scripts/test_tax.py) went red
It compares the planner's tax engine and yearly plan with a SEPARATE calculation using its own copy of the official numbers
(the "2026 PARAMETERS" block at the top of the script). The Actions run prints lines starting FAIL.
- You just changed tax numbers (new year, or an edit in `getDefaultTaxRules`): update the PARAMETERS block to the same official figures. Two copies on purpose: if they disagree, one has a typo. Find which by checking the official table (canada.ca, Revenu Québec or Ontario), not by copying one into the other.
- You did not touch tax numbers: a code change broke a calculation. Revert it or fix it, then run `python3 scripts/test_tax.py`.
- The check does not block the site (Pages deploys on its own); it only alerts you.
