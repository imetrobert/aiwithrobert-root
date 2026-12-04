# Red runs in imetrobert/Facebook-marketplace-generator: workflows only this repo has
Last changed: 2026-12-03. Read steps 1 and 2 of https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/WORKFLOW-ERRORS.md first (common errors); this page is step 3 for this repo.

### Facebook-marketplace-generator, claims-tracker (Deploy Supabase function)
| Workflow | Usual cause | Read | Fix |
|---|---|---|---|
| Deploy Supabase function (pressed by hand) | `SUPABASE_ACCESS_TOKEN` expired (most common), `GEMINI_API_KEY` not set, or the check after deploy got 404 | `RUNBOOK.md` of that repo, `docs/KEYS.md` | Renew the token at supabase.com > Account > Access Tokens, update the secret, re-run |
| Checks (marketplace) | `npm test` (Playwright) failed after a change in `js/` | `README.md` "Tests" | Fix the named file; a single browser timeout: re-run |

Links for the files named above (open these exact links; never build a link yourself):
- RUNBOOK.md: https://raw.githubusercontent.com/imetrobert/Facebook-marketplace-generator/main/RUNBOOK.md
- README.md: https://raw.githubusercontent.com/imetrobert/Facebook-marketplace-generator/main/README.md
- docs/KEYS.md (keys and secrets): https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/KEYS.md
- docs/CHANGE-FILES.md: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/CHANGE-FILES.md

Another file of this repo: open its CLAUDE.md, https://raw.githubusercontent.com/imetrobert/Facebook-marketplace-generator/main/CLAUDE.md
