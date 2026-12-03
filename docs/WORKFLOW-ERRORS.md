# GitHub "Run failed" emails: what each one means and how to fix it
Last changed: 2026-12-03 (if Robert says a newer date, open this link again with ?r= and any number added)

For free Claude, written to be read once from its raw link. Do not explore any repo. Find the repo and workflow name in
the email, read only the matching row, then follow it. Every fix goes to Robert as ONE change file
(`docs/CHANGE-FILES.md` here) or as a button to press. Never suggest paid Claude.

## Step 0: where the error lines are
The email alone does not contain the error. Its subject reads either
`[imetrobert/REPO] Run failed: WORKFLOW NAME - main (abc1234)` or `[imetrobert/REPO] WORKFLOW NAME workflow run`
(the email body then says "WORKFLOW NAME: All jobs have failed"). The error lines are saved automatically about a minute
after the failure at `https://raw.githubusercontent.com/imetrobert/REPO/main/docs/LAST-RED-RUN.md` (workflow name, failed
step, last ~40 lines). Open that first. The file does not exist until a repo's first failure after 2026-12-03 ("404: Not Found" is normal then).
Only if it shows an older run, or the repo has none, ask Robert to paste the
lines: email "View workflow run" > red job > red step > press and hold the last lines > Copy.

## Step 1: errors that mean the same thing in every repo (check these first)
| Text in the error lines | Meaning | Fix |
|---|---|---|
| `rejected`, `fetch first`, `non-fast-forward`, `cannot lock ref`, `failed to push` | Two bots pushed at the same moment (push race) | Re-run: run page > Re-run jobs > Re-run failed jobs. Nothing to change |
| `429`, `500`, `502`, `503`, `ETIMEDOUT`, `ECONNRESET`, `socket hang up`, `Could not resolve host`, `npm ERR! network`, `RPC failed`, a step stuck then cancelled | Temporary network or service hiccup | Re-run once. If it fails the same way twice, read its own row below |
| `401`, `403 Forbidden`, `Invalid API key`, `key rejected`, `JWT`, `Add these repository secrets`, `secret ... is not set` | A key expired, was rotated or is missing | `docs/KEYS.md` here: find the secret name from the error, renew it at the link, update it in the repo's Settings > Secrets and variables > Actions, re-run |
| `Resource not accessible by integration`, `Permission to ... denied to github-actions` | The workflow lost write permission | Repo Settings > Actions > General > Workflow permissions: "Read and write" and tick "Allow GitHub Actions to create and approve pull requests". Re-run |
| `RESOURCE_EXHAUSTED`, `quota`, `rate limit` with Gemini | Free Gemini daily limit used up | Wait until 3 am Eastern, then re-run. Never change code for this |
| Email subject "scheduled workflow ... disabled" (not "Run failed") | GitHub paused a schedule after 60 days without commits | Actions > that workflow > "Enable workflow". The Keepalive commit workflows normally prevent it |
| Email about a Dependabot pull request, or a red check on a PR | The PR's check failed; nothing reached the live site | Do not merge it. Close it, or paste its failing lines to fix the PR branch |
| `No artifacts named "github-pages" were found`, `Fetching artifact metadata failed`, deploy-pages failing in seconds | GitHub Pages hiccup (the upload worked, the deploy could not see it) | Re-run failed jobs. Nothing to change. Seen 2026-12-03 in the marketplace repo; re-run went green |
| `Process completed with exit code 1` and nothing else useful | The real message is a few lines higher | Ask Robert for 20 more lines above it |

## Step 2: workflows that exist in many repos
| Workflow name in the email | What it does | Usual cause | Fix |
|---|---|---|---|
| Apply change file | Applies a `changes/*.txt` file, runs the repo's checks, commits | A FIND text did not match the current file, or the repo's checks failed after applying | Nothing was changed. Read `changes/failed/NAME.why.txt` in that repo, then `docs/CHANGE-FILES.md` here; write a corrected change file with FIND copied from the current file (or its `docs/chunks` piece) |
| Chunks for free Claude | Cuts big files into `docs/chunks/` | Push race | Re-run. Harmless: only the pieces are stale until the next push |
| Clean merged branches | Deletes branches of merged PRs (pressed by hand) | Permission or a branch already gone | Re-run once; harmless if it keeps failing (branches just stay) |
| Keepalive commit (or Keepalive) | Tiny commit on the 1st and 15th so schedules keep running | Push race or permission | Re-run. If permission: Step 1 "Resource not accessible" row |
| pages build and deployment | GitHub's own publishing of the site | GitHub hiccup, almost always | Re-run. Twice red: Settings > Pages must show source `main` (or "GitHub Actions" for invoicing, jobs, ETF, marketplace) and the custom domain from `CNAME` |
| Deploy to GitHub Pages (invoicing, jobs, ETF, marketplace) | Builds the React/static app and publishes it | `npm run build` error = code mistake in the last commit; `npm ci` error = lock file out of date | Build error: the lines name the file and line; fix with one change file in that repo. `npm ci` error: say so; the fix is a lock-file update (needs a computer, `npm install`), so suggest reverting the last commit instead (GitHub web > the commit > Revert) |
| Build check / PR build check | Same build on a pull request | Same as above, but nothing went live | Do not merge the PR until it is green |
| Ping IndexNow (seniors, biz, blog) | Tells Bing about changed pages | Key file not yet published, or IndexNow answered 4xx | Harmless; re-run later. The site is unaffected |
| Make WebP copies of the photos | Makes `.webp` copies after a photo upload | Photo is not a real JPEG, or wrong name | Re-upload the photo as `.jpg` with the exact same file name (see that repo's CLAUDE.md "Photos") |

## Step 3: one-of-a-kind workflows, by repo
Full links for every file named below are listed at the end of this page.

### aiwithrobert-retireqc, aiwithrobert-retireon, imetrobert-retire (the three planners)
| Workflow | Usual cause | Read | Fix |
|---|---|---|---|
| Checks | A `scripts/test_*.py` or `check_planner.py` failed after a change; the line `FAIL ...` names the test | `docs/if-something-breaks.md` of that repo, then the recipe named in `docs/common-edits.md` | One change file fixing the named place. Tax test: compare `getDefaultTaxRules()` with the "2026 PARAMETERS" block of `scripts/test_tax.py` against the official table; never change both blindly. `check_drift` (Quebec): `account.js` differs between planners, copy the same version to all three. Flaky browser timeout once: re-run |
| Build guide (Quebec, Ontario) | Markup slip in `docs/guide/en.md` / `fr.md`, or push race with another guide build | `docs/guide/README.md` | Push race: harmless if another "Build guide" run near it is green. Otherwise fix the line named |
| Guide screenshots | Browser could not open a screen (pressed by hand) | none | Re-run; then run Build guide |
| Tax rules draft (free AI) | Gemini quota or key, or the drafted figures failed the sanity check | `docs/common-edits.md` "Yearly figures to refresh" | Quota/key: Step 1. Sanity check: nothing was proposed; update by hand later from the official tables (January checklist in `docs/JANUARY-CHECKLIST.md` here) |

### aiwithrobert (seniors.aiwithrobert.com) and aiwithrobert-biz (biz.aiwithrobert.com)
| Workflow | Usual cause | Read | Fix |
|---|---|---|---|
| Build Assets | `check_content_sync.py` (a `data-i18n` key differs between `index.html` and `js/i18n.js`, or a French entry is missing) or `check_site.py` (bad JSON-LD, broken anchor, wrong email/phone, price missing from llms.txt) | that repo's `CLAUDE.md` and `docs/common-edits.md` | The failing line names the key or file; one change file in `index.html` and/or `js/i18n.js` (en and fr). Business: JSON-LD wording also needs `FR_SUBS` in `scripts/build_fr_page.py` |
| Sync testimonials | Supabase not reachable (re-run), or the TESTIMONIALS:START/END markers or the `nav-testimonials` item were removed from `index.html` | `docs/common-edits.md` "testimonial" | Restore the markers with a change file |
| Sync insights (biz, every 30 min) | The blog page could not be read (temporary), or the same check failure as Build Assets | `docs/reference.md` "The Briefing section" | Twice in a row: re-run; still red: paste lines |
| Build Law 25 PDFs (biz) | Browser step failed, or a text error in `scripts/build_law25_pdfs.py` | `docs/common-edits.md` "Law 25" | Re-run; text error: one change file in that script |

### aiwithrobert-root (hub, aiwithrobert.com)
| Workflow | Usual cause | Read | Fix |
|---|---|---|---|
| Weekly health check | It found a real problem: a site down, a certificate or a date in `ops/expiries.json` coming due, a repo CLAUDE.md too big | the run's printed list | Fix what each FAIL line names; dates are edited in `ops/expiries.json` |
| Weekly Supabase backup | Missing or rotated `SUPABASE_SERVICE_KEY` / `BACKUP_PASSPHRASE` (the error says which) | `docs/BACKUP-RESTORE.md`, `docs/KEYS.md` | Renew the secret, re-run |
| Restore from a Supabase backup | Pressed by hand; `RESTORE` not typed exactly, or wrong run id | `docs/BACKUP-RESTORE.md` | Re-run with the exact inputs |
| Build Hub | Error in `scripts/build_hub.py` after an edit | that script's error line | One change file in `scripts/build_hub.py` |
| Apply change files (shared) | This is the robot every repo uses; its failure shows up as "Apply change file" in the other repo | Step 2 "Apply change file" | same |

### Ai-with-Robert-Invoicing-System (invoices.aiwithrobert.com)
| Workflow | Usual cause | Read | Fix |
|---|---|---|---|
| Checks | `check_money` / `check_due_and_export` / `check_payments` / `check_remittances` / `check_expenses` failed after a code change; `check_prices.py` = a Business price differs from biz.aiwithrobert.com | `CLAUDE.md` "Cheap-edit habits", `docs/common-edits.md` | Price drift: make `BUSINESS_SERVICES` in `src/lib/services.js`, the biz Pricing section and the toolkit `FX_PRICE` equal. Other: fix the named file |
| Supabase Keep-Alive (daily) | Supabase paused the free project, or the anon key changed | `docs/KEYS.md` | Supabase dashboard > restore the project; or update `VITE_SUPABASE_ANON_KEY` |
| Rebuild email banners | Pressed by hand; Pillow/font step failed | `CLAUDE.md` table row "Email header banners" | Re-run |

### tsx-etf-signal-notifier (invest.imetrobert.com)
| Workflow | Usual cause | Read | Fix |
|---|---|---|---|
| Daily ETF signals (hourly on weekdays) | `Supabase rejected the secret key` (renew `SUPABASE_SERVICE_ROLE_KEY`); `Yahoo 429/5xx` or `No chart data` (temporary, next hour retries); `Insufficient history` (a newly added ticker, under 210 days of prices); `EmailJS 4xx` (EmailJS keys or monthly quota) | `RUNBOOK.md`, `docs/KEYS.md` | One red run among hourly runs: ignore. Several in a row: follow the cause; for a new ticker, remove it from the watchlist in the app |
| Apply Supabase schema | `supabase/schema.sql` has an error, or `SUPABASE_DB_URL` changed | `CLAUDE.md` rules (schema must stay idempotent) | Fix the SQL line named (use `if not exists` / `create or replace`) |

### jobs (jobs.imetrobert.com)
| Workflow | Usual cause | Read | Fix |
|---|---|---|---|
| Checks | `scripts/check_jobs.mjs` failed after a change | `CLAUDE.md` "Checks" | Fix the file it names |
| Job scan (Refresh button) | Gemini quota (Step 1), `SUPABASE_SERVICE_ROLE_KEY` rejected, or a job board changed its feed | `SETUP.md` section "When something goes wrong" only | Quota: wait. A single source failing is logged and skipped; only paste if every source fails |

### Facebook-marketplace-generator, claims-tracker (Deploy Supabase function)
| Workflow | Usual cause | Read | Fix |
|---|---|---|---|
| Deploy Supabase function (pressed by hand) | `SUPABASE_ACCESS_TOKEN` expired (most common), `GEMINI_API_KEY` not set, or the check after deploy got 404 | `RUNBOOK.md` of that repo, `docs/KEYS.md` | Renew the token at supabase.com > Account > Access Tokens, update the secret, re-run |
| Checks (marketplace) | `npm test` (Playwright) failed after a change in `js/` | `README.md` "Tests" | Fix the named file; a single browser timeout: re-run |

### Supabase-platform- (access.imetrobert.com)
| Workflow | Usual cause | Read | Fix |
|---|---|---|---|
| Page tests | `tests/admin.test.mjs` failed after an edit to `docs/index.html`; `APPS_WITH_URLS` count wrong after adding an app | `COMMON-EDITS.md` "Add an app" | Fix the count or the page block named |

### aiwithrobert-toolkit (toolkit.aiwithrobert.com)
| Workflow | Usual cause | Read | Fix |
|---|---|---|---|
| Maintain | `check_toolkit.py`: `FX_PRICE` or the booking link differs from biz.aiwithrobert.com (most common), a migration without grants, or a JavaScript syntax error | `docs/common-edits.md` | Price: make `FX_PRICE` equal to the Business Pricing section. Syntax: the line named in `index.html` |

### imetrobert.github.io (blog and www.imetrobert.com)
All blog workflows (monthly blog, Approve, Discard, Regenerate, Redraft, Replay, Rollback, Promo kit, LinkedIn redraft,
Model Scout, AI answer check, Content gap suggestion, Blog health report, Blog tests, Code map, Test All API Keys):
read `docs/DIAGNOSE.md` of that repo, "Step 2: read the error code" (first 40 lines only), and run **Blog health report**
(Actions > Run workflow) for a plain-language summary to paste. Gemini quota is the most common cause: wait until 3 am Eastern.
Run-once tools (Add LinkedIn Hint, Rebuild Blog Index, Plan research test, Rehearse publish) only fail when pressed; re-run or ignore.

## Links for every file named above (open these exact links; never build a link yourself)

aiwithrobert-root:
- docs/START-HERE.md: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/START-HERE.md
- docs/CHANGE-FILES.md: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/CHANGE-FILES.md
- docs/KEYS.md: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/KEYS.md
- docs/BACKUP-RESTORE.md: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/BACKUP-RESTORE.md
- docs/JANUARY-CHECKLIST.md: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/JANUARY-CHECKLIST.md
- ops/expiries.json: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/ops/expiries.json
- scripts/build_hub.py: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/scripts/build_hub.py

aiwithrobert-retireqc:
- docs/if-something-breaks.md: https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireqc/main/docs/if-something-breaks.md
- docs/common-edits.md: https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireqc/main/docs/common-edits.md

aiwithrobert-retireon:
- docs/if-something-breaks.md: https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireon/main/docs/if-something-breaks.md
- docs/common-edits.md: https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireon/main/docs/common-edits.md

imetrobert-retire:
- docs/if-something-breaks.md: https://raw.githubusercontent.com/imetrobert/imetrobert-retire/main/docs/if-something-breaks.md
- docs/common-edits.md: https://raw.githubusercontent.com/imetrobert/imetrobert-retire/main/docs/common-edits.md

aiwithrobert-retireqc:
- docs/guide/README.md: https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireqc/main/docs/guide/README.md

aiwithrobert-retireon:
- docs/guide/README.md: https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireon/main/docs/guide/README.md

aiwithrobert:
- CLAUDE.md: https://raw.githubusercontent.com/imetrobert/aiwithrobert/main/CLAUDE.md
- docs/common-edits.md: https://raw.githubusercontent.com/imetrobert/aiwithrobert/main/docs/common-edits.md
- docs/reference.md: https://raw.githubusercontent.com/imetrobert/aiwithrobert/main/docs/reference.md

aiwithrobert-biz:
- CLAUDE.md: https://raw.githubusercontent.com/imetrobert/aiwithrobert-biz/main/CLAUDE.md
- docs/common-edits.md: https://raw.githubusercontent.com/imetrobert/aiwithrobert-biz/main/docs/common-edits.md
- docs/reference.md: https://raw.githubusercontent.com/imetrobert/aiwithrobert-biz/main/docs/reference.md

Ai-with-Robert-Invoicing-System:
- CLAUDE.md: https://raw.githubusercontent.com/imetrobert/Ai-with-Robert-Invoicing-System/main/CLAUDE.md
- docs/common-edits.md: https://raw.githubusercontent.com/imetrobert/Ai-with-Robert-Invoicing-System/main/docs/common-edits.md

tsx-etf-signal-notifier:
- CLAUDE.md: https://raw.githubusercontent.com/imetrobert/tsx-etf-signal-notifier/main/CLAUDE.md
- RUNBOOK.md: https://raw.githubusercontent.com/imetrobert/tsx-etf-signal-notifier/main/RUNBOOK.md

jobs:
- CLAUDE.md: https://raw.githubusercontent.com/imetrobert/jobs/main/CLAUDE.md
- SETUP.md: https://raw.githubusercontent.com/imetrobert/jobs/main/SETUP.md

Facebook-marketplace-generator:
- RUNBOOK.md: https://raw.githubusercontent.com/imetrobert/Facebook-marketplace-generator/main/RUNBOOK.md
- README.md: https://raw.githubusercontent.com/imetrobert/Facebook-marketplace-generator/main/README.md

claims-tracker:
- RUNBOOK.md: https://raw.githubusercontent.com/imetrobert/claims-tracker/main/RUNBOOK.md

Supabase-platform-:
- COMMON-EDITS.md: https://raw.githubusercontent.com/imetrobert/Supabase-platform-/main/COMMON-EDITS.md

aiwithrobert-toolkit:
- docs/common-edits.md: https://raw.githubusercontent.com/imetrobert/aiwithrobert-toolkit/main/docs/common-edits.md

imetrobert.github.io:
- docs/DIAGNOSE.md: https://raw.githubusercontent.com/imetrobert/imetrobert.github.io/main/docs/DIAGNOSE.md

A file in another repo that is not listed: open that repo's CLAUDE.md link from `docs/LINKS.md` here (https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/LINKS.md) and follow it.

## Repos with no workflows
`aiwithrobert-retraiteqc` (redirect only), `aiwithrobert-brand-assets`, `price-matcher` (archived) never send run emails.

## Keeping this page current
A new workflow needs one row here (name exactly as in its `name:` line). Updated 2026-12-03 from every repo's
`.github/workflows` (120 workflows in 14 repos).
