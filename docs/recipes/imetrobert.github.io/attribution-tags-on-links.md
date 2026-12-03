<!-- Recipe from imetrobert/imetrobert.github.io docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/imetrobert.github.io/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/imetrobert.github.io (Blog and personal site www.imetrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/imetrobert.github.io/main/CLAUDE.md
Answer with ONE change file for imetrobert/imetrobert.github.io (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Attribution tags on links
- Share buttons (LinkedIn, Email, Copy link, Share): tagged automatically, `utm_source=<channel>&utm_medium=share&utm_campaign=issue-YYYY-MM`
  (`utils.tag_share_links`; run `python3 scripts/tag_share_links.py` to re-tag old pages, safe to repeat).
- Links to biz.aiwithrobert.com: tagged `utm_source=imetrobert-blog` with a campaign per place (issue CTA, related reading, blog home).
- Links you post yourself on LinkedIn: add `?utm_source=linkedin&utm_medium=social&utm_campaign=<what it is>`.
- Never tag links between pages of www.imetrobert.com: it splits the visit in Google Analytics.
