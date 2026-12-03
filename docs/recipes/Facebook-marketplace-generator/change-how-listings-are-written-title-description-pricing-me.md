<!-- Recipe from imetrobert/Facebook-marketplace-generator docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/Facebook-marketplace-generator/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/Facebook-marketplace-generator (Marketplace listings fbmarket.imetrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/Facebook-marketplace-generator/main/CLAUDE.md
Answer with ONE change file for imetrobert/Facebook-marketplace-generator (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Change how listings are written (title, description, pricing method)
Edit `js/prompts.js`: `listingPrompt()` (wording and rules), `listingSchema` (response fields), `intakePrompt()` / `intakeSchema`
(the questions asked after the photos), `FB_CATEGORIES` / `FB_CONDITIONS` (must match Facebook's own values, keep them in English).
Open `docs/code-map.md` for line numbers. Run `npm test` (flow, questions and guided tests read the prompts).
