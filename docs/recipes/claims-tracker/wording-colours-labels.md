<!-- Recipe from imetrobert/claims-tracker docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/claims-tracker/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/claims-tracker (Claims tracker tax.imetrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/claims-tracker/main/CLAUDE.md
Answer with ONE change file for imetrobert/claims-tracker (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## 8. Wording, colours, labels
Text you see on screen: ONE replace-everywhere block with the exact words as they show (no code reading needed;
tested 2026-12-05):
```
@@@ REPLACE ALL IN: index.html
@@@ FIND
Claims Tracker
@@@ REPLACE
Tax Claims Tracker
@@@ END
```
If the words also appear inside code you did not mean to change, use a normal FIND/REPLACE on that one line instead
(open `docs/chunks/INDEX.md` to find the piece). Colours: the `:root` CSS variables near the top of `index.html`.
