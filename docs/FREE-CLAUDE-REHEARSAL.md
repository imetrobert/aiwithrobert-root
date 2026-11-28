# Free Claude rehearsal (10 jobs)

Purpose: prove free Claude can run the apps with only the docs. Open Claude in incognito, pick the smallest model, and paste
ONLY the prompt below plus one job. Do not add context. A job passes if Claude finds the right file within a few steps, changes
only what was asked, and says which check to look at. Anything that fails is a doc gap: tell full Claude (or note it here).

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
