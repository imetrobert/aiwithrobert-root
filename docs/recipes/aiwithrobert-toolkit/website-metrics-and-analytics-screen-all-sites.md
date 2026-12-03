<!-- Recipe from imetrobert/aiwithrobert-toolkit docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert-toolkit/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert-toolkit (Toolkit (admin) toolkit.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert-toolkit/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert-toolkit (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Website metrics and analytics screen (all sites)

Home button "Website analytics (both sites)" opens `analyticsScreen()` (search the file for it). `GA_BASE` is the shared GA4 property (539541576) and `GA_LINKS` the
one-tap reports (Realtime, traffic sources, pages, events); a different property id means changing `GA_BASE` and `ANALYTICS_LINKS`. GA cannot filter by Site from a link,
so each site has a field for the owner's own saved GA/Looker Studio view, kept in localStorage (`tk-ga-saved`, this device only).
