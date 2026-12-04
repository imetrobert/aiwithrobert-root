# Red runs in imetrobert/Ai-with-Robert-Invoicing-System: workflows only this repo has
Last changed: 2026-12-03. Read steps 1 and 2 of https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/WORKFLOW-ERRORS.md first (common errors); this page is step 3 for this repo.

### Ai-with-Robert-Invoicing-System (invoices.aiwithrobert.com)
| Workflow | Usual cause | Read | Fix |
|---|---|---|---|
| Checks | `check_money` / `check_due_and_export` / `check_payments` / `check_remittances` / `check_expenses` failed after a code change; `check_prices.py` = a Business price differs from biz.aiwithrobert.com | `CLAUDE.md` "Cheap-edit habits", `docs/common-edits.md` | Price drift: make `BUSINESS_SERVICES` in `src/lib/services.js`, the biz Pricing section and the toolkit `FX_PRICE` equal. Other: fix the named file |
| Supabase Keep-Alive (daily) | Supabase paused the free project, or the anon key changed | `docs/KEYS.md` | Supabase dashboard > restore the project; or update `VITE_SUPABASE_ANON_KEY` |
| Rebuild email banners | Pressed by hand; Pillow/font step failed | `CLAUDE.md` table row "Email header banners" | Re-run |

Links for the files named above (open these exact links; never build a link yourself):
- CLAUDE.md: https://raw.githubusercontent.com/imetrobert/Ai-with-Robert-Invoicing-System/main/CLAUDE.md
- docs/common-edits.md: https://raw.githubusercontent.com/imetrobert/Ai-with-Robert-Invoicing-System/main/docs/common-edits.md
- docs/KEYS.md (keys and secrets): https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/KEYS.md
- docs/CHANGE-FILES.md: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/CHANGE-FILES.md

Another file of this repo: open its CLAUDE.md, https://raw.githubusercontent.com/imetrobert/Ai-with-Robert-Invoicing-System/main/CLAUDE.md
