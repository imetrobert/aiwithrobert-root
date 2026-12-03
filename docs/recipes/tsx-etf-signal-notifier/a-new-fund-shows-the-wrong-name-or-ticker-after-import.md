<!-- Recipe from imetrobert/tsx-etf-signal-notifier docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/tsx-etf-signal-notifier/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/tsx-etf-signal-notifier (ETF tracker invest.imetrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/tsx-etf-signal-notifier/main/CLAUDE.md
Answer with ONE change file for imetrobert/tsx-etf-signal-notifier (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## 7. A new fund shows the wrong name or ticker after import
`src/lib/funds.js` (name cleanup and matching) and `src/lib/fundProxies.js` (stand-in tickers for
funds with no price feed). Keep `scripts/test-holdings-import.mjs` passing (`npm test`).
