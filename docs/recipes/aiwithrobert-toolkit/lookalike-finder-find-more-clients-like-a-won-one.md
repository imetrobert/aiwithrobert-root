<!-- Recipe from imetrobert/aiwithrobert-toolkit docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert-toolkit/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert-toolkit (Toolkit (admin) toolkit.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert-toolkit/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert-toolkit (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Lookalike finder (find more clients like a won one)
Button "Find more like this client (AI)" on a Won or After-session lead card calls `lookalikeStart(r)` (grep it, just before `fdSend`). It opens the Prospect finder form with the brand, the kind (from the pitch's industry, if known), the area (kept, else Montréal) and the "Anything else" note filled in ("Similar to my client X ..."). Nothing new is sent anywhere: the finder's own prompt, rules, paste step and prospect list do the rest. To change the wording of the note, edit the one `FD.f.notes = ...` line. Test: `python3 scripts/test_lead_origins.py`.
