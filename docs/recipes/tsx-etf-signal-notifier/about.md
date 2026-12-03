<!-- Recipe from imetrobert/tsx-etf-signal-notifier docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/tsx-etf-signal-notifier/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/tsx-etf-signal-notifier (ETF tracker invest.imetrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/tsx-etf-signal-notifier/main/CLAUDE.md
Answer with ONE change file for imetrobert/tsx-etf-signal-notifier (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

# Common edits — recipes (ETF Tracker, invest.imetrobert.com)

Edit the one file named and commit to main. The site deploys on push (Actions → Deploy to GitHub Pages). Never
commit a secret (service-role key and EmailJS keys live in Actions secrets). Free tier only.
`supabase/schema.sql` auto-applies on push to main (apply-schema.yml) so it must stay idempotent.
