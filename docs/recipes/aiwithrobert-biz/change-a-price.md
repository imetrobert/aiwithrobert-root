<!-- Recipe from imetrobert/aiwithrobert-biz docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert-biz/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert-biz (Business site biz.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert-biz/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert-biz (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Change a price
Keys: `price1-amt` to `price4-amt` (Assessment, Workflow Setup, Team Training, Starter Bundle), `pricing-also` (talks, monthly
support, extra help), `pricing-note`. Edit in `index.html` + `js/i18n.js` (en + fr), then ALSO:
- `llms.txt` Pricing line
- FAQ answer `faq-a-cost` (if it quotes the number)
- `ba-math-text` (before/after section) if the Workflow Setup price ($2,000) changes
- JSON-LD `"price"` / offer fields near the top of `index.html` (and `FR_SUBS` in `scripts/build_fr_page.py` if you reword a JSON-LD string)
- the toolkit's `FX_PRICE` (repo aiwithrobert-toolkit) and the invoicing app's `BUSINESS_SERVICES` (`src/lib/services.js`) must stay equal.
`check_site.py` fails if a home-page price is missing from `llms.txt`.
