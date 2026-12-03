<!-- Recipe from imetrobert/ai-with-robert-invoicing-system docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/ai-with-robert-invoicing-system/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/ai-with-robert-invoicing-system (Invoicing invoices.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/ai-with-robert-invoicing-system/main/CLAUDE.md
Answer with ONE change file for imetrobert/ai-with-robert-invoicing-system (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Reword anything the client sees (PDF, public page, email)
`src/lib/i18n.js`: change the EN and FR strings together. The in-app admin screens stay English.
The file is small (about 6 KB): read it whole from its raw link and write one change file with two FIND/REPLACE blocks, the EN line and the FR line (each key appears once per language, e.g. `    thanks: '...'`). Inside single quotes write a French apostrophe as `\'` or switch the line to double quotes; the robot builds the app and refuses the change if a quote is broken.
