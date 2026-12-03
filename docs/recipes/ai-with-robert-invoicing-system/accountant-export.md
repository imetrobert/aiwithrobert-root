<!-- Recipe from imetrobert/ai-with-robert-invoicing-system docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/ai-with-robert-invoicing-system/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/ai-with-robert-invoicing-system (Invoicing invoices.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/ai-with-robert-invoicing-system/main/CLAUDE.md
Answer with ONE change file for imetrobert/ai-with-robert-invoicing-system (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Accountant export
Tax Summary screen: choose year, period (full year or a quarter, by service date) and what to include, then "Accountant CSV". Logic: `src/lib/accountantExport.js` (summary per brand + both brands, then one row per invoice with GST, HST and QST split; opens in Excel with accents). Tax split per invoice: `getTaxBreakdown()` in `invoiceUtils.js` (shared with the on-screen Tax Summary). Tested by `scripts/check_due_and_export.mjs`.
