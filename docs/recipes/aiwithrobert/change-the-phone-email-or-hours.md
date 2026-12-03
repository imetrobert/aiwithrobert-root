<!-- Recipe from imetrobert/aiwithrobert docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert (Seniors site seniors.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Change the phone, email or hours
Phone 514-250-8491 and `seniors@aiwithrobert.com` repeat in the same places as prices plus the nav link and contact section
(`grep -rn "514-250-8491" index.html js/i18n.js js/language.js llms.txt`). `check_site.py` fails on any other phone or email
(form placeholders are allowed).
