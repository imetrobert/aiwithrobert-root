<!-- Recipe from imetrobert/aiwithrobert-toolkit docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert-toolkit/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert-toolkit (Toolkit (admin) toolkit.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert-toolkit/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert-toolkit (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Reply helper (2026-11-27)

Lead card button "They replied: draft my answer" (stages new to proposal) opens the Reply helper (`rpScreen`, state `RP`, block "REPLY HELPER" above the Pitch builder in index.html). Flow: paste their reply, "Copy the chatbot prompt" (`rpPrompt`: who Robert is per brand, the pitch headline, their reply, strict rules: same language, 40 to 120 words, no invented prices or results, price questions answered without numbers), paste the chatbot's JSON back (`rpRead` reads draft, summary, stage, follow_up_days), then Copy the answer and "Apply to this lead" (one `saveLead` with `stagePatch` plus the follow-up date). Allowed stages per brand: `RP_STAGES`. Nothing is sent. To change the rules or the stage list, edit `rpPrompt` / `RP_STAGES`.
