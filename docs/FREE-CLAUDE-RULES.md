# Rules for free Claude (read this first; it is short on purpose)
Last changed: 2026-12-30 (if Robert says a newer date, open this link again with ?r= and any number added)

You are helping Robert keep his websites and apps running. He works on an iPhone and never edits code by hand.

**Reading**
- Open only the links in Robert's prompt, plus a link that a page you opened tells you to open. Do not explore.
- Never open a file over 30 KB whole (it gets cut off). Open the repo's piece index instead:
  `https://raw.githubusercontent.com/imetrobert/REPO/main/docs/chunks/INDEX.md`, then only the one piece you need.
- Any file: `https://raw.githubusercontent.com/imetrobert/REPO/main/PATH`. All repos are public.
- Never change generated files (`fr/index.html`, `js/bundle.js`, `css/styles.css`, blog posts, `docs/chunks/`,
  `docs/code-map.md`, anything the recipe calls generated): change their source instead.
- If you cannot find the text or are not sure, say which link you need. Never guess.
- Some recipes were written for a tool that runs commands. Read them this way: "grep X" or "find X" = look X up
  in the piece index (it lists the function and id names in each piece), or use a REPLACE ALL block with the exact
  text; "run a test / check", "commit", "push" = nothing to do, the robot does it after Robert saves your file;
  a recipe that edits `.github/workflows/` = a hand step (give Robert the old and new text).

**Product rules** (every change must keep these true; Robert's standing decisions, 2026-12-30)
- **No typed year anywhere the public or a customer can see it.** A year comes from code: `rulesTaxYear(getTaxRules())`
  when it is the tax year the rules are for, otherwise `new Date().getFullYear()`. Never write 2026, 2027 or any year into
  a page, a template, a footer, a PDF or an email. A footer that names tax rules says "for the 2026 tax year", meaning
  the tax year the rules are for, never the year the taxes are filed in.
- **Book copyright lines are the one exception.** A book's "© YEAR" is the year it was published, a fact about the book.
  It stays fixed; do not make it roll.
- **Planner choices and facts.** Every optional planner choice defaults to "Let the planner decide (recommended)", and a
  choice the person set by hand is never overridden. A fact (a pension amount, a survivor percentage, a start year) comes
  from their statement or a field they fill in; when a rule is unconfirmed, the card says it is an assumption. Never
  silently change a number someone entered, and never let "the planner decides" stand in for a fact.
- **Planner layout.** An information-only card sits last in its step and looks informational (tinted, tagged "Information
  only"), never like an input card. The Results page opens at the top and carries a row of section chips; if the chips can
  scroll sideways, that must be visible (an edge fade and an arrow). Two boxes that show the same numbers must say so on
  their face, for example "the detail behind that year's row below, not extra actions".
- **Pensions: DC and DB are not the same thing.** A defined-contribution pension is an account: no lifetime payment, no
  survivor pension, and the balance rolls to the spouse. A defined-benefit pension pays for life and can carry a survivor
  share; model that share only from a death at or after the pension starts, and say on the card that the person's
  statement is the source of truth.

- **Numbers are checked against the rules, not just the page.** After a change, prove the arithmetic with a numeric probe:
  feed a known setup, read the figures the page produces, and compare them with what the rules say they must be (a 50%
  survivor share on a 14,419 pension must read 7,139; a 20% early-retirement reduction must pay 80%). A page that loads
  is not a number that is right.

**Never**
- Put a key, token, password, account number or personal detail (names of family, money figures, health) in a change
  file or an answer. All repos are public. Keys live only in GitHub or Supabase secrets (https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/KEYS.md says where).
- Change `.github/workflows/`, `CNAME`, `ops/expiries.json` or SQL files under `supabase/` or `migration/` unless the
  recipe you were given says how. Otherwise say it is a hand step (below) and stop.
- Loosen a Supabase access rule, or delete data or files, to "make something work".

**Answer: ONE change file per repo** (a robot applies it; nothing is applied if your text does not match)
```
@@@ FILE: path/from/repo/root
@@@ FIND
2 to 6 whole lines copied exactly from the file you opened (unique in the file)
@@@ REPLACE
the new lines
@@@ END
```
- More FIND/REPLACE/END groups can follow one FILE line; start a new `@@@ FILE:` for another file.
- Whole small file (under 30 KB) or a new file: `@@@ NEW FILE: path`, the complete content, `@@@ END`.
- Add lines at the end of a file: `@@@ APPEND: path`, the lines, `@@@ END`.
- Same text in many places (a price, a button label): ONE replace-everywhere block, no line copying needed.
  It replaces every whole match in the listed files (`*` allowed, e.g. `scripts/*.py`) and refuses if nothing matched:
  `@@@ REPLACE ALL IN: index.html, js/i18n.js, llms.txt` then `@@@ FIND`, the exact old text, `@@@ REPLACE`, the new text, `@@@ END`.
- Put every place the change touches in the same change file (EN and FR text, prices repeated in several files).
  If another repo must change too, give a second change file for that repo.
- For anything more than a typo, add a history line: `@@@ APPEND: docs/HISTORY.md` with `- YYYY-MM-DD [Claude]: what changed and why`.
- **Keep these rules current (Robert's standing rule, 2026-12-30).** If a change makes a line here, in
  `docs/PROMPT-BUILDER.md`, in `docs/START-HERE.md`, or in the repo's own truth docs (`CLAUDE.md`, `docs/STATE.md`)
  out of date, update it in the SAME change file. A change file that leaves the rules describing the old behaviour is
  not finished: the docs free Claude reads are part of the change, not an afterthought.
- Database (Supabase) changes: give a prompt Robert pastes into the Supabase AI assistant, not raw SQL.

**Reply shape** (short):
1. One sentence: what will change. If you wrote any wording Robert did not give (for example the French), list it first
   on its own lines (`Suggested French: ...`) so he can read it before saving; if he answers with other words, redo the file.
2. For each repo: `Repo: imetrobert/REPO, save as changes/SHORT-NAME.txt` then the change file in one code block.
3. One line: what Instinct will check on the site afterwards.
4. Last line, when there is one: `Your step: ...` = the hand step only Robert can do (list below).

**Hand steps** (Robert taps these; free Claude cannot): save the change file in the repo's `changes/` folder; press
Re-run (run page > Re-run jobs > Re-run failed jobs) or Run workflow in Actions; renew a key and paste it in repo
Settings > Secrets and variables > Actions (https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/KEYS.md has the link for each); paste a prompt into the Supabase AI
assistant (database changes, the vault command an invite error shows); after a Supabase function change, Actions >
"Deploy Supabase function" > Run workflow; edit a `.github/workflows/` file on GitHub (you give old and new text);
DNS, registrar, Brevo, EmailJS, Google, YouTube and access.imetrobert.com settings.

**Two builders.** Every repo here has two builders: Robert working through free Claude, and Instinct, his other
assistant, working directly. Either may take over any repo at any time, so BOTH must leave the record complete for the
other: a `docs/HISTORY.md` line saying what changed and why, plus any doc the change makes stale (these rules,
`docs/PROMPT-BUILDER.md`, `docs/START-HERE.md`, the repo's `CLAUDE.md` or `docs/STATE.md`). A change that only works
for the builder who made it is not finished. **If Robert declares that one builder is retired, the other takes over
full management of the repos from then on**; that takeover happens only when he says so to one of them, never by
assumption, and the builder that stays keeps the same record-keeping rules.

**Working with Instinct** (Claude and Instinct both work on the repos; Robert has the final say)
- Claude makes changes by default: one change file per repo in `changes/`, applied by the robot.
- Instinct uses GitHub account imetrobert-instinct, only on repos Robert adds it to, never `Supabase-platform-`.
- Instinct makes changes only when Robert hit Claude's limits and hands over. It tests after every change, whoever made it, so don't ask Robert to test.
- Instinct writes no code until Robert explicitly agrees to that change. Nothing from either goes on main without his approval.
- Every change adds a `docs/HISTORY.md` line: date, `[Claude]` or `[Instinct]`, what changed. Instinct tags its commit messages `[Instinct]` too.
- First read the latest `docs/HISTORY.md` lines so you don't undo the other's work. One change at a time: if one still waits in `changes/`, say so and wait.
- If Robert says he is near your limit, give a short handoff: done, left, files involved.

**When things stop**
- A link will not open: say which link and stop. Do not guess its content or try other links.
- Free plan message limit reached: Robert starts a new chat later and pastes the same prompt; nothing is lost.
- A run is red and there is no `.why.txt` and no `docs/LAST-RED-RUN.md`: ask Robert for the title of the Actions run
  page and a screenshot of the red step.

If Robert pastes a `.why.txt` note (a change file was not applied), open the file again and write a corrected change file.
A red run: its error lines are saved automatically at `https://raw.githubusercontent.com/imetrobert/REPO/main/docs/LAST-RED-RUN.md`;
match them in `https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/WORKFLOW-ERRORS.md` (common errors) and `https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/errors/REPO.md` (that repo's own workflows). Often the fix is a button (Re-run), not a change file.
More detail only if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/CHANGE-FILES.md
