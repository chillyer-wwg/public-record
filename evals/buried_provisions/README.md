---
date: 2026-12-19
as_of: 2026-12-19
author: claude-opus-5-5 via Claude Code
requested_by: Cole
evidence: [MEASURED, OBSERVED]
sources: [evals/buried_provisions/cases.csv, evals/buried_provisions/results.csv, tools/eval_scan.py]
---

# Test set: provisions reporters documented as buried

This folder holds enacted provisions that news outlets, watchdogs or CRS documented as buried,
added late, or giving special treatment, each pinned to a section and a verbatim quote of the
enrolled text. `tools/eval_scan.py` measures whether `tools/bill_scan.py` points a reader at them,
and how much of each bill a reader would have to read to get there.

`cases.csv` was assembled on 2026-12-19 by a research subagent (claude-opus-5-5, high effort),
which reported reading every provision in the enrolled text. The quotes are re-checked against
GovInfo XML on every eval run, so a wrong quote shows up as `quote_found: no`. The descriptions of
how each provision was buried are OBSERVED (reporting cited in `sources`).

## Results on 2026-12-19 (MEASURED, `python tools/eval_scan.py`)

| | Caught | Share of a bill's sections to read |
|---|---|---|
| Quote found in the enrolled XML | 12 of 15 | |
| "Read first" tier (special treatment + watched topic) | 3 of 12 | 4.2% |
| Any special-treatment flag | 9 of 12 | 16.2% |
| Any flag | 12 of 12 | 41.6% |
| Version diff shows the unit as added or changed | 5 of 5 with an earlier version on file | |

The 3 cases without results (2002 Homeland Security Act, both 2005 cases) have no XML on GovInfo:
the XML URL returns a web page. They need a plain-text splitter.

**These numbers are optimistic.** Three patterns were added after reading the cases they catch:
`zeroed_out` (obbba-cafe-zero), `definition_carveout` (hemp-thc-redefinition; also aimed at the
2002 and 2005 cases that have no XML), and the "candidates/holders of Federal office" terms in
`congress_itself` (ndaa26-fbi-notice). Without them, 9 of 12 are flagged at all. Before changing a
rule to raise these numbers, add new cases the change was not written against.

The three provisions with no special-treatment flag (ndaa26-fbi-notice, cloud-act, risaa-ecsp)
use only topic words (surveillance, federal officeholders). See `proposals/0001-reading-tiers.md`.

## Reader trials: can a cheap model do the reading? (MEASURED, `reader_trials.csv`)

`tools/eval_readers.py` scores a reader model's JSON lines on a test bill: whether it reported the
known provisions in the parts it read, and whether its quotes are real. Runs on 2026-12-19, all
with Claude Haiku and the reader prompt in `playbooks/read-a-bill.md`:

| Bill | Setup | Outcome |
|---|---|---|
| H.R. 3746 (2023 debt limit, 120 units) | 1 reader, 4 parts | Worked. 89 items, all quotes exact. Reported the pipeline section and marked it special treatment |
| H.R. 5371 (2025 shutdown law, 559 units) | 2 readers, 8 and 7 parts | Both exceeded the 128,000-token output limit and wrote nothing |
| H.R. 5371 | 4 readers, 3 to 4 parts each, 40-item cap | Parts 1-4 and 9-12 exceeded the limit again. Parts 13-15 worked (31 items, all exact). Parts 5-8 worked (40 items, the cap, all exact): reported the hemp redefinition but did not mark it special treatment |
| H.R. 5371 | 1 reader, part 9 only, 20-item cap, answer in the reply | Worked. 7 items, all exact. Reported the senators' lawsuit section and described its terms correctly (checked against the text) |

Caveats: the H.R. 5371 retries changed three things at once (batch size, an item cap, and the
words "or benefits members of Congress themselves" in the special-treatment list). The last change
makes the senate-data-suit case easier to find, so the part-9 success is not a blind result. Every
figure Haiku put in its items appeared in the text or was correct arithmetic labelled as such.

Reading so far: Haiku's quoting is reliable (167 of 167 quotes exact across the runs that
finished), and every known provision in a part it finished was reported (3 of 3; 2 marked special
treatment). But on appropriations text it ran past the output limit in 4 of 7 batches and produced
nothing. Batches of 1 to 2 parts, with the
answer returned in the reply instead of a file, are the next setup to test. For now, use
Sonnet-class readers for long bills (H.R. 1: four readers, 170 items, every quote real).

## Negative controls (OBSERVED by the research subagent, not yet scripted)

House-passed H.R. 1 (2025) carried provisions that are not in the enrolled law: a limit on courts
enforcing contempt (House section 70302), a 10-year moratorium on state AI laws (43201(c)),
expedited gas permitting with court-jurisdiction limits (41004), and a bar on judicial review of
fee-paid environmental reviews (80151(c)). A diff of `eh` against `enr` should list them as
removed. That check is not automated yet.

## Adding a case

Add a row to `cases.csv`: the enrolled GovInfo package, the section number, a verbatim quote of
the operative sentence, how it was buried, an earlier version's package if one exists, and the
reporting. Run the eval. A case the scanner misses is the most useful kind.
