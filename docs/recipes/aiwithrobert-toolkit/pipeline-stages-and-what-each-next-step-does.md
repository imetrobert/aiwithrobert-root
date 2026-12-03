<!-- Recipe from imetrobert/aiwithrobert-toolkit docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert-toolkit/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert-toolkit (Toolkit (admin) toolkit.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert-toolkit/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert-toolkit (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Pipeline stages and what each "Next step" does
`LEAD_ST`, `LEAD_LABEL`, `LEAD_FLOW` (Business), `leadFlow()` (Seniors has fewer stages), `leadAct()` (the "Did you already...?" question), `changeStage()`.
Website checks become leads in `inqAutoLeads()` (note text: `feasNote()`); waitlist sign-ups in `wlAutoLeads()`.
