"""Shared helpers for the fetchers: polite HTTP, repo paths, and CSV writing that keeps diffs quiet.

Standard library only, so every fetcher runs on Windows, GitHub Actions and any cloud agent with
no install step.
"""

import csv
import io
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
USER_AGENT = "public-record/0.1 (+https://github.com/chillyer-wwg/public-record)"

_last_request = 0.0


def get(url, accept=None, delay=0.25, retries=3):
    """GET a URL and return the body as bytes. Waits `delay` seconds between requests."""
    global _last_request
    headers = {"User-Agent": USER_AGENT}
    if accept:
        headers["Accept"] = accept
    for attempt in range(retries):
        wait = _last_request + delay - time.monotonic()
        if wait > 0:
            time.sleep(wait)
        _last_request = time.monotonic()
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code < 500 or attempt == retries - 1:
                raise
        except urllib.error.URLError:
            if attempt == retries - 1:
                raise
        time.sleep(2 * (attempt + 1))


def now_utc():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def congress_for_year(year):
    return (year - 1789) // 2 + 1


def session_for_year(year):
    return 1 if year % 2 == 1 else 2


def ordinal(n):
    n = int(n)
    if 10 <= n % 100 <= 20:
        return f"{n}th"
    return f"{n}{ {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th') }"


# congress.gov URL path segment for each bill type, keyed by the compact type code.
BILL_TYPES = {
    "hr": "house-bill",
    "hres": "house-resolution",
    "hjres": "house-joint-resolution",
    "hconres": "house-concurrent-resolution",
    "s": "senate-bill",
    "sres": "senate-resolution",
    "sjres": "senate-joint-resolution",
    "sconres": "senate-concurrent-resolution",
}


def bill_code(raw):
    """'H R 185', 'H.R. 185', 'S.J.Res. 4' -> ('hr', '185'). Returns (None, None) for non-bills."""
    if not raw:
        return None, None
    parts = raw.replace(".", " ").split()
    if len(parts) < 2 or not parts[-1].isdigit():
        return None, None
    code = "".join(parts[:-1]).lower()
    return (code, parts[-1]) if code in BILL_TYPES else (None, None)


def bill_url(congress, raw):
    code, number = bill_code(raw)
    if not code:
        return ""
    return f"https://www.congress.gov/bill/{ordinal(congress)}-congress/{BILL_TYPES[code]}/{number}"


def write_csv(path, fieldnames, rows, key):
    """Write rows to a CSV, keeping each row's old fetched_at when nothing else in it changed.

    A nightly run that learns nothing new then leaves the file byte-identical, so git history
    only shows real changes. Returns True if the file changed.
    """
    path = Path(path)
    rows = [{c: "" if r.get(c) is None else str(r.get(c)) for c in fieldnames} for r in rows]
    old = {}
    if path.exists():
        with path.open(newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                old[tuple(r.get(k, "") for k in key)] = r
    for r in rows:
        prev = old.get(tuple(r[k] for k in key))
        if prev and all(r[c] == prev.get(c, "") for c in fieldnames if c != "fetched_at"):
            r["fetched_at"] = prev.get("fetched_at", r["fetched_at"])
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=fieldnames, lineterminator="\n", extrasaction="ignore")
    w.writeheader()
    for r in rows:
        w.writerow(r)
    text = buf.getvalue()
    if path.exists() and path.read_text(encoding="utf-8") == text:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="")
    return True


def read_csv(path):
    path = Path(path)
    if not path.exists():
        return []
    with path.open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))
