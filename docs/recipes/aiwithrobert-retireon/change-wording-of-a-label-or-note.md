<!-- Recipe from imetrobert/aiwithrobert-retireon docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireon/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert-retireon (Ontario retirement planner retireon.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireon/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert-retireon (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## 2. Change wording of a label or note
Use ONE replace-everywhere block with the exact old text as it shows on screen (it also renames the matching entries in the tests and the guide):
```
@@@ REPLACE ALL IN: index.html, scripts/*.py, docs/guide/en.md
@@@ FIND
Show my plan
@@@ REPLACE
Show my retirement plan
@@@ END
```
English only: there is no French layer in this app.
Do not touch ids or `onrp_`/`qcrp_`/`csl_` keys. The robot runs every test before keeping the change; if it refuses, read `changes/failed/NAME.why.txt`.
