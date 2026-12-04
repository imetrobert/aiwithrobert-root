# Red runs in imetrobert/aiwithrobert-biz: workflows only this repo has
Last changed: 2026-12-03. Read steps 1 and 2 of https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/WORKFLOW-ERRORS.md first (common errors); this page is step 3 for this repo.

### aiwithrobert (seniors.aiwithrobert.com) and aiwithrobert-biz (biz.aiwithrobert.com)
| Workflow | Usual cause | Read | Fix |
|---|---|---|---|
| Build Assets | `check_content_sync.py` (a `data-i18n` key differs between `index.html` and `js/i18n.js`, or a French entry is missing) or `check_site.py` (bad JSON-LD, broken anchor, wrong email/phone, price missing from llms.txt) | that repo's `CLAUDE.md` and `docs/common-edits.md` | The failing line names the key or file; one change file in `index.html` and/or `js/i18n.js` (en and fr). Business: JSON-LD wording also needs `FR_SUBS` in `scripts/build_fr_page.py` |
| Sync testimonials | Supabase not reachable (re-run), or the TESTIMONIALS:START/END markers or the `nav-testimonials` item were removed from `index.html` | `docs/common-edits.md` "testimonial" | Restore the markers with a change file |
| Sync insights (biz, every 30 min) | The blog page could not be read (temporary), or the same check failure as Build Assets | `docs/reference.md` "The Briefing section" | Twice in a row: re-run; still red: paste lines |
| Build Law 25 PDFs (biz) | Browser step failed, or a text error in `scripts/build_law25_pdfs.py` | `docs/common-edits.md` "Law 25" | Re-run; text error: one change file in that script |

Links for the files named above (open these exact links; never build a link yourself):
- CLAUDE.md: https://raw.githubusercontent.com/imetrobert/aiwithrobert-biz/main/CLAUDE.md
- docs/common-edits.md: https://raw.githubusercontent.com/imetrobert/aiwithrobert-biz/main/docs/common-edits.md
- docs/reference.md: https://raw.githubusercontent.com/imetrobert/aiwithrobert-biz/main/docs/reference.md
- docs/KEYS.md (keys and secrets): https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/KEYS.md
- docs/CHANGE-FILES.md: https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/CHANGE-FILES.md

Another file of this repo: open its CLAUDE.md, https://raw.githubusercontent.com/imetrobert/aiwithrobert-biz/main/CLAUDE.md
