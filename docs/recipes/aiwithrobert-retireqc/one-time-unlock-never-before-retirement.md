<!-- Recipe from imetrobert/aiwithrobert-retireqc docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireqc/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert-retireqc (Quebec retirement planner retireqc.aiwithrobert.com (EN/FR)). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireqc/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert-retireqc (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## One-time unlock never before retirement
`syncUnlockMin()` keeps `#rlifUnlockAge` at or above the retirement age (the age today if already retired) and at least 55; getProfileData applies the same floor to `p.rlifUnlockAge`, and the results show an "Unlock age adjusted" note when it moved the age. French strings are in the Quebec P.push block.
