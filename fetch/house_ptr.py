"""House members' stock-trade reports (STOCK Act periodic transaction reports) filed in a year.

Reads the House Clerk's yearly disclosure index (a zip holding an XML list of every filing) and
keeps filing type P, the periodic transaction report. Writes data/disclosures/house_ptr_<year>.csv:
who filed, when, their seat, and the link to the PDF.

The trades themselves (asset, date, amount range) are only inside each PDF, and some PDFs are
scanned paper filings with no text layer. This fetcher does not read the PDFs.

Usage: python fetch/house_ptr.py [--year 2026]
"""

import argparse
import io
import sys
import unicodedata
import xml.etree.ElementTree as ET
import zipfile
from datetime import date, datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import DATA, get, now_utc, read_csv, write_csv

ZIP_URL = "https://disclosures-clerk.house.gov/public_disc/financial-pdfs/{year}FD.zip"
PDF_URL = "https://disclosures-clerk.house.gov/public_disc/ptr-pdfs/{year}/{doc}.pdf"
FIELDS = ["filing_date", "name", "seat", "bioguide_id", "doc_id", "pdf_url", "source_url", "fetched_at"]


def fold(s):
    """Lowercase without accents, so 'Sánchez' matches 'Sanchez'."""
    return "".join(c for c in unicodedata.normalize("NFKD", s or "") if not unicodedata.combining(c)).lower()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--year", type=int, default=date.today().year)
    args = ap.parse_args()

    url = ZIP_URL.format(year=args.year)
    z = zipfile.ZipFile(io.BytesIO(get(url)))
    root = ET.fromstring(z.read(f"{args.year}FD.xml").decode("utf-8-sig"))
    members = read_csv(DATA / "members" / "house.csv")
    fetched_at, rows = now_utc(), []
    for m in root.findall("Member"):
        if (m.findtext("FilingType") or "").strip() != "P":
            continue
        sd = (m.findtext("StateDst") or "").strip()
        seat = f"{sd[:2]}-{'AL' if sd[2:] in ('00', '') else int(sd[2:])}" if len(sd) >= 3 and sd[2:].isdigit() else sd
        last = fold((m.findtext("Last") or "").split()[-1:] and (m.findtext("Last") or "").split()[-1])
        match = [r["bioguide_id"] for r in members
                 if r["seat"] == seat and r["bioguide_id"] and last and last in fold(r["name"])]
        doc = (m.findtext("DocID") or "").strip()
        rows.append({
            "filing_date": datetime.strptime(m.findtext("FilingDate").strip(), "%m/%d/%Y").date().isoformat(),
            "name": " ".join(x for x in (m.findtext(t) for t in ("Prefix", "First", "Last", "Suffix")) if x and x.strip()),
            "seat": seat,
            "bioguide_id": match[0] if len(match) == 1 else "",
            "doc_id": doc,
            "pdf_url": PDF_URL.format(year=args.year, doc=doc),
            "source_url": url,
            "fetched_at": fetched_at,
        })
    rows.sort(key=lambda r: (r["filing_date"], r["doc_id"]))
    changed = write_csv(DATA / "disclosures" / f"house_ptr_{args.year}.csv", FIELDS, rows, key=("doc_id",))
    print(f"house stock-trade reports {args.year}: {len(rows)} ({'changed' if changed else 'unchanged'}), "
          f"{sum(1 for r in rows if not r['bioguide_id'])} without a bioguide match")


if __name__ == "__main__":
    main()
