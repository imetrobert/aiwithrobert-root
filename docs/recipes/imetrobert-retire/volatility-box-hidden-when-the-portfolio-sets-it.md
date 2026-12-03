<!-- Recipe from imetrobert/imetrobert-retire docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/imetrobert-retire/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/imetrobert-retire (Personal retirement planner retire.imetrobert.com (Quebec)). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/imetrobert-retire/main/CLAUDE.md
Answer with ONE change file for imetrobert/imetrobert-retire (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Volatility box hidden when the portfolio sets it

In Step 3 (Monte Carlo), choosing "My portfolio's own history" in `mcVolSource` hides the `mcVolatility` box, its label (`mcVolLabel`) and hint (`mcVolHint`); the measured figure is shown in the blue panel (`mcPortfolioStatus`). The hidden box still holds the value. Code: `applyMcVolSource()`.
