<!-- Recipe from imetrobert/Facebook-marketplace-generator docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/Facebook-marketplace-generator/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/Facebook-marketplace-generator (Marketplace listings fbmarket.imetrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/Facebook-marketplace-generator/main/CLAUDE.md
Answer with ONE change file for imetrobert/Facebook-marketplace-generator (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Change how listings are written (title, description, pricing method)
Edit `js/prompts.js`: `listingPrompt()` (wording and rules), `listingSchema` (response fields), `intakePrompt()` / `intakeSchema`
(the questions asked after the photos), `FB_CATEGORIES` / `FB_CONDITIONS` (must match Facebook's own values, keep them in English).
Open `docs/code-map.md` for line numbers. The tests check some exact sentences of the prompts, so to reword a
sentence use ONE replace-everywhere block over the code and the tests (tested 2026-12-05):
```
@@@ REPLACE ALL IN: js/prompts.js, tests/*.mjs
@@@ FIND
did not answer any of the questions
@@@ REPLACE
answered none of the questions
@@@ END
```
New rules or fields: a normal FIND/REPLACE in `js/prompts.js`; the robot runs `npm test` and refuses the change if a test breaks.
