<!-- Recipe from imetrobert/aiwithrobert-biz docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert-biz/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert-biz (Business site biz.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert-biz/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert-biz (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## The Briefing (Insights) section

`#insights` (nav item "The Briefing") links to the blog at www.imetrobert.com/blog/, which is branded as this site's newsletter since 2026-11-17.
Wording: `nav-insights`, `insights-*` keys (EN + FR, same rule as everything else). The latest issue title, date and link between
`<!-- INSIGHTS:START/END -->` are baked every 30 minutes from the blog's RSS feed by `scripts/sync_insights.py` (workflow `sync-insights.yml`,
every 30 minutes, or Actions > Sync insights > Run workflow right after an issue is approved). Never edit that block by hand. The blog is English only, so the
FR page shows the English title (its label and note are French). If the blog moves or is renamed: change `FEED` / links in the script and the `utm_source=biz-site` links.
