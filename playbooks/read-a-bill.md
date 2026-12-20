---
date: 2026-12-19
as_of: 2026-12-19
author: claude-opus-5-5 via Claude Code
requested_by: Cole
evidence: [MEASURED]
sources: [tools/bill_scan.py, tools/verify_quotes.py, tools/eval_scan.py, evals/buried_provisions/]
---

# Read a bill

This playbook turns a long bill into a short list of what it does, with every item quoted from
the text and checked by a script. It is written so a small, cheap model can do the reading: the
bill is cut into parts of about 10,000 tokens, each reader handles whole sections, and a script,
not the model's say-so, decides whether a quote is real.

## 1. Get the text

```
python fetch/bill_text.py 119 hr 1                    # bills from 2013 on
python fetch/bill_text.py --package BILLS-113hr83enr  # older bills, by GovInfo package ID
```

This writes `data/bills/<congress>-<type><number>/`. The latest version gets the full treatment:
`contents.md`, `flags.md`, `hits.csv`, `sections.csv`, `text/part-NNN.md`, and a `changes-vs-*.md`
against each earlier version. GovInfo has no XML for some older bills (seen for 2002 and 2005
laws); those need a plain-text splitter that does not exist yet (see tasks/QUEUE.md).

## 2. Orient before reading

1. `contents.md`: every section heading. Read all of it. A heading that does not fit the bill's
   subject is the cheapest signal there is.
2. `changes-vs-<earlier>.md`: what was added between versions. Text added late (in the Senate, in
   conference, in a managers' amendment) is where riders tend to arrive. In the test set, 5 of 5
   provisions with an earlier version on file showed up as "added".
3. `flags.md`: the scanner's pattern hits. Treat them as a reading order, not a verdict:
   - "Read first" (special treatment plus a watched topic) is about 4% of sections and caught 3 of
     12 known provisions.
   - Any special-treatment flag is about 16% of sections and caught 9 of 12.
   - Any flag at all is about 42% of sections and caught 12 of 12.
   (MEASURED by `tools/eval_scan.py` on 2026-12-19; see evals/buried_provisions/README.md.)

The flags miss provisions that use ordinary words: a definition quietly narrowed, a dollar figure
changed. Reading is still required.

## 3. Read

Split the text parts among readers. Give each reader the prompt below with its file range filled
in. Readers read whole units and return JSON lines.

- Sonnet-class readers handled 6 to 7 parts each (about 50 to 125 units) on H.R. 1.
- Haiku-class readers: at most 4 parts (about 120 units). With 7 to 8 parts of an
  appropriations act (220 to 250 units), both Haiku readers ran past the 128,000-token output
  limit and wrote nothing (2026-12-19, evals/buried_provisions/reader_trials.csv).

Rules that matter most for small models:
- Read every unit, including dull-looking ones.
- Quotes are copied, never paraphrased. The script throws out anything that doesn't match.
- Numbers come from the text. When a section amends another law, the resulting figure may not
  appear in the section; the reader says so instead of filling it in from memory.
- Watch for: definitions that start excluding something ("does not include", "excludes"); "shall
  not apply"; "notwithstanding any other provision of law"; penalties or rates struck and
  replaced with zero; limits on lawsuits or court review; anything naming a company, a project, or
  members of Congress themselves.

### Reader prompt

```
You are reading part of a federal bill to tell an ordinary American household what it does to
them. The bill is <BILL, Congress, public law, date>. It has been split into text files of about
10,000 tokens. You read files part-<A>.md through part-<B>.md in <PATH>/text/.

Each file contains units (sections). Each unit starts with an anchor line <a id="u0042"></a> and
a heading "### u0042 · <section number> <heading>". Read every unit in your files, in full. Do not
skip units because a heading looks dull. Read only these files, and write no files.

Report every unit that changes something an ordinary household could feel or should know about:
money in or out (taxes, credits, benefits, fees, loan terms), health coverage, food assistance,
student loans, energy bills and credits, environment and public land, immigration enforcement,
the debt limit, anything else a typical person would care about. Also report, in any area, every
unit that gives special treatment: benefits a named company or industry, limits lawsuits or
court review, waives or overrides another law, zeroes out a penalty or fee, narrows a
definition so a rule stops applying to someone, or benefits members of Congress themselves.
Skip purely administrative units unless they give special treatment. Report at most 40 units;
if more qualify, keep the 40 most important (special treatment first) and name the rest by unit
id only.

Rules:
1. The quote is copied exactly from the file, 15 to 60 words, the sentence that does the thing.
   A script checks every quote; one that does not match is thrown out.
2. Numbers come from the text, not memory. If the resulting number is not stated in the unit,
   say "not stated in this section".
3. Say when it starts and ends if the text says so.
4. Plain words. Say who is affected as specifically as the text allows.
5. If unsure what a unit does, say so in confidence rather than guessing.

Return a fenced block of JSON lines, one object per reported unit:
{"unit": "u0042", "section": "70101", "heading": "...", "area": "taxes|health|food|student_loans|
energy|environment_land|immigration|debt|defense|farm|special_treatment|other",
"special_treatment": true/false, "who": "...", "effect": "...", "numbers": "...", "when": "...",
"quote": "exact text", "household_relevance": "high|medium|low", "confidence": "high|medium|low"}

After the block, list the units you read and judged not worth reporting (id and heading).
```

## 4. Verify

Save the readers' JSON lines to a file and run:

```
python tools/verify_quotes.py items.jsonl .cache/bills/<package>.xml --out checked.jsonl
```

Every item gets `exact`, `normalized`, `other_unit:uNNNN` or `missing`. Fix or drop every
`missing` item by reading the unit yourself. Each item also gets a `numbers_check`: any figure in
its `numbers` field that does not appear in the unit is listed. Most such flags so far were
correct arithmetic ("twice such dollar amount" read as $300; "sixty days" read as 60), but each
one has to be looked at, because a remembered number looks the same.

Then a stronger model, or a person, reads the high-relevance and special-treatment items against
their units and corrects the `effect` lines. Record how many items each check changed. That number
is how we learn which reader models can be trusted with what.

Render the checked items into a list for the bill folder:

```
python tools/render_items.py data/bills/<bill>/<version> checked*.jsonl --out data/bills/<bill>/<version>/reader-items.md \
  --title "..." --author "<reader model> via <tool>" --source-url <bill XML URL> --as-of <version date>
```

To score a reader model on a bill in the test set: `python tools/eval_readers.py
evals/buried_provisions <package> --model <name> items.jsonl`.

## 5. Write it up

One finding per bill in `findings/`, with frontmatter. Each item: section, quote, plain effect,
who is affected, link to the text part. Separate what the text says (CODE) from what anyone
infers about who benefits (SUSPECTED unless the text names them). Opinion goes under `Take`.

## 6. When you change the scanner

Run `python tools/eval_scan.py` before and after, and put both summaries in the pull request.
Say which cases a new pattern was written to catch: recall on cases you tuned against is not
evidence the pattern generalizes. Add new cases to `evals/buried_provisions/cases.csv` whenever
reporting documents a provision the scan missed.
