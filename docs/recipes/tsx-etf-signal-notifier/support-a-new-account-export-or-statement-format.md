<!-- Recipe from imetrobert/tsx-etf-signal-notifier docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/tsx-etf-signal-notifier/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/tsx-etf-signal-notifier (ETF tracker invest.imetrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/tsx-etf-signal-notifier/main/CLAUDE.md
Answer with ONE change file for imetrobert/tsx-etf-signal-notifier (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## 8. Support a new account export or statement format
`src/lib/holdingsExport.js` (detects the institution from the header row and parses the file),
`src/lib/statementCost.js` (Manulife PDF statement cost parser), tested by
`scripts/test-holdings-import.mjs`. Add a sample row to that test for the new format.
