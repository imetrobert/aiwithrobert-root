<!-- Recipe from imetrobert/aiwithrobert-retireon docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireon/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert-retireon (Ontario retirement planner retireon.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireon/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert-retireon (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## 10. Change the sign-in screen, welcome banner or saved plans
Edit `account.js` only (texts are in `T`, English and French). Keep: encryption before upload, no secret keys,
no innerHTML. Run `python3 scripts/test_account.py`. The guide is `guide.pdf` in the repo root (replace the file to update it; `CFG.docs` points at it).
The same change usually belongs in the other planner's `account.js` too.
