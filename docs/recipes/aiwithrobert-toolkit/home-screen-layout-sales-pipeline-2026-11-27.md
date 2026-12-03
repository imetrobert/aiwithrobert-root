<!-- Recipe from imetrobert/aiwithrobert-toolkit docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert-toolkit/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert-toolkit (Toolkit (admin) toolkit.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert-toolkit/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert-toolkit (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Home screen layout (sales pipeline, 2026-11-27)

The home screen buttons are grouped in `homeScreen()` (index.html): "Win clients" = numbered pipeline steps built with `pstep(n, button, hint)` (1 Website metrics, 2 Prospect finder, 3 Pitch builder, 4 Leads, 5 Feasibility check for Business only), "Run the sessions" (Start a new session card, Saved materials, Speaking engagements), "After the event" (Testimonials; Surveys for Seniors only), "Settings and backup" (Site availability, backup import, cloud line, sign out). The hint lines under each step say how it feeds the next; edit them there. To add a tool, add a `pstep` or a button in the right group. CSS: `.sech` (section heading), `.pls` (step row), `.pnum`, `.phint`. Do not reuse the class name `pstep` for CSS: it already styles the lead stage chips.
