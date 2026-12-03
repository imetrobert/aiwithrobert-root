<!-- Recipe from imetrobert/jobs docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/jobs/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/jobs (Job Match jobs.imetrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/jobs/main/CLAUDE.md
Answer with ONE change file for imetrobert/jobs (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## "Why this score" and the salary filter (added 2026-12-02)
- "Why this score" on each card is built from what the scorer already stores (no re-scoring):
  `src/lib/scoreBreakdown.js` (score bands `TIER_BANDS` mirror the bands in `scripts/scoring.js`;
  keep them equal). Thresholds for ✓ / ✕ are in `scoreBreakdown()`.
- Salary filter on Matches: `src/lib/salary.js` (`SALARY_FLOORS` = the choices; hourly figures under
  1,000 are multiplied by 2,080). The choice is remembered on the device.
- No email notifications from this app, by Robert's choice.
- After any change: `node scripts/check_jobs.mjs`.
