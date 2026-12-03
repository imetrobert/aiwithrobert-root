<!-- Recipe from imetrobert/aiwithrobert-biz docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert-biz/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert-biz (Business site biz.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert-biz/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert-biz (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Add or change a before/after example (`#examples`)
Cards use keys `ba1-` to `ba6-` (`-title`, `-before`, `-after`, `-worth`). To add card 7: copy one `<div class="ba-card">` in
`index.html`, add four `ba7-*` keys in `js/i18n.js` (en + fr), keep the "Illustration: N a week, M minutes saved on each, is X hours a week" line
(hours stay inside the "two to three hours" in `ba-math-text`). Examples are illustrations, never client results, and must be doable
on a low-cost plan (no "runs by itself" claims). The grid is three columns, so keep the count a multiple of three. Subtitle key `ba-subtitle` says how many.
Each card has a picture in `img/`: `ba-quote.webp`, `ba-updates.webp`, `ba-followup.webp`, `ba-advisor.webp`, `ba-documents.webp`, `ba-maintenance.webp` (800 px wide WebP, each under 25 KB, `alt=""` because they are decorative, class `ba-img`). To change one, Robert uploads a new WebP on GitHub with the SAME file name and about the same size; free Claude cannot upload images. A new card needs its own picture file and an `<img class="ba-img" ...>` copied from a neighbouring card. No pictures of people or invented clients.
