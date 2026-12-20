"""Split a bill's XML into units and flag language worth reading closely.

Input is GovInfo bill XML in the bill DTD (the `xml` format BILLSTATUS lists for every version).
A unit is a section, or a paragraph of an appropriations act. Output, in the directory --out:

  sections.csv   one row per unit: where it sits, its heading, word count, flag counts, text part
  hits.csv       every flag hit: unit, category, matched words, the text around it
  flags.md       units with hits, grouped by category; units that stack a loosening flag on a
                 watched topic come first
  contents.md    every unit heading in order, so an off-topic section can be spotted by eye
  text/part-NNN.md  the full text in parts of about PART_CHARS characters, so a model with a
                 small context window can read the bill one part at a time
  changes-vs-<label>.md  with --compare: units added, removed or changed against another version

Flags are text matches, not judgements. A flag says "read this"; it never says "this is bad".

Usage: python tools/bill_scan.py BILL.xml --out DIR [--name LABEL] [--source-url URL]
                                 [--compare OLDER.xml --compare-name LABEL]
"""

import argparse
import csv
import hashlib
import io
import re
import xml.etree.ElementTree as ET
from datetime import date
from pathlib import Path

PART_CHARS = 40_000

CONTAINERS = {"division", "title", "subtitle", "part", "subpart", "chapter", "subchapter"}
APPROPS = {"appropriations-major", "appropriations-intermediate", "appropriations-small"}
BLOCK = CONTAINERS | APPROPS | {"section", "subsection", "paragraph", "subparagraph", "clause",
                                "subclause", "item", "subitem", "quoted-block", "toc-entry",
                                "continuation-text", "after-quoted-block"}

# Each category is a list of patterns, case-insensitive except named_beneficiary.
# Keep them literal and explainable; a reader should be able to say why a line matched.
CATEGORIES = {
    "override": [
        # Also catches "Notwithstanding section 2(c) or any other provision of law".
        r"notwithstanding\b[^.;]{0,120}?\bany other (?:provision of )?law",
        r"shall not be subject to", r"shall not apply", r"without regard to", r"\bwaive[sd]?\b",
        r"\bwaiver\b", r"\bexempt(?:ed|s)? from\b", r"\bexemption from\b",
    ],
    "liability_shield": [
        r"no cause of action", r"shall not be liable", r"\bimmun(?:e|ity) from\b", r"safe harbor",
        r"releas(?:e|ed|es) from (?:all |any )?liability", r"hold harmless",
        r"shall not give rise to", r"\bno (?:civil |criminal )?liability\b", r"\bliability protection",
    ],
    "judicial_review": [
        r"not (?:be )?subject to judicial review", r"no court shall have jurisdiction",
        r"shall not be reviewable", r"exclusive jurisdiction",
        r"deemed to (?:satisfy|comply|be sufficient|have been)", r"deemed sufficient",
        r"\bratif(?:y|ies|ied)\b", r"\bapproves? all authorizations\b",
    ],
    "environment": [
        r"National Environmental Policy Act", r"\bNEPA\b", r"Federal Water Pollution Control Act",
        r"Clean Water Act", r"Clean Air Act", r"Comprehensive Environmental Response", r"\bCERCLA\b",
        r"Superfund", r"Endangered Species Act", r"Safe Drinking Water Act", r"Solid Waste Disposal Act",
        r"Resource Conservation and Recovery Act", r"Toxic Substances Control Act",
        r"environmental (?:review|impact statement|assessment)", r"categorical exclusion",
        r"\bPFAS\b", r"perfluoro", r"hydraulic fracturing", r"underground injection",
        r"hazardous (?:substance|waste)", r"\bpesticides?\b", r"\bemissions?\b", r"discharge of",
        r"\bwetlands?\b", r"oil and gas", r"lease sales?", r"\bcoal\b", r"\bmining\b", r"\bpipelines?\b",
        r"public lands?", r"national (?:forest|monument|wildlife refuge)",
    ],
    "surveillance": [
        r"Foreign Intelligence Surveillance", r"\bFISA\b", r"section 702", r"electronic surveillance",
        r"\bintercept(?:ion|ed|s)?\b", r"\bwiretap", r"geolocation", r"\bbiometric", r"facial recognition",
        r"data broker", r"\bmetadata\b", r"electronic communications? service provider",
        r"cybersecurity threat indicator", r"information sharing",
    ],
    "secrecy": [
        r"section 552 of title 5", r"Freedom of Information Act", r"exempt from disclosure",
        r"shall not be (?:made )?(?:public|disclosed)", r"classified annex", r"\bunder seal\b",
    ],
    "funding_rider": [
        r"None of the funds (?:made available|appropriated)", r"no funds (?:made available|appropriated)",
    ],
    "preemption": [
        r"\bpreempt", r"supersedes? any (?:State|provision of State)",
        r"no State (?:or political subdivision (?:of a State |thereof )?)?(?:may|shall)",
    ],
    "sunset_or_repeal": [
        r"\bsunset\b", r"shall cease to (?:have effect|be effective)", r"termination date",
        r"is (?:hereby )?repealed", r"shall have no force or effect", r"\brescinded\b",
    ],
    "congress_itself": [
        r"Members? of Congress", r"Representatives? in Congress", r"\bSenators?\b", r"Senate office",
        r"Member of the (?:House|Senate)", r"candidates? for Federal office", r"holders? of Federal office",
    ],
    "named_beneficiary": [
        r"\b(?:LLC|L\.L\.C\.|Inc\.|Incorporated|Corp\.)", r"\b[A-Z][\w&.-]+ (?:Corporation|Company)\b",
    ],
    "right_to_sue": [
        r"may bring (?:a|an) (?:civil )?action", r"shall have a (?:private )?(?:right|cause) of action",
    ],
    # Narrowing a definition is how a rule can stop applying without saying so.
    "definition_carveout": [
        r"\bdoes not include\b", r"\bshall not include\b", r"\bexcludes\b",
    ],
    # A penalty, fee, tax or rate set to zero, by striking and inserting or by restating the law.
    "zeroed_out": [
        r"(?<![\d.,])\$0(?:\.00)?(?![\d.,]*\d)", r"inserting\W{0,4}0 percent", r"inserting\W{0,4}zero\b",
    ],
}
COMPILED = {c: [re.compile(p, 0 if c == "named_beneficiary" else re.I) for p in ps]
            for c, ps in CATEGORIES.items()}
# A unit that both gives special treatment and touches a watched topic goes to the top of flags.md.
SPECIAL = {"override", "liability_shield", "judicial_review", "secrecy", "preemption", "right_to_sue",
           "definition_carveout", "zeroed_out"}
TOPICS = {"environment", "surveillance", "congress_itself", "named_beneficiary"}


def flat(el):
    """Render an element's text with a line break before each structural element."""
    parts = []

    def walk(e):
        tag = e.tag if isinstance(e.tag, str) else ""
        if tag in BLOCK:
            parts.append("\n")
        if tag == "quote":
            parts.append("“")  # the printed bill shows <quote> text in quotation marks
        if e.text:
            parts.append(e.text)
        for c in e:
            walk(c)
            if c.tail:
                parts.append(c.tail)
        if tag == "quote":
            parts.append("”")
        if tag == "enum":
            parts.append(" ")
        elif tag == "header":
            parts.append(". ")

    walk(el)
    lines = (" ".join(l.split()) for l in "".join(parts).split("\n"))
    return "\n".join(l for l in lines if l)


def normalize(s):
    """Drop quote marks and fold dashes, spacing and case, for matching quotes against bill text.

    GovInfo's HTML writes ``quotes'' and -- where the XML has “quotes” and —, and readers copy
    from either.
    """
    s = re.sub(r"``|''|[“”„\"‘’`']", "", s)
    s = re.sub(r"—|–|--", "-", s)
    s = re.sub(r"\s+", " ", s).lower()
    return re.sub(r"\s*([-()])\s*", r"\1", s).strip()


def words(el, tag):
    child = el.find(tag)
    return " ".join("".join(child.itertext()).split()) if child is not None else ""


def label(el):
    return " ".join(x for x in (words(el, "enum"), words(el, "header")) if x)


def units(root):
    """(path, element, heading) for each section or appropriations paragraph, skipping quoted law.

    In appropriations acts a general provision is often a headerless <section> preceded by a
    header-only <appropriations-small>; that heading is carried onto the section.
    """
    body = None
    for tag in ("legis-body", "engrossed-amendment-body", "resolution-body"):
        body = root.find(f".//{tag}")
        if body is not None:
            break
    out = []

    def walk(e, path):
        approps, pending = {}, ""
        for c in e:
            tag = c.tag if isinstance(c.tag, str) else ""
            if tag == "quoted-block":
                continue
            if tag in CONTAINERS:
                walk(c, path + [label(c)])
                pending = ""
            elif tag == "section":
                out.append((path, c, words(c, "header") or pending))
                pending = ""
            elif tag in APPROPS:
                if tag == "appropriations-major":
                    approps = {}
                elif tag == "appropriations-intermediate":
                    approps.pop("appropriations-intermediate", None)
                header_only = len(flat(c).split()) <= len(label(c).split()) + 1
                ctx = [approps[k] for k in ("appropriations-major", "appropriations-intermediate") if k in approps]
                if header_only and tag == "appropriations-small":
                    pending = words(c, "header")
                elif not header_only:
                    out.append((path + ctx, c, words(c, "header")))
                if tag != "appropriations-small":
                    approps[tag] = label(c)
            else:
                walk(c, path)

    if body is not None:
        walk(body, [])
    return out


def snippet(line, m, width=300):
    a, b = max(0, m.start() - width), min(len(line), m.end() + width)
    return ("…" if a else "") + line[a:b] + ("…" if b < len(line) else "")


def scan(xml_path):
    root = ET.parse(xml_path).getroot()
    rows, hits = [], []
    for i, (path, el, heading) in enumerate(units(root), 1):
        uid = f"u{i:04d}"
        text = flat(el)
        counts = {}
        for line in text.split("\n"):
            for cat, pats in COMPILED.items():
                for p in pats:
                    for m in p.finditer(line):
                        counts[cat] = counts.get(cat, 0) + 1
                        hits.append({"unit": uid, "category": cat, "match": m.group(0), "context": snippet(line, m)})
        rows.append({
            "unit": uid,
            "path": " / ".join(p for p in path if p),
            "enum": words(el, "enum"),
            "header": heading,
            "words": len(text.split()),
            "flags": ";".join(f"{c}:{n}" for c, n in sorted(counts.items())),
            "part": "",
            "hash": hashlib.sha1(text.encode("utf-8")).hexdigest()[:12],
            "text": text,
        })
    return {
        "title": " ".join((root.findtext(".//official-title") or "").split()),
        "dc_title": " ".join((root.findtext(".//{http://purl.org/dc/elements/1.1/}title") or "").split()),
        "rows": rows,
        "hits": hits,
    }


def frontmatter(source_url, as_of, note):
    return ("---\n"
            f"date: {date.today().isoformat()}\n"
            f"as_of: {as_of}\n"
            "author: tools/bill_scan.py\n"
            "requested_by: Cole\n"
            "evidence: [MEASURED]\n"
            f"sources: [{source_url}]\n"
            f"note: {note}\n"
            "---\n\n")


def write_csv(path, fields, rows):
    buf = io.StringIO()
    w = csv.DictWriter(buf, fields, lineterminator="\n", extrasaction="ignore")
    w.writeheader()
    w.writerows(rows)
    path.write_text(buf.getvalue(), encoding="utf-8", newline="")


def unit_ref(r):
    return f"[{r['unit']}](text/{r['part']}#{r['unit']})" if r["part"] else r["unit"]


def write_outputs(result, out, source_url, as_of, name, text=True):
    """Write sections.csv always; with text=True also hits.csv, flags.md, contents.md and text parts."""
    out.mkdir(parents=True, exist_ok=True)
    rows, hits = result["rows"], result["hits"]
    prov = {"source_url": source_url, "fetched_at": as_of}
    n_parts = 0

    if text:
        parts, cur, size = [], [], 0
        for r in rows:
            block = (f'<a id="{r["unit"]}"></a>\n\n### {r["unit"]} · {r["enum"]} {r["header"]}\n\n'
                     + (f'*{r["path"]}*\n\n' if r["path"] else "") + r["text"].replace("\n", "\n\n") + "\n\n")
            if cur and size + len(block) > PART_CHARS:
                parts.append(cur)
                cur, size = [], 0
            cur.append((r, block))
            size += len(block)
        if cur:
            parts.append(cur)
        n_parts = len(parts)
        text_dir = out / "text"
        text_dir.mkdir(exist_ok=True)
        for old in text_dir.glob("part-*.md"):
            old.unlink()
        for n, part in enumerate(parts, 1):
            fn = f"part-{n:03d}.md"
            for r, _ in part:
                r["part"] = fn
            (text_dir / fn).write_text(
                frontmatter(source_url, as_of,
                            f"{name}, text part {n} of {n_parts}, units {part[0][0]['unit']} to {part[-1][0]['unit']}")
                + f"# {name}: part {n} of {n_parts}\n\n" + "".join(b for _, b in part),
                encoding="utf-8", newline="\n")

    write_csv(out / "sections.csv",
              ["unit", "path", "enum", "header", "words", "flags", "part", "hash", "source_url", "fetched_at"],
              [{**r, **prov} for r in rows])
    if not text:
        return n_parts

    write_csv(out / "hits.csv", ["unit", "category", "match", "context", "source_url", "fetched_at"],
              [{**h, **prov} for h in hits])

    by_unit = {r["unit"]: r for r in rows}
    contents = [frontmatter(source_url, as_of, f"{name}, every unit heading in order"),
                f"# {name}: contents\n\n{result['title']}\n\n{len(rows)} units, "
                f"{sum(r['words'] for r in rows):,} words, {n_parts} text parts.\n"]
    last_path = None
    for r in rows:
        if r["path"] != last_path:
            contents.append(f"\n**{r['path'] or '(top level)'}**\n\n")
            last_path = r["path"]
        contents.append(f"- {unit_ref(r)} {r['enum']} {r['header']} ({r['words']} words)"
                        + (f" · {r['flags']}" if r["flags"] else "") + "\n")
    (out / "contents.md").write_text("".join(contents), encoding="utf-8", newline="\n")

    cats = {}
    for h in hits:
        cats.setdefault(h["unit"], set()).add(h["category"])
    stacked = [u for u, cs in cats.items() if cs & SPECIAL and cs & TOPICS]
    lines = [frontmatter(source_url, as_of, f"{name}, flag hits; text matches, not judgements"),
             f"# {name}: flags\n\n",
             "Each hit is a match against a fixed pattern list in tools/bill_scan.py. A hit means "
             "\"read this unit\"; it does not mean the provision is harmful. Every hit, with its "
             "surrounding text, is in hits.csv.\n\n",
             f"{len(rows)} units, {len(hits)} hits, {len(cats)} units with at least one hit.\n\n",
             "## Read first: units that give special treatment and touch a watched topic\n\n",
             f"Special treatment: {', '.join(sorted(SPECIAL))}. Topics: {', '.join(sorted(TOPICS))}.\n\n"]
    lines += [f"- {unit_ref(by_unit[u])} {by_unit[u]['enum']} {by_unit[u]['header']} "
              f"({by_unit[u]['words']} words) · {', '.join(sorted(cats[u]))}\n" for u in stacked] or ["None.\n"]
    for cat in CATEGORIES:
        per_unit = {}
        for h in hits:
            if h["category"] == cat:
                per_unit.setdefault(h["unit"], []).append(h)
        if not per_unit:
            continue
        lines.append(f"\n## {cat} ({sum(len(v) for v in per_unit.values())} hits in {len(per_unit)} units)\n\n")
        for u, hs in per_unit.items():
            r = by_unit[u]
            lines.append(f"- {unit_ref(r)} {r['enum']} {r['header']}: {len(hs)} × "
                         f"{', '.join(sorted({h['match'].lower() for h in hs}))}  \n  > {hs[0]['context']}\n")
    (out / "flags.md").write_text("".join(lines), encoding="utf-8", newline="\n")
    return n_parts


def match_units(new_rows, old_rows):
    """Pair each new unit with an old one: same number and heading, else same heading, else same text.

    Returns {new unit id: old row}. Heading and text matches only pair units that are unique on
    both sides, so renumbering is followed but repeated headings are not guessed at.
    """
    pairs, used = {}, set()
    keys = (lambda r: (r["enum"].lower().rstrip("."), r["header"].lower()),
            lambda r: r["header"].lower() if r["header"] else None,
            lambda r: r["hash"])
    for key in keys:
        counts_new, counts_old = {}, {}
        for r in new_rows:
            if r["unit"] not in pairs and key(r):
                counts_new[key(r)] = counts_new.get(key(r), 0) + 1
        for r in old_rows:
            if r["unit"] not in used and key(r):
                counts_old[key(r)] = counts_old.get(key(r), 0) + 1
        old_by = {key(r): r for r in old_rows if r["unit"] not in used and key(r) and counts_old[key(r)] == 1}
        for r in new_rows:
            k = key(r)
            if r["unit"] in pairs or not k or counts_new.get(k) != 1 or k not in old_by:
                continue
            pairs[r["unit"]] = old_by[k]
            used.add(old_by[k]["unit"])
    return pairs


def compare(new, old, out, source_url, as_of, name, old_name, slug):
    """Write changes-vs-<slug>.md: units added, removed, changed or renumbered against an older version."""
    pairs = match_units(new["rows"], old["rows"])
    matched_old = {o["unit"] for o in pairs.values()}
    added = [r for r in new["rows"] if r["unit"] not in pairs]
    removed = [o for o in old["rows"] if o["unit"] not in matched_old]
    changed = [(r, pairs[r["unit"]]) for r in new["rows"] if r["unit"] in pairs and pairs[r["unit"]]["hash"] != r["hash"]]
    moved = [(r, o) for r, o in ((r, pairs[r["unit"]]) for r in new["rows"] if r["unit"] in pairs)
             if o["enum"] != r["enum"]]
    same = len(pairs) - len(changed)

    def was(r, o):
        return f" (was {o['enum']} {o['header']})" if (o["enum"], o["header"]) != (r["enum"], r["header"]) else ""

    lines = [frontmatter(source_url, as_of, f"{name} compared with {old_name}"),
             f"# {name} compared with {old_name}\n\n",
             "Units are paired by section number and heading, then by heading alone, then by identical "
             "text, so renumbered sections are followed. A section whose heading and text both changed "
             "shows as one removal and one addition.\n\n",
             f"{len(added)} added, {len(removed)} removed, {len(changed)} changed, {same} unchanged "
             f"({len(moved)} renumbered).\n\n## Added in {name}\n\n"]
    lines += [f"- {unit_ref(r)} {r['enum']} {r['header']} ({r['words']} words)"
              + (f" · {r['flags']}" if r["flags"] else "") + "\n" for r in added] or ["None.\n"]
    lines.append(f"\n## Removed since {old_name}\n\n")
    lines += [f"- {o['enum']} {o['header']} ({o['words']} words)"
              + (f" · {o['flags']}" if o["flags"] else "") + "\n" for o in removed] or ["None.\n"]
    lines.append("\n## Changed\n\n")
    lines += [f"- {unit_ref(r)} {r['enum']} {r['header']}{was(r, o)}: {o['words']} → {r['words']} words"
              + (f" · {r['flags']}" if r["flags"] else "") + "\n" for r, o in changed] or ["None.\n"]
    (out / f"changes-vs-{slug}.md").write_text("".join(lines), encoding="utf-8", newline="\n")
    return len(added), len(removed), len(changed)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("xml")
    ap.add_argument("--out", required=True)
    ap.add_argument("--name", default="", help="label used in headings, e.g. 'H.R. 185 (enrolled)'")
    ap.add_argument("--source-url", default="")
    ap.add_argument("--as-of", default=date.today().isoformat())
    ap.add_argument("--compare", help="an older version's XML to diff against")
    ap.add_argument("--compare-name", default="earlier version")
    args = ap.parse_args()

    out = Path(args.out)
    res = scan(args.xml)
    name = args.name or res["dc_title"] or Path(args.xml).stem
    src = args.source_url or Path(args.xml).name
    n_parts = write_outputs(res, out, src, args.as_of, name)
    print(f"{name}: {len(res['rows'])} units, {sum(r['words'] for r in res['rows']):,} words, "
          f"{len(res['hits'])} flag hits, {n_parts} text parts -> {out}")
    if args.compare:
        slug = re.sub(r"[^a-z0-9]+", "-", args.compare_name.lower()).strip("-") or "earlier"
        a, r, c = compare(res, scan(args.compare), out, src, args.as_of, name, args.compare_name, slug)
        print(f"compared with {args.compare_name}: {a} added, {r} removed, {c} changed")


if __name__ == "__main__":
    main()
