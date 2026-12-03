<!-- Recipe from imetrobert/aiwithrobert-retireqc docs/common-edits.md. Generated daily from https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireqc/main/docs/common-edits.md ; edit the source, not this page. -->
Repo: imetrobert/aiwithrobert-retireqc (Quebec retirement planner retireqc.aiwithrobert.com (EN/FR)). Repo guide if needed: https://raw.githubusercontent.com/imetrobert/aiwithrobert-retireqc/main/CLAUDE.md
Answer with ONE change file for imetrobert/aiwithrobert-retireqc (format: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md).

## Update the user guide (guide.pdf)
The guide is written in Markdown: `docs/guide/en.md` and `fr.md`. Find the chapter by its `# Title`, change the words, commit to main. The **Build guide** workflow rebuilds `guide.pdf` (about a minute; check the Actions tab is green). Markup is in `docs/guide/README.md`. Do not edit `guide.pdf` itself.
- A button was renamed: search the .md files for the old name and replace it everywhere.
- Screens look different: Actions, **Guide screenshots**, Run workflow (it retakes the pictures and commits them), then Actions, **Build guide**, Run workflow to rebuild the PDF (a bot commit does not start it by itself).
- Add a feature: add a short chapter (or a paragraph in the closest chapter) in plain words, then one line in the contents happens by itself.
