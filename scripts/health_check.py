#!/usr/bin/env python3
"""Weekly health check of every AI with Robert / imetrobert app. Run by .github/workflows/health.yml.

Prints a Markdown report (also written to the job summary) and exits 1 if anything needs action, so
GitHub emails the owner. Standard library only. Sections: live sites, Supabase, latest result of every
repo's workflows, TLS certificates, domain registration, and ops/expiries.json.
Run locally: python3 scripts/health_check.py   (needs network)
"""
import concurrent.futures
import datetime as dt
import email.utils
import json
import os
import re
import socket
import ssl
import sys
import urllib.error
import urllib.request

OWNER = "imetrobert"
SUPABASE = "https://ipnajvgwtjrlecbqfwrh.supabase.co"
ANON = "sb_publishable_oPa7fZdSTeXKuCwpOF338Q_PcXS57go"   # publishable key, already public in every app

# (label, [candidate urls; ONE must work], text that must appear or None)
SITES = [
    ("Hub aiwithrobert.com", ["https://aiwithrobert.com/"], "AI with Robert"),
    ("Hub (French)", ["https://aiwithrobert.com/fr/"], "AI with Robert"),
    ("Seniors site", ["https://seniors.aiwithrobert.com/"], "AI with Robert"),
    ("Seniors site (French)", ["https://seniors.aiwithrobert.com/fr/"], "AI with Robert"),
    ("Business site", ["https://biz.aiwithrobert.com/"], "AI with Robert"),
    ("Business feasibility check script", ["https://biz.aiwithrobert.com/js/feascheck.js"], None),
    ("Blog home", ["https://www.imetrobert.com/"], "Robert"),
    ("Blog index", ["https://www.imetrobert.com/blog/"], None),
    ("Blog latest post", ["https://www.imetrobert.com/blog/posts/latest.html"], None),
    ("Blog feed", ["https://www.imetrobert.com/blog/feed.xml"], None),
    ("Toolkit", ["https://toolkit.aiwithrobert.com/"], None),
    ("Invoicing app", ["https://invoices.imetrobert.com/", "https://invoices.aiwithrobert.com/"], None),
    ("ETF tracker", ["https://invest.imetrobert.com/"], None),
    ("Marketplace generator", ["https://fbmarket.imetrobert.com/"], None),
    ("Claims tracker", ["https://tax.imetrobert.com/"], None),
    ("Job search", ["https://jobs.imetrobert.com/"], None),
    ("Quebec planner", ["https://retireqc.aiwithrobert.com/"], None),
    ("Quebec planner (French address)", ["https://retraiteqc.aiwithrobert.com/"], None),
    ("Ontario planner", ["https://retireon.aiwithrobert.com/"], None),
    ("Personal planner", ["https://retire.imetrobert.com/"], None),
    ("Access rights page", ["https://access.imetrobert.com/"], None),
]
REPOS = ["aiwithrobert", "aiwithrobert-biz", "aiwithrobert-root", "aiwithrobert-toolkit",
         "Ai-with-Robert-Invoicing-System", "Facebook-marketplace-generator", "tsx-etf-signal-notifier",
         "imetrobert.github.io", "claims-tracker", "jobs", "Supabase-platform-",
         "aiwithrobert-retireqc", "aiwithrobert-retireon", "imetrobert-retire"]
DOMAINS = {"aiwithrobert.com": "com", "imetrobert.com": "com"}
TLS_HOSTS = ["aiwithrobert.com", "seniors.aiwithrobert.com", "biz.aiwithrobert.com", "www.imetrobert.com",
             "toolkit.aiwithrobert.com", "invest.imetrobert.com", "fbmarket.imetrobert.com", "tax.imetrobert.com",
             "jobs.imetrobert.com", "access.imetrobert.com", "retireqc.aiwithrobert.com", "retireon.aiwithrobert.com",
             "retraiteqc.aiwithrobert.com", "retire.imetrobert.com"]
# (label, home page, Google Analytics id that must be in the page or None)
CONTENT_SITES = [
    ("Hub", "https://aiwithrobert.com/", None),
    ("Seniors site", "https://seniors.aiwithrobert.com/", "G-DM4EY880K2"),
    ("Business site", "https://biz.aiwithrobert.com/", None),
    ("Blog and personal site", "https://www.imetrobert.com/", "G-Y0FZTVVLBS"),
]
BLOG_FEED = "https://www.imetrobert.com/blog/feed.xml"
BLOG_MAX_AGE_DAYS = 40          # a monthly issue is due on the 1st; 40 days without a new one means a missed or unapproved issue
TLS_WARN_DAYS, DOMAIN_WARN_DAYS, ITEM_WARN_DAYS, RUN_MAX_AGE_DAYS = 10, 45, 14, 21


def fetch(url, headers=None, tries=3, timeout=20, limit=400000):
    """Return (status, body_text, error). Retries so one blip does not email anyone."""
    last = ""
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=dict({"User-Agent": "awr-health-check"}, **(headers or {})))
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.status, r.read(limit).decode("utf-8", "replace"), ""
        except urllib.error.HTTPError as e:
            last = f"HTTP {e.code}"
            if e.code < 500:
                return e.code, "", last
        except Exception as e:  # network, DNS, TLS, timeout
            last = f"{type(e).__name__}: {e}"
        if i < tries - 1:
            import time
            time.sleep(4 * (i + 1))
    return 0, "", last


def check_sites():
    rows = []
    for label, urls, needle in SITES:
        problems = []
        for u in urls:
            code, body, err = fetch(u)
            if code == 200 and (needle is None or needle.lower() in body.lower()):
                rows.append((True, label, u))
                break
            problems.append(f"{u}: {err or ('HTTP %d' % code) if code != 200 else 'missing text ' + repr(needle)}")
        else:
            rows.append((False, label, "; ".join(problems)))
    return rows


def host_of(url):
    return url.split("/")[2]


def check_content(today):
    """Silent breakages the plain 'is it up' check cannot see: accidental noindex or robots block, broken JSON-LD,
    lost analytics tag, dead sitemap URLs, the Business feasibility table, and a missed monthly blog issue."""
    rows = []
    for label, url, ga in CONTENT_SITES:
        code, body, err = fetch(url)
        if code != 200:
            rows.append((False, f"{label}: home page", err or f"HTTP {code}"))
            continue
        problems = []
        if re.search(r'<meta[^>]+name=["\']robots["\'][^>]*noindex', body, re.I):
            problems.append("home page has a noindex tag (hidden from Google)")
        bad_ld = 0
        for block in re.findall(r'<script[^>]+application/ld\+json[^>]*>(.*?)</script>', body, re.S | re.I):
            try:
                json.loads(block)
            except Exception:
                bad_ld += 1
        if bad_ld:
            problems.append(f"{bad_ld} JSON-LD block(s) are not valid JSON")
        if ga and ga not in body:
            problems.append(f"analytics tag {ga} is missing")
        rcode, rbody, _ = fetch(f"https://{host_of(url)}/robots.txt", tries=2, limit=20000)
        if rcode == 200 and re.search(r"^\s*Disallow:\s*/\s*$", rbody, re.M | re.I):
            problems.append("robots.txt blocks the whole site")
        rows.append((not problems, f"{label}: page, schema, analytics, robots", "; ".join(problems) or "ok"))

    for sm in sorted({f"https://{host_of(u)}/sitemap.xml" for _, u, _ in CONTENT_SITES}):
        code, body, err = fetch(sm, tries=2)
        if code != 200:
            rows.append((False, f"Sitemap {host_of(sm)}", err or f"HTTP {code}"))
            continue
        urls = re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", body)
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
            results = list(ex.map(lambda u: (u, fetch(u, tries=2, limit=2000)[0]), urls))
        dead = [f"{u} (HTTP {c})" for u, c in results if c != 200]
        rows.append((bool(urls) and not dead, f"Sitemap {host_of(sm)}: {len(urls)} URLs",
                     "; ".join(dead[:5]) + (f" and {len(dead) - 5} more" if len(dead) > 5 else "") if dead else ("ok" if urls else "no URLs listed")))

    req = urllib.request.Request(SUPABASE + "/rest/v1/rpc/public_caps", method="POST", data=b"{}",
                                 headers={"apikey": ANON, "Content-Type": "application/json", "User-Agent": "awr-health-check"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            ok = r.status == 200 and isinstance(json.loads(r.read()), dict)
        rows.append((ok, "Feasibility check table (public_caps)", "ok" if ok else "unexpected answer"))
    except Exception as e:
        rows.append((False, "Feasibility check table (public_caps)", f"{type(e).__name__}: {e}"))

    code, body, err = fetch(BLOG_FEED)
    m = re.search(r"<lastBuildDate>([^<]+)</lastBuildDate>", body)
    if code != 200 or not m:
        rows.append((False, "Blog: newest issue date", err or "feed has no lastBuildDate"))
    else:
        age = (today - email.utils.parsedate_to_datetime(m.group(1))).days
        rows.append((age <= BLOG_MAX_AGE_DAYS, "Blog: newest issue date",
                     f"{age} days old" + ("" if age <= BLOG_MAX_AGE_DAYS else f" (more than {BLOG_MAX_AGE_DAYS}: this month's issue was not generated or not approved)")))
    return rows


# ---- Page quality (SEO / AI-answer basics on every sitemap page) and dead outbound links -----------------------------
QUALITY_SITES = ["https://seniors.aiwithrobert.com", "https://biz.aiwithrobert.com", "https://www.imetrobert.com"]
LINK_SKIP = ("linkedin.com", "facebook.com", "instagram.com", "x.com", "twitter.com", "google.com", "goo.gl", "youtube.com",
             "youtu.be", "wa.me", "tel:", "mailto:", "googletagmanager.com", "google-analytics.com", "gstatic.com", "googleapis.com")   # these block bots, so a failure there says nothing


def page_problems(url, body):
    """Things that quietly cost search and AI-answer visibility. Returns a list of short problem texts."""
    out = []
    if not re.search(r"<title>\s*[^<\s][^<]*</title>", body, re.I):
        out.append("no <title>")
    if not re.search(r'<meta[^>]+name=["\']description["\'][^>]+content=["\'][^"\']{40,}', body, re.I):
        out.append("meta description missing or very short")
    if not re.search(r'<link[^>]+rel=["\']canonical["\']', body, re.I):
        out.append("no canonical link")
    if len(re.findall(r"<h1[\s>]", body, re.I)) != 1:
        out.append("not exactly one <h1>")
    for block in re.findall(r'<script[^>]+application/ld\+json[^>]*>(.*?)</script>', body, re.S | re.I):
        try:
            data = json.loads(block)
        except Exception:
            continue                                  # invalid JSON is reported by the content check
        for node in (data if isinstance(data, list) else [data]):
            if not isinstance(node, dict):
                continue
            t = node.get("@type")
            t = t[0] if isinstance(t, list) and t else t
            need = {"Article": ["headline", "datePublished", "dateModified"],
                    "BlogPosting": ["headline", "datePublished", "dateModified"],
                    "FAQPage": ["mainEntity"]}.get(t, [])
            missing = [k for k in need if not node.get(k)]
            if missing:
                out.append(f"{t} schema lacks {', '.join(missing)}")
            if t == "VideoObject":
                # Search Console warns unless uploadDate has a time and timezone, e.g. 2026-11-24T12:00:00-05:00
                if not re.fullmatch(r"\d{4}-\d\d-\d\dT\d\d:\d\d(:\d\d)?(Z|[+-]\d\d:\d\d)", str(node.get("uploadDate", ""))):
                    out.append("VideoObject uploadDate needs a time and timezone (like 2026-11-24T12:00:00-05:00)")
    return out


def check_page_quality():
    rows = []
    for site in QUALITY_SITES:
        code, body, err = fetch(site + "/sitemap.xml", tries=2)
        urls = re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", body) if code == 200 else []
        if not urls:
            rows.append((False, f"Page quality {host_of(site)}", err or "no sitemap URLs"))
            continue
        urls = [u for u in urls if "/staging/" not in u]
        posts = sorted(u for u in urls if "/blog/posts/" in u and not u.endswith("latest.html"))
        urls = [u for u in urls if u not in posts or u in posts[-3:]][:60]   # old issues are frozen, only the newest 3 count
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
            pages = list(ex.map(lambda u: (u, fetch(u, tries=2)), urls))
        bad = []
        for u, (c, b, e) in pages:
            if c == 200 and "http-equiv=\"refresh\"" not in b.lower():   # redirect stubs are noindex on purpose
                pr = page_problems(u, b)
                if pr:
                    bad.append(f"{u.replace(site, '') or '/'}: {', '.join(pr)}")
        rows.append((not bad, f"Page quality {host_of(site)}: {len(urls)} pages",
                     "; ".join(bad[:4]) + (f" and {len(bad) - 4} more" if len(bad) > 4 else "") if bad else "ok"))
    return rows


def check_outbound_links():
    """Links from home pages to other sites that are definitely dead (404/410 or the name no longer exists)."""
    rows = []
    for _, url, _ in CONTENT_SITES:
        code, body, err = fetch(url)
        if code != 200:
            continue
        host = host_of(url)
        links = sorted({m for m in re.findall(r'<a\s[^>]*href=["\'](https?://[^"\'#\s]+)', body)
                        if host_of(m) != host and not host_of(m).endswith(".".join(host.split(".")[-2:])) and not any(k in m for k in LINK_SKIP)})[:25]
        with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
            res = list(ex.map(lambda l: (l, fetch(l, tries=2, limit=2000)), links))
        dead = [f"{l} ({c or e})" for l, (c, _, e) in res if c in (404, 410) or (c == 0 and "gaierror" in e)]
        rows.append((not dead, f"Outbound links {host}: {len(links)} checked", "; ".join(dead[:4]) if dead else "ok"))
    return rows


AI_LOG = "https://www.imetrobert.com/ops/ai-answer-log.json"
AI_LOG_MAX_AGE_DAYS = 45


def check_ai_answers(today):
    """Monthly AI-answer check (blog repo, ai-answer-check.yml). Fails only if it stopped running; the numbers are shown."""
    code, body, err = fetch(AI_LOG, tries=2)
    if code != 200:
        return [(False, "AI answer check log", err or f"HTTP {code}: run Actions > AI answer check in imetrobert.github.io once")]
    runs = json.loads(body).get("runs") or []
    if not runs:
        return [(False, "AI answer check log", "no runs recorded")]
    last = runs[-1]
    age = (today.date() - dt.date.fromisoformat(last["date"])).days
    res = [r for r in last["results"] if "error" not in r]
    named, cited = sum(r["named"] for r in res), sum(r["cited"] for r in res)
    prev = ""
    if len(runs) > 1:
        pr = [r for r in runs[-2]["results"] if "error" not in r]
        prev = f"; previous run named {sum(r['named'] for r in pr)}, cited {sum(r['cited'] for r in pr)} of {len(pr)}"
    detail = f"Gemini named the sites in {named} and cited them in {cited} of {len(res)} questions ({age} days ago){prev}"
    if age > AI_LOG_MAX_AGE_DAYS:
        return [(False, "AI answer check", f"last run {age} days ago (more than {AI_LOG_MAX_AGE_DAYS}). {detail}")]
    return [(True, "AI answer check (Gemini only)", detail)]


# ---- Docs for free Claude: single source of truth stays complete, current and small -------------------------------------
HUB_DOCS = ["APPS", "KEYS", "EMAIL-SETUP", "JANUARY-CHECKLIST", "SEO-AIO-GEO", "BACKUP-RESTORE", "LINKS"]
REVIEWED_DOCS = ["START-HERE", "EMAIL-SETUP"]
REVIEW_MAX_AGE_DAYS = 150          # "Last reviewed: YYYY-MM-DD" line; edit the date after you re-read the doc
CLAUDE_MD_FAIL_BYTES = 16000       # a repo map this big costs tokens on every task; the largest should stay under it
CLAUDE_MD_NOTE_BYTES = 8000


def check_docs(today, root=None):
    """Hub docs exist and are linked from START-HERE, every repo is named there, review dates are fresh, repo maps stay small."""
    root = root or os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    def read(name):
        try:
            return open(os.path.join(root, "docs", name + ".md"), encoding="utf-8").read()
        except OSError:
            return None
    start = read("START-HERE")
    if start is None:
        return [(False, "Docs for free Claude", "docs/START-HERE.md is missing")]
    rows, linked = [], (start + (read("APPS") or "")).lower()
    missing = [d for d in HUB_DOCS if read(d) is None]
    unlinked = [d for d in HUB_DOCS if d.lower() not in linked]
    rows.append((not missing and not unlinked, "Hub docs present and linked from START-HERE",
                 "; ".join(x for x in (("missing: " + ", ".join(missing)) if missing else "",
                                       ("not named in START-HERE or APPS: " + ", ".join(unlinked)) if unlinked else "") if x)
                 or f"{len(HUB_DOCS)} docs"))
    absent = [r for r in REPOS if r.lower() not in start.lower()]
    rows.append((not absent, "Every repo is named in START-HERE", ("not listed: " + ", ".join(absent)) if absent else f"{len(REPOS)} repos"))
    old = []
    for d in REVIEWED_DOCS:
        m = re.search(r"Last reviewed:\s*(\d{4}-\d{2}-\d{2})", read(d) or "")
        if not m:
            old.append(f"{d} has no 'Last reviewed: YYYY-MM-DD' line")
            continue
        age = (today.date() - dt.date.fromisoformat(m.group(1))).days
        if age > REVIEW_MAX_AGE_DAYS:
            old.append(f"{d} last reviewed {age} days ago")
    rows.append((not old, "Docs reviewed recently", "; ".join(old) + ". Re-read it, fix anything out of date, then change its date" if old else "up to date"))
    sizes, unread = {}, []
    for repo in REPOS:
        code, body, err = fetch(f"https://raw.githubusercontent.com/{OWNER}/{repo}/main/CLAUDE.md", tries=2, limit=200000)
        if code == 200:
            sizes[repo] = len(body.encode("utf-8"))
        else:
            unread.append(repo)
    big = sorted(((n, r) for r, n in sizes.items() if n > CLAUDE_MD_FAIL_BYTES), reverse=True)
    big_note = sorted(((n, r) for r, n in sizes.items() if n > CLAUDE_MD_NOTE_BYTES), reverse=True)
    detail = ("over %d bytes: " % CLAUDE_MD_FAIL_BYTES + ", ".join(f"{r} {n}" for n, r in big) + ". Trim it so free Claude reads less") if big else \
             ("largest: " + ", ".join(f"{r} {n}" for n, r in big_note[:3]) if big_note else "all small")
    if unread:
        detail += f" (could not read: {', '.join(unread)})"
    rows.append((not big, "Repo CLAUDE.md maps stay small", detail))
    # pages free Claude reads whole must stay under the ~30 KB a fetch can carry
    heavy = []
    for u in ("https://raw.githubusercontent.com/imetrobert/imetrobert.github.io/main/docs/DIAGNOSE.md",
              "https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/START-HERE.md",
              "https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/WORKFLOW-ERRORS.md",
              "https://raw.githubusercontent.com/imetrobert/aiwithrobert-root/main/docs/FREE-CLAUDE-RULES.md"):
        code, body = fetch(u, tries=2, limit=60000)[:2]
        if code == 200 and len((body or "").encode("utf-8")) > 28000:
            heavy.append(f"{u.split('/')[4]} {u.split('/main/')[-1]} {len(body.encode('utf-8'))}")
    rows.append((not heavy, "Pages free Claude reads whole stay under 28 KB",
                 ("too big: " + ", ".join(heavy) + ". Split the page (by section) so a free Claude fetch is not cut off") if heavy else "all under 28 KB"))
    # every direct link free Claude is told to open must still work (a renamed file would otherwise fail silently)
    urls = sorted(set(re.findall(r"https://raw\.githubusercontent\.com/[^\s)]+", read("LINKS") or "")))
    dead = [u.split("/main/")[-1] + " (" + u.split("/")[4] + ")" for u in urls if fetch(u, tries=2, limit=2000)[0] != 200]
    rows.append((bool(urls) and not dead, "Direct links open (docs/LINKS.md)",
                 ("no links found in LINKS.md" if not urls else (("dead: " + ", ".join(dead[:6]) + ". A file was renamed or removed: fix docs/LINKS.md and START-HERE") if dead else f"{len(urls)} links"))))
    return rows



def check_supabase():
    rows = []
    h = {"apikey": ANON}
    code, body, err = fetch(SUPABASE + "/auth/v1/health", h)
    rows.append((code == 200, "Supabase sign-in service", err or f"HTTP {code}"))
    for app in ("seniors", "business"):
        req = urllib.request.Request(SUPABASE + "/rest/v1/rpc/site_capacity", method="POST",
                                     data=json.dumps({"p_site": app}).encode(),
                                     headers={"apikey": ANON, "Content-Type": "application/json", "User-Agent": "awr-health-check"})
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                rows.append((r.status == 200, f"Supabase site_capacity({app})", f"HTTP {r.status}"))
        except urllib.error.HTTPError as e:
            # a 4xx on a wrong argument name still proves the database answers; only 5xx/network means down
            rows.append((e.code < 500, f"Supabase site_capacity({app})", f"HTTP {e.code}"))
        except Exception as e:
            rows.append((False, f"Supabase site_capacity({app})", f"{type(e).__name__}: {e}"))
    return rows


def check_workflows(today):
    """Latest completed run of every workflow in every repo; flag a failure still unresolved."""
    rows = []
    token = os.environ.get("GITHUB_TOKEN", "")
    h = {"Accept": "application/vnd.github+json"}
    if token:
        h["Authorization"] = "Bearer " + token
    for repo in REPOS:
        code, body, err = fetch(f"https://api.github.com/repos/{OWNER}/{repo}/actions/runs?per_page=60", h, limit=8000000)
        if code != 200:
            rows.append((False, repo, f"could not read Actions ({err or code})"))
            continue
        latest = {}
        for run in json.loads(body).get("workflow_runs", []):
            if run.get("status", "completed") != "completed":  # (the API's status filter can miss newer runs, so filter here)
                continue
            # only real runs on the main branch count: a red pull request (e.g. a Dependabot update that fails its
            # Build check) or a test run on a side branch is not an outage and must not email you
            if run["name"] == "Weekly health check":     # its own earlier red would keep it red forever; a failed run already emails you
                continue
            if run.get("event", "").startswith("pull_request") or run.get("head_branch") not in ("main", "master"):
                continue
            latest.setdefault(run["name"], run)          # newest first
        bad = []
        for name, run in latest.items():
            if run["conclusion"] != "failure":
                continue
            # the repo-wide list can miss a newer run; ask that one workflow for its newest main run before flagging
            wf = (run.get("path") or "").split("/")[-1]
            if wf:
                c3, b3, _ = fetch(f"https://api.github.com/repos/{OWNER}/{repo}/actions/workflows/{wf}/runs?branch=main&per_page=5", h, limit=2000000)
                if c3 == 200:
                    newer = [x for x in json.loads(b3).get("workflow_runs", []) if x.get("status", "completed") == "completed" and not x.get("event", "").startswith("pull_request")]
                    if newer and newer[0]["conclusion"] != "failure":
                        continue
            age = (today - dt.datetime.fromisoformat(run["created_at"].replace("Z", "+00:00"))).days
            if age <= RUN_MAX_AGE_DAYS:
                bad.append(f"{name} (failed {age}d ago: {run['html_url']})")
        rows.append((not bad, repo, "; ".join(bad) if bad else f"{len(latest)} workflows, none failing"))
    return rows


def check_workflow_lists(h=None):
    """Every workflow is listed in that repo's red-log.yml (else its failures are not saved for free Claude), and no
    scheduled workflow was switched off by GitHub for inactivity."""
    if h is None:
        h = {"Accept": "application/vnd.github+json"}
        if os.environ.get("GITHUB_TOKEN"):
            h["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    missing, off = [], []
    for repo in REPOS:
        code, body, _ = fetch(f"https://api.github.com/repos/{OWNER}/{repo}/actions/workflows?per_page=100", h, limit=2000000)
        if code != 200:
            continue
        flows = json.loads(body).get("workflows", [])
        off += [f"{repo}: {w['name']}" for w in flows if w.get("state") == "disabled_inactivity"]
        c2, red, _ = fetch(f"https://raw.githubusercontent.com/{OWNER}/{repo}/main/.github/workflows/red-log.yml", tries=2, limit=200000)
        if c2 != 200:
            missing.append(f"{repo}: no red-log.yml")
            continue
        for w in flows:
            path = w.get("path", "")
            if not path.startswith(".github/workflows/") or path.endswith(("red-log.yml", "-reusable.yml")):
                continue  # GitHub's own (Dependabot, Pages) or the red-log robot itself
            if f'"{w["name"]}"' not in red and w.get("state") == "active":
                missing.append(f"{repo}: {w['name']}")
    rows = [(not missing, "Red-run lists (red-log.yml) name every workflow",
             ("not listed: " + ", ".join(missing[:8]) + ". Add the name to that repo's .github/workflows/red-log.yml (hand edit on GitHub), or its failures are not saved to docs/LAST-RED-RUN.md") if missing else "all listed")]
    rows.append((not off, "No schedule switched off by GitHub",
                 ("switched off: " + ", ".join(off[:6]) + ". Open that repo's Actions tab, pick the workflow, tap Enable workflow") if off else "none"))
    return rows


def tls_days_left(host):
    ctx = ssl.create_default_context()
    with socket.create_connection((host, 443), timeout=15) as s:
        with ctx.wrap_socket(s, server_hostname=host) as t:
            exp = ssl.cert_time_to_seconds(t.getpeercert()["notAfter"])
    return int((exp - dt.datetime.now(dt.timezone.utc).timestamp()) // 86400)


def check_tls():
    rows = []
    for host in TLS_HOSTS:
        try:
            d = tls_days_left(host)
            rows.append((d >= TLS_WARN_DAYS, host, f"certificate valid for {d} more days"))
        except Exception as e:
            rows.append((False, host, f"{type(e).__name__}: {e}"))
    return rows


def check_domains(today):
    rows, notes = [], []
    for dom, tld in DOMAINS.items():
        code, body, err = fetch(f"https://rdap.verisign.com/{tld}/v1/domain/{dom}", tries=2)
        exp = None
        if code == 200:
            for ev in json.loads(body).get("events", []):
                if ev.get("eventAction") == "expiration":
                    exp = dt.datetime.fromisoformat(ev["eventDate"].replace("Z", "+00:00"))
        if exp is None:
            notes.append(f"{dom}: registration date could not be read ({err or code}); check it by hand")
            continue
        d = (exp - today).days
        rows.append((d >= DOMAIN_WARN_DAYS, dom, f"registration expires {exp.date()} ({d} days)"))
    return rows, notes


def check_items(path, today):
    rows, notes = [], []
    try:
        items = json.load(open(path, encoding="utf-8"))["items"]
    except Exception as e:
        return [(False, "ops/expiries.json", f"unreadable: {e}")], notes
    for it in items:
        if not it.get("date"):
            notes.append(f"{it['name']}: no date set (edit ops/expiries.json)")
            continue
        d = (dt.datetime.fromisoformat(it["date"]).replace(tzinfo=dt.timezone.utc) - today).days
        rows.append((d > ITEM_WARN_DAYS, it["name"], f"expires {it['date']} ({d} days). Renew: {it.get('renew', '')}"))
    return rows, notes


# One line of "what to do" shown under a section that has a FAIL, so the summary alone is enough to act on.
HINTS = {
    "Live sites": "Reload the site yourself. Still down: open the repo's Settings > Pages (is it published?) and its Actions tab (did the last deploy fail?).",
    "Content and search visibility": "Open the line marked FAIL. noindex, robots or JSON-LD: the last push to that repo broke it; paste the line to Claude with that repo's CLAUDE.md. Dead sitemap URL: the page was renamed or deleted. Blog issue date: open www.imetrobert.com/blog/staging/preview.html and approve, or see docs/DIAGNOSE.md in the blog repo. public_caps: the toolkit's capability table was not published.",
    "Supabase": "Check https://status.supabase.com, then https://supabase.com/dashboard/project/ipnajvgwtjrlecbqfwrh (a paused project has a Restore button). All sign-ins depend on it.",
    "Latest automated runs in every repo": "Open that repo's Actions tab, tap the red run and read the error. Key or token errors include the fix steps; every key is listed in docs/KEYS.md. An old red clears itself after the next green run.",
    "TLS certificates": "In the repo's Settings > Pages turn Enforce HTTPS off and on again; if the domain is not verified, check DNS at Name Services.",
    "Domain registration": "Renew the domain at Name Services (billing), then the date here clears by itself.",
    "Renewals you track": "Renew the item named, then update its date in ops/expiries.json (https://github.com/imetrobert/aiwithrobert-root/edit/main/ops/expiries.json).",
}


def render(sections, notes):
    out, failed = ["# Weekly health check", f"_{dt.datetime.now(dt.timezone.utc):%Y-%m-%d %H:%M} UTC_", ""], 0
    for title, rows in sections:
        bad = [r for r in rows if not r[0]]
        failed += len(bad)
        out.append(f"## {title}: {'ALL OK' if not bad else str(len(bad)) + ' NEED ACTION'}")
        for ok, label, detail in rows:
            out.append(f"- {'OK' if ok else '**FAIL**'} {label}: {detail}")
        if bad and title in HINTS:
            out.append(f"  - **What to do:** {HINTS[title]}")
        out.append("")
    if notes:
        out.append("## Notes (do not fail the check)")
        out += [f"- {n}" for n in notes] + [""]
    out.append("Next step if anything failed: open docs/START-HERE.md in this repo and use the matching prompt.")
    return "\n".join(out), failed


def safe(name, fn, *args):
    try:
        return fn(*args)
    except Exception as e:                      # the check itself broke: say so loudly
        return [(False, name, f"the check crashed: {type(e).__name__}: {e}")]


def main():
    today = dt.datetime.now(dt.timezone.utc)
    dom_rows, dom_notes = check_domains(today)
    item_rows, item_notes = check_items(os.path.join(os.path.dirname(__file__), "..", "ops", "expiries.json"), today)
    sections = [("Live sites", safe("sites", check_sites)), ("Supabase", safe("supabase", check_supabase)),
                ("Content and search visibility", safe("content", check_content, today)),
                ("Page quality and links", safe("quality", check_page_quality) + safe("links", check_outbound_links) + safe("ai", check_ai_answers, today)),
                ("Docs for free Claude", safe("docs", check_docs, today)),
                ("Latest automated runs in every repo", safe("workflows", check_workflows, today) + safe("workflow lists", check_workflow_lists)),
                ("TLS certificates", safe("tls", check_tls)), ("Domain registration", dom_rows), ("Renewals you track", item_rows)]
    text, failed = render(sections, dom_notes + item_notes)
    print(text)
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8").write(text + "\n")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
