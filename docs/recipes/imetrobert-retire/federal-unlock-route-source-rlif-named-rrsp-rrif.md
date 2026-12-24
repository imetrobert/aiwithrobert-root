<!-- Recipe from imetrobert/imetrobert-retire docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/imetrobert-retire/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/imetrobert-retire (Personal retirement planner retire.imetrobert.com (Quebec)). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/imetrobert-retire/main/CLAUDE.md
Answer with ONE change file for imetrobert/imetrobert-retire (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## 26. Federal unlock route (source -> RLIF -> named RRSP/RRIF)
Change a rule (60-day window, 50% cap, gates, status text) only in `ACCT_RULES.rlifRouteCheck`, then run `python3 scripts/test_rlif_route.py` and `scripts/test_rrif_rrsp.py`. Add a destination: `ROUTE_DESTS`, the Step 2 `rlifDest` select, the engine route block, `buildAccountLedger` kinds and the test. Never rank a route: keep `rlifRouteCheck` without an "ok" status. A new account kind must also get a label in `buildAccountLedger` and `xAcctLabel` (year cards).

**Recipe 26b: a locked-in account's minimum.** Each account (new LIF, held LIF, RLIF) has its own `forced*` line in `runSimulation`, its own `lockMin*` row field, timeline event and ledger kind. Never pool minimums; never let the LIRA or Bell pension draw without a supported move. Run `scripts/test_rlif_route.py`, `test_lif_limits.py`, `test_rrif_rrsp.py`.

**Recipe 26c: Bell wording or gates.** Bell facts live in `bellAccess` (reason text), `bellIncome.reason`, the Step 2 notes and `ptAccountMoves` (`bellMove`). Keep them consistent with the engine: Bell never draws or opens a LIF. Run `test_rrif_rrsp.py` and `test_rlif_route.py`.
