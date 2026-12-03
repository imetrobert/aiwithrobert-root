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

Fastest way (no line copying): one replace-everywhere block per written form. Example, Workflow Setup $2,000 to $2,500
(English `$2,000`, French `2 000 $` with a plain space):
```
@@@ REPLACE ALL IN: index.html, js/i18n.js, llms.txt
@@@ FIND
$2,000
@@@ REPLACE
$2,500
@@@ END
@@@ REPLACE ALL IN: index.html, js/i18n.js, llms.txt
@@@ FIND
2 000 $
@@@ REPLACE
2 500 $
@@@ END
```
Then check by reading the text map pages `pricing.md` and `price1.md` to `price4.md`
(https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/text/aiwithrobert-biz/INDEX.md) for anything the
blocks miss: the Starter Bundle (`price4-amt`) is a discounted total of the others, so changing one price may mean changing
the bundle price too (ask Robert). Separate change files, one per repo: toolkit `FX_PRICE` (FIND `workflow: 2000,`) and
invoicing `src/lib/services.js` (FIND `rate: 2000.00,`); their own price recipes say more.
