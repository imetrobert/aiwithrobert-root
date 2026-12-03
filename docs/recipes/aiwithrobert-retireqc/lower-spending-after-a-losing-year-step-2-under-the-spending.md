<!-- Recipe from imetrobert/aiwithrobert-retireqc docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireqc/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert-retireqc (Quebec retirement planner retireqc.aiwithrobert.com (EN/FR)). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireqc/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert-retireqc (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## 21. Lower spending after a losing year (Step 2, under the spending field)
- Code: block `// ---- Lower spending after a losing year` in `index.html` (`leanFrac`, `leanUi`, `leanCheck`, `leanFillSaved`, `leanFillDraft`, `leanSheetUpdate`, `leanLoad`, `leanRender`). Engine hooks in `runSimulation`: `lastYearLossSim`, `needBaseY` / `leanCutY` / `annualNetNeedY`, and row fields `leanCut`, `leanSaved`. Saved as `leanOn` ('on'/'off') and `leanPct`; expense items may carry `lean`.
- A 'losing year' is a year whose market return (before the real-return adjustment) is below zero; the cut applies the NEXT year only. To make it last longer, change how `lastYearLossSim` is set.
- Not cut: Life events, the home-sale housing cost change, the first plan year. Not available in household mode (the box is hidden and `leanFrac` returns 0).
- Skipping Life events: each event card gets 'Skip it if that year is a lean year' (`leanSkipBox`, saved as `skipLean` on the event). It only works while the lower-spending option is on. In a lean year ticked events are dropped and their money counts toward the cut first: everyday cut = max(0, spending x percent - skipped events). Results list them as money not spent.
- Flag logic: lean total = sum of each expense's `lean` (or its normal amount when blank); it must be at most the reduced target (normal total times (1 minus the percent)), with a 0.5% / $1 tolerance.
- French: entries under the comment 'Lower spending after a losing year' in the Quebec `index.html`; the panel text is split into small elements so the translator matches each piece. Run `python3 scripts/audit_french.py` after wording changes.
- Test: `python3 scripts/test_lean_year.py`.
