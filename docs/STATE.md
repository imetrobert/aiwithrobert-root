# Where things stand (tiny state note)

Last updated: 2026-11-28. Update one line when something finishes; delete done lines. Not a history.

## Open (waiting on Robert)
- Try a real Manulife statement PDF and each Wealthsimple statement PDF (one per account) on the ETF Import page when the December statements arrive. They were built from lookalike files only. If one misreads, revert PR #35, #37 or #38 in `tsx-etf-signal-notifier` or ask free Claude to fix `src/lib/statementCost.js` / `src/lib/wsStatement.js` with a fake-number test.
- 1 Dec 2026: the first blog issue written for small businesses and branded as Business. After it stages, check the preview for the new logo and name (docs/DIAGNOSE.md in the blog repo).
- 15 Jan 2027: yearly tax numbers for the three planners (docs/JANUARY-CHECKLIST.md; the weekly check turns red until done). Gmail "Send mail as" also ends then (docs/EMAIL-SETUP.md).

## Done on purpose (do not redo)
- 28 Nov 2026 upgrades: Node 22, Python 3.13, Vite 8, React 19, pdfjs 6, tesseract.js 7, react-router 7. EmailJS stays on v4. Dependabot skips major versions.
- 28 Nov 2026: CLAUDE.md files slimmed; photo recipes and WebP workflows (Seniors, Business); undo and known-issues doc; 17-job free-Claude rehearsal all passing (docs/FREE-CLAUDE-REHEARSAL.md).

## Where to go next
START-HERE (router) > the repo's CLAUDE.md > its docs/common-edits.md or docs/if-something-breaks.md. Undo a change or check a known quirk: docs/UNDO-AND-KNOWN-ISSUES.md.
