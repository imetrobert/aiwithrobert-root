<!-- Recipe from imetrobert/aiwithrobert docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert (Seniors site seniors.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## After any content change
Bump `<lastmod>` for `/` and `/fr/` in `sitemap.xml`. The IndexNow workflow pings search engines on push.

### Published testimonials (added from the toolkit)
`js/testimonials.js` (separate file, NOT in bundle.js, home page only) calls the public Supabase RPC `public_testimonials(site)` and appends the testimonials Robert published in the toolkit's "Testimonials" screen as extra cards in the existing testimonials container (same classes, so styling is inherited).
Only consented, approved wording is ever returned (checked by the database). To remove one, unpublish it in the toolkit, not here. The hand-written testimonial cards in index.html and i18n.js are unchanged. The `?v=` stamp is automatic (scripts/stamp_assets.py).

### Testimonials are no longer hand-written here (2026-11-17)
The hand-written testimonial cards and their i18n keys were removed. The section starts hidden (`display:none` in index.html) and `js/testimonials.js` reveals it when at least one testimonial is published in the toolkit's Testimonials screen. Do not add testimonial text to index.html or i18n.js; add it in the toolkit.
Still hand-written on purpose (AI-facing copies): the Review JSON-LD and the quote in llms.txt on the Seniors site; update them if the wording of a published testimonial changes.

### Google review link on a testimonial (Seniors only)
Each published testimonial can carry an optional Google review link (set in the toolkit's Testimonials screen, field "Google review link"). `js/testimonials.js` (`reviewLinks: true` here only; the Business site has no Google profile) shows it as the "See this review on Google" button (`.testimonial-gbp-link`, EN/FR by page path). Only https links on Google domains are accepted.

### Testimonials are baked into the page every morning (2026-11-17)
`scripts/sync_testimonials.py` (workflow "Sync testimonials", daily 09:17 UTC and on demand) reads the public RPC `public_testimonials`, writes the cards between `<!-- TESTIMONIALS:START/END -->` in index.html, shows or hides the `#testimonials` section, and rewrites the Review JSON-LD and the "## Testimonials" section of llms.txt (anonymous testimonials are left out of the JSON-LD). `fr/index.html` is rebuilt from it.
Right after publishing or unpublishing in the toolkit: Actions > Sync testimonials > Run workflow. Until then `js/testimonials.js` adds new ones live (it skips quotes already in the page). Never edit the baked cards or those blocks by hand. Offline test: `TESTIMONIALS_JSON=rows.json python3 scripts/sync_testimonials.py`.
The Google button label is i18n key `testimonial-gbp-link`.

### Testimonial language (2026-11-17)
Each testimonial says which language it was written in (`lang`) and may carry an approved translation (`text_alt`, `context_alt`), both set in the toolkit's Testimonials screen. The English page shows English wording and /fr/ shows French. With no translation the original is shown with a small label ("Testimonial in its original language (French)" / "Témoignage dans sa langue d’origine (anglais)", CSS `.testimonial-original`). Same rule in `js/testimonials.js` (`wording()`) and `scripts/sync_testimonials.py` (`pick()`); the sync stores the French cards in a comment after `TESTIMONIALS:END` and `scripts/build_fr_page.py` (`swap_testimonials`) moves them into /fr/. Never edit those by hand; change the label wording in both files.
