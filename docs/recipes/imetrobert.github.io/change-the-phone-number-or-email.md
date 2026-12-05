<!-- Recipe from imetrobert/imetrobert.github.io docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/imetrobert.github.io/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/imetrobert.github.io (Blog and personal site www.imetrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/imetrobert.github.io/main/CLAUDE.md
Answer with ONE change file for imetrobert/imetrobert.github.io (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## 1. Change the phone number or email
Phone `514-250-8491` and email `robert@imetrobert.com` each appear in two places in `index.html`: the JSON-LD Person block near the top (`"email"`, `"telephone"`, about lines 68-69) and the `.contact-bar` in the body (about line 228). One replace-everywhere block changes every copy (tested 2026-12-05):
```
@@@ REPLACE ALL IN: index.html
@@@ FIND
robert@imetrobert.com
@@@ REPLACE
NEW@imetrobert.com
@@@ END
```
Same for the phone (`514-250-8491`). Pages redeploys about a minute after the robot applies it.
