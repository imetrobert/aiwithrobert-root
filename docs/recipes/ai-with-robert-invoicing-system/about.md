<!-- Recipe from imetrobert/ai-with-robert-invoicing-system docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/ai-with-robert-invoicing-system/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/ai-with-robert-invoicing-system (Invoicing invoices.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/ai-with-robert-invoicing-system/main/CLAUDE.md
Answer with ONE change file for imetrobert/ai-with-robert-invoicing-system (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

# Common edits — recipes (invoices.aiwithrobert.com)

Deploy = merge/push to `main` (`.github/workflows/deploy.yml`). Reload the app on the phone after a deploy (a cached phone keeps
the old code). Weekly safety net: the "Checks" workflow runs `scripts/check_money.mjs` (tax and numbering rules) and
`scripts/check_prices.py` (Business prices equal the website); a red run means something drifted. Run either by hand from
GitHub > Actions > Checks > Run workflow.
