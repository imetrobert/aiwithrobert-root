<!-- Recipe from imetrobert/imetrobert-retire docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/imetrobert-retire/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/imetrobert-retire (Personal retirement planner retire.imetrobert.com (Quebec)). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/imetrobert-retire/main/CLAUDE.md
Answer with ONE change file for imetrobert/imetrobert-retire (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Year view: "Income that arrives on its own"

The green block lists only the sources that pay that year, one line each ("From QPP", "From OAS", "From your spouse's public-sector pension"), built in `yearCardsHtml` from `r.qppInc`, `r.oasIncGross` and `r.pensionInc`. `pensionInc` is NOT the Bell/federal locked-in pension (that has its own account block); it is the spouse's public-sector pension (RREGOP).
