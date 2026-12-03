<!-- Recipe from imetrobert/Facebook-marketplace-generator docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/Facebook-marketplace-generator/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/Facebook-marketplace-generator (Marketplace listings fbmarket.imetrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/Facebook-marketplace-generator/main/CLAUDE.md
Answer with ONE change file for imetrobert/Facebook-marketplace-generator (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## New Supabase table
Migration in `supabase/` with explicit Data API grants in the SAME file (copy `supabase/usage.sql`), access through
`has_app_access('fb-marketplace')`. Run it by hand in the Supabase SQL editor before deploying. A test fails if a secret key appears in the client.
