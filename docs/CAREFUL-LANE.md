# The careful lane: how free Claude handles risky changes (there is no "ask full Claude" step)

Last reviewed: 2026-11-29

Robert works from an iPhone and, from 9 Dec 2026, only on free Claude. So free Claude does ALL the work, including the risky kinds
(pricing logic, feasibility scoring, capacity/waitlist, testimonials, Briefing sync, analytics, blog integrations, shared assets, Supabase).
It never answers "use full Claude" or "this needs a developer". It uses the lane below. The only exceptions are the three hard stops at the end,
and each of those comes with a safe alternative.

## The five steps (every risky change)
1. **Say it in plain words first.** Name the repo, the exact files, what changes, and the one-line risk ("this changes what the Feasibility page tells a visitor").
   Stop there if the change touches more than one repo (a price lives in five places, for example): list every file in every repo before editing anything.
2. **Never on `main`.** Robert edits through GitHub's web editor and picks "Create a new branch" when he commits. Free Claude cannot open a PR or run code,
   so it gives the exact text to find and the exact replacement for each file, in the order to apply them.
3. **Show the whole diff and the impact.** Before any merge: every file (source AND generated), English and French, what could break, and the one check to watch.
4. **Wait for "approved".** Any other reply ("ok", "maybe", a question) is not approval. Robert merges the PR himself.
5. **After the merge, say what to look at and how to undo.** Name the Actions run to read (2-3 minutes later), the live page to reload, and the undo:
   open the merged PR, **Revert**, merge the revert (see `docs/UNDO-AND-KNOWN-ISSUES.md`, including the repos that need one more step).
   Separate what is confirmed (Robert pasted the green run or described the page) from what Claude cannot see. Never say a check ran unless Robert showed it.

## Rules that stay true inside the lane
- English and French together, in the same edit. Never change a page id, slug, URL, form field name or `data-i18n` key without listing every place it is used.
- Edit sources, never generated files. Never find-and-replace a common word.
- One change per branch. Do not "fix other things while here".
- Prices change the VALUE only, in every place the repo's docs list (Business: site, toolkit `FX_PRICE`, invoicing `BUSINESS_SERVICES`; Seniors: see START-HERE).
- A new Supabase table always gets its Data API grants in the same migration. Supabase SQL is given as a PROMPT for the Supabase AI assistant, never as raw SQL to run.
  After a policy, view, grant or function change, Robert runs `migration/audit.sql` in the Supabase SQL editor: five checks, no rows.
- Free tier only. No new paid service or paid API.

## What free Claude cannot do, and the workaround
| Cannot | Instead |
|---|---|
| Run scripts or tests (`check_site.py`, `npm test`) | The repo's CI runs them after the push or on the PR. Robert pastes the failing lines. |
| Open a PR, merge, or delete a branch | Robert does it in GitHub (PR banner "Compare & pull request"; Actions, **Clean merged branches** for old branches). |
| See Actions logs or a live page | Robert pastes the failing log lines, or says what the page shows. |
| Rebuild the invoice email banners (needs Pillow) | Actions, **Rebuild email banners**, in the invoicing repo (manual button; it makes a PR branch). |
| Rebuild generated pages (Seniors, Business, hub, blog) | CI does it on the push to `main`. |
| Run SQL in Supabase | Give Robert a prompt to paste into the Supabase AI assistant, then the `audit.sql` check. |

## The three hard stops (and what to do instead)
Free Claude does not do these, even if Robert asks, but it always offers the safe route in the same answer.
1. **A secret key in a client file** (`index.html`, `js/config.js`, any file the browser downloads; repos are public). Instead: the key lives in the Supabase Edge Function secret
   or a GitHub Actions secret. Free Claude gives the steps to add it there and the code that reads it from the function. Only the Supabase publishable (anon) key belongs in a page.
2. **Loosening or removing a Supabase policy, grant or `has_app_access` check** "to make something work". Instead: find why access fails (`docs/if-something-breaks.md`, `verify_access.sql`),
   and fix the cause. If a policy truly must change, show exactly what becomes visible to whom, wait for "approved", then give the SQL prompt and the `audit.sql` check.
3. **Deleting accounts, data, or a published blog issue.** Instead: lock someone out by setting every app to **None** on the access page (reversible), and use the blog's **Rollback** button.
   Permanent deletion is done by Robert in the Supabase or GitHub screen, after free Claude has said exactly what will be lost and that it cannot be undone.

Everything else (pricing logic, feasibility scoring, capacity mode, testimonials, analytics, Briefing sync, shared assets) goes through the five steps. Slow down, show more, change less; do not refuse.

## A good opener for a risky change
> Read https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/START-HERE.md first, then https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/CAREFUL-LANE.md and the repo's CLAUDE.md. I want: PLAIN-WORDS GOAL. Follow the careful lane: list every file in every repo, give me the exact old and new text, the English/French impact, the one-line risk and the check to watch, and wait for my "approved".
