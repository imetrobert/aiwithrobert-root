<!-- Recipe from imetrobert/jobs docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/jobs/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/jobs (Job Match jobs.imetrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/jobs/main/CLAUDE.md
Answer with ONE change file for imetrobert/jobs (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Matches page quick wins (added 2026-12-02)
- Search box (title, company, place) and the "New" label for roles scored since the last visit
  (`LAST_VISIT_KEY` in `src/components/Jobs.jsx`, stored on the device).
- Setting a role to Applied sets a follow-up a week later unless one exists (`setStatus` in
  `src/components/JobCard.jsx`; change 7 there). Status save errors are shown on the card.
- The scan sends long id lists in batches of 100 (`inBatches` in `scripts/run-job-scan.js`); use it for
  any new `.in(...)` on a list that can grow.
