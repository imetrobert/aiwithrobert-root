<!-- Recipe from imetrobert/aiwithrobert-retireon docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireon/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert-retireon (Ontario retirement planner retireon.aiwithrobert.com). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireon/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert-retireon (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## 11. Government statements (CPP Statement of Contributions)
`statements.js` reads the PDF on the device (pdf.js is self-hosted in `vendor/pdfjs/`). Part 1 is the parser
(`parseCppStatement`: rows `{year, contributions, pensionableEarnings, rawCode, isMaximum, isQPP, isPostRetirement, isPending}`,
`YMPE` 1966-2026, `YAMPE` 2024-2026; "M" resolves to the YMPE). Part 2 is the page (Preview, then Apply).
- Only the statement's own estimate at 65 is applied (to `cppMonthlyAmt` or `spouseCppMonthlyAmt`). A history is shown, never turned into a pension.
- New year: add the YMPE (and YAMPE) to the two tables at the top of `statements.js` (CRA "CPP contribution rates, maximums and exemptions").
- A real statement that is not read: add its layout quirk to `parseCppStatement`, add a FAKE fixture in `scripts/make_fake_statements.py`
  (never a real statement: this repo is public), and run `python3 scripts/test_statements.py`.
- Keep it free of network calls and web addresses: `scripts/check_planner.py` fails otherwise.
