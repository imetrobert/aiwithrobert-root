<!-- Recipe from imetrobert/aiwithrobert-retireon docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireon/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert-retireon (Ontario retirement planner retireon.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireon/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert-retireon (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## 22. Back button in the header and Save scenario at the top of the results
- Back: button `#navBackBtn` ("← Back") in the header next to Menu; block `// ---- Back button in the top bar` (`NAV_HIST`, `navBack`, `navBackUi`) wraps `showStep` so every screen change records where you came from. Back closes an open menu first, otherwise returns to the last screen (or the previous step). Hidden only on the first screen with no history. Sheets (expense list, info notes) keep their own close buttons.
- Results: a second "💾 Save scenario" button (`#saveScenarioTop`) sits next to "Test different returns"; it calls the same `saveScenario()` as the one at the bottom.
- Test: `python3 scripts/test_nav_back.py`.
