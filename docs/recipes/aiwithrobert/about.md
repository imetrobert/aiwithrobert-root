<!-- Recipe from imetrobert/aiwithrobert docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert (Seniors site seniors.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

# Common edits — recipes (seniors.aiwithrobert.com)

Every recipe ends the same way: run `python3 scripts/check_site.py` and `python3 scripts/check_content_sync.py`
(or just push to `main`: CI rebuilds the bundle, CSS, `?v=` versions, French page and guide pages, runs both checks and
commits the result). Never hand-edit `fr/index.html`, `js/bundle.js`, `css/styles.css`, `articles/`, `fr/articles/`,
and never touch the `?v=` numbers.

Rule for any visible text with `data-i18n="key"`: change the SAME English text in `index.html` AND in `js/i18n.js` (en),
and write the French in `js/i18n.js` (fr). Find a key fast: `grep -n "key-name" index.html js/i18n.js`.
