<!-- Recipe from imetrobert/aiwithrobert-retireon docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireon/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert-retireon (Ontario retirement planner retireon.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireon/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert-retireon (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Yearly figures to refresh (December to January)
1. Run Actions > Tax rules draft (or wait for the January run). Check the PR's `tax-rules-draft.md` against the official tables, then merge.
2. Figures outside `getDefaultTaxRules()`, checked by hand (grep the name in index.html): `CARE` (Ontario credits and drug benefit), `OAS_FULL_MONTHLY` (Service Canada quarterly table). Change the number, then run `python3 scripts/test_care.py` and `python3 scripts/test_oas_years.py`.
3. GIS and survivor figures are in the tax rules: `gisSingleMaxMonthly`, `gisCoupleMaxMonthly`, `gisSingleTopupCutoff`, `gisCoupleTopupCutoff`, `gainsMaxMonthly`, `govSurvivorMaxMonthly`, `govCombinedMaxMonthly`.
