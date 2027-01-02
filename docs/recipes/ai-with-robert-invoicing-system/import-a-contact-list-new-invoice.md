<!-- Recipe from imetrobert/ai-with-robert-invoicing-system docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/ai-with-robert-invoicing-system/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/ai-with-robert-invoicing-system (Invoicing invoices.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/ai-with-robert-invoicing-system/main/CLAUDE.md
Answer with ONE change file for imetrobert/ai-with-robert-invoicing-system (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## "Import a contact" list (new invoice)
`src/components/LeadImport.jsx` lists every contact the toolkit knows about, whatever stage of the sales pipeline it is in, plus the website inquiries and waitlist sign-ups
that have not become a lead yet. The pipeline contacts come from the toolkit's own sessions (table `toolkit_sessions`, the lead inside `data`): the stage is read from
`lead.status` and shown on the line, an archived lead is left out, and a lead in any other stage, won and lost included, is offered. A website row whose email is already in
the pipeline is not offered twice. Logic: `src/lib/pipelineContacts.js` (tested by `scripts/check_pipeline_import.mjs`, run from `check_usual_services.mjs` so the robot's
check line covers it); wiring: `load()` in `LeadImport.jsx`. If the toolkit table cannot be read, the list falls back to the website rows not archived.

### Lead to invoice handoff
The toolkit's Won lead card has "Create invoice" (`#/invoice/new?brand=..&lead_name=..&lead_email=..&lead_org=..&lead_lang=..`). `applyLeadParams()` in `InvoiceForm.jsx` reads those (run once, after the client list loads):
a returning client (same email) gets saved address and usual services; a new one gets the name, email, company and language, and a suggested service line from their latest `site_inquiries` row (`suggestServiceIds`).
Change the parameter names in both repos together (toolkit `invoiceUrl()` in index.html).
