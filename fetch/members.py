"""Who holds each House and Senate seat, plus members who left during the current Congress.

House:  House Clerk MemberData.xml (seat, district, party, bioguide ID, vacancy notes).
Senate: unitedstates/congress-legislators (bioguide and LIS IDs; Senate votes use LIS IDs).
Former members of this Congress come from Voteview's member list, so votes cast before someone
left can still be tied to a district.

Writes data/members/house.csv and data/members/senate.csv.
"""

import csv
import io
import json
import sys
import urllib.error
import xml.etree.ElementTree as ET
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import DATA, congress_for_year, get, now_utc, ordinal, write_csv

CLERK_URL = "https://clerk.house.gov/xml/lists/MemberData.xml"
LEGISLATORS_URL = "https://unitedstates.github.io/congress-legislators/legislators-current.json"
VOTEVIEW_URL = "https://voteview.com/static/data/out/members/{chamber}{congress}_members.csv"
VOTEVIEW_PARTY = {"100": "D", "200": "R", "328": "I"}
FULL_PARTY = {"Democrat": "D", "Republican": "R", "Independent": "I"}

HOUSE_FIELDS = ["status", "seat", "state", "district", "bioguide_id", "name", "party", "hometown",
                "phone", "office", "sworn_date", "note", "source_url", "fetched_at"]
SENATE_FIELDS = ["status", "state", "class", "state_rank", "bioguide_id", "lis_id", "name", "party",
                 "term_start", "term_end", "phone", "website", "note", "source_url", "fetched_at"]


def seat(state, district):
    return f"{state}-{'AL' if district in ('', '0', 'AL') else district}"


def voteview_members(chamber, congress):
    """Everyone Voteview lists for this chamber and Congress. Empty early in a new Congress."""
    url = VOTEVIEW_URL.format(chamber="H" if chamber == "House" else "S", congress=congress)
    try:
        body = get(url).decode("utf-8")
    except urllib.error.HTTPError as e:
        print(f"voteview {url}: HTTP {e.code}; former members skipped")
        return url, []
    return url, [r for r in csv.DictReader(io.StringIO(body)) if r["chamber"] == chamber]


def house(fetched_at, congress):
    root = ET.fromstring(get(CLERK_URL))
    published = root.get("publish-date", "")
    rows, at_large = [], set()
    for m in root.find("members").findall("member"):
        sd = m.findtext("statedistrict")
        st, dist = sd[:2], str(int(sd[2:]))
        if dist == "0":
            at_large.add(st)
        info = m.find("member-info")
        bioguide = (info.findtext("bioguideID") or "").strip()
        sworn = (info.find("sworn-date").get("date") or "") if info.find("sworn-date") is not None else ""
        rows.append({
            "status": "current" if bioguide else "vacant",
            "seat": seat(st, dist),
            "state": st,
            "district": "AL" if dist == "0" else dist,
            "bioguide_id": bioguide,
            "name": info.findtext("official-name") or "",
            "party": info.findtext("party") or "",
            "hometown": info.findtext("townname") or "",
            "phone": info.findtext("phone") or "",
            "office": " ".join(x for x in (info.findtext("office-room"), info.findtext("office-building")) if x),
            "sworn_date": f"{sworn[:4]}-{sworn[4:6]}-{sworn[6:]}" if len(sworn) == 8 else "",
            "note": (info.findtext("footnote") or "").strip(),
            "source_url": CLERK_URL,
            "fetched_at": fetched_at,
        })
    current = {r["bioguide_id"] for r in rows if r["bioguide_id"]}
    vv_url, vv = voteview_members("House", congress)
    for r in vv:
        if not r["bioguide_id"] or r["bioguide_id"] in current:
            continue
        st, dist = r["state_abbrev"], r["district_code"]
        if st in at_large or dist == "0":
            dist = "AL"
        rows.append({
            "status": "former",
            "seat": seat(st, dist),
            "state": st,
            "district": dist,
            "bioguide_id": r["bioguide_id"],
            "name": r["bioname"],
            "party": VOTEVIEW_PARTY.get(r["party_code"], r["party_code"]),
            "note": f"Served in the {ordinal(congress)} Congress; not in Clerk MemberData published {published}",
            "source_url": vv_url,
            "fetched_at": fetched_at,
        })
    rows.sort(key=lambda r: (r["state"], int(r["district"]) if r["district"].isdigit() else 0, r["status"]))
    return write_csv(DATA / "members" / "house.csv", HOUSE_FIELDS, rows, key=("seat", "bioguide_id"))


def senate(fetched_at, congress):
    people = json.loads(get(LEGISLATORS_URL))
    rows = []
    for p in people:
        term = p["terms"][-1]
        if term["type"] != "sen":
            continue
        rows.append({
            "status": "current",
            "state": term["state"],
            "class": term.get("class", ""),
            "state_rank": term.get("state_rank", ""),
            "bioguide_id": p["id"]["bioguide"],
            "lis_id": p["id"].get("lis", ""),
            "name": p["name"].get("official_full") or f"{p['name']['first']} {p['name']['last']}",
            "party": FULL_PARTY.get(term.get("party", ""), term.get("party", "")),
            "term_start": term.get("start", ""),
            "term_end": term.get("end", ""),
            "phone": term.get("phone", ""),
            "website": term.get("url", ""),
            "source_url": LEGISLATORS_URL,
            "fetched_at": fetched_at,
        })
    current = {r["bioguide_id"] for r in rows}
    vv_url, vv = voteview_members("Senate", congress)
    for r in vv:
        if not r["bioguide_id"] or r["bioguide_id"] in current:
            continue
        rows.append({
            "status": "former",
            "state": r["state_abbrev"],
            "bioguide_id": r["bioguide_id"],
            "name": r["bioname"],
            "party": VOTEVIEW_PARTY.get(r["party_code"], r["party_code"]),
            "note": f"Served in the {ordinal(congress)} Congress; not in congress-legislators current list",
            "source_url": vv_url,
            "fetched_at": fetched_at,
        })
    rows.sort(key=lambda r: (r["state"], r["status"], r.get("class", "")))
    return write_csv(DATA / "members" / "senate.csv", SENATE_FIELDS, rows, key=("state", "bioguide_id"))


def main():
    fetched_at = now_utc()
    congress = congress_for_year(date.today().year)
    print("house.csv", "changed" if house(fetched_at, congress) else "unchanged")
    print("senate.csv", "changed" if senate(fetched_at, congress) else "unchanged")


if __name__ == "__main__":
    main()
