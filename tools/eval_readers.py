"""Score a reader model's output on a bill against the known provisions in an eval set.

Readers follow playbooks/read-a-bill.md and return JSON lines. This script checks their quotes
(as tools/verify_quotes.py does), finds which units hold the known provisions for that bill
(as tools/eval_scan.py does), and records whether the readers reported each of them. One row per
run is appended to <set>/reader_trials.csv, so models can be compared over time.

Usage: python tools/eval_readers.py <set> <package> --model NAME ITEMS.jsonl [ITEMS.jsonl ...]
Example: python tools/eval_readers.py evals/buried_provisions BILLS-118hr3746enr --model haiku r1.jsonl
"""

import argparse
import csv
import json
import sys
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import bill_scan
import eval_scan
import verify_quotes

FIELDS = ["run_date", "model", "package", "known", "known_reported", "missed", "items", "exact", "normalized",
          "other_unit", "missing", "special_flagged", "notes"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("set")
    ap.add_argument("package")
    ap.add_argument("items", nargs="+")
    ap.add_argument("--model", required=True)
    ap.add_argument("--notes", default="")
    ap.add_argument("--sections", help="the bill's sections.csv; with --parts, only known provisions in "
                                       "the parts the readers read are scored")
    ap.add_argument("--parts", help="parts the readers read, e.g. 9 or 13-15")
    args = ap.parse_args()

    case_dir = ROOT / args.set
    with (case_dir / "cases.csv").open(newline="", encoding="utf-8") as f:
        cases = [c for c in csv.DictReader(f) if c["package"] == args.package]
    rows = eval_scan.load(args.package)["rows"]
    covered = None
    if args.sections and args.parts:
        lo, _, hi = args.parts.partition("-")
        wanted = {f"part-{n:03d}.md" for n in range(int(lo), int(hi or lo) + 1)}
        with open(args.sections, newline="", encoding="utf-8") as f:
            covered = {r["unit"] for r in csv.DictReader(f) if r["part"] in wanted}
    known = {}
    for c in cases:
        frags = eval_scan.fragments(c["quote"])
        hit = next((u for u in rows if frags and all(f in bill_scan.normalize(u["text"]) for f in frags)), None)
        if hit and (covered is None or hit["unit"] in covered):
            known[c["id"]] = hit["unit"]

    items = []
    for path in args.items:
        items += [json.loads(l) for l in Path(path).read_text(encoding="utf-8").splitlines() if l.strip()]
    counts = {"exact": 0, "normalized": 0, "other_unit": 0, "missing": 0}
    for it in items:
        it["quote_check"] = verify_quotes.check(it, rows)
        counts[it["quote_check"].split(":")[0]] += 1
    reported = {it.get("unit") for it in items}
    special = {it.get("unit") for it in items if it.get("special_treatment") in (True, "true")}
    found = [cid for cid, u in known.items() if u in reported]
    missed = [cid for cid in known if cid not in found]

    row = {"run_date": date.today().isoformat(), "model": args.model, "package": args.package,
           "known": len(known), "known_reported": len(found), "missed": " ".join(missed), "items": len(items),
           **counts, "special_flagged": sum(1 for cid in found if known[cid] in special), "notes": args.notes}
    out = case_dir / "reader_trials.csv"
    new = not out.exists()
    with out.open("a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, FIELDS, lineterminator="\n")
        if new:
            w.writeheader()
        w.writerow(row)
    for cid in known:
        print(f"{cid} ({known[cid]}): {'reported' if cid in found else 'MISSED'}"
              f"{', marked special treatment' if known[cid] in special else ''}")
    print(f"{args.model} on {args.package}: {len(items)} items; quotes {counts}; "
          f"{len(found)}/{len(known)} known provisions reported")


if __name__ == "__main__":
    main()
