<!-- Recipe from imetrobert/ai-with-robert-invoicing-system docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/ai-with-robert-invoicing-system/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/ai-with-robert-invoicing-system (Invoicing invoices.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/ai-with-robert-invoicing-system/main/CLAUDE.md
Answer with ONE change file for imetrobert/ai-with-robert-invoicing-system (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Change brand colours, logo or tagline
`src/lib/brands.js` (logos in `public/logos/`). Email header banners are images (Gmail dark mode inverts HTML): rebuild the four banner pictures:
GitHub, **Actions**, **Rebuild email banners**, **Run workflow** (merge the colour or wording change first). It needs no computer. If the pictures really change it pushes the branch `bot/email-banners` and prints a link in the run summary (GitHub does not let Actions open the PR itself): open the link, tap Create pull request, check the four pictures under Files changed, merge, wait for Deploy, reload the app in Safari. If nothing changed the run says "already up to date" and makes no branch.
