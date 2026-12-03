<!-- Recipe from imetrobert/aiwithrobert-retireqc docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireqc/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert-retireqc (Quebec retirement planner retireqc.aiwithrobert.com (EN/FR)). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireqc/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert-retireqc (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## 20. Balance dates and forecast vs actual (Step 2 and results panel)
- Code: block `// ---- Balance dates and forecast vs actual` in `index.html` (`BAL`, `BAL_ACCTS`, `balOnChange`, `balRecordForecast`, `balForecastAt`, `balPanelHtml`, `balRender`). Hooks: `getFormProfile` (balDates/balFc/balLog), `populateFormRaw` (`balLoad`), `calculateRetirementPlan` (`balRecordForecast` after the final run), `planSig` (ignores `balFc`), `runSimulation` returns `accum`.
- To add an account: add a row to `BAL_ACCTS` (input id, key, label) and the same key position in the forecast row built in `balRecordForecast`.
- Display: in Step 2 the box is collapsed with a green tick and the next refresh date while balances are up to date, and opens in red when a refresh is due; on the results page it appears only when a refresh is due (`balPanelHtml('step2' | 'results')`).
- To change when a balance counts as old: `BAL_STALE_DAYS` (365). Minimum gap before a comparison is logged: `BAL_MIN_T` (0.25 year).
- Panel text sits in separate small elements on purpose so the French translator can match each piece (`EXACT` / `P.push` entries 'Balance check-up' and following in the Quebec `index.html`); run `python3 scripts/audit_french.py` after wording changes.
- Test: `python3 scripts/test_balance_dates.py` (forecast starts at the entered balances, stamping, comparison, stale flag, save/load, planSig, import, French).
