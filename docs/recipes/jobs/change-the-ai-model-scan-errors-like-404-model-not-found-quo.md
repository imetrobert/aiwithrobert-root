<!-- Recipe from imetrobert/jobs docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/jobs/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/jobs (Job Match jobs.imetrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/jobs/main/CLAUDE.md
Answer with ONE change file for imetrobert/jobs (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## 4. Change the AI model (scan errors like 404, "model not found", quota 0)
`scripts/llm.js`: the list `DEFAULT_GEMINI_CHAIN`. Gemini names are retired often and a pinned
name can silently route elsewhere (see the comment in that file). Without touching the code, add a line
`GEMINI_MODEL_CHAIN: gemini-3.5-flash-lite,gemini-3.1-flash-lite` (comma list) or `GEMINI_MODEL: <one model>`
to the `env:` block of the scan step in `.github/workflows/job-scan.yml` (the workflow does not set them today).
Key: secret `GEMINI_API_KEY`.
