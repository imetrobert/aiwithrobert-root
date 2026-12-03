<!-- Recipe from imetrobert/ai-with-robert-invoicing-system docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/ai-with-robert-invoicing-system/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/ai-with-robert-invoicing-system (Invoicing invoices.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/ai-with-robert-invoicing-system/main/CLAUDE.md
Answer with ONE change file for imetrobert/ai-with-robert-invoicing-system (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Business expenses (sole proprietor, Quebec)
- Page `/expenses` (`src/components/Expenses.jsx`): Expenses, Mileage and Year summary tabs. All maths is in `src/lib/expenses.js`; test `node scripts/check_expenses.mjs`.
- Add or rename a category: edit `CATEGORIES` in `expenses.js` (id, label, federal T2125 line) AND the `category` check list in the migration/schema (run the change in Supabase). Meals are halved by the `meals` id; car costs are prorated by the `vehicle` id.
- Receipt photos go to the private Supabase bucket `receipts` (5 MB cap, shrunk to about 1600 px on the phone); viewed by 2-minute signed links. Deleting an expense deletes its photo.
- "I am registered for GST/QST" ticks per expense: ticked = tax is claimed back (not part of the cost); unticked = tax counts as part of the cost. Before registering, leave it unticked.
- Equipment over about $500 uses the `capital` category: it is listed but not deducted (capital cost allowance is the accountant's job).
- Year summary revenue = paid invoices by service date; tax collected = sent and paid invoices. Not tax advice; keep receipts 6 years.
