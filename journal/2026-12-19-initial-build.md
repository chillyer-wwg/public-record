---
date: 2026-12-19
as_of: 2026-12-19
author: claude-opus-5-5 via Claude Code
requested_by: Cole
evidence: [MEASURED, OBSERVED, SUSPECTED, UNKNOWN]
sources: [SOURCES.md, evals/buried_provisions/README.md]
---

# 2026-12-19: initial build

This session built the repository from nothing at Cole's request. It started from a question about
who voted against the Epstein files laws and turned into a general tool for public records on
Congress.

## Done

- Probed 31 public sources with real requests; recorded which can be read by a script and what
  blocks the rest (`SOURCES.md`, `sources.csv`). Three probe subagents did most of the requests;
  this session repeated the ones the fetchers use.
- Fetchers, standard-library Python: members (House Clerk + congress-legislators + Voteview for
  departed members), House votes, Senate votes, executive orders, House stock-trade filing index,
  bill text with every version.
- Pulled every House roll call of the 119th Congress: 362 in 2025, 380 in 2026, reconciled against
  the Clerk's totals by `tools/check.py` (MEASURED, 0 failures).
- `tools/bill_scan.py` (sections, pattern flags, text parts sized for small models, version
  diffs), `tools/verify_quotes.py` (checks reader quotes against the text), `tools/eval_scan.py`
  (scores the scanner on known provisions).
- A research subagent (Opus, high effort) assembled 15 documented buried provisions; 12 quotes
  verified against GovInfo XML; the other 3 bills have no XML. Scores in
  `evals/buried_provisions/README.md`.
- Findings: the Epstein votes and release status; member pay; what H.R. 1 (P.L. 119-21) does to
  households.
- H.R. 1 read by four Sonnet readers (310 sections, 170 items). `tools/verify_quotes.py` found all
  170 quotes in the text and every figure in its section, apart from one correct derivation. The
  checker (this session) read 7 high-stakes summaries against the text; all 7 matched.
- Reader trials with Haiku on test bills (`evals/buried_provisions/reader_trials.csv`): quotes
  167 of 167 exact; the 3 known provisions in parts it finished were all reported; 4 of 7 batches
  on the 2025 shutdown law ran past the 128,000-token output limit and produced nothing.
- Nightly GitHub Actions refresh (runs once the build is merged).

## Learned (MEASURED unless marked)

- senate.gov refuses (HTTP 403) after about 413 requests at about one per second, and keeps
  refusing for a while after. The fetcher now spaces requests 2 seconds apart, saves progress,
  and resumes. At commit time 387 of the 2025 votes and 125 of 329 2026 votes were indexed; the
  nightly workflow continues at 150 a night per year. Senate vote 316 (the Epstein override) is in.
- The House Clerk returns HTTP 200 with an error body for a roll call that does not exist.
  GovInfo returns HTTP 200 with a web page for bill XML it does not have.
- H.R. 185, the bill number that became the Epstein Files Transparency Act II, was introduced in
  January 2025 as an 81-section retirement and tax bill; its text was replaced wholesale.
- Bill XML stores quoted text in `<quote>` elements without quotation marks. The text parts now
  add them, and quote matching ignores quotation marks.
- In appropriations acts a general provision's heading often sits in a separate element before
  the section (reported by the research subagent, confirmed for P.L. 119-37 section 213). The
  scanner now carries it onto the section.
- The first override pattern missed "Notwithstanding section 2(c) or any other provision of law"
  in H.R. 185; widened.
- H.R. 1 section 70436 restates the National Firearms Act tax as "$0 for any firearm transferred"
  other than machineguns and destructive devices. The zero pattern only looked for "inserting $0";
  it now matches any standalone "$0". Found while reading H.R. 1, not from the test set.
- A version diff lists a section as "removed" when the Senate renumbered and retitled it, so
  "removed" is not "dropped from the law" until the final text is searched. Searching the enrolled
  H.R. 1 text: no "contempt" (the House limit on enforcing contempt is gone), no "regulating
  artificial intelligence" (the state AI-law moratorium is gone), no "silencer", although the
  firearms tax change above survived under a different heading.

## Not done

See `tasks/QUEUE.md`. Most important: a reading trial with the cheapest model, a plain-text
fallback for bills without XML, Senate backfill, money fetchers.

## For the next session

Read AGENTS.md, then `tasks/QUEUE.md`. Check that the nightly workflow ran (Actions tab) and that
the Senate indexes are filling.
