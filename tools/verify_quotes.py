"""Check that every quote a reader returned is really in the bill.

Input is a JSON-lines file of items, each with at least "unit" and "quote" (the format the readers
in playbooks/read-a-bill.md return), and the bill's XML. Each item gets a "quote_check":

  exact             the quote appears in the named unit, spacing aside
  normalized        it appears once quote marks, dashes and case are folded
  other_unit:uNNNN  it appears, but in a different unit than the reader named
  missing           it is not in the bill; the item must be fixed or dropped

Each item also gets a "numbers_check": figures in its "numbers" field that do not appear in the
unit are listed, since they may have come from memory rather than the text.

Usage: python tools/verify_quotes.py ITEMS.jsonl BILL.xml [--out CHECKED.jsonl]
"""

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bill_scan


def squash(s):
    return re.sub(r"\s+", " ", s).strip()


def check(item, rows):
    quote = item.get("quote", "")
    frags_exact = [squash(f) for f in re.split(r"…|\.\.\.", quote) if len(squash(f)) >= 15]
    frags_norm = [bill_scan.normalize(f) for f in re.split(r"…|\.\.\.", quote) if len(bill_scan.normalize(f)) >= 15]
    if not frags_norm:
        return "missing"
    named = next((r for r in rows if r["unit"] == item.get("unit")), None)
    if named and all(f in squash(named["text"]) for f in frags_exact):
        return "exact"
    if named and all(f in bill_scan.normalize(named["text"]) for f in frags_norm):
        return "normalized"
    other = next((r for r in rows if all(f in bill_scan.normalize(r["text"]) for f in frags_norm)), None)
    return f"other_unit:{other['unit']}" if other else "missing"


NUMBER = re.compile(r"\$?\d[\d,]*(?:\.\d+)?")
SLASH_DATE = re.compile(r"\b\d{1,2}/\d{1,2}/(\d{4})\b")


def check_numbers(item, rows):
    """Figures in the reader's "numbers" field that do not appear anywhere in the named unit.

    Catches amounts a reader remembered instead of read. Small integers (under 10) are skipped:
    they appear in nearly every unit as paragraph numbers. Dates written 12/31/2032 are checked
    by their year only, since bills spell out the month.
    """
    named = next((r for r in rows if r["unit"] == item.get("unit")), None)
    if not named:
        return []
    text = named["text"].replace(",", "")
    numbers = SLASH_DATE.sub(lambda m: m.group(1), item.get("numbers", "") or "")
    missing = []
    for tok in NUMBER.findall(numbers):
        bare = tok.lstrip("$").replace(",", "").rstrip(".")
        if not bare or (bare.isdigit() and int(bare) < 10):
            continue
        if bare not in text:
            missing.append(tok.rstrip(",."))
    return missing


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("items")
    ap.add_argument("xml")
    ap.add_argument("--out")
    args = ap.parse_args()
    rows = bill_scan.scan(args.xml)["rows"]
    items = [json.loads(line) for line in Path(args.items).read_text(encoding="utf-8").splitlines() if line.strip()]
    counts = {}
    for it in items:
        it["quote_check"] = check(it, rows)
        key = it["quote_check"].split(":")[0]
        counts[key] = counts.get(key, 0) + 1
        missing = check_numbers(it, rows)
        it["numbers_check"] = "ok" if not missing else "not in unit: " + ", ".join(missing)
        if missing:
            counts["numbers_unverified"] = counts.get("numbers_unverified", 0) + 1
            print(f"numbers: {it.get('unit')} {it.get('section', '')}: {it['numbers_check']}")
    if args.out:
        Path(args.out).write_text("".join(json.dumps(it, ensure_ascii=False) + "\n" for it in items),
                                  encoding="utf-8", newline="\n")
    for it in items:
        if it["quote_check"] not in ("exact", "normalized"):
            print(f"{it['quote_check']}: {it.get('unit')} {it.get('section', '')} {it.get('quote', '')[:120]}")
    print(f"{len(items)} items: " + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())))
    return 0 if counts.get("missing", 0) == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
