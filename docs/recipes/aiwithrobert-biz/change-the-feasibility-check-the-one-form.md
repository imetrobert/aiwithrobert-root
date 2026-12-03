<!-- Recipe from imetrobert/aiwithrobert-biz docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert-biz/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert-biz (Business site biz.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert-biz/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert-biz (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Change the feasibility check (the one form)
All in `js/feascheck.js`: wording EN/FR (`T`), the booking link and the 3-need limit (`CONFIG`), the verdict fallback table (`SNAPSHOT`).
Live verdicts come from the toolkit ("Publish this table to the website"); only the heading and intro are i18n keys (`feas-title`, `feas-intro`).
The result shows verdicts only, never how-to, conditions, plan comparison or prices.
