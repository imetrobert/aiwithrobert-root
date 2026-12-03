<!-- Recipe from imetrobert/claims-tracker docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/claims-tracker/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/claims-tracker (Claims tracker tax.imetrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/claims-tracker/main/CLAUDE.md
Answer with ONE change file for imetrobert/claims-tracker (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## 5. Change what the tax summary counts
`renderSummary()` and `summaryTotals()` (they must match): "not covered" = amount_submitted minus
amount_paid, active rows only, per person, for the chosen tax year. `tax_year` is set from the
service date in `saveReviewed()`.
