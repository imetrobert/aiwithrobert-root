<!-- Recipe from imetrobert/claims-tracker docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/claims-tracker/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/claims-tracker (Claims tracker tax.imetrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/claims-tracker/main/CLAUDE.md
Answer with ONE change file for imetrobert/claims-tracker (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## 4. Change the duplicate rule
`findDuplicateGroups()` (pure function between the markers `DUP-FINDER-START` / `DUP-FINDER-END`):
groups active rows by person + service date + amount submitted. One paid row plus $0 rows = "likely",
the $0 rows are proposed for removal; identical rows = "likely" (entered twice); anything else =
"possible", nothing is assumed. `renderDuplicateReview()` shows the groups on the Claims tab (it
also appears right after you save an upload); `applyDuplicateGroup()` marks rows Duplicate (never
deletes; Restore undoes it) or "Not a duplicate" (`flag_status` = rejected_not_duplicate, never
proposed again). After changing the rule run `node scripts/check_duplicates.mjs`.
