<!-- Recipe from imetrobert/aiwithrobert-retireqc docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireqc/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert-retireqc (Quebec retirement planner retireqc.aiwithrobert.com (EN/FR)). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireqc/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert-retireqc (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## 23. Results cards fold; health and care credit worked out from Step 2
- Every results card (`.chart-card` and `.plan-sum` in Step 4) folds when its title is tapped: `resultCardsCollapsible()` (called at the end of `renderResultsUi`), state in `CC_STATE` while the page is open. Closed by default: the ids in `CC_CLOSED_BY_DEFAULT` (now `retCalendar`). A new card is foldable automatically if it is a `.chart-card` with an `<h3>` first.
- No inputs on the results page. The optional Step 2 card "Health and care costs" (`#careCostBox`, field `careCostAnnual`, saved with the scenario) feeds the credit shown in the results card `#careCard` (`careResultHtml`, formula `careCredit`, figures in `CARE`). Empty field: the card tells the person where to enter it.
- Test: `python3 scripts/test_care.py` (credit formula, no input on the card, automatic credit, folding, calendar closed).
