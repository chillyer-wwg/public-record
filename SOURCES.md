---
date: 2026-12-19
as_of: 2026-12-19
author: claude-opus-5-5 via Claude Code
requested_by: Cole
evidence: [MEASURED, SUSPECTED]
sources: [sources.csv]
---

# Sources: what a script can read, and what it cannot

This file records, for each public source on Congress, whether a script can read it without a
person clicking, and what stops it when it cannot. `sources.csv` holds the same list in
machine-readable form, with the URL pattern, key, gate, format and freshness of each source.

Every entry was probed with real requests on 2026-12-19 (MEASURED). `probed_by` in the CSV says
who: `session` means the session that built this repo fetched it directly; `subagent` means a
probe agent reported it and the session did not repeat the request.

## The count

Of 31 sources probed: 11 are open bulk files, 11 are APIs (4 of them need a free api.data.gov key
before real use), 1 works only by scraping HTML, 4 need a human click, and 4 are blocked to
scripts.

## Used by the fetchers now

| Source | Fetcher | Notes |
|---|---|---|
| House Clerk roll-call XML | `fetch/house_votes.py` | A roll that doesn't exist yet returns HTTP 200 with an error body, not 404 |
| House Clerk MemberData.xml | `fetch/members.py` | Districts, vacancies, who resigned and when |
| senate.gov roll-call XML | `fetch/senate_votes.py` | **Rate-limited**: HTTP 403 after about 413 requests at about one per second, still refused after a short pause. The fetcher spaces requests 2 seconds apart and resumes on the next run |
| congress-legislators | `fetch/members.py` | Maps Senate LIS IDs to bioguide IDs. Lags on vacancies |
| Voteview member lists | `fetch/members.py` | Districts for members who left during the Congress |
| GovInfo BILLSTATUS and bill text | `fetch/bill_text.py` | Text versions, actions, recorded votes. Enrolled text can lag enactment by days |
| Federal Register API | `fetch/executive_orders.py` | |
| House disclosure index | `fetch/house_ptr.py` | Who filed stock-trade reports, when, and the PDF link |

## Open but not used yet

FEC bulk files, the lobbying API at lda.gov (the old lda.senate.gov address no longer resolves),
House lobbying XML, USAspending, House disbursement CSVs (member office spending, including staff
pay), CRS reports through their HTML route, the Census geocoder (address to district), DOJ's press
release API.

With a free api.data.gov key: Congress.gov API, GovInfo API, FEC API, Regulations.gov. Cole makes
the key; agents don't create accounts.

## Blocked, or human-only. These are findings

| Source | What stops a script |
|---|---|
| **DOJ Epstein Library** | The landing page sits behind an Akamai JavaScript challenge. Listing pages open, but every PDF redirects to an "Are you 18?" page that needs a click. No manifest or zip. Nothing was posted under the 2026 act as of the probe |
| **Senate financial disclosures (eFD)** | A legal terms agreement each session, plus CSRF tokens and Akamai bot cookies. No bulk download or API. Senators' stock trades are only reachable this way |
| **House stock-trade PDFs** | The trades (asset, date, amount) exist only inside PDFs. One of two opened was a scanned paper filing with no text; 68 of 524 2026 reports have paper-style IDs (SUSPECTED all scans) |
| **House Oversight Epstein files** | Google Drive and Dropbox folders |
| **OpenSecrets** | API shut down 2025-04-15; bulk data behind a Cloudflare challenge |
| **CBO cost estimates** | DataDome CAPTCHA (an RSS feed of all publications works) |
| **GovTrack API** | Cloudflare challenge |
| **ProPublica Congress API** | 401; SUSPECTED closed to new users |
| **State legislatures** | Open States and LegiScan need an account and key; Open States' only keyless option is a 10.9 GB monthly database dump |

The pattern: vote records and bill text are open and well structured. Money is open for campaigns
and lobbying. **The most sensitive records are the hardest to automate: senators' stock trades,
the trade details of House members, and the Epstein files.**

Agents do not get around any of these blockers (see AGENTS.md rule 7). Getting past one is a
choice for Cole: for example, he can accept the eFD terms himself in a browser, or click through
the DOJ age page.
