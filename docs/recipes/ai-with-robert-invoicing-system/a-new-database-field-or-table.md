<!-- Recipe from imetrobert/ai-with-robert-invoicing-system docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/ai-with-robert-invoicing-system/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/ai-with-robert-invoicing-system (Invoicing invoices.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/ai-with-robert-invoicing-system/main/CLAUDE.md
Answer with ONE change file for imetrobert/ai-with-robert-invoicing-system (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## A new database field or table
Migration file in `supabase/migrations/` WITH the Data API grants (copy `20261110210000_add_email_send_log.sql`), run it by hand in the Supabase
SQL editor BEFORE deploying, then update `supabase/schema.sql`. For a new invoice field also: `InvoiceForm.jsx`, the three renderers
(`pdfGenerator.js`, `InvoicePublic.jsx`, `InvoiceView.jsx`) and `invoice_public_v` if the client page needs it.
