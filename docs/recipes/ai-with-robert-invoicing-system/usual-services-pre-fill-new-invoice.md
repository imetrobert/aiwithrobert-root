<!-- Recipe from imetrobert/ai-with-robert-invoicing-system docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/ai-with-robert-invoicing-system/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/ai-with-robert-invoicing-system (Invoicing invoices.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/ai-with-robert-invoicing-system/main/CLAUDE.md
Answer with ONE change file for imetrobert/ai-with-robert-invoicing-system (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Usual services pre-fill (new invoice)
Picking a client (or a Business company) in the new-invoice form fills the service lines from that client's last 5 invoices of the same brand: only services that
appear on EVERY one of them, with their most common quantity, people and rate (a tie goes to the newest). It only runs on a new invoice whose lines are still empty, so
it never overwrites anything typed, and every line stays editable. Logic: `src/lib/usualServices.js` (tested by `scripts/check_usual_services.mjs`, run by Checks);
wiring: `prefillUsualServices()` in `InvoiceForm.jsx`. To change how many invoices count, edit `USUAL_LOOKBACK`.
