<!-- Recipe from imetrobert/Facebook-marketplace-generator docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/Facebook-marketplace-generator/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/Facebook-marketplace-generator (Marketplace listings fbmarket.imetrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/Facebook-marketplace-generator/main/CLAUDE.md
Answer with ONE change file for imetrobert/Facebook-marketplace-generator (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## A Gemini model was retired or generation fails with "no longer available"
Models are discovered from the key, not hard-coded. If a retired name keeps being picked, add it to the `RETIRED` pattern in
`js/gemini.js` (above `rankModels`). Family preference (flash-lite first, then flash, then pro) is `MODEL_PREFERENCES.tiers` in
`js/config.js`. A seller can also pick a model in Settings. Then `npm test` (tests/models.test.mjs asserts the ranking).
