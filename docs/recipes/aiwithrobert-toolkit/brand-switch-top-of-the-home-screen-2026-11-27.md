<!-- Recipe from imetrobert/aiwithrobert-toolkit docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert-toolkit/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert-toolkit (Toolkit (admin) toolkit.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert-toolkit/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert-toolkit (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Brand switch (top of the home screen, 2026-11-27)

`brandSwitch()` (index.html, just above `homeScreen`) draws the two big Seniors / Business buttons in each brand's own colours with a SELECTED tag, and a banner below ("You are working in: ...") that lists the tools of that brand (`BRAND_TOOLS`: edit the text when tools are added). Every screen also shows a SENIORS or BUSINESS pill next to the brand name in the header and a 6px header bottom border in the brand colour (CSS `.bpill`, `header.top`; classes `.bsw`, `.bswb`, `.bnd` next to `.opt`). The old brand buttons inside "Start a new session" were replaced by a one-line reminder. Colours come from `BRANDING.brands`, so a colour change in `BRANDING` updates the switch.
