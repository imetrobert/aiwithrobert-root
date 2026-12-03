<!-- Recipe from imetrobert/claims-tracker docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/claims-tracker/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/claims-tracker (Claims tracker tax.imetrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/claims-tracker/main/CLAUDE.md
Answer with ONE change file for imetrobert/claims-tracker (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## 3. Change the AI model (scan errors like "model not found" or quota 0)
`supabase/functions/claims-extract/index.ts`, the line `const MODEL = '...'`. Then Actions →
**Deploy Supabase function** → Run workflow (needs repo secret `SUPABASE_ACCESS_TOKEN`).
Google retires models often; use a current Flash-Lite name. The key itself is the Supabase secret
`CLAIMS_GEMINI_API_KEY` (Dashboard → Edge Functions → Secrets), changing it needs no redeploy.
