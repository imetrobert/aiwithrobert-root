<!-- Recipe from imetrobert/imetrobert-retire docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/imetrobert-retire/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/imetrobert-retire (Personal retirement planner retire.imetrobert.com (Quebec)). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/imetrobert-retire/main/CLAUDE.md
Answer with ONE change file for imetrobert/imetrobert-retire (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## 26. Federal unlock route (source -> RLIF -> named RRSP/RRIF)
Change a rule (60-day window, 50% cap, gates, status text) only in `ACCT_RULES.rlifRouteCheck`, then run `python3 scripts/test_rlif_route.py` and `scripts/test_rrif_rrsp.py`. Add a destination: `ROUTE_DESTS`, the Step 2 `rlifDest` select, the engine route block, `buildAccountLedger` kinds and the test. Never rank a route: keep `rlifRouteCheck` without an "ok" status. A new account kind must also get a label in `buildAccountLedger` and `xAcctLabel` (year cards).

**Recipe 26b: a locked-in account's minimum.** Each account (new LIF, held LIF, RLIF) has its own `forced*` line in `runSimulation`, its own `lockMin*` row field, timeline event and ledger kind. Never pool minimums; never let the LIRA or Bell pension draw without a supported move. Run `scripts/test_rlif_route.py`, `test_lif_limits.py`, `test_rrif_rrsp.py`.

**Recipe 26c: Bell wording or gates.** Bell facts live in `bellAccess` (reason text), `bellIncome.reason`, the Step 2 notes and `ptAccountMoves` (`bellMove`). Keep them consistent with the engine: Bell never draws or opens a LIF. Run `test_rrif_rrsp.py` and `test_rlif_route.py`.

**Recipe 26d: a Bell assumption number.** Any new Bell number must carry the label 'Assumed, pending Bell confirmation' wherever it shows (Results panel, year cards, timeline, CSV, audit export) and must stay out of ranking. Never write an assumed age, date or election into the Bell fields. Run `scripts/test_bell_illustration.py` and `scripts/test_rlif_route.py`. That label is for Bell Retirement Income numbers only. The transfer-out route is not labelled that way: Bell's 2025 DC document sets it out in writing, so the route carries 'Route confirmed by Bell's 2025 DC document' and the assumption label goes only on what is still open (account-level processing by Bell and Desjardins, the spouse's consent, the planner's dates).

Adding a Bell figure to the comparison panel: compute it in `bellRunSummary` from the display-scaled rows (never from raw `scheduleRows`), print it with the `dollarsTxt` basis, and add it to the FIX 1 list in `scripts/test_bell_illustration.py`.

Adding a new Bell run or case: decide whether a confirmed dated route may execute in it (normally not: set `__bellNoRoute`), keep it out of the dated forecast, and add a column to the comparison panel only through `dcell`/`hasDated` in `bellRenderResults`.

Any test that expects a real Bell route to move money must answer the spouse question (`rlifHasSpouse='no'`, or 'yes' with `rlifSpouseAttest='yes'`). In tests, date inputs keep their last value: set every date field explicitly.

Adding another date field to the profile: use `setDateField`/`getDateField` and add its id to the listener regex that clears the invalid marker, otherwise a loaded impossible date is silently dropped by the browser.

Recipe: a new RRIF strategy. Add it to `RRIF_STRATS`, give `rrifStratAmount` (and `rrifRecommendCompute`) its rule, keep it to RRSP money, and add its fixture to `scripts/test_rrif_recommend.py`. Do not run it when a Bell/RLIF route ends in an RRSP or RRIF.

Recipe: change the minimum saving that justifies a conversion strategy. Edit `RRIF_MIN_SAVE` in `index.html` only; the card copy reads it, and the stub cases in `scripts/test_rrif_recommend.py` (section 9) must be updated to match.
