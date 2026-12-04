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
| Apply change file | (same) | `Could not push after 5 tries` (no `.why.txt`) | Five other commits landed while it ran (rare; it already re-applies once main moves). The change file is still in `changes/`: Re-run the failed run, or re-save the same file under a new name |
| Chunks for free Claude | Cuts big files into `docs/chunks/` | Push race | Re-run. Harmless: only the pieces are stale until the next push |
| Clean merged branches | Deletes branches of merged PRs (pressed by hand) | Permission or a branch already gone | Re-run once; harmless if it keeps failing (branches just stay) |
| Keepalive commit (or Keepalive) | Tiny commit on the 1st and 15th so schedules keep running | Push race or permission | Re-run. If permission: Step 1 "Resource not accessible" row |
| pages build and deployment | GitHub's own publishing of the site | GitHub hiccup, almost always | Re-run. Twice red: Settings > Pages must show source `main` (or "GitHub Actions" for invoicing, jobs, ETF, marketplace) and the custom domain from `CNAME` |
| Deploy to GitHub Pages (invoicing, jobs, ETF, marketplace) | Builds the React/static app and publishes it | `npm run build` error = code mistake in the last commit; `npm ci` error = lock file out of date | Build error: the lines name the file and line; fix with one change file in that repo. `npm ci` error: say so; the fix is a lock-file update (needs a computer, `npm install`), so suggest reverting the last commit instead (GitHub web > the commit > Revert) |
| Build check / PR build check | Same build on a pull request | Same as above, but nothing went live | Do not merge the PR until it is green |
| Ping IndexNow (seniors, biz, blog) | Tells Bing about changed pages | Key file not yet published, or IndexNow answered 4xx | Harmless; re-run later. The site is unaffected |
| Make WebP copies of the photos | Makes `.webp` copies after a photo upload | Photo is not a real JPEG, or wrong name | Re-upload the photo as `.jpg` with the exact same file name (see that repo's CLAUDE.md "Photos") |

## Step 3: workflows only one repo has
Open that repo's page (repo name in lower case): `https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/errors/REPO.md`
(for example https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/errors/aiwithrobert-biz.md or https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/errors/ai-with-robert-invoicing-system.md). Each page holds its
table and the exact links for the files it names.

## Repos with no workflows
`aiwithrobert-retraiteqc` (redirect only), `aiwithrobert-brand-assets`, `price-matcher` (archived) never send run emails.

## Keeping this page current
A new workflow needs one row here (common) or on its repo page in `docs/errors/` (name exactly as in its `name:` line). Updated 2026-12-03 from every repo's
`.github/workflows` (120 workflows in 14 repos).
