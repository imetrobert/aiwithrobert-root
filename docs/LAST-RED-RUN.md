# Last red run in imetrobert/aiwithrobert-root

Written automatically when a workflow fails (shared robot: aiwithrobert-root scripts/red_log.py).
Free Claude: match the error lines below in https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/WORKFLOW-ERRORS.md (common errors) and docs/errors/<this repo, lower case>.md there, then answer
with ONE change file or the button to press. If the run below is older than the email Robert got, ask him to paste the lines.

- Workflow: Weekly health check (health.yml)
- When: 2026-12-28T22:25:38Z  (written 2026-12-28 22:27 UTC)
- Commit: chore: refresh recipe pages and text maps [skip ci]
- Run page: https://github.com/imetrobert/aiwithrobert-root/actions/runs/52398777917

## Job "health" failed at step: Check every app, certificate, domain and renewal
Errors reported by GitHub:
```
Process completed with exit code 1.
```
Lines that mention a failure or error:
```
- **FAIL** Page quality www.imetrobert.com: 9 pages: /blog/ai-plan-changes.html: Article schema lacks datePublished
- **FAIL** aiwithrobert-toolkit: Apply change file (failed 0d ago: https://github.com/imetrobert/aiwithrobert-toolkit/actions/runs/52196805379)
- **FAIL** Gmail 'Send mail as' ends: confirm Apple Mail sends from the custom addresses: expires 2027-01-05 (7 days). Renew: Already replaced on 2026-11-20 (docs/EMAIL-SETUP.md: Apple Mail on iPhone with Brevo SMTP). After 1 January, send one test email from Apple Mail from each address (robert@ime
```
Output before the error:
```
- OK aiwithrobert.com: registration expires 2031-01-12 (1475 days)
- OK imetrobert.com: registration expires 2036-09-29 (3562 days)
## Renewals you track: 1 NEED ACTION
- OK Update tax numbers for the new year (three planners): see docs/JANUARY-CHECKLIST.md: expires 2027-01-15 (17 days). Renew: do docs/JANUARY-CHECKLIST.md, then set this date to the next 15 January
- **FAIL** Gmail 'Send mail as' ends: confirm Apple Mail sends from the custom addresses: expires 2027-01-05 (7 days). Renew: Already replaced on 2026-11-20 (docs/EMAIL-SETUP.md: Apple Mail on iPhone with Brevo SMTP). After 1 January, send one test email from Apple Mail from each address (robert@ime
  - **What to do:** Renew the item named, then update its date in ops/expiries.json (https://github.com/imetrobert/aiwithrobert-root/edit/main/ops/expiries.json).
## Notes (do not fail the check)
- GitHub token saved on the blog review page (blog_preview_pat): no date set (edit ops/expiries.json)
- Gemini API key (blog): no date set (edit ops/expiries.json)
- Supabase secret key in the vault (invites): no date set (edit ops/expiries.json)
- EmailJS plan quota cycle: no date set (edit ops/expiries.json)
- ElevenLabs commercial licence check (Business video narration): no date set (edit ops/expiries.json)
- Bing Webmaster verification and sitemaps for the Business site: no date set (edit ops/expiries.json)
- YouTube upload date and duration for the Business video (VideoObject uses 2026-11-24 / PT37S): no date set (edit ops/expiries.json)
Next step if anything failed: open docs/START-HERE.md in this repo and use the matching prompt.
##[error]Process completed with exit code 1.
```

