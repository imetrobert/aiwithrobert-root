# Undo a bad change, and known quirks

Last reviewed: 2026-11-28

## Undo the last change (iPhone, about two minutes)
1. GitHub, the repo, **Pull requests**, **Closed**, open the pull request that broke things.
2. Tap **Revert**. GitHub opens a new pull request that undoes it. Tap **Create pull request**, then **Merge pull request**.
3. Wait for the repo's Actions run to go green (sites rebuild their generated files by themselves).
4. If you edited a file directly on `main` (no pull request): open the file, **History**, the bad commit, the three dots, **Revert**.

Never revert by deleting files, and never revert a published blog issue by hand: use the **Rollback** button on the blog's "nothing pending" page.

## Reverts that need one more step
| Repo | After the revert |
|------|------------------|
| Supabase-platform- (access page) | If the old change touched `migration/*.sql`, the live Supabase function does NOT change by itself: re-run the whole old function in the Supabase SQL editor, then `migration/audit.sql` (five checks, no rows). Ask free Claude for a prompt to paste into the Supabase AI assistant. |
| claims-tracker, Facebook marketplace | If the change touched `supabase/functions/...`, run Actions, **Deploy Supabase function** (manual). |
| jobs | The cover-letter function `supabase/functions/generate-application` has no deploy workflow: redeploy it by hand in the Supabase dashboard (SETUP.md, keep Verify JWT ON). |
| ETF tracker | `supabase/schema.sql` applies itself on push. A reverted schema does not drop new columns; leave them. |
| Invoicing app | Revert, wait for Deploy, then reload the app in Safari (a Home Screen copy keeps the old version). A migration was run by hand: reverting the app does not undo it. |
| Seniors, Business, hub, blog home page | Nothing extra; CI rebuilds `fr/index.html`, the bundle and the guide pages. |
| Retirement planners | Nothing extra. Never revert `account.js` alone: it must stay identical in all three planners. |
| Blog (published issues) | Use the Rollback button, not Revert. |

## Known quirks (do not re-diagnose these)
- **ETF `npm test` timezone failure: FIXED 2026-11-28** (pension period length now uses UTC days). If a test fails only in one timezone again, suspect a date built with `new Date('YYYY-MM-DDT12:00:00')` (local time).
- **Four copies of the app list** (access page `index.html`, `invite.html`, `migration/invite_user.sql`, `migration/resend_invite.sql`). Change all four. The SQL files only take effect when re-run in Supabase.
- **Free Claude's link reader can keep an old copy of a file for 5 to 15 minutes after a merge.** If it says a section is missing that you just added, add `?v=2` (then `?v=3`...) to the end of the link and ask again.
- **Free Claude cannot open "docs/START-HERE.md in repo X" by name.** Every prompt needs the full raw link (see `docs/LINKS.md`).
- **Seniors photos**: each `.jpg` has a `.webp` twin shown first. The Make WebP copies workflow rebuilds it after you upload a new jpg with the same name.
- **EmailJS stays on v4** on purpose (no end-of-support date; a real send cannot be tested).
- **Dependabot skips major npm upgrades** on purpose.
- **ETF statement import** (Manulife and Wealthsimple PDFs) was built from lookalike files. A Wealthsimple USD holding has no Canadian-dollar cost on the statement, and Manulife PDFs have no tickers. If a real statement misreads, send free Claude what the Import page shows (no account numbers) and ask it to fix `src/lib/statementCost.js` or `src/lib/wsStatement.js` with a fake-number test. Reverting PR #35, #37 or #38 removes the PDF features.
- **A red "Checks" run on a pull request that only changes Markdown is not expected** (those workflows skip docs-only changes). No run at all is normal.
- **iPhone Home Screen apps cache the old version**: reload in Safari.
