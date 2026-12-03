<!-- Recipe from imetrobert/tsx-etf-signal-notifier docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/tsx-etf-signal-notifier/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/tsx-etf-signal-notifier (ETF tracker invest.imetrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/tsx-etf-signal-notifier/main/CLAUDE.md
Answer with ONE change file for imetrobert/tsx-etf-signal-notifier (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Holding details, "Why no alert?" and Target mix (added 2026-12-02)
- Chart: the job saves one year of closes and 50/200-day averages per ticker in `etf_price_history`
  (`chartPoints` in `src/lib/signalRules.js`); `src/components/PriceChart.jsx` draws it. Longer chart:
  change `days` in `chartPoints` (252 = one year).
- "Why no alert?" wording: `src/lib/whyNoAlert.js` (uses the same thresholds as the job).
- Target mix: `src/lib/assetMix.js`. A fund guessed wrong: tap Details on the holding and pick what it
  counts as (saved in `etf_holdings.asset_class`), or add its symbol to `TICKERS` in `assetMix.js`.
  Drift band (5 points) is the `band` default in `rebalanceHints`. Targets live in table `etf_targets`.
- After any change: `npm test`.
