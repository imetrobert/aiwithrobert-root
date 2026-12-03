<!-- Recipe from imetrobert/aiwithrobert-retireqc docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireqc/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert-retireqc (Quebec retirement planner retireqc.aiwithrobert.com (EN/FR)). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireqc/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert-retireqc (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## 2. Change wording of a label or note
Use ONE replace-everywhere block with the exact old text as it shows on screen (it also renames the matching entries in the tests, the guide and the French table):
```
@@@ REPLACE ALL IN: index.html, scripts/*.py, docs/guide/en.md
@@@ FIND
Show my plan
@@@ REPLACE
Show my retirement plan
@@@ END
```
French: add a second block the same way for the French text (copy it exactly as the French screen shows it; ask Robert if unsure), with `docs/guide/fr.md` in the list. If the English text had no French entry yet, add one with a normal FIND/REPLACE on the `Object.assign(EXACT, {` line. Test by hand: `window.QCRP_I18N.toggle()` in the browser console.
Do not touch ids or `onrp_`/`qcrp_`/`csl_` keys. The robot runs every test before keeping the change; if it refuses, read `changes/failed/NAME.why.txt`.
