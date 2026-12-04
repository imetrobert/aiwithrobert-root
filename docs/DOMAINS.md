# Domains, DNS, HTTPS certificates and redirects
Last changed: 2026-12-03. For free Claude: almost everything here is a hand step for Robert (registrar or GitHub
settings). Give him the exact screen and the exact value; never a change file unless a `CNAME` file is wrong.

## Where things are
- Both domains (aiwithrobert.com, imetrobert.com) are registered at Name Services (access.name-services.com); DNS lives
  there too. Mail forwarding is there as well: email questions go to `docs/EMAIL-SETUP.md`, which also lists the DNS records.
- Every site is GitHub Pages. Each subdomain is a DNS **CNAME record pointing to `imetrobert.github.io`**.

| Address | Repo | Where GitHub learns the address |
|---|---|---|
| aiwithrobert.com | aiwithrobert-root | `CNAME` file (apex: A records to GitHub Pages IPs at the registrar) |
| seniors.aiwithrobert.com | aiwithrobert | `CNAME` file |
| biz.aiwithrobert.com | aiwithrobert-biz | `CNAME` file |
| toolkit.aiwithrobert.com | aiwithrobert-toolkit | `CNAME` file |
| invoices.aiwithrobert.com | Ai-with-Robert-Invoicing-System | Settings > Pages > Custom domain (no file; deployed by Actions) |
| retireqc.aiwithrobert.com | aiwithrobert-retireqc | `CNAME` file |
| retraiteqc.aiwithrobert.com | aiwithrobert-retraiteqc | `CNAME` file (redirect page only) |
| retireon.aiwithrobert.com | aiwithrobert-retireon | `CNAME` file |
| www.imetrobert.com | imetrobert.github.io | `CNAME` file |
| invest.imetrobert.com | tsx-etf-signal-notifier | Settings > Pages > Custom domain (no file) |
| fbmarket.imetrobert.com | Facebook-marketplace-generator | `CNAME` file |
| tax.imetrobert.com | claims-tracker | `CNAME` file |
| jobs.imetrobert.com | jobs | `public/CNAME` |
| retire.imetrobert.com | imetrobert-retire | `CNAME` file |
| access.imetrobert.com | Supabase-platform- | `CNAME` and `docs/CNAME` |

## Common problems
| What Robert sees | Cause | Fix (hand step unless said) |
|---|---|---|
| "Your connection is not private" / certificate warning | GitHub has not (re)issued the HTTPS certificate, often after a DNS or domain change | Repo Settings > Pages: wait up to 24 h after a DNS change; if "Enforce HTTPS" is greyed, remove the custom domain, Save, type it again, Save; tick "Enforce HTTPS" when it allows |
| Site not found / 404 "There isn't a GitHub Pages site here" | Custom domain missing in Settings > Pages, or `CNAME` file changed | Put the address back (table above). A wrong `CNAME` file is the only case for a change file |
| "Domain's DNS record could not be retrieved" or "improperly configured" in Settings > Pages | DNS record missing or pointing elsewhere | Registrar > DNS: CNAME record for the subdomain pointing to `imetrobert.github.io` (no `https://`, no path). Allow up to an hour |
| A new subdomain is wanted | | Registrar CNAME to `imetrobert.github.io`, then the repo's `CNAME` file (change file) or Settings > Pages, then Enforce HTTPS |
| Old address must forward to a new one | | Copy one of the hub's redirect pages (for example `feasibility/index.html` in aiwithrobert-root: noindex + meta refresh) to the old path with the new address, or, for a whole subdomain, a redirect repo like aiwithrobert-retraiteqc |
| Domain renewal notice | | Renew at the registrar; then update the date in `ops/expiries.json` (change file in aiwithrobert-root) |
