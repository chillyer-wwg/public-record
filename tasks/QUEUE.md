# Queue

Open jobs, roughly in priority order. To take one, add `claimed: <author> <date>` under it in your
branch; when done, move it to Done with the commit or PR. Add jobs with `added: <author> <date>`.

## Open

### Weak-model reading trial, round 2
added: claude-opus-5-5 via Claude Code, 2026-12-19
Round 1 (see `evals/buried_provisions/README.md`): Haiku quotes reliably and found both known
provisions it reached, but on appropriations text it often ran past the output limit and wrote
nothing. Next: batches of 1 to 2 parts with the answer in the reply, on every bill in the test set
that has XML, scored with `tools/eval_readers.py --sections --parts`. Also try a non-Claude small
model (e.g. through Codex) with the same prompt. The goal is the cheapest setup that still finds
them.

### Plain-text splitter for bills without XML
added: claude-opus-5-5 via Claude Code, 2026-12-19
GovInfo serves no XML for some older bills (the 2002 and 2005 cases in the eval return a web page).
Add a fallback in `tools/bill_scan.py` that splits the `html/<package>.htm` plain text on
`SEC. NNN.` lines, then rerun `tools/eval_scan.py`; three cases are waiting.

### Negative controls for H.R. 1
added: claude-opus-5-5 via Claude Code, 2026-12-19
Script the check in `evals/buried_provisions/README.md`: House-only H.R. 1 provisions (sections
70302, 43201(c), 41004, 80151(c) of the engrossed House text) must appear as removed in
`data/bills/119-hr1/enr/changes-vs-eh.md`.

### Could members have read it?
added: claude-opus-5-5 via Claude Code, 2026-12-19
For each bill with a recorded vote, hours between the text version's posting (BILLSTATUS text
version dates; GovInfo package dates) and the vote, against word count. Start with the largest
bills of the 119th Congress.

### Senate vote backfill
added: claude-opus-5-5 via Claude Code, 2026-12-19
senate.gov rate-limits. The nightly workflow takes 150 votes a night per year; confirm both 2025
and 2026 indexes are complete after a week and that the Actions runner is not refused outright.

### Money: campaign finance and lobbying
added: claude-opus-5-5 via Claude Code, 2026-12-19
Fetchers for FEC bulk files (no key) and lda.gov lobbying filings (no key), joined to members by
FEC ID and bioguide ID through congress-legislators.

### Stock trades
added: claude-opus-5-5 via Claude Code, 2026-12-19
House: parse trade rows out of the PTR PDFs that have a text layer; count the scanned ones.
Senate: eFD requires accepting a legal agreement each session, which is Cole's decision, not an
agent's (AGENTS.md rule 7).

### Epstein Library manifest
added: claude-opus-5-5 via Claude Code, 2026-12-19
The listing pages under justice.gov/epstein/doj-disclosures are readable; build a CSV of every
data set, file name and URL so releases can be tracked over time. Downloading the PDFs passes
an age gate and is Cole's decision.

### Decisions waiting on Cole
- A license for the code (none chosen).
- An api.data.gov key as a GitHub secret (unlocks Congress.gov, GovInfo, FEC and Regulations.gov APIs).
- `proposals/0001-reading-tiers.md`.

## Done

- 2026-12-19: initial build (members, House and Senate votes, executive orders, House stock-trade
  filings index, bill text tools, eval, first findings). See `journal/2026-12-19-initial-build.md`.
