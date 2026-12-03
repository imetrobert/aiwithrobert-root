<!-- Recipe from imetrobert/imetrobert-retire docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/imetrobert-retire/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/imetrobert-retire (Personal retirement planner retire.imetrobert.com (Quebec)). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/imetrobert-retire/main/CLAUDE.md
Answer with ONE change file for imetrobert/imetrobert-retire (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Saved scenarios are not changed by editing
`saveProfileProgress()` (autosave on every calculation) never writes into a scenario that was saved on purpose: it keeps the edits as a draft in the current-profile key with `dirty = true` (compared with `planSig`) and leaves the saved copy, its name and its results alone. The results status line then says the changes are not saved; only "Save on this device" (overwrite or save as new) changes the saved scenario. The "new scenario" name box starts with the name typed in the name box.
