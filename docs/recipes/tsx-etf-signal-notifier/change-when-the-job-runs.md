<!-- Recipe from imetrobert/tsx-etf-signal-notifier docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/tsx-etf-signal-notifier/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/tsx-etf-signal-notifier (ETF tracker invest.imetrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/tsx-etf-signal-notifier/main/CLAUDE.md
Answer with ONE change file for imetrobert/tsx-etf-signal-notifier (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## 4. Change when the job runs
`src/lib/runWindow.js`: `EVENING_CRON` (UTC; the 21:30 weekday run, after the close). The workflow still
starts the job hourly, but every run that is not that one exits at the top of `scripts/run-signals.js`
before it fetches anything, so there is one check a day. The decision comes from the cron string in the
event payload, which is why a run GitHub starts hours late still counts as the run it was scheduled to
be. `src/lib/runFreshness.js` has the same time, for the dashboard's "last updated" warning: keep the two
in step. The `cron:` lines in `.github/workflows/daily-signals.yml` only decide when GitHub starts a run,
and editing them needs a hand edit (the change-file robot refuses workflow files).
GitHub pauses schedules after 60 days of no repo activity: Actions → Daily ETF signals → Enable workflow.
