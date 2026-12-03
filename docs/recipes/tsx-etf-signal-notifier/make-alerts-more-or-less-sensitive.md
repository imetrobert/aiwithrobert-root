<!-- Recipe from imetrobert/tsx-etf-signal-notifier docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/tsx-etf-signal-notifier/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/tsx-etf-signal-notifier (ETF tracker invest.imetrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/tsx-etf-signal-notifier/main/CLAUDE.md
Answer with ONE change file for imetrobert/tsx-etf-signal-notifier (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## 2. Make alerts more or less sensitive
`src/lib/signalRules.js`: `STRETCH_PCT` (alert when price is this % above or below its 200-day
average; default 10). Smaller = more alerts. `STRETCH_EXIT_PCT` (default 8) is where the alert state
ends again: keep it about 2 below `STRETCH_PCT`, or a price sitting at the line repeats the same alert
every hour. `TREND_BAND_PCT` (0.25) does the same for the golden/death cross. Run `npm test` after a
change. Dedupe goes through `etf_signal_state`; do not remove that.
