<!-- Recipe from imetrobert/aiwithrobert-toolkit docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert-toolkit/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert-toolkit (Toolkit (admin) toolkit.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert-toolkit/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert-toolkit (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Change the AI prompt rules
`buildPrompt()` holds the PERSONALISATION RULES, LENGTH RULE, VENUE rule and TRANSCRIPT RULES; `VOICE` holds per-brand voice guardrails; `JSON_RULES` is appended to every
prompt so replies can be read by `readAiJson()`. Intake questions: `VENUE_Q`, `SIZE_QS`, `TRANSCRIPT_Q` and the `examples` question.
