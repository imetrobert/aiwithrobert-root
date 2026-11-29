# Where things stand (tiny state note)

Last updated: 2026-11-29. Update one line when something finishes; delete done lines. Not a history.

## Open (waiting on Robert)
- Try a real Manulife statement PDF and each Wealthsimple statement PDF (one per account) on the ETF Import page when the December statements arrive. They were built from lookalike files only. If one misreads, revert PR #35, #37 or #38 in `tsx-etf-signal-notifier` or ask free Claude to fix `src/lib/statementCost.js` / `src/lib/wsStatement.js` with a fake-number test.
- 1 Dec 2026: the first blog issue written for small businesses and branded as Business. After it stages, check the preview for the new logo and name (docs/DIAGNOSE.md in the blog repo).
- 15 Jan 2027: yearly tax numbers for the three planners (docs/JANUARY-CHECKLIST.md; the weekly check turns red until done). Gmail "Send mail as" also ends then (docs/EMAIL-SETUP.md).
- Business site (biz.aiwithrobert.com): Robert still has to check the header on his phone, English and French, after the brand-casing release (it was never rendered in a browser); request Search Console indexing for the new guides and home URLs; mark `feasibility_submit` as a GA4 key event; confirm the TechHelp listing email. He is away until 12 Dec.

## Done on purpose (do not redo)
- 28 Nov 2026 upgrades: Node 22, Python 3.13, Vite 8, React 19, pdfjs 6, tesseract.js 7, react-router 7. EmailJS stays on v4. Dependabot skips major versions.
- 28 Nov 2026: CLAUDE.md files slimmed; photo recipes and WebP workflows (Seniors, Business); undo and known-issues doc; 17-job free-Claude rehearsal all passing (docs/FREE-CLAUDE-REHEARSAL.md).
- 29 Nov 2026, Business site, all merged and deployed: #68 five service pages and three industry guides (EN and FR) with FAQs and illustrations; #69 homepage alignment (five service cards, "Guides by industry" band, free feasibility check as the main call to action, West End plus Greater Montréal wording); #70 housekeeping (unused i18n keys removed, per-guide published dates); #71 brand casing "AI With Robert".
- Left lowercase on purpose: "AI with Robert for Seniors" / "pour aînés" and main-site references (separate sites), the css/nav.css comment, logo.svg, og-share-1200x630.png (wordmark is inside the image). Never replace "with" blindly.
- Merged branches (for example `marketing-upgrade/service-pages`, squash-merged in #68) are not deleted: Actions > Clean merged branches, dry run first.

## Where to go next
START-HERE (router) > the repo's CLAUDE.md > its docs/common-edits.md or docs/if-something-breaks.md. Undo a change or check a known quirk: docs/UNDO-AND-KNOWN-ISSUES.md.
