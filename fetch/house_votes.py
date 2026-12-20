"""Every recorded House vote for a year, from the House Clerk's roll-call XML.

Writes data/votes/house/<year>/index.csv (one row per roll call) and roll<NNN>.csv (one row per
member, with district from data/members/house.csv). Rolls already on disk are skipped unless
--refetch is given. The Clerk returns HTTP 200 with a short error body for a roll that does not
exist yet, so the end of the year's rolls is found by that body, not by the status code.

Usage: python fetch/house_votes.py [--year 2026] [--refetch] [--max N]
Run fetch/members.py first so districts resolve.
"""

import argparse
import sys
import urllib.error
import xml.etree.ElementTree as ET
from datetime import date, datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import DATA, bill_url, get, now_utc, read_csv, write_csv

XML_URL = "https://clerk.house.gov/evs/{year}/roll{roll:03d}.xml"
PAGE_URL = "https://clerk.house.gov/Votes/{year}{roll}"

INDEX_FIELDS = ["roll", "date", "time", "congress", "session", "bill", "bill_title", "question",
                "vote_type", "result", "yeas", "nays", "present", "not_voting", "clerk_url",
                "bill_url", "source_url", "fetched_at"]
ROLL_FIELDS = ["bioguide_id", "name", "party", "state", "district", "seat", "position",
               "source_url", "fetched_at"]


def parse_roll(body):
    root = ET.fromstring(body)
    meta = root.find("vote-metadata")
    totals = meta.find("vote-totals/totals-by-vote")
    t = lambda tag: (totals.findtext(tag) or "").strip() if totals is not None else ""
    when = datetime.strptime(meta.findtext("action-date").strip(), "%d-%b-%Y").date().isoformat()
    time_el = meta.find("action-time")
    info = {
        "date": when,
        "time": time_el.get("time-etz", "") if time_el is not None else "",
        "congress": meta.findtext("congress", "").strip(),
        "session": meta.findtext("session", "").strip(),
        "bill": " ".join((meta.findtext("legis-num") or "").split()),
        "bill_title": " ".join((meta.findtext("vote-desc") or "").split()),
        "question": " ".join((meta.findtext("vote-question") or "").split()),
        "vote_type": meta.findtext("vote-type", "").strip(),
        "result": meta.findtext("vote-result", "").strip(),
        "yeas": t("yea-total"),
        "nays": t("nay-total"),
        "present": t("present-total"),
        "not_voting": t("not-voting-total"),
    }
    votes = []
    for rv in root.find("vote-data").findall("recorded-vote"):
        leg = rv.find("legislator")
        votes.append({
            "bioguide_id": leg.get("name-id", ""),
            "name": leg.text or "",
            "party": leg.get("party", ""),
            "state": leg.get("state", ""),
            "position": (rv.findtext("vote") or "").strip(),
        })
    return info, votes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--year", type=int, default=date.today().year)
    ap.add_argument("--refetch", action="store_true", help="re-download rolls already on disk")
    ap.add_argument("--max", type=int, default=0, help="stop after this many new rolls (0 = no limit)")
    args = ap.parse_args()

    out = DATA / "votes" / "house" / str(args.year)
    index_path = out / "index.csv"
    index = {int(r["roll"]): r for r in read_csv(index_path)}
    members = {r["bioguide_id"]: r for r in read_csv(DATA / "members" / "house.csv") if r["bioguide_id"]}

    roll, fetched = 1, 0
    while True:
        if roll in index and not args.refetch:
            roll += 1
            continue
        url = XML_URL.format(year=args.year, roll=roll)
        try:
            body = get(url)
        except urllib.error.HTTPError as e:
            if e.code != 404:
                raise
            break
        if b"<rollcall-vote" not in body:
            break
        fetched_at = now_utc()
        info, votes = parse_roll(body)
        rows = []
        for v in votes:
            m = members.get(v["bioguide_id"], {})
            rows.append({**v,
                         "name": m.get("name") or v["name"],
                         "district": m.get("district", ""),
                         "seat": m.get("seat", ""),
                         "source_url": url,
                         "fetched_at": fetched_at})
        write_csv(out / f"roll{roll:03d}.csv", ROLL_FIELDS, rows, key=("bioguide_id",))
        index[roll] = {"roll": roll, **info,
                       "clerk_url": PAGE_URL.format(year=args.year, roll=roll),
                       "bill_url": bill_url(info["congress"], info["bill"]),
                       "source_url": url, "fetched_at": fetched_at}
        fetched += 1
        if fetched % 25 == 0:
            print(f"house {args.year}: roll {roll}", flush=True)
        if args.max and fetched >= args.max:
            break
        roll += 1

    rows = [index[k] for k in sorted(index)]
    if rows:
        write_csv(index_path, INDEX_FIELDS, rows, key=("roll",))
    print(f"house {args.year}: {fetched} new rolls, {len(rows)} in index")


if __name__ == "__main__":
    main()
