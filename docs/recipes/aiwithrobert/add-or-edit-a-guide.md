<!-- Recipe from imetrobert/aiwithrobert docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert (Seniors site seniors.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Add or edit a guide
Edit `scripts/articles_data.py` only (EN and FR blocks), then `python3 scripts/build_articles.py` (CI also runs it). It rebuilds the pages, the
`GUIDES:START/END` block in `sitemap.xml` and `## Guides` in `llms.txt`. Independence wording (Bell Canada) and the Person id are set in `build_articles.py`.
