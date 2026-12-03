<!-- Recipe from imetrobert/tsx-etf-signal-notifier docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/tsx-etf-signal-notifier/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/tsx-etf-signal-notifier (ETF tracker invest.imetrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/tsx-etf-signal-notifier/main/CLAUDE.md
Answer with ONE change file for imetrobert/tsx-etf-signal-notifier (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Import a Manulife statement PDF in one step (added 2026-11-28)
The Import page's single file box takes a Wealthsimple or Manulife holdings export (CSV) **or** a Manulife Statement of Account (PDF).
A PDF goes through `readStatementFile()` in `src/components/ImportHoldings.jsx`: `readStatementPdf` and `parseStatementLines` (`src/lib/statementCost.js`) read it on the device,
`statementToExportAccounts` gives it the same shape as an export, and `buildSections(..., fromStatement = true)` builds the review. A statement has no tickers, so funds already on file
(or remembered in `etf_fund_map`) match by name and new funds need a ticker (Find ticker). Removals are never pre-selected for a statement import (`include` is false for `remove` rows),
because a missing name there is not proof of a sale (USD accounts are skipped). A Wealthsimple statement PDF is read by `src/lib/wsStatement.js` (one account per statement, Portfolio Assets table; symbols get `.TO` unless the holding on file has another exchange; a US holding has no CAD cost on the statement). Tests: `npm test`
(`statementToExportAccounts` cases). The separate "attach statement" box under the cost notice still works for adding cost to an export.
