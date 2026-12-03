<!-- Recipe from imetrobert/aiwithrobert-toolkit docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert-toolkit/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert-toolkit (Toolkit (admin) toolkit.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert-toolkit/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert-toolkit (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Lead back-links to the pitch (2026-11-27)

A lead made by "I sent it" in the Pitch builder stores `lead.pitch = { o, out, fid }` (prospect details without the logo or notes, the generated pitch, and the finder card id), written in `ptAddLead()`. `leadNext()` shows "Where this lead came from" under the next step: Open the pitch I sent (restores `PT` and opens the result stage), Open their website, Open the prospect list (finder). Leads made before this change, or typed in by hand, have no `pitch` and show nothing.
