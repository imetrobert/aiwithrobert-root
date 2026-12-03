<!-- Recipe from imetrobert/aiwithrobert-retireon docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireon/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert-retireon (Ontario retirement planner retireon.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireon/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert-retireon (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## 1. Yearly tax update (every January)
1. `getDefaultTaxRules()`: federal and Ontario brackets, basic amounts, age and pension credits, and
   `verifiedDate`. Source: Canada Revenue Agency and the provincial tax authority tables for the new year.
2. `TFSA_ANNUAL_LIMIT` (the new year's limit).
3. Government pension defaults: the maximum CPP and OAS monthly amounts in the input defaults
   (`cppMonthlyAmt`, `oasMonthlyAmt` and the spouse versions). OAS maximum changes each quarter.
4. `APP_VERSION` and `<title>` say "2026 rules": update the year. 5. Run the check and one plan.
Users who customised rules on screen keep their own (`onrp_tax_rules_v1`); that is expected.

### January checklist, key by key (names as in `getDefaultTaxRules()`; grep the name)
Usually change every year (take the new value from the official table, then set `verifiedDate`):
- Federal: `fedBpaFull`, `fedBpaReduced`, `fedBpaPhaseStart`, `fedBpaPhaseEnd`, `fedBrackets`, `fedAgeAmountMax`, `fedAgeAmountThreshold`, `fedPensionAmountMax` (the pension amount is a fixed 2000 by law, check only), `oasClawbackThreshold`.
- Ontario: `onBpa`, `onBrackets`, `onAgeAmount`, `onPensionIncomeAmount`, `onSeniorReductionThreshold`, `onSurtaxThreshold1`, `onSurtaxThreshold2`, `onTaxReductionBasic`; check `onCreditRate` and the surtax rates (`onSurtaxRate1`, `onSurtaxRate2`) against the lowest bracket and the law. The Ontario Health Premium is coded in `onHealthPremium()`, not in the rules: check it against the official premium table and edit only if the table changed. Ontario LIF maximum (`ontarioLifMaxPct`) uses a fixed 6% table from FSRA guidance: change only if FSRA changed it.
- `fedLifReferenceRate` (federal LIF maximum), `inflationNearTermPath` (next year first, then the long-run rate), `TFSA_ANNUAL_LIMIT`, and the CPP/QPP and OAS maximum monthly defaults in the form.
Normally stay as they are (change only if the law or regulator changed them): `fedCreditRate`, `oasClawbackRate`, `rrifMinRates`, `rrifMinRate95Plus`, the withholding tiers and rates, `inflationLongRunRate`.

Check the yearly tax check script too: `scripts/test_tax.py` has its own copy of the numbers (block "2026 PARAMETERS"); change it to the same new values or the Actions run turns red. Also search the guide source (`docs/guide/en.md`) and the page text for "2026" and update the year. Never guess a number: if the official 2027 table is not published yet, wait and keep the old one.
