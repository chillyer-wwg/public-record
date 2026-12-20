"""Download every text version of a bill from GovInfo and run tools/bill_scan.py on it.

Two ways to name a bill:
  python fetch/bill_text.py 119 hr 185
      Reads GovInfo's BILLSTATUS XML (113th Congress, 2013, onward) for the list of text versions.
  python fetch/bill_text.py --package BILLS-109hr6eh --package BILLS-109hr6enr
      For older bills, or to pick versions by hand. Give packages oldest first.

Writes data/bills/<congress>-<type><number>/:
  versions.csv           each version: code, name, date, XML URL
  <latest>/              full bill_scan output for the latest version (text parts, flags, contents)
  <latest>/changes-vs-<code>.md   what changed against each earlier version
  <code>/sections.csv    unit list for each earlier version
Raw XML is cached in .cache/bills/ (not committed).
"""

import argparse
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "tools"))
from common import DATA, ROOT, get, now_utc, write_csv
import bill_scan

STATUS_URL = "https://www.govinfo.gov/bulkdata/BILLSTATUS/{c}/{t}/BILLSTATUS-{c}{t}{n}.xml"
XML_URL = "https://www.govinfo.gov/content/pkg/{p}/xml/{p}.xml"
PACKAGE = re.compile(r"BILLS-(\d+)([a-z]+?)(\d+)([a-z]+)$")
CACHE = ROOT / ".cache" / "bills"
VERSION_FIELDS = ["code", "name", "date", "package", "xml_url", "source_url", "fetched_at"]


def versions_from_status(c, t, n):
    url = STATUS_URL.format(c=c, t=t, n=n)
    bill = ET.fromstring(get(url, accept="application/xml")).find("bill")
    out = []
    for item in bill.findall("textVersions/item"):
        for f in item.findall("formats/item"):
            u = (f.findtext("url") or "").strip()
            m = re.search(r"/(BILLS-[^/]+)/xml/", u)
            if m:
                out.append({"code": PACKAGE.match(m.group(1)).group(4), "name": item.findtext("type") or "",
                            "date": (item.findtext("date") or "")[:10], "package": m.group(1),
                            "xml_url": u, "source_url": url})
    # Undated versions (usually the enrolled bill) sort last.
    out.sort(key=lambda v: (v["date"] or "9999", v["code"] == "enr"))
    return bill.findtext("title") or "", out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("bill", nargs="*", help="congress type number, e.g. 119 hr 185")
    ap.add_argument("--package", action="append", default=[], help="GovInfo package ID, oldest first")
    args = ap.parse_args()
    fetched_at = now_utc()

    if args.package:
        m = PACKAGE.match(args.package[0])
        c, t, n = m.group(1), m.group(2), m.group(3)
        title = ""
        versions = [{"code": PACKAGE.match(p).group(4), "name": "", "date": "", "package": p,
                     "xml_url": XML_URL.format(p=p), "source_url": XML_URL.format(p=p)} for p in args.package]
    elif len(args.bill) == 3:
        c, t, n = args.bill
        title, versions = versions_from_status(c, t.lower(), n)
    else:
        ap.error("give 'congress type number' or --package")
    if not versions:
        sys.exit(f"no XML text versions found for {c} {t} {n}")

    bill_dir = DATA / "bills" / f"{c}-{t}{n}"
    CACHE.mkdir(parents=True, exist_ok=True)
    for v in versions:
        path = CACHE / f"{v['package']}.xml"
        if not path.exists():
            path.write_bytes(get(v["xml_url"]))
        v["path"] = path
        v["fetched_at"] = fetched_at
    write_csv(bill_dir / "versions.csv", VERSION_FIELDS, versions, key=("code",))

    latest = versions[-1]
    label = lambda v: f"{t.upper()} {n} {v['code']}" + (f" ({v['name']})" if v["name"] else "")
    res = bill_scan.scan(latest["path"])
    parts = bill_scan.write_outputs(res, bill_dir / latest["code"], latest["xml_url"],
                                    latest["date"] or fetched_at[:10], label(latest))
    print(f"{label(latest)}: {len(res['rows'])} units, {sum(r['words'] for r in res['rows']):,} words, "
          f"{len(res['hits'])} hits, {parts} text parts{' - ' + title if title else ''}")
    for v in versions[:-1]:
        old = bill_scan.scan(v["path"])
        bill_scan.write_outputs(old, bill_dir / v["code"], v["xml_url"], v["date"] or fetched_at[:10],
                                label(v), text=False)
        a, r, ch = bill_scan.compare(res, old, bill_dir / latest["code"], latest["xml_url"],
                                     latest["date"] or fetched_at[:10], label(latest), label(v), v["code"])
        print(f"  vs {label(v)}: {a} added, {r} removed, {ch} changed")


if __name__ == "__main__":
    main()
