<!-- Recipe from imetrobert/aiwithrobert docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert (Seniors site seniors.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Reword the hero, a title or a button
`grep -n 'data-i18n="hero-' index.html` (prefixes: `nav-`, `hero-`/`stat-`, `entity-aside`/`geo-summary`, `service1-3-`, `pricing-`/`badge-`, `about-`/`exp-`,
`testimonial1-`, `contact-`/`form-`/`free-call-`/`success-`, `faq-q-`/`faq-a-`, `footer-`). Meta title/description also live in `js/language.js`.
