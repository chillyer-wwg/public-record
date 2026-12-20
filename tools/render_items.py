"""Render checked reader items as Markdown, grouped by area, for a bill finding.

Input: JSON-lines files that went through tools/verify_quotes.py (each item has "quote_check").
Items whose quote is missing from the bill are left out and listed at the end. The output is a
draft section for a finding; a person or a stronger model still reads each item against its unit
before it is published.

Usage: python tools/render_items.py BILL_DIR CHECKED.jsonl [...] --out FILE.md
BILL_DIR is the version folder, e.g. data/bills/119-hr1/enr (used for text-part links).
"""

import argparse
import csv
import json
from datetime import date
from pathlib import Path

AREAS = [("taxes", "Taxes"), ("health", "Health coverage"), ("food", "Food assistance"),
         ("student_loans", "Student loans and education"), ("energy", "Energy"),
         ("environment_land", "Environment and public land"), ("immigration", "Immigration"),
         ("debt", "Federal debt"), ("defense", "Defense"), ("farm", "Farm programs"),
         ("special_treatment", "Special treatment"), ("other", "Other")]
RANK = {"high": 0, "medium": 1, "low": 2}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("bill_dir")
    ap.add_argument("items", nargs="+")
    ap.add_argument("--out", required=True)
    ap.add_argument("--min-relevance", default="low", choices=list(RANK))
    ap.add_argument("--title", default="Reader items")
    ap.add_argument("--author", required=True, help="who read, e.g. 'claude-sonnet readers via Claude Code'")
    ap.add_argument("--source-url", required=True, help="the bill XML the quotes were checked against")
    ap.add_argument("--as-of", required=True, help="the bill version's date, YYYY-MM-DD")
    args = ap.parse_args()

    with (Path(args.bill_dir) / "sections.csv").open(newline="", encoding="utf-8") as f:
        part = {r["unit"]: r["part"] for r in csv.DictReader(f)}
    items = []
    for p in args.items:
        items += [json.loads(l) for l in Path(p).read_text(encoding="utf-8").splitlines() if l.strip()]
    good = [i for i in items if i.get("quote_check") in ("exact", "normalized")]
    bad = [i for i in items if i not in good]

    lines = ["---\n", f"date: {date.today().isoformat()}\n", f"as_of: {args.as_of}\n",
             f"author: {args.author}\n", "requested_by: Cole\n", "evidence: [CODE, SUSPECTED]\n",
             f"sources: [{args.source_url}]\n",
             "note: quotes checked by tools/verify_quotes.py; effect lines are the readers' and are SUSPECTED until checked\n",
             "---\n\n", f"# {args.title}\n\n",
             f"{len(good)} items with quotes found in the bill text"
             + (f", {len(bad)} dropped" if bad else "") + ". Each links to its text part.\n"]
    for key, title in AREAS:
        group = [i for i in good if i.get("area") == key
                 and RANK.get(i.get("household_relevance"), 2) <= RANK[args.min_relevance]]
        if not group:
            continue
        group.sort(key=lambda i: (RANK.get(i.get("household_relevance"), 2), i.get("unit", "")))
        lines.append(f"\n### {title}\n\n")
        for i in group:
            link = f"text/{part.get(i['unit'], '')}#{i['unit']}"
            tags = [i.get("household_relevance", "") + " relevance"]
            if i.get("special_treatment") in (True, "true"):
                tags.append("special treatment")
            if i.get("confidence") and i["confidence"] != "high":
                tags.append(f"reader confidence {i['confidence']}")
            lines.append(f"**Sec. {i.get('section', '')}, {i.get('heading', '')}** ([{i['unit']}]({link}); "
                         f"{', '.join(tags)})  \n{i.get('effect', '')}"
                         + (f" Figures: {i['numbers']}." if i.get("numbers") else "")
                         + (f" When: {i['when']}." if i.get("when") else "")
                         + f"  \n> {i.get('quote', '')}\n\n")
    if bad:
        lines.append("\n### Items dropped: quote not found in the named unit\n\n")
        lines += [f"- {i.get('unit')} Sec. {i.get('section', '')} {i.get('heading', '')}: {i.get('quote_check')}\n"
                  for i in bad]
    Path(args.out).write_text("".join(lines), encoding="utf-8", newline="\n")
    print(f"{len(good)} items rendered, {len(bad)} dropped -> {args.out}")


if __name__ == "__main__":
    main()
