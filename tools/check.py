"""Pass/fail checks on the repo. Prints every failure and exits 1 if there is any.

1. Every Markdown file, except the few in EXEMPT, opens with frontmatter that has date, as_of,
   author, requested_by, evidence and sources, with date and as_of as YYYY-MM-DD.
2. Every CSV under data/ has source_url and fetched_at columns, filled on every row.
3. sources.csv has a probed_at and probed_by on every row.
4. For every vote index row with numeric totals, the totals equal the counts of positions in that
   vote's per-member file, and every per-member file is listed in its index.

Usage: python tools/check.py
"""

import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXEMPT = {"README.md", "AGENTS.md", "CLAUDE.md", "tasks/QUEUE.md"}
SKIP_DIRS = {".git", ".cache", ".github", "__pycache__", "local"}
REQUIRED = ["date", "as_of", "author", "requested_by", "evidence", "sources"]
DAY = re.compile(r"^\d{4}-\d{2}-\d{2}$")

# Position words, per chamber, counted toward each total column.
HOUSE = {"yeas": {"Yea", "Aye"}, "nays": {"Nay", "No"}, "present": {"Present"}, "not_voting": {"Not Voting"}}
SENATE = {"yeas": {"Yea", "Guilty"}, "nays": {"Nay", "Not Guilty"}, "present": {"Present", "Present, Giving Live Pair"},
          "absent": {"Not Voting"}}


def rel(p):
    return p.relative_to(ROOT).as_posix()


def files(pattern):
    for p in sorted(ROOT.rglob(pattern)):
        if not SKIP_DIRS & set(p.relative_to(ROOT).parts):
            yield p


def frontmatter(path):
    lines = path.read_text(encoding="utf-8").split("\n")
    if not lines or lines[0].strip() != "---":
        return None
    meta = {}
    for line in lines[1:]:
        if line.strip() == "---":
            return meta
        if ":" in line and not line.startswith((" ", "\t", "-")):
            k, v = line.split(":", 1)
            meta[k.strip()] = v.split("#", 1)[0].strip()
    return None


def read(path):
    with path.open(newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return r.fieldnames or [], list(r)


def main():
    fails, n_md, n_csv, n_rows, n_votes = [], 0, 0, 0, 0

    for p in files("*.md"):
        if rel(p) in EXEMPT:
            continue
        n_md += 1
        meta = frontmatter(p)
        if meta is None:
            fails.append(f"{rel(p)}: no frontmatter block")
            continue
        missing = [k for k in REQUIRED if not meta.get(k)]
        if missing:
            fails.append(f"{rel(p)}: frontmatter missing {', '.join(missing)}")
        for k in ("date", "as_of"):
            if meta.get(k) and not DAY.match(meta[k]):
                fails.append(f"{rel(p)}: {k} is not YYYY-MM-DD: {meta[k]!r}")

    for p in files("*.csv"):
        if not rel(p).startswith("data/"):
            continue
        n_csv += 1
        fields, rows = read(p)
        n_rows += len(rows)
        for col in ("source_url", "fetched_at"):
            if col not in fields:
                fails.append(f"{rel(p)}: no {col} column")
            elif any(not r[col] for r in rows):
                fails.append(f"{rel(p)}: {sum(1 for r in rows if not r[col])} rows with empty {col}")

    src = ROOT / "sources.csv"
    if src.exists():
        fields, rows = read(src)
        for col in ("probed_at", "probed_by"):
            if col not in fields or any(not r[col] for r in rows):
                fails.append(f"sources.csv: {col} missing or empty")

    for chamber, positions, num, prefix, width in (("house", HOUSE, "roll", "roll", 3),
                                                   ("senate", SENATE, "vote", "vote", 5)):
        for index in files(f"data/votes/{chamber}/*/index.csv"):
            listed = {int(r[num]) for r in read(index)[1]}
            for vote_file in index.parent.glob(f"{prefix}*.csv"):
                if int(vote_file.stem[len(prefix):]) not in listed:
                    fails.append(f"{rel(vote_file)}: not listed in {index.name}")
            for row in read(index)[1]:
                if not (row.get("yeas", "").isdigit() and row.get("nays", "").isdigit()):
                    continue
                vote_file = index.parent / f"{prefix}{int(row[num]):0{width}d}.csv"
                if not vote_file.exists():
                    fails.append(f"{rel(index)}: {num} {row[num]} has no {vote_file.name}")
                    continue
                n_votes += 1
                cast = [r["position"] for r in read(vote_file)[1]]
                for col, words in positions.items():
                    want = int(row.get(col) or 0)
                    got = sum(1 for c in cast if c in words)
                    if want != got:
                        fails.append(f"{rel(vote_file)}: {col} index says {want}, file has {got}")

    for f in fails:
        print("FAIL", f)
    print(f"check.py: {n_md} markdown files, {n_csv} data CSVs ({n_rows:,} rows), {n_votes} votes reconciled, "
          f"{len(fails)} failures")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
