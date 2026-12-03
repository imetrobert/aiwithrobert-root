<!-- Recipe from imetrobert/aiwithrobert-toolkit docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert-toolkit/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert-toolkit (Toolkit (admin) toolkit.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert-toolkit/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert-toolkit (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Testimonial publish note ("refresh now" box)

After Publish, Unpublish or saving a live testimonial, `tmSyncBox()` (index.html, next to `tmSave`) shows a box with the next automatic refresh time of the site's
"Sync testimonials" workflow (`TM_SYNC`: Seniors repo imetrobert/aiwithrobert 09:17 UTC, Business repo imetrobert/aiwithrobert-biz 09:27 UTC; keep equal to the cron
lines in those repos' `sync-testimonials.yml`) and a button to the workflow page to run it now. If a cron time or repo name changes, edit `TM_SYNC`.
