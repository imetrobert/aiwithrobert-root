# Red runs in imetrobert/imetrobert.github.io: workflows only this repo has
Last changed: 2026-12-03. Read steps 1 and 2 of https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/WORKFLOW-ERRORS.md first (common errors); this page is step 3 for this repo.

### imetrobert.github.io (blog and www.imetrobert.com)
All blog workflows (monthly blog, Approve, Discard, Regenerate, Redraft, Replay, Rollback, Promo kit, LinkedIn redraft,
Model Scout, AI answer check, Content gap suggestion, Blog health report, Blog tests, Code map, Test All API Keys):
read `docs/DIAGNOSE.md` of that repo, "Step 2: read the error code" (first 40 lines only), and run **Blog health report**
(Actions > Run workflow) for a plain-language summary to paste. Gemini quota is the most common cause: wait until 3 am Eastern.
Run-once tools (Add LinkedIn Hint, Rebuild Blog Index, Plan research test, Rehearse publish) only fail when pressed; re-run or ignore.
Games and books (Delete a game, Keep games and books out of search, Book visitor counter, Turn off book counter):
not blog runs; their steps are in `docs/GAMES.md` and `docs/BOOKS.md` of that repo. A red Book visitor counter is
usually a network blip (re-run); Delete a game stops (red) unless the confirm box says DELETE in capitals and the game name matches a file in `games/` exactly (the run lists the games present).

Links for the files named above (open these exact links; never build a link yourself):
- docs/DIAGNOSE.md: https://raw.githubusercontent.com/imetrobert/imetrobert.github.io/main/docs/DIAGNOSE.md
- docs/KEYS.md (keys and secrets): https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/KEYS.md
- docs/CHANGE-FILES.md: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/CHANGE-FILES.md

Another file of this repo: open its CLAUDE.md, https://raw.githubusercontent.com/imetrobert/imetrobert.github.io/main/CLAUDE.md
