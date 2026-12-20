"""Executive orders published in the Federal Register in a year, from the Federal Register API.

Writes data/executive_orders/<year>.csv: number, title, signing and publication dates, citation,
and links to the Federal Register page and the GovInfo PDF. No key needed.

Usage: python fetch/executive_orders.py [--year 2026]
"""

import argparse
import json
import sys
import urllib.parse
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from common import DATA, get, now_utc, write_csv

API = "https://www.federalregister.gov/api/v1/documents.json"
FIELDS = ["executive_order_number", "title", "signing_date", "publication_date", "citation",
          "document_number", "html_url", "pdf_url"]
CSV_FIELDS = ["eo_number", "title", "signing_date", "publication_date", "citation", "document_number",
              "html_url", "pdf_url", "source_url", "fetched_at"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--year", type=int, default=date.today().year)
    args = ap.parse_args()

    query = [("per_page", "100"), ("order", "newest"),
             ("conditions[presidential_document_type]", "executive_order"),
             ("conditions[publication_date][year]", str(args.year))] + [("fields[]", f) for f in FIELDS]
    first = url = f"{API}?{urllib.parse.urlencode(query)}"
    fetched_at, rows = now_utc(), []
    while url:
        page = json.loads(get(url))
        for d in page.get("results", []):
            rows.append({**d, "eo_number": d.get("executive_order_number") or "", "source_url": first,
                         "fetched_at": fetched_at})
        url = page.get("next_page_url")
    rows.sort(key=lambda r: (r["publication_date"], r["eo_number"]))
    changed = write_csv(DATA / "executive_orders" / f"{args.year}.csv", CSV_FIELDS, rows, key=("document_number",))
    print(f"executive orders {args.year}: {len(rows)} ({'changed' if changed else 'unchanged'})")


if __name__ == "__main__":
    main()
