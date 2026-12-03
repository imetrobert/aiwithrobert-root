<!-- Recipe from imetrobert/aiwithrobert-retireqc docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireqc/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert-retireqc (Quebec retirement planner retireqc.aiwithrobert.com (EN/FR)). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireqc/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert-retireqc (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## French gotchas (Quebec planner)
- In a `P.push` pattern a literal `?`, `(`, `)` must be escaped as `\\?`, `\\(`, `\\)` (two backslashes in the JS string). An unescaped `?` silently stops the pattern matching.
- An `EXACT` key must equal the current English text; if you reword the English, update the key (stale keys leave English on screen). `EXACT` is also tried with `<strong>`/`<em>` tags removed.
- `statements.js` re-renders itself on the `qcrp-lang` event; its file button is a styled label (the native "Choose File" box is hidden), text in `TXT.en` / `TXT.fr`.
- Audit: open `?lang=fr`, walk every step, popup and result view, and look for English. Popup titles go through the translator in `showInfo`.
- Account tags and labels built in code (e.g. "RRSP → TFSA", "surplus → …", "You : …", "Your spouse, 2055") need their own `P.push` patterns; check them with a deficit plan, a defined-benefit pension, life events and couple mode on `?lang=fr`.
- French audit: run `python3 scripts/audit_french.py` after any English wording change (needs `pip install playwright` and `playwright install chromium`). It exits 0 when no English is left (the "Switch to English" button is ignored); each hit is printed with the screen it was on.
