# Red runs in imetrobert/aiwithrobert-retireqc: workflows only this repo has
Last changed: 2026-12-03. Read steps 1 and 2 of https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/WORKFLOW-ERRORS.md first (common errors); this page is step 3 for this repo.

### aiwithrobert-retireqc, aiwithrobert-retireon, imetrobert-retire (the three planners)
| Workflow | Usual cause | Read | Fix |
|---|---|---|---|
| Checks | A `scripts/test_*.py` or `check_planner.py` failed after a change; the line `FAIL ...` names the test | `docs/if-something-breaks.md` of that repo, then the recipe named in `docs/common-edits.md` | One change file fixing the named place. Tax test: compare `getDefaultTaxRules()` with the "2026 PARAMETERS" block of `scripts/test_tax.py` against the official table; never change both blindly. `check_drift` (Quebec): `account.js` differs between planners, copy the same version to all three. Flaky browser timeout once: re-run |
| Build guide (Quebec, Ontario) | Markup slip in `docs/guide/en.md` / `fr.md`, or push race with another guide build | `docs/guide/README.md` | Push race: harmless if another "Build guide" run near it is green. Otherwise fix the line named |
| Guide screenshots | Browser could not open a screen (pressed by hand) | none | Re-run; then run Build guide |
| Tax rules draft (free AI) | "STOPPED: Gemini did not answer (... HTTP 429)": the free quota is used (it already waited and retried, then tried a second model); "draft is ready on branch ... GitHub did not let Actions open the pull request"; or the drafted figures failed the sanity check | `docs/common-edits.md` "Yearly figures to refresh" | 429: run it again the next day (Actions > Tax rules draft (free AI) > Run workflow). Pull request not allowed: open the compare link in the error and tap Create pull request. Sanity check: nothing was proposed; update by hand later from the official tables |

Links for the files named above (open these exact links; never build a link yourself):
- docs/if-something-breaks.md: https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireqc/main/docs/if-something-breaks.md
- docs/common-edits.md: https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireqc/main/docs/common-edits.md
- docs/guide/README.md: https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireqc/main/docs/guide/README.md
- docs/KEYS.md (keys and secrets): https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/KEYS.md
- docs/CHANGE-FILES.md: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/CHANGE-FILES.md

Another file of this repo: open its CLAUDE.md, https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireqc/main/CLAUDE.md
