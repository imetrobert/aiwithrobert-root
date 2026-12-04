# Red runs in imetrobert/aiwithrobert-root: workflows only this repo has
Last changed: 2026-12-03. Read steps 1 and 2 of https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/WORKFLOW-ERRORS.md first (common errors); this page is step 3 for this repo.

### aiwithrobert-root (hub, aiwithrobert.com)
| Workflow | Usual cause | Read | Fix |
|---|---|---|---|
| Weekly health check | It found a real problem: a site down, a certificate or a date in `ops/expiries.json` coming due, a repo CLAUDE.md too big | the run's printed list | Fix what each FAIL line names; dates are edited in `ops/expiries.json` |
| Weekly Supabase backup | Missing or rotated `SUPABASE_SERVICE_KEY` / `BACKUP_PASSPHRASE` (the error says which) | `docs/BACKUP-RESTORE.md`, `docs/KEYS.md` | Renew the secret, re-run |
| Restore from a Supabase backup | Pressed by hand; `RESTORE` not typed exactly, or wrong run id | `docs/BACKUP-RESTORE.md` | Re-run with the exact inputs |
| Build Hub | Error in `scripts/build_hub.py` after an edit | that script's error line | One change file in `scripts/build_hub.py` |
| Apply change files (shared) | This is the robot every repo uses; its failure shows up as "Apply change file" in the other repo | Step 2 "Apply change file" | same |

Links for the files named above (open these exact links; never build a link yourself):
- docs/START-HERE.md: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/START-HERE.md
- docs/CHANGE-FILES.md: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/CHANGE-FILES.md
- docs/KEYS.md: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/KEYS.md
- docs/BACKUP-RESTORE.md: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/BACKUP-RESTORE.md
- docs/JANUARY-CHECKLIST.md: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/JANUARY-CHECKLIST.md
- ops/expiries.json: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/ops/expiries.json
- scripts/build_hub.py: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/scripts/build_hub.py
- docs/KEYS.md (keys and secrets): https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/KEYS.md
- docs/CHANGE-FILES.md: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/CHANGE-FILES.md

Another file of this repo: open its CLAUDE.md, https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/CLAUDE.md
