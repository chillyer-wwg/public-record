"""Score tools/bill_scan.py against provisions with known answers.

For each case in evals/<set>/cases.csv: get the enrolled bill XML from GovInfo (cached in
.cache/bills/), scan it, find the unit whose text contains the case's quote, and record whether
the scan flagged that unit and whether it made the read-first list. If the case names an earlier
version (compare_package), also record whether a version diff surfaces the unit as added or changed.

The quote search doubles as a check on the research that produced the case: a quote that is not
in the bill text is reported as not found, and that case scores nothing.

Usage: python tools/eval_scan.py [evals/buried_provisions]
Writes <set>/results.csv and prints a summary.
"""

import csv
import io
import re
import sys
import urllib.error
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "fetch"))
sys.path.insert(0, str(ROOT / "tools"))
from common import get
import bill_scan

XML_URL = "https://www.govinfo.gov/content/pkg/{p}/xml/{p}.xml"
CACHE = ROOT / ".cache" / "bills"
FIELDS = ["id", "quote_found", "unit", "enum", "header", "section_matches", "flags", "special", "read_first",
          "units", "flagged_units", "special_units", "read_first_units", "surfaced_by_diff", "source_url", "run_date"]


norm = bill_scan.normalize


def fragments(quote):
    return [f for f in (norm(p) for p in re.split(r"…|\.\.\.", quote)) if len(f) >= 15]


def load(package):
    path = CACHE / f"{package}.xml"
    if not path.exists():
        body = get(XML_URL.format(p=package))
        if b"<html" in body[:1000].lower():
            raise LookupError("GovInfo returned a web page, not XML")
        CACHE.mkdir(parents=True, exist_ok=True)
        path.write_bytes(body)
    return bill_scan.scan(path)


def section_id(enum):
    return re.sub(r"(?i)^sec(tion)?\.?\s*", "", enum).rstrip(".").strip().lower()


def main():
    case_dir = ROOT / (sys.argv[1] if len(sys.argv) > 1 else "evals/buried_provisions")
    with (case_dir / "cases.csv").open(newline="", encoding="utf-8") as f:
        cases = list(csv.DictReader(f))
    results = []
    for c in cases:
        r = {"id": c["id"], "source_url": XML_URL.format(p=c["package"]), "run_date": date.today().isoformat()}
        try:
            scan = load(c["package"])
        except (urllib.error.HTTPError, LookupError) as e:
            results.append({**r, "quote_found": f"no XML ({e})"})
            print(f"{c['id']}: no XML ({e})", flush=True)
            continue
        rows = scan["rows"]
        cats = {}
        for h in scan["hits"]:
            cats.setdefault(h["unit"], set()).add(h["category"])
        read_first = {u for u, cs in cats.items() if cs & bill_scan.SPECIAL and cs & bill_scan.TOPICS}
        special = {u for u, cs in cats.items() if cs & bill_scan.SPECIAL}
        frags = fragments(c["quote"])
        hit = next((u for u in rows if frags and all(f in norm(u["text"]) for f in frags)), None)
        r.update({"units": len(rows), "flagged_units": len(cats), "special_units": len(special),
                  "read_first_units": len(read_first)})
        if not hit:
            results.append({**r, "quote_found": "no"})
            print(f"{c['id']}: quote not found in the bill text", flush=True)
            continue
        r.update({
            "quote_found": "yes",
            "unit": hit["unit"],
            "enum": hit["enum"],
            "header": hit["header"],
            "section_matches": "yes" if section_id(hit["enum"]) == c["section"].lower() else "no",
            "flags": hit["flags"],
            "special": "yes" if hit["unit"] in special else "no",
            "read_first": "yes" if hit["unit"] in read_first else "no",
        })
        if c.get("compare_package"):
            try:
                old = load(c["compare_package"])
                pair = bill_scan.match_units(rows, old["rows"]).get(hit["unit"])
                r["surfaced_by_diff"] = "added" if pair is None else ("changed" if pair["hash"] != hit["hash"] else "no")
            except (urllib.error.HTTPError, LookupError) as e:
                r["surfaced_by_diff"] = f"no XML ({e})"
        results.append(r)
        print(f"{c['id']}: unit {hit['unit']} {hit['enum']} flags=[{hit['flags']}] read_first={r['read_first']}"
              f"{' diff=' + r['surfaced_by_diff'] if r.get('surfaced_by_diff') else ''}", flush=True)

    buf = io.StringIO()
    w = csv.DictWriter(buf, FIELDS, lineterminator="\n", extrasaction="ignore")
    w.writeheader()
    w.writerows(results)
    (case_dir / "results.csv").write_text(buf.getvalue(), encoding="utf-8", newline="")

    found = [r for r in results if r.get("quote_found") == "yes"]
    diffed = [r for r in found if r.get("surfaced_by_diff") in ("added", "changed", "no")]
    surfaced = [r for r in diffed if r["surfaced_by_diff"] in ("added", "changed")]
    print(f"\n{len(found)}/{len(results)} quotes found in the bill text. For those, the tier the provision "
          f"landed in, and the average share of a bill's units in that tier:")
    for label, col, n_col in (("read first (special treatment + watched topic)", "read_first", "read_first_units"),
                              ("any special-treatment flag", "special", "special_units"),
                              ("any flag at all", "flags", "flagged_units")):
        caught = [r for r in found if r.get(col) not in ("", "no", None)]
        share = sum(r[n_col] / r["units"] for r in found) / len(found) if found else 0
        print(f"  {label}: {len(caught)}/{len(found)} caught; {share:.1%} of units to read")
    print(f"Version diff: {len(surfaced)}/{len(diffed)} surfaced as added or changed.")


if __name__ == "__main__":
    main()
