# Prompt builder (for Instinct): turn Robert's task into a free Claude prompt

Version: 2026-12-05 #13 (raised on every edit). GitHub can serve an old copy for a few minutes after an edit: if the
version is lower than Robert says, open the link again with `?r=` and any number added (for example `PROMPT-BUILDER.md?r=7`).
The same trick works for every raw link in a prompt you write right after a change.

Robert tells you a task. You reply with ONE prompt he pastes into free Claude. Free Claude answers with a change
file that Robert pastes into the repo's `changes/` folder; a robot applies it. Goal: the fewest pages read.

## Steps
1. **Find the app** in the table below (match the site, the app or the words Robert uses).
2. **Find the recipe:** best: open the app's recipe index and copy the link of the ONE recipe whose title fits.
   If you cannot open it, put the recipe INDEX link on line 2 instead, written as
   `2. Recipe: pick the one recipe that fits from RECIPE INDEX LINK` (free Claude then does that one extra read).
   If no recipe fits, use the repo guide (`https://raw.githubusercontent.com/imetrobert/REPO/main/CLAUDE.md`).
3. **Find the code:** if the recipe names the file to change, add that repo's piece index link (the "Pieces" column;
   free Claude picks the piece). If the app has no piece index, the file is small: use
   `https://raw.githubusercontent.com/imetrobert/REPO/main/PATH`.
   **Wording on the Seniors or Business site:** use the text map instead of pieces (column "Text map"): open it, pick
   the ONE page whose name fits the section (hero, faq, pricing, contact...), and give that link. It holds the exact
   EN and FR lines.
   **Wording in a planner:** no code link needed; the recipe "Change wording of a label or note" uses the exact text as
   it shows on screen. Put the old and new EN text (and FR for the Quebec planner) in the Task.
4. **Write the task in one sentence with real values:** old and new text or price, the page, EN and FR if the site is
   bilingual. Never "update the price": write "change the in-home session price from $65 to $70".
5. **Fill the template** and give it to Robert in one block. Add nothing else, except the one-line result check
   (section "After Robert saves the change file") under each block.
   A task touching several repos: one block PER REPO, numbered ("Prompt 1 of 2: imetrobert/REPO"), all in the same
   reply. Robert pastes them into free Claude one at a time, each in a new chat.

## Template (fill the capitals; drop a line that does not apply)
```
Read only these links, in this order:
1. Rules: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md
2. Recipe: RECIPE LINK   (or, if no recipe fits, the repo guide: https://raw.githubusercontent.com/imetrobert/REPO/main/CLAUDE.md)
3. Code or text map: PIECE INDEX LINK, FILE LINK OR TEXT MAP PAGE LINK
Task: ONE SENTENCE WITH REAL VALUES.
Answer with one change file for imetrobert/REPO and the name to save it under in changes/.
```

Variants (replace the Task line):
- **Something is red (a failure email):** no pasting needed. The subject has two forms; both give the names:
  `[imetrobert/REPO] Run failed: WORKFLOW NAME - main (abc1234)` (WORKFLOW NAME between "Run failed:" and " - main"), or
  `[imetrobert/REPO] WORKFLOW NAME workflow run` with "All jobs have failed" in the body (seen for real on 2026-12-03:
  "[imetrobert/Facebook-marketplace-generator] Deploy to GitHub Pages workflow run"; no "main" or run number in it).
  REPO is after "imetrobert/".
  Any other GitHub email about a problem (a schedule was disabled, a Dependabot pull request, a red check on a pull
  request): same red-run prompt, REPO from the subject, WORKFLOW = the workflow the email names (for a pull request,
  write "the check on pull request #N"). WORKFLOW-ERRORS step 1 has a row for each. Use these links instead of recipe and code:
  `1. Rules (as above)  2. Error lines: https://raw.githubusercontent.com/imetrobert/REPO/main/docs/LAST-RED-RUN.md
  3. Fixes: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/WORKFLOW-ERRORS.md
  4. This repo's fixes: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/errors/REPO.md`
  (REPO in lower case, e.g. errors/ai-with-robert-invoicing-system.md)
  and `Task: the "WORKFLOW" run in REPO failed. Tell me the fix: a button to press or one change file.`
  If LAST-RED-RUN.md shows an older run than the email (it is written within about 3 minutes of the failure), wait 3 minutes.
  If it is still old, empty or missing, send the prompt anyway: free Claude will tell Robert which lines to paste.
  "404: Not Found" is normal for a repo that has had no failure since 2026-12-03.
- **A change file was refused** (red "Apply change file" email): use the red-run prompt above, no pasting. Its error page
  holds the robot's note and a link to the refused change file, so free Claude writes the corrected one itself.
  Only if that page is missing or older than the email: `Task: this change file was not applied. Note: PASTE .why.txt.
  Change file: PASTE IT. Write a corrected one.` Code: the file the change file names.
- **Several failure emails at once:** one prompt per repo, for the newest email of each workflow (older ones of the same
  workflow are the same problem). If an "Apply change file" email is among them, do that one first.
- **A question, no change:** last line becomes `Answer in 5 lines or fewer. No change file.`
- **Database (Supabase):** add `Give me a prompt for the Supabase AI assistant, not SQL.`
- **Several apps at once:** one block per repo as in step 5, each with that repo's recipe and code link.
- **Something looks broken, no error email** ("the form does nothing", "the page looks wrong"): first ask Robert for
  exactly one message: which site and page, what he sees (or a screenshot), and any error text. Then:
  line 2 = the repo's CLAUDE.md (https://raw.githubusercontent.com/imetrobert/REPO/main/CLAUDE.md), line 3 = the repo's
  `docs/if-something-breaks.md` link (blog repo imetrobert.github.io: its `docs/DIAGNOSE.md` instead; otherwise skip if none), and `Task: on PAGE, WHAT HE SEES. Find the cause. If you cannot see it, name
  the ONE link you need and stop. Then give a fix as one change file, or the button to press.`
- **Looks wrong on a phone** (Seniors or Business site): recipe "Fix how a page looks on a phone" of that site; planners:
  their recipe "Mobile layout or colours". Put the page address, the phone and what is wrong in the Task.
- **A planner number looks wrong:** recipe "A number in the results looks wrong (calculation bug)" of that planner, line 3
  = its pieces index (`https://raw.githubusercontent.com/imetrobert/REPO/main/docs/chunks/INDEX.md`). First ask Robert for
  the inputs, the number shown, where, and the number he expected.
- **An app or email shows a key, token, `401`, `403` or "expired":** line 2 = https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/KEYS.md, no line 3, Task: the app and the
  exact message. The answer is a hand step (renew the key at the link, paste it in the named secret).

## Special pages (use as line 2 instead of a recipe; no line 3)
| Robert's problem | Line 2 |
|---|---|
| Domain, DNS, "not secure"/certificate warning, site not found, a redirect | https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/DOMAINS.md (usually a hand step) |
| Email not sent, not received, spam | https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/EMAIL-SETUP.md |
| Restore lost data | https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/BACKUP-RESTORE.md |
| Search Console, Google/Bing, SEO, AI answers | https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/SEO-AIO-GEO.md |
| Blog run or review page failed | https://raw.githubusercontent.com/imetrobert/imetrobert.github.io/main/docs/DIAGNOSE.md |
| Keys, tokens, renewals | https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/KEYS.md |
| Undo a change that went wrong | https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/UNDO-AND-KNOWN-ISSUES.md |
| A brand-new kind of page or feature (no recipe) | the repo's CLAUDE.md; Task ends "Propose the smallest way first, in 5 lines; no change file yet." |

## Price changes (always more than one repo)
Line 3 for a price: on the Business site, the text map page of that price (exact EN and FR wording); Seniors site and toolkit,
no line 3 (its recipe holds the exact one-line change); in invoicing, the file link
https://raw.githubusercontent.com/imetrobert/ai-with-robert-invoicing-system/main/src/lib/services.js (4 KB). Put old and new price in the Task.
- **Business price** (biz.aiwithrobert.com): 3 prompts.
  1. aiwithrobert-biz, recipe https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/recipes/aiwithrobert-biz/change-a-price.md ,
     text map https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/text/aiwithrobert-biz/pricing.md
     use the card page, not pricing.md, for the four main prices (pricing.md does not hold their amounts):
     `price1.md` = Assessment, `price2.md` = Workflow Setup, `price3.md` = Team Training, `price4.md` = Starter Bundle.
     Talks, monthly support and extra help are on `pricing.md`.
  2. aiwithrobert-toolkit, recipe https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/recipes/aiwithrobert-toolkit/change-a-price-proposal-builder-and-quotes.md
  3. ai-with-robert-invoicing-system, recipe https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/recipes/ai-with-robert-invoicing-system/change-a-business-price.md
  Order: site first, then toolkit and invoicing (their weekly checks compare against the live site).
- **Seniors price** (seniors.aiwithrobert.com): 2 prompts.
  1. aiwithrobert, recipe https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/recipes/aiwithrobert/change-a-price.md ,
     no line 3 (the recipe holds the three exact forms; current prices are on the `Prices:` line of that repo's CLAUDE.md)
  2. ai-with-robert-invoicing-system, recipe https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/recipes/ai-with-robert-invoicing-system/change-a-seniors-price.md

## Planner tasks: which planners?
There are three planners: Quebec (EN + FR), Ontario (EN), personal (EN). A feature or wording change usually belongs in
all three. If Robert names one, do that one; if not, ask "Quebec only, or all three?" before writing. All three = three
blocks (one per repo, same recipe name in each repo's recipe index). Ontario and personal are English only: their blocks
carry the English change alone, no French and no lookup. If a label differs between planners, the robot refuses the
block that matches nothing and says so; nothing changes in that repo. The French for a Quebec wording change: look it up in
https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/text/aiwithrobert-retireqc/INDEX.md (by first letter
of the English) and put old and new French in the Task; if Robert gave no new French, write "suggest the French" instead.
Free Claude then shows its suggestion first ("Suggested French: ...") so Robert reads it before saving the file.
Line 3 for planner wording: none. The Task carries the exact English and French, so free Claude needs only rules and recipe.
Lookup pages: one per first letter of the English (accented letters like É have their own page); text starting with a
digit, quote or symbol is on `0-9.md`. No page for a letter, or the text is not on its page: it is built from a pattern
(numbers, ages) and not in the table; then write "find the French in the code" in the Task and add line 3:
https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireqc/main/docs/chunks/INDEX.md

## Pages without a date
Recipe pages, wording maps and their indexes are rebuilt from the repos every hour, so they carry no date. Right after a
change to a repo's wording or recipes, wait an hour (a stale FIND is refused by the robot, so nothing breaks), or add
`?r=` and a number to the link once the hour has passed.

## After Robert saves the change file (tell him this in one line under the prompt)
About 1 to 5 minutes later (the robot runs that repo's tests first: about 1 minute for the websites and the hub,
3 to 5 for the planners, the marketplace and the access page), in that repo's Actions tab, "Apply change file" turns green and the file is in
`changes/applied/`; the site shows the change a few minutes later (force-reload). Red, or the file is in `changes/failed/`:
nothing changed; use the "A change file was refused" variant with the `.why.txt` note (or the red-run variant).
- **Not sure which app or recipe:** use the long route:
  `Read https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/START-HERE.md and its task router, then TASK. Answer with one change file per repo.`

## Apps (H = https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/recipes , R = https://raw.githubusercontent.com/imetrobert)
| App, words Robert uses | Repo | Recipe index | Pieces (big files) |
|---|---|---|---|
| Seniors site, seniors.aiwithrobert.com, prices for seniors, workshop | aiwithrobert | H/aiwithrobert/INDEX.md | R/aiwithrobert/main/docs/chunks/INDEX.md |
| Business site, biz.aiwithrobert.com, feasibility, service pages | aiwithrobert-biz | H/aiwithrobert-biz/INDEX.md | R/aiwithrobert-biz/main/docs/chunks/INDEX.md |
| Blog, The Briefing, imetrobert.com, LinkedIn post, homepage | imetrobert.github.io | H/imetrobert.github.io/INDEX.md | R/imetrobert.github.io/main/docs/code-map.md |
| Toolkit, leads, pitch, proposal, talks, testimonials | aiwithrobert-toolkit | H/aiwithrobert-toolkit/INDEX.md | R/aiwithrobert-toolkit/main/docs/chunks/INDEX.md |
| Invoices, invoicing, payments, GST/QST | ai-with-robert-invoicing-system | H/ai-with-robert-invoicing-system/INDEX.md | R/ai-with-robert-invoicing-system/main/docs/chunks/INDEX.md |
| ETF tracker, invest.imetrobert.com, alerts, holdings | tsx-etf-signal-notifier | H/tsx-etf-signal-notifier/INDEX.md | R/tsx-etf-signal-notifier/main/docs/chunks/INDEX.md |
| Job Match, jobs, job scan | jobs | H/jobs/INDEX.md | R/jobs/main/docs/chunks/INDEX.md |
| Access page, invite, lock out, who can open what | Supabase-platform- | H/Supabase-platform-/INDEX.md | R/Supabase-platform-/main/docs/chunks/INDEX.md |
| Claims tracker, tax claims | claims-tracker | H/claims-tracker/INDEX.md | R/claims-tracker/main/docs/chunks/INDEX.md |
| Marketplace listings | Facebook-marketplace-generator | H/Facebook-marketplace-generator/INDEX.md | R/Facebook-marketplace-generator/main/docs/chunks/INDEX.md |
| Quebec planner (EN/FR), retireqc | aiwithrobert-retireqc | H/aiwithrobert-retireqc/INDEX.md | R/aiwithrobert-retireqc/main/docs/chunks/INDEX.md |
| Ontario planner, retireon | aiwithrobert-retireon | H/aiwithrobert-retireon/INDEX.md | R/aiwithrobert-retireon/main/docs/chunks/INDEX.md |
| Personal planner, retire.imetrobert.com | imetrobert-retire | H/imetrobert-retire/INDEX.md | R/imetrobert-retire/main/docs/chunks/INDEX.md |
| Hub aiwithrobert.com, health check, backups, email setup | aiwithrobert-root | (none: use START-HERE) | (small files) |

Text maps (wording, exact EN + FR lines):
- Seniors: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/text/aiwithrobert/INDEX.md
- Business: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/text/aiwithrobert-biz/INDEX.md

Write the links out in full in the prompt (free Claude cannot expand H or R). A planner change usually applies to all
three planners: one prompt per planner, or ask in the Task line for one change file per planner repo.

## Check before you send (10 seconds)
- Every link is a full `https://raw.githubusercontent.com/...` address, copied, not typed from memory (free Claude cannot expand H or R).
- One block per repo; a planner task asks "Quebec only, or all three?" first; each block uses its own repo's recipe link.
- The Task has real values (old and new text or number, which page), and EN + FR for the two websites and the Quebec planner.
- Nothing private in the prompt: no key, password, account number, family name or money figure (the repos are public).
- The one-line result check (section "After Robert saves the change file") is under each block.

## Good red-run prompt, for reference
Email subject: `[imetrobert/Facebook-marketplace-generator] Run failed: Checks - main (ab12cd3)` gives REPO
`Facebook-marketplace-generator` (errors page in lower case) and WORKFLOW `Checks`:
```
Read only these links, in this order:
1. Rules: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md
2. Error lines: https://raw.githubusercontent.com/imetrobert/Facebook-marketplace-generator/main/docs/LAST-RED-RUN.md
3. Fixes: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/WORKFLOW-ERRORS.md
4. This repo's fixes: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/errors/facebook-marketplace-generator.md
Task: the "Checks" run in Facebook-marketplace-generator failed. Tell me the fix: a button to press or one change file.
```
Result check: the next "Checks" run in that repo is green (Actions tab), or the button free Claude named turns it green.

## Good prompt, for reference
```
Read only these links, in this order:
1. Rules: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md
2. Recipe: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/recipes/aiwithrobert/reword-the-hero-a-title-or-a-button.md
3. Code or text map: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/text/aiwithrobert/hero.md
Task: change the Seniors site main headline (key hero-title) from "AI & Technology Training for Seniors in Montreal" to "AI and Technology Help for Seniors in Montreal", in English; suggest the French.
Answer with one change file for imetrobert/aiwithrobert and the name to save it under in changes/.
```
Opening hours are the exception: they live only in the search-engine data of index.html, not in the wording, so an hours
change uses the pieces link (https://raw.githubusercontent.com/imetrobert/aiwithrobert/main/docs/chunks/INDEX.md) on line 3.
