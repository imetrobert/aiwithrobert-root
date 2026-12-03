<!-- Recipe from imetrobert/claims-tracker docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/claims-tracker/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/claims-tracker (Claims tracker tax.imetrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/claims-tracker/main/CLAUDE.md
Answer with ONE change file for imetrobert/claims-tracker (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## 7. Add a field to every claim (e.g. "receipt number")
Needs a database change: add the column in the Supabase SQL editor
(`alter table public.claims add column receipt_no text;`), no new grants needed for an existing
table. Then add it in `saveReviewed()`, `renderClaims()` and the exports. The table definition is
documented in the Supabase-platform- repo, `migration/schema_claims.sql`.
