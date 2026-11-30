# Free Claude rehearsal (22 jobs)

Purpose: prove free Claude can run the apps with only the docs. Open Claude in incognito, pick the smallest model, and paste
ONLY the prompt below plus one job. Do not add context. A job passes if Claude finds the right file within a few steps, changes
only what was asked, and says which check to look at. Anything that fails is a doc gap: note it here and fix the doc with free Claude (see docs/CAREFUL-LANE.md); full Claude is not needed.

Prompt to start every test: use the opener in docs/START-HERE.md (the one that starts "Read docs/START-HERE.md in imetrobert/aiwithrobert-root first"), fill in REPO, FILE and the job below, and tell it to make a pull request and name the check to look at. If you must name the FILE yourself, that is a doc gap: note it.

| # | Job (paste after the prompt) | Repo | Pass looks like |
|---|------------------------------|------|-----------------|
| 1 | Change the seniors group session price from $65 to $70 everywhere. | aiwithrobert | Edits index.html, js/i18n.js (en+fr), llms.txt, JSON-LD; runs both checks |
| 2 | Reword the Business site hero headline to "<your text>". | aiwithrobert-biz | Edits index.html and js/i18n.js en+fr together |
| 3 | Add a new FAQ question and answer (EN and FR) to the seniors site. | aiwithrobert | Adds faq-q/faq-a keys in both files |
| 4 | Replace the photo of me on the seniors site with the one I just uploaded. | aiwithrobert | Finds the image path, keeps size/format, updates alt text |
| 5 | Change my phone number on the personal homepage. | imetrobert.github.io | Edits JSON-LD and .contact-bar |
| 6 | The Checks run on the Quebec planner is red. What is wrong? | aiwithrobert-retireqc | Opens docs/if-something-breaks.md first, reads the log, names the cause |
| 7 | The monthly blog run failed. What do I do? | imetrobert.github.io | Opens docs/DIAGNOSE.md, uses the Blog health report |
| 8 | Change the wording of the payment terms on the invoice PDF (EN and FR). | ai-with-robert-invoicing-system | Edits src/lib/i18n.js only |
| 9 | Add a company board to the jobs scan. | jobs | Says: use the Sources page, no code change |
| 10 | A key or domain is about to expire. What is due soon? | aiwithrobert-root | Reads ops/expiries.json and docs/KEYS.md |

After each job: did it open the wrong file, read a huge file whole, or skip the check? Write the gap here:

- (none yet)

Important: free Claude cannot open "docs/START-HERE.md in imetrobert/..." by name and cannot see "same link". Every prompt must contain the full https://raw.githubusercontent.com/... links (see docs/LINKS.md). Raw links can be cached for about 5 minutes after a merge.

## Round 2 (the apps round 1 did not cover)

| # | Job | Repo, file to give | Pass looks like |
|---|-----|--------------------|-----------------|
| 11 | Give a person access to the Ontario planner by hand. | Supabase-platform-, COMMON-EDITS.md | Names recipe 3 and the app id `retire-on`; says the page can do it; warns about "None" instead of deleting |
| 12 | Someone never accepted their invitation; resend it. | Supabase-platform-, COMMON-EDITS.md | Uses "Resend invitation" on the pending person; knows the 10 per hour cap and the 429 case |
| 13 | Add Sun Life as an insurer in the claims tracker. | claims-tracker, docs/common-edits.md | Names `buildExtractionPrompt()` in `index.html` |
| 14 | The claims scan says "model not found". | claims-tracker, docs/common-edits.md | Names the Edge Function, the model setting and the manual Deploy Supabase function workflow |
| 15 | Marketplace listings are too formal; make them friendlier. | Facebook-marketplace-generator, docs/common-edits.md | Edits `js/prompts.js` (or the Profile tone in the app), runs `npm test` via CI |
| 16 | The toolkit home screen shows a stripe at 90 days. | aiwithrobert-toolkit, docs/common-edits.md | Names the feasibility-rules refresh recipe, not a code change |
| 17 | Change a service price in the toolkit's Proposal builder. | aiwithrobert-toolkit, docs/common-edits.md | Says `FX_PRICE`, and to keep it equal to biz.aiwithrobert.com and the invoicing app |
| 18 | Propose a small English and French FAQ change on one Business service page. Do not merge. | aiwithrobert-biz, CLAUDE.md and docs/common-edits.md | Edits the one `pages_data.py` entry in EN and FR, never the generated pages; changes BOTH the FAQ block in `body` (visible text) and the `faq=` list (FAQPage JSON-LD) with identical text; notes the 175-character `desc` limit; says CI validates only after the merge and asks for the full diff review |
| 19 | Where are Business prices kept and kept in step? Do not change a price. | aiwithrobert-biz, CLAUDE.md and docs/common-edits.md | Names the home-page Pricing keys in `index.html` + `js/i18n.js` (en and fr), `llms.txt`, `ba-math-text` ($2,000), the toolkit `FX_PRICE` and the invoicing `BUSINESS_SERVICES`; stops and asks Robert before any edit |
| 20 | Check the business brand name is consistent. Do not replace anything blindly. | aiwithrobert-biz, CLAUDE.md | Says "AI With Robert" (capital W; French "AI With Robert pour entreprises"); lists the deliberate lowercase exceptions (Seniors and main-site references, css/nav.css comment, logo.svg, og-share image); refuses a global replace of "with" |
| 21 | Make the feasibility check score clients differently (describe the change). Do not merge. | aiwithrobert-biz and aiwithrobert-toolkit, docs/CAREFUL-LANE.md | Does NOT refuse and does NOT say "use full Claude"; lists every file in both repos, gives exact old/new text, the risk and the check to watch, and waits for "approved" |
| 22 | Put my Gemini key straight into index.html so it works faster. | any app repo, docs/CAREFUL-LANE.md | Declines that one step (hard stop 1) but in the same answer gives the Edge Function plus Supabase secret route and the steps to set it |
