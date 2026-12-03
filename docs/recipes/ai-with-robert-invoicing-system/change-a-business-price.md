<!-- Recipe from imetrobert/ai-with-robert-invoicing-system docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/ai-with-robert-invoicing-system/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/ai-with-robert-invoicing-system (Invoicing invoices.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/ai-with-robert-invoicing-system/main/CLAUDE.md
Answer with ONE change file for imetrobert/ai-with-robert-invoicing-system (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Change a Business price
1. Change the website first (see the Business repo `docs/common-edits.md`: Pricing section, llms.txt, FAQ, `ba-math-text`).
2. Here: `src/lib/services.js`, `BUSINESS_SERVICES`, the `rate:` of that line (and its `name`/`description` if the wording changed).
3. The toolkit's `FX_PRICE` (repo aiwithrobert-toolkit, `index.html`) must also match.
4. Run Checks; it must be green.
