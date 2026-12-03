<!-- Recipe from imetrobert/claims-tracker docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/claims-tracker/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/claims-tracker (Claims tracker tax.imetrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/claims-tracker/main/CLAUDE.md
Answer with ONE change file for imetrobert/claims-tracker (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## 1. Add an insurer (e.g. Sun Life)
1. `index.html`, the `<select id="insurer-select">` (near line 166): add `<option value="Sun Life">Sun Life</option>`.
2. `buildExtractionPrompt(insurer)`: add a `'Sun Life': ...` line to the `hints` object describing
   the statement's column names (copy the Manulife or Blue Cross line and change the labels).
3. The insurer name is stored as text in `claims.insurer`; no database change needed.
