<!-- Recipe from imetrobert/aiwithrobert-toolkit docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert-toolkit/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert-toolkit (Toolkit (admin) toolkit.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert-toolkit/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert-toolkit (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## RULE: a new field on a lead must be added to `cleanLead` (2026-11-27)

The Leads screen runs every saved record through `cleanSession()` -> `cleanLead()` (index.html, just above `cleanLead`). That function copies ONLY the fields it lists, so a field you add to `lead` anywhere else silently disappears on the Leads screen, after a cloud sync and after a backup restore. When you add a lead field: (1) add it to `cleanLead` (or to `cleanPitchRef` for the stored pitch), (2) test with `cleanSession(Store.all()[0]).rec.lead` in the browser console, not only with the raw record. This bug hid the "Where this lead came from" links until 2026-11-27.
