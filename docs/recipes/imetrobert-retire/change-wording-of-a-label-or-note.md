<!-- Recipe from imetrobert/imetrobert-retire docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/imetrobert-retire/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/imetrobert-retire (Personal retirement planner retire.imetrobert.com (Quebec)). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/imetrobert-retire/main/CLAUDE.md
Answer with ONE change file for imetrobert/imetrobert-retire (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## 2. Change wording of a label or note
Use ONE replace-everywhere block with the exact old text as it shows on screen (it also renames the matching entries in the tests):
```
@@@ REPLACE ALL IN: index.html, scripts/*.py
@@@ FIND
Show my plan
@@@ REPLACE
Show my retirement plan
@@@ END
```
English only: there is no French layer in this app.
Do not touch ids or `onrp_`/`qcrp_`/`csl_` keys. The robot runs every test before keeping the change; if it refuses, read `changes/failed/NAME.why.txt`.
