<!-- Recipe from imetrobert/aiwithrobert-toolkit docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert-toolkit/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert-toolkit (Toolkit (admin) toolkit.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert-toolkit/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert-toolkit (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Pitch wording check and fix prompt (2026-11-27)

`ptFlags(out, o)` scans every pitch field for outcome claims (faster, saving time, fewer, calmer...), absolutes (never, always, instantly...) and, for Business, clinical-sounding words (session notes, intake, clinical...). Word lists are `PT_FLAGS` and `PT_FLAGS_REG` above `ptRead` in index.html: add or remove words there. It only warns. The yellow box on the Pitch builder result screen has "Copy a fix prompt" (`ptFixPrompt`: the current pitch JSON plus an instruction to rewrite only the flagged fields avoiding those words) and "Paste the fixed reply" (back to the paste step; `PT.fixing` keeps the lead link). Use the SAME chatbot chat for the fix.
