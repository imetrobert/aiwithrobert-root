<!-- Recipe from imetrobert/aiwithrobert docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert (Seniors site seniors.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Change a price
Current prices are on the `Prices:` line of `CLAUDE.md` (keep this heading free of numbers: its page link is used in
prompts and would change with it).
**Free Claude: you do not need to open the code for this.** Each Seniors price appears in exactly three forms, in
`index.html`, `js/i18n.js` and `llms.txt` (checked 2026-12-03): `$N` (English), `N$` (French) and `"price": "N"`
(search-engine data). Change file for imetrobert/aiwithrobert, one block per form (example: in-home $65 to $70):
```
@@@ REPLACE ALL IN: index.html, js/i18n.js, llms.txt, CLAUDE.md
@@@ FIND
$65
@@@ REPLACE
$70
@@@ END
@@@ REPLACE ALL IN: js/i18n.js
@@@ FIND
65$
@@@ REPLACE
70$
@@@ END
@@@ REPLACE ALL IN: index.html
@@@ FIND
"price": "65"
@@@ REPLACE
"price": "70"
@@@ END
@@@ APPEND: docs/HISTORY.md
- YYYY-MM-DD: in-home session price changed from $65 to $70.
@@@ END
```
Then, only when it applies:
- **$35 group vs $275 Starter:** different offers; confirm which one Robert means.
- **Lowest or highest price changes** ($35 or $500): also `"priceRange": "$35 - $500 CAD"` in `index.html` (a FIND/REPLACE).
- **Package prices** ($275, $500): the saving text is derived ("Save $25" Starter, "Save $100" Complete, and per-hour
  figures like "$55/hr"); recompute it and change it the same way (REPLACE ALL on `Save $25` etc.).
- **The invoicing app** keeps its own copy: second change file for imetrobert/ai-with-robert-invoicing-system,
  `src/lib/services.js`, the line `rate: 65.00,` (FIND it with the `id:` line above it; read the file, it is small).
- If the robot says a form was "found nowhere", drop that block and resend.
The site rebuilds the French page by itself; `check_site.py` (run by the robot) fails if `llms.txt` and the page disagree.
