<!-- Recipe from imetrobert/imetrobert-retire docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/imetrobert-retire/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/imetrobert-retire (Personal retirement planner retire.imetrobert.com (Quebec)). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/imetrobert-retire/main/CLAUDE.md
Answer with ONE change file for imetrobert/imetrobert-retire (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## 20. Balance dates and forecast vs actual (Step 2 and results panel)
- Code: block `// ---- Balance dates and forecast vs actual` in `index.html` (`BAL`, `BAL_ACCTS`, `balOnChange`, `balRecordForecast`, `balForecastAt`, `balPanelHtml`, `balRender`). Hooks: `getFormProfile` (balDates/balFc/balLog), `populateFormRaw` (`balLoad`), `calculateRetirementPlan` (`balRecordForecast` after the final run), `planSig` (ignores `balFc`), `runSimulation` returns `accum`. ETF import: `applyTrackerImport` sets `balAsOf` to the export's date.
- To add an account: add a row to `BAL_ACCTS` (input id, key, label) and the same key position in the forecast row built in `balRecordForecast`.
- Display: in Step 2 the box is collapsed with a green tick and the next refresh date while balances are up to date, and opens in red when a refresh is due; on the results page it appears only when a refresh is due (`balPanelHtml('step2' | 'results')`).
- To change when a balance counts as old: `BAL_STALE_DAYS` (365). Minimum gap before a comparison is logged: `BAL_MIN_T` (0.25 year).
- Panel text sits in separate small elements on purpose (keep it that way if French is ever added).
- Test: `python3 scripts/test_balance_dates.py` (forecast starts at the entered balances, stamping, comparison, stale flag, save/load, planSig, import, French).
