# History and decisions (for free Claude)

Read this only to learn WHY something is the way it is, or before reversing a decision. Current rules and recipes are in `CLAUDE.md` and `docs/START-HERE.md`; open the real file before editing. Condensed on 2026-12-01 from Robert's working notes. Public repo: no personal, financial or account details here. When a significant change is made, add one dated line at the end.

## Where each repo's history is
Every repo has `docs/HISTORY.md` (decisions and why). Raw link pattern: https://raw.githubusercontent.com/imetrobert/<repo>/main/docs/HISTORY.md . Repos: aiwithrobert (Seniors), aiwithrobert-biz (Business), aiwithrobert-toolkit, Ai-with-Robert-Invoicing-System, tsx-etf-signal-notifier (invest app), Facebook-marketplace-generator, claims-tracker, jobs, Supabase-platform- (access page), aiwithrobert-retireqc / -retireon / imetrobert-retire (planners, same file), imetrobert.github.io (blog). The email setup is in docs/EMAIL-SETUP.md here.

## Estate decisions
- One shared Supabase login for every private app; per-app access set at access.imetrobert.com. Each app's own repo owns its tables: every new table or migration carries explicit Data API grants in the same file (Supabase stopped auto-granting on 2026-10-30), RLS through has_app_access('<app>').
- Public on purpose: hub, Seniors, Business, www.imetrobert.com (personal site and the Briefing blog), client invoice links. Everything else sits behind the login, including the blog review pages.
- Free tier only everywhere. Paid Claude access ends about 2026-12-06 and he returns to the free tier: docs, recipes, checks and automatic builds were front-loaded so free Claude can do routine work with few tokens. Free Claude reads full raw.githubusercontent.com links, cannot run scripts or see Actions logs; add ?r=N to bypass a stale cache.
- Watchers: Monday health check (scripts/health_check.py; only main counts), Sunday encrypted Supabase backup with a phone restore workflow, monthly Dependabot plus Build check in invoicing, ETF and jobs (major upgrades ignored). A manual "Clean merged branches" workflow exists in 13 repos.
- Analytics: GA4 shared property for Seniors, Business and hub split by custom dimension Site; blog has its own property; anonymous site_hits counters feed the toolkit; ?countme=1 opts a device out.
- Brand: "AI With Robert" capital W everywhere client-facing (decided 2026-11-29); seniors and hub references to "for Seniors" stay lowercase on purpose. Business navy #11304c and gold #c9a227.
- Own-visit and request-access: login screens of several apps carry a "request access" mailto line; it is intentionally absent from the personal planner, claims and ETF apps.
- Retired: CartMatch (price-matcher). Planners: three login-gated apps, see their HISTORY.md.
- Tokens held in browsers exist only on the blog review/health pages and the jobs Refresh button; both show links to create a new fine-grained token. Workflow secrets are listed in docs/KEYS.md.
- 2026-12-01: every app repo got `scripts/chunks.py` + workflow "Chunks for free Claude": files over 30 KB are cut into ~25 KB pieces in `docs/chunks/` with `docs/chunks/INDEX.md` (line ranges and the functions/ids in each piece), rebuilt on every push, because free Claude cannot read past ~100 KB or a line range. LINKS.md lists each index; START-HERE has the reading rule. A committed `scripts/__pycache__` was removed from the hub.
- 2026-12-01: a Business Build Assets run went red because the new chunks job pushed at the same moment. Every bot workflow in the 13 repos now retries a rejected push (pull --rebase, up to 5 tries) and the chunks job waits 60 s first. A red run with 'Commit and push' as the failing step and a passing re-run is this race; rerun the workflow (Actions, Run workflow).

## 2026-12-02: change-file robot
- Robert asked that he never hand-edit code on the iPhone. Free Claude now gives every fix as a change file (docs/CHANGE-FILES.md); he pastes it as a new file in a repo's changes/ folder and the robot (scripts/apply_changes.py via .github/workflows/apply-changes-reusable.yml, called by apply-changes.yml in each repo) applies it all-or-nothing, runs that repo's checks, commits and restarts its build/deploy workflows (bot commits do not start them by themselves). Failed files go to changes/failed/ with a .why.txt note and the run turns red.
- START-HERE gained the change-file section and router rows for the 2026-12-02 ETF, invoicing, Job Match, access-page and planner features.
- 2026-12-02: first live run of the change-file robot (this line was added by it).

## 2026-12-03: guide for every "Run failed" email
- Robert asked that every GitHub failure email be covered by a recipe free Claude can follow cheaply. Added docs/WORKFLOW-ERRORS.md: how to copy the error lines from a phone, an Instinct prompt, errors common to all repos (push race, network, keys, permissions, Gemini quota, paused schedules, Dependabot), the workflows found in many repos, and one row per one-of-a-kind workflow (120 workflows in 14 repos), with full raw links. START-HERE router row and LINKS entry added; every repo's docs/if-something-breaks.md now points to it. Keep it current: a new workflow needs one row.
