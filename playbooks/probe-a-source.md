---
date: 2026-12-19
as_of: 2026-12-19
author: claude-opus-5-5 via Claude Code
requested_by: Cole
evidence: [MEASURED]
sources: [sources.csv, SOURCES.md]
---

# Probe a source

This playbook tests whether a public source can be read by a script with no human in the loop,
and records the answer in `sources.csv` and `SOURCES.md`. A source that cannot be read
automatically is a finding, not a failure; record what stops it.

## Test

Use plain requests with the repo's own user agent. Never pretend to be a browser to get past a
block; that is rule 7 in AGENTS.md.

```
curl -s -o /dev/null -w "%{http_code} %{content_type} %{size_download}\n" -A "public-record/0.1" URL
curl -s -D - -o /dev/null -A "public-record/0.1" URL      # headers: rate limits, cookies, redirects
curl -s -A "public-record/0.1" URL | head -c 2000          # what came back
```

Record for each source:
- HTTP status, and what the body really is. Some sites answer 200 with an error page (the House
  Clerk for a roll call that doesn't exist yet; GovInfo for bill XML it doesn't have).
- Format: JSON, XML, CSV, ZIP, PDF, HTML. Whether the PDFs have a text layer.
- Key: none, DEMO_KEY, free key, paid.
- Gate: CAPTCHA, JavaScript challenge (Cloudflare "Just a moment", Akamai `bm-verify`, DataDome),
  age or terms click-through, login, CSRF form.
- Rate limit: headers like `X-Ratelimit-Limit`, or the request count at which it started refusing.
  senate.gov refused after about 413 requests at about one per second.
- Freshness: `Last-Modified`, publish dates in the data.

## Record

Add or update a row in `sources.csv` (`method` is one of api, bulk, html-scrape, human-click,
blocked; `probed_by` is `session` if you made the request yourself, `subagent` if another agent
reported it) and the matching section of `SOURCES.md`. Run `python tools/check.py`.

## Do not

- Solve or route around a CAPTCHA, bot challenge, age gate or terms agreement.
- Create accounts or API keys. List what is needed; Cole decides.
- Hammer a site: space requests (the fetchers use 0.25 to 2 seconds) and stop on 403 or 429.
