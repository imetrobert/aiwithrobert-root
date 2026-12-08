# Last red run in imetrobert/aiwithrobert-root

Written automatically when a workflow fails (shared robot: aiwithrobert-root scripts/red_log.py).
Free Claude: match the error lines below in https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/WORKFLOW-ERRORS.md (common errors) and docs/errors/<this repo, lower case>.md there, then answer
with ONE change file or the button to press. If the run below is older than the email Robert got, ask him to paste the lines.

- Workflow: Weekly health check (health.yml)
- When: 2026-12-08T01:58:07Z  (written 2026-12-08 01:59 UTC)
- Commit: Instinct: paste-free red-run prompts (PROMPT-BUILDER v13) (#109)
- Run page: https://github.com/imetrobert/aiwithrobert-root/actions/runs/47966941326

## Job "health" failed at step: Check every app, certificate, domain and renewal
Errors reported by GitHub:
```
Process completed with exit code 1.
```
Lines that mention a failure or error:
```
- **FAIL** Page quality www.imetrobert.com: 9 pages: /blog/ai-plan-changes.html: Article schema lacks datePublished
- **FAIL** aiwithrobert-root: Apply change file (failed 2d ago: https://github.com/imetrobert/aiwithrobert-root/actions/runs/47555174077)
- **FAIL** aiwithrobert-retireqc: Tax rules draft (free AI) (failed 2d ago: https://github.com/imetrobert/aiwithrobert-retireqc/actions/runs/47553385292)
```
Output before the error:
```
## Domain registration: ALL OK
- OK aiwithrobert.com: registration expires 2031-01-12 (1495 days)
- OK imetrobert.com: registration expires 2036-09-29 (3583 days)
## Renewals you track: ALL OK
- OK Update tax numbers for the new year (three planners): see docs/JANUARY-CHECKLIST.md: expires 2027-01-15 (37 days). Renew: do docs/JANUARY-CHECKLIST.md, then set this date to the next 15 January
- OK Gmail 'Send mail as' ends: confirm Apple Mail sends from the custom addresses: expires 2027-01-05 (27 days). Renew: Already replaced on 2026-11-20 (docs/EMAIL-SETUP.md: Apple Mail on iPhone with Brevo SMTP). After 1 January, send one test email from Apple Mail from each address (robert@imetrobe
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

