<!-- Recipe from imetrobert/aiwithrobert-retireqc docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireqc/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert-retireqc (Quebec retirement planner retireqc.aiwithrobert.com (EN/FR)). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireqc/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert-retireqc (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## 11. Government statements (read a PDF and fill a field)
`statements.js` + `vendor/pdfjs/` (self-hosted pdf.js, loaded only when a PDF is picked). The page block is
`<details id="stmtShortcut">` in step 1. The file is read in the browser only: no network call, nothing saved
(`check_planner.py` fails if `statements.js` names a web address or calls fetch).
- Today it reads the Retraite Québec Statement of Participation, section A ("Estimate of the amount of your
  retirement pension (monthly)": two rows, "continue contributing" / "stopped today", amounts at age 60 and 65)
  and fills `qppMonthlyAmt` (or `spouseQppMonthlyAmt`) after a Preview and a tap on Apply. Layout source: the
  public example on retraitequebec.gouv.qc.ca ("Statement of Participation under the QPP").
- Also reads a public-sector pension statement (RREGOP and similar; `parsePublic()`): three yearly scenarios (earliest possible, earliest unreduced, at 65), fills `ownPensionAnnual` and `ownPensionStartAge` and sets `pensionType` to a DB option. Skipped automatically in planners without `#ownPensionAnnual`. Layout source: Retraite Québec's public example PDF; the amount positions there were not visible to me, so it is the least verified reader.
- If Retraite Québec changes wording: edit `START_RX`, `END_RX`, `KIND_CONT`, `KIND_STOP` at the top of the
  QPP block in `statements.js`. Unknown layouts still work through the "Pick the number yourself" list.
- New statement type (OAS, CPP, a tax slip): copy `parseQpp()` into `parseXxx()`, add its fixture to
  `scripts/make_fake_statements.py` (FAKE data only; this repo is public), add a case to
  `scripts/test_statements.py`, and add the French text to `TXT.fr`.
- Never commit a real statement. Test with `python3 scripts/make_fake_statements.py` then
  `python3 scripts/test_statements.py` (needs `pip install playwright reportlab`).
- Screenshots and scans are NOT read (no OCR yet); the message asks for the PDF.
