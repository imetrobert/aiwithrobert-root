# Red runs in imetrobert/jobs: workflows only this repo has
Last changed: 2026-12-03. Read steps 1 and 2 of https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/WORKFLOW-ERRORS.md first (common errors); this page is step 3 for this repo.

### jobs (jobs.imetrobert.com)
| Workflow | Usual cause | Read | Fix |
|---|---|---|---|
| Checks | `scripts/check_jobs.mjs` failed after a change | `CLAUDE.md` "Checks" | Fix the file it names |
| Job scan (Refresh button) | Gemini quota (Step 1), `SUPABASE_SERVICE_ROLE_KEY` rejected, or a job board changed its feed | `SETUP.md` section "When something goes wrong" only | Quota: wait. A single source failing is logged and skipped; only paste if every source fails |

Links for the files named above (open these exact links; never build a link yourself):
- CLAUDE.md: https://raw.githubusercontent.com/imetrobert/jobs/main/CLAUDE.md
- SETUP.md: https://raw.githubusercontent.com/imetrobert/jobs/main/SETUP.md
- docs/KEYS.md (keys and secrets): https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/KEYS.md
- docs/CHANGE-FILES.md: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/CHANGE-FILES.md

Another file of this repo: open its CLAUDE.md, https://raw.githubusercontent.com/imetrobert/jobs/main/CLAUDE.md
