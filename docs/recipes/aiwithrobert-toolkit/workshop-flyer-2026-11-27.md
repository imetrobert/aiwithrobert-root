<!-- Recipe from imetrobert/aiwithrobert-toolkit docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert-toolkit/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert-toolkit (Toolkit (admin) toolkit.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert-toolkit/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert-toolkit (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Workshop flyer (2026-11-27)

Each talk card in Speaking engagements has "Make a flyer (PDF)" (`openFlyer`, `flyerScreen`, `flyerPage`, `flPdf`, state `FL`, text `FL_TXT`, block "WORKSHOP FLYER" above the Pitch builder in index.html). One A4 page in the talk's brand colours with the talk's own QR (`talkUrl`, campaign `talk-<slug>`, so scans still count under Where leads come from). No AI: the title, date, place, cost and up to 4 "what you will learn" lines are typed in the form; flyer language switches the headings and the date format. Layout is inline styles only (same reason as `ptPage`). Keep the page body above the footer (about 175 px of room at 4 bullets). The PDF needs internet the first time (html2canvas and jsPDF from `PDF_LIBS`).
