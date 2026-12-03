<!-- Recipe from imetrobert/ai-with-robert-invoicing-system docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/ai-with-robert-invoicing-system/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/ai-with-robert-invoicing-system (Invoicing invoices.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/ai-with-robert-invoicing-system/main/CLAUDE.md
Answer with ONE change file for imetrobert/ai-with-robert-invoicing-system (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Tax rates or invoice numbers
`src/lib/invoiceUtils.js`: `getProvinceTaxRate` (QC 14.975 = GST 5 + QST 9.975, ON 13, Atlantic 15, others 5), `generateInvoiceNumber`
(Seniors `AWR-YYYYMM-001`, Business `AWR-B-YYYYMM-001`). After any change run `node scripts/check_money.mjs`.
