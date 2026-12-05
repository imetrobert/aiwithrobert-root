# Change files: how a fix reaches a repo without hand-editing (every repo)

Robert works on an iPhone. Hand-editing code in GitHub's mobile editor is slow and error-prone, so **free Claude
never asks him to edit a file by hand**. It writes a **change file**; Robert pastes it into a new file in the
repo's `changes/` folder; a robot applies it, runs the repo's checks and publishes. If anything does not match
exactly, the robot changes nothing and explains why.

## For Robert (iPhone, about 1 minute)
1. Copy free Claude's change file (the whole answer is fine: text outside the `@@@` lines is ignored).
2. In Safari open `github.com/imetrobert/REPO` (the repo free Claude named).
3. Tap **Add file**, then **Create new file**.
4. In the name box type `changes/` then a short name ending in `.txt`, for example `changes/price-65.txt`.
5. Tap the big box, paste, tap **Commit changes**, keep "Commit directly to the main branch", tap **Commit changes**.
6. Wait 2 minutes. Open the repo's **Actions** tab: the run **Apply change file** is green = done (the site
   rebuilds by itself). Red = nothing was changed: open `changes/failed/`, open the `.why.txt` file, copy it,
   paste it to free Claude together with the change file and ask for a corrected change file.

Applied files are kept in `changes/applied/` (a log). Nothing else to clean up.

## For free Claude: write the fix as a change file
Always give the fix as ONE change file in a single code block, plus one line telling Robert the repo name and a
file name for step 4 (for example: "Repo aiwithrobert-biz, name it `changes/price-65.txt`"). Never ask him to open a
file, scroll, search or retype anything.

Format (each instruction is a line starting with `@@@`; text between them is copied exactly):

```
@@@ FILE: path/from/repo/root.html
@@@ FIND
the exact current text, copied character for character from the file
(two to six whole lines, enough to be unique in the file)
@@@ REPLACE
the new text that takes its place
@@@ END
```

- Several `@@@ FIND` / `@@@ REPLACE` / `@@@ END` groups can follow one `@@@ FILE:` line; start another `@@@ FILE:`
  for another file. One change file = one fix, and it is all-or-nothing.
- **Small file (under about 30 KB) or a new file:** give the whole file instead:
  `@@@ NEW FILE: path` + the complete content + `@@@ END` (replaces the file if it exists).
- **Add a line at the end** (for example `docs/HISTORY.md`): `@@@ APPEND: path` + the lines + `@@@ END`.
- **If main changes while the robot runs** (another change file, a bot commit): it starts again on the newest version
  and applies the files once more, so nothing is lost; only five clashes in a row stop it.
- **Same text in many places** (a price, a button label, a name): `@@@ REPLACE ALL IN: file1, file2, folder/*.py`, then
  `@@@ FIND` + the exact old text + `@@@ REPLACE` + the new text + `@@@ END`. Replaces every whole match (`65` does
  not touch `165` or `6.5`), lists the count per file in the run summary, and refuses if nothing matched. Files
  matched by a `*` pattern may hold zero; named files may too, but the total must be at least one. A named file this
  repo does not have is skipped and reported (so a sibling planner's recipe still works); if none exists, refused.
- **FIND must come from the current file.** Open the file (or its `docs/chunks/` piece) through its link in
  `docs/LINKS.md` and copy the text; never retype it from memory. It must appear exactly once in the file: if the
  text is common, include the line above or below. Spaces at line ends do not matter; everything else does.
- Copy indentation exactly. Do not include line numbers. (If the indentation got lost in copying, the robot still
  matches when the text is unique, and indents the REPLACE lines the same way.)
- Paths are from the repo root and case-sensitive (`js/i18n.js`, not `JS/i18n.js`).
- When a change touches text that lives in several files (prices, phone number, EN and FR wording), put every
  place in the same change file so nothing is left half-changed.
- The robot cannot change `.github/workflows/` files or anything in `changes/`. For those (rare), give exact
  old text and new text and say it must be done by hand.
- Generated files (`fr/index.html`, `js/bundle.js`, `css/styles.css`, blog posts, `docs/code-map.md`,
  `docs/chunks/`) are never edited: change their source; the robot restarts the build that regenerates them.

## What the robot does (for whoever maintains it)
- Each repo: `.github/workflows/apply-changes.yml` (runs when a `changes/*.txt` file is committed, or by hand) calls
  `imetrobert/aiwithrobert-root/.github/workflows/apply-changes-reusable.yml`, which downloads
  `scripts/apply_changes.py` from this repo. Each caller lists the repo's own quick checks and the build or deploy
  workflows to start afterwards (a commit made by the robot does not start them on its own).
- Per change file: parse, apply in memory, write, run the checks; on any failure restore every touched file, move
  the change file to `changes/failed/` with a `.why.txt` note, and turn the run red (GitHub emails Robert).
- Test: `python3 scripts/test_apply_changes.py` in this repo. A fix to the robot is made here once and every repo
  uses it from the next run.
