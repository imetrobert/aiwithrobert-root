<!-- Recipe from imetrobert/aiwithrobert-biz docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert-biz/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert-biz (Business site biz.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert-biz/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert-biz (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Fix how a page looks on a phone
Styles are split by part of the page; never edit `css/styles.css` (generated from these on push).
- Layout at phone or tablet width: `css/responsive.css` (about 7 KB; breakpoints 1200, 1024 and 768 px). Most phone fixes go here.
- Cards, pricing, testimonials, FAQ, contact and other sections: `css/sections.css` (about 17 KB).
- Top menu and language switch: `css/nav.css`; hero: `css/hero.css`; fonts and shared spacing: `css/base.css`.
All are small enough to open whole: `https://raw.githubusercontent.com/imetrobert/aiwithrobert-biz/main/css/FILE.css`.
Ask Robert for the page address, the phone (iPhone model is enough) and a screenshot or a description of what is wrong.
Prefer adding a rule inside the existing `@media (max-width: 768px)` block of `responsive.css` over changing a desktop rule.
The robot rebuilds `css/styles.css` before its checks. After it is green, Robert force-reloads the page on the phone.
