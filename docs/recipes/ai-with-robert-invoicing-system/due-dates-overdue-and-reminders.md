<!-- Recipe from imetrobert/ai-with-robert-invoicing-system docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/ai-with-robert-invoicing-system/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/ai-with-robert-invoicing-system (Invoicing invoices.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/ai-with-robert-invoicing-system/main/CLAUDE.md
Answer with ONE change file for imetrobert/ai-with-robert-invoicing-system (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Due dates, overdue and reminders
- `invoices.due_date` (date, optional) and `invoices.reminded_at`; migration `supabase/migrations/20261127120000_add_due_date_and_reminders.sql` (run by hand first, then deploy).
- New invoices default to Net 15 (`DEFAULT_TERMS_DAYS` in `src/lib/invoiceUtils.js`); the form has a terms picker (`PAYMENT_TERMS`) and an editable date. Old invoices have no due date and never show as overdue.
- Overdue = status Sent + due date before today (Eastern): `daysOverdue()` / `isOverdue()`. Dashboard: red banner, "Overdue" status filter, red tag on the card. Invoice page: "Send reminder" button (sent invoices only) uses `sendInvoiceEmail(invoice, { reminder: true })`, wording keys `reminder*` and `amountOverdue` in `src/lib/i18n.js` (EN + FR), counts toward the EmailJS quota.
- The due date prints on the PDF, client page and email only while the invoice is unpaid.
