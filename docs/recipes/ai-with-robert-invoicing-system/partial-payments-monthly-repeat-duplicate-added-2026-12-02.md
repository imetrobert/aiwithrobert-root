<!-- Recipe from imetrobert/ai-with-robert-invoicing-system docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/ai-with-robert-invoicing-system/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/ai-with-robert-invoicing-system (Invoicing invoices.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/ai-with-robert-invoicing-system/main/CLAUDE.md
Answer with ONE change file for imetrobert/ai-with-robert-invoicing-system (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Partial payments, monthly repeat, duplicate (added 2026-12-02)
- **Partial payments:** recorded on the invoice page ("Payments received"), stored in `invoices.payments`.
  Rules in `src/lib/payments.js` (an invoice marked Paid by hand always counts as fully paid). When some
  money came in, the PDF, client page and email show "Invoice total / Amount paid / Balance due"
  (EN/FR keys `invoiceTotal`, `amountPaid`, `balanceDue`, `balanceDueCad` in `src/lib/i18n.js`).
- **Monthly repeat:** "Repeat monthly" on an invoice sets `repeat_monthly` and `repeat_next`. On that date
  the dashboard shows it under "Ready to repeat"; "Create draft" opens `#/invoice/new?from=<id>&repeat=1`
  and, once saved, moves the original's `repeat_next` a month on (`src/lib/recurring.js`).
- **Duplicate:** the Duplicate button opens `#/invoice/new?from=<id>` (`copyFrom()` in `InvoiceForm.jsx`):
  same client, services, discount, tax and notes; new number, today's date, Draft; payments never copied.
- **Reminders** stay manual (the "Send reminder" button). Automatic reminders were built and removed on 2026-12-02 at Robert's request; the unused `invoice_settings` table and `auto_reminded_at` column were left in the database (harmless).
- Checks: `node scripts/check_payments.mjs`.
