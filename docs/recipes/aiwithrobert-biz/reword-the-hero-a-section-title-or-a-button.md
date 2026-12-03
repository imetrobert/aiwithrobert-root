<!-- Recipe from imetrobert/aiwithrobert-biz docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert-biz/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert-biz (Business site biz.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert-biz/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert-biz (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Reword the hero, a section title or a button
`grep -n 'data-i18n="hero-' index.html` (prefixes: `nav-`, `hero-`, `stat-`, `opp-`, `ba-`, `pricing-`/`price1-4-`, `service1-4-`, `process-`/`step1-3-`, `speaking-`,
`about-`/`exp-`, `feas-`/`contact-`, `faq-q-`/`faq-a-`, `footer-`). Meta title/description also live in `js/language.js` and must match `<head>`.
