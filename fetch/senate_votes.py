"""Every recorded Senate vote for a year, from senate.gov's roll-call XML.

Writes data/votes/senate/<year>/index.csv (one row per vote) and vote<NNNNN>.csv (one row per
senator). Senate files identify senators by LIS ID; bioguide IDs come from data/members/senate.csv,
and for senators who have left, from a last-name and state match against the same file.
Votes already on disk are skipped unless --refetch is given.

senate.gov rate-limits (HTTP 403 after a few hundred quick requests), so requests are spaced
DELAY seconds apart, raw XML is cached in .cache/senate/, and a refused run saves its progress
and exits 3; the next run resumes.

Usage: python fetch/senate_votes.py [--year 2026] [--refetch] [--max N] [--only N ...]
Run fetch/members.py first.
"""

import argparse
import sys
import urllib.error
import xml.etree.ElementTree as ET
from datetime import date, datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import DATA, ROOT, bill_url, congress_for_year, get, now_utc, read_csv, session_for_year, write_csv

DELAY = 2.0
CACHE = ROOT / ".cache" / "senate"
BASE = "https://www.senate.gov/legislative/LIS"
MENU_URL = BASE + "/roll_call_lists/vote_menu_{c}_{s}.xml"
XML_URL = BASE + "/roll_call_votes/vote{c}{s}/vote_{c}_{s}_{n:05d}.xml"
PAGE_URL = BASE + "/roll_call_votes/vote{c}{s}/vote_{c}_{s}_{n:05d}.htm"

INDEX_FIELDS = ["vote", "date", "time", "congress", "session", "document", "title", "question",
                "majority_required", "result", "yeas", "nays", "present", "absent", "senate_url",
                "bill_url", "source_url", "fetched_at"]
VOTE_FIELDS = ["lis_member_id", "bioguide_id", "name", "party", "state", "position",
               "source_url", "fetched_at"]


def text(el, path):
    return " ".join((el.findtext(path) or "").split())


def parse_vote(body):
    root = ET.fromstring(body)
    when = datetime.strptime(text(root, "vote_date"), "%B %d, %Y, %I:%M %p")
    doc = " ".join(x for x in (text(root, "document/document_type"), text(root, "document/document_number")) if x)
    info = {
        "date": when.date().isoformat(),
        "time": when.strftime("%H:%M"),
        "congress": text(root, "congress"),
        "session": text(root, "session"),
        "document": doc,
        "title": text(root, "vote_title") or text(root, "document/document_title"),
        "question": text(root, "vote_question_text"),
        "majority_required": text(root, "majority_requirement"),
        "result": text(root, "vote_result_text"),
        "yeas": text(root, "count/yeas"),
        "nays": text(root, "count/nays"),
        "present": text(root, "count/present"),
        "absent": text(root, "count/absent"),
    }
    votes = [{
        "lis_member_id": text(m, "lis_member_id"),
        "last_name": text(m, "last_name"),
        "name": f"{text(m, 'first_name')} {text(m, 'last_name')}",
        "party": text(m, "party"),
        "state": text(m, "state"),
        "position": text(m, "vote_cast"),
    } for m in root.find("members").findall("member")]
    return info, votes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--year", type=int, default=date.today().year)
    ap.add_argument("--refetch", action="store_true", help="re-download votes already on disk")
    ap.add_argument("--max", type=int, default=0, help="stop after this many new votes (0 = no limit)")
    ap.add_argument("--only", type=int, nargs="+", default=[], help="fetch just these vote numbers")
    args = ap.parse_args()
    c, s = congress_for_year(args.year), session_for_year(args.year)

    out = DATA / "votes" / "senate" / str(args.year)
    index_path = out / "index.csv"
    index = {int(r["vote"]): r for r in read_csv(index_path)}
    senators = read_csv(DATA / "members" / "senate.csv")
    by_lis = {r["lis_id"]: r for r in senators if r["lis_id"]}

    def bioguide(v):
        if v["lis_member_id"] in by_lis:
            return by_lis[v["lis_member_id"]]["bioguide_id"]
        last = v["last_name"].upper()
        hits = [r for r in senators if r["state"] == v["state"] and r["name"].upper().startswith(last + ",")]
        return hits[0]["bioguide_id"] if len(hits) == 1 else ""

    menu = ET.fromstring(get(MENU_URL.format(c=c, s=s), delay=DELAY))
    numbers = sorted(int(v.findtext("vote_number")) for v in menu.find("votes").findall("vote"))
    if args.only:
        numbers = [n for n in numbers if n in set(args.only)]
    fetched, refused = 0, False
    try:
        for n in numbers:
            if n in index and not args.refetch:
                continue
            url = XML_URL.format(c=c, s=s, n=n)
            cached = CACHE / f"vote_{c}_{s}_{n:05d}.xml"
            if cached.exists() and not args.refetch:
                body = cached.read_bytes()
            else:
                try:
                    body = get(url, delay=DELAY)
                except urllib.error.HTTPError as e:
                    if e.code != 403:
                        raise
                    refused = True
                    break
                cached.parent.mkdir(parents=True, exist_ok=True)
                cached.write_bytes(body)
            fetched_at = now_utc()
            info, votes = parse_vote(body)
            rows = [{**v, "bioguide_id": bioguide(v), "source_url": url, "fetched_at": fetched_at} for v in votes]
            rows.sort(key=lambda r: (r["state"], r["name"]))
            write_csv(out / f"vote{n:05d}.csv", VOTE_FIELDS, rows, key=("lis_member_id",))
            index[n] = {"vote": n, **info,
                        "senate_url": PAGE_URL.format(c=c, s=s, n=n),
                        "bill_url": bill_url(c, info["document"]),
                        "source_url": url, "fetched_at": fetched_at}
            fetched += 1
            if fetched % 25 == 0:
                print(f"senate {args.year}: vote {n}", flush=True)
            if args.max and fetched >= args.max:
                break
    finally:
        rows = [index[k] for k in sorted(index)]
        if rows:
            write_csv(index_path, INDEX_FIELDS, rows, key=("vote",))
    print(f"senate {args.year}: {fetched} new votes, {len(rows)} in index")
    if refused:
        # senate.gov rate-limits: it answered 403 after about 400 quick requests, then 200 again
        # a minute later. Progress is saved; a later run resumes where this one stopped.
        print(f"senate {args.year}: senate.gov refused a request (HTTP 403); rerun later to resume")
        sys.exit(3)


if __name__ == "__main__":
    main()
