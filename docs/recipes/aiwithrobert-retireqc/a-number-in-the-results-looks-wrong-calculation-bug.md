<!-- Recipe from imetrobert/aiwithrobert-retireqc docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireqc/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert-retireqc (Quebec retirement planner retireqc.aiwithrobert.com (EN/FR)). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireqc/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert-retireqc (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## A number in the results looks wrong (calculation bug)
First get from Robert: the scenario (age, province planner, the inputs that matter for the number), the number shown,
where (which year card or box) and the number he expected and why. Ask for exactly that, nothing more.
Where the maths lives (find the piece in `https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireqc/main/docs/chunks/INDEX.md`,
open only that piece): tax `calculateTax`, withholding `calcWithholdingTax`, RRIF/LIF `rrifMinFactor` and
`federalLifMaxPct`, the year-by-year plan `runSimulation`, display `yearCardsHtml` / `renderResultsUi`, the
yearly figures `getDefaultTaxRules`. If the figure itself is out of date, that is the yearly tax update (recipe 1),
not a bug. Fix in one change file; the robot runs every test before keeping it (tax, household, home sale and the
rest), so a fix that breaks another result is refused. Add a history line saying what was wrong and the expected value.
