# AGENTS.md: start here

This repository keeps public records on what the US Congress does: who holds each seat, how
every member voted on every recorded vote, what the bills say, and which public sources a script
can read without a human clicking. Fetchers pull official data into CSV files every night. Bill
tools split long bills into readable parts and flag language worth reading. Findings are written
up with quotes, links and evidence labels, so anyone can check them.

This file is for any model or person working here: Claude, Codex, a phone agent, a human. It is
the only entry point; `CLAUDE.md` just imports it.

## Read in this order

1. This file.
2. `tasks/QUEUE.md`: open jobs. Pick one, or do what the person in front of you asked.
3. The newest file in `journal/`: what the last session did and left unfinished.
4. `SOURCES.md` before touching a data source; the playbook in `playbooks/` before a bill read,
   a source probe or a post draft.

## Map

| Path | What it holds |
|---|---|
| `data/members/` | `house.csv` (every seat: current, vacant, and members who left this Congress), `senate.csv` |
| `data/votes/house/<year>/` | `index.csv`, one row per roll call; `rollNNN.csv`, one row per member |
| `data/votes/senate/<year>/` | `index.csv`; `voteNNNNN.csv`, one row per senator |
| `data/bills/<congress>-<type><number>/` | `versions.csv`; per version: `sections.csv`, `flags.md`, `hits.csv`, `contents.md`, `text/part-NNN.md`, `changes-vs-<version>.md` |
| `data/disclosures/` | House stock-trade report filings (who, when, PDF link) |
| `data/executive_orders/` | Executive orders by year |
| `fetch/` | One script per source. Standard-library Python only |
| `tools/bill_scan.py` | Splits bill XML into units and flags language; see `playbooks/read-a-bill.md` |
| `tools/check.py` | Pass/fail gate for the whole repo |
| `findings/` | One file per finding, with quotes and evidence labels |
| `playbooks/` | Step-by-step procedures |
| `proposals/` | Suggested changes to tools, rules or playbooks |
| `journal/` | One file per working session |
| `evals/` | Test sets with known answers for the bill tools |
| `SOURCES.md`, `sources.csv` | Every source probed: how to reach it, what blocks it |

## Commands

Python 3.10 or newer, no installs. On Cole's Windows PC Python is
`%LOCALAPPDATA%\Microsoft\WindowsApps\python3.13.exe`; elsewhere `python`.

```
python fetch/members.py                       # run first; votes look up districts here
python fetch/house_votes.py --year 2026       # new House roll calls
python fetch/senate_votes.py --year 2026      # new Senate votes (rate-limited; resumes)
python fetch/house_ptr.py --year 2026         # House stock-trade report filings
python fetch/executive_orders.py --year 2026
python fetch/bill_text.py 119 hr 185          # every text version of a bill, scanned and diffed
python fetch/bill_text.py --package BILLS-109hr6enr   # bills before 2013, by GovInfo package ID
python tools/check.py                         # must pass before any commit
```

## Rules

1. **Label the evidence.** Every claim in a finding, journal entry or proposal carries one of:
   - **MEASURED**: a tool or query produced it. Name the file or command.
   - **CODE**: readable in a source text. Cite the bill version and section, or file and line.
   - **OBSERVED**: a person or outlet reported it. Link it.
   - **SUSPECTED**: reasoning, not demonstrated. May be wrong.
   - **UNKNOWN**: cannot be established from here. Say so the first time it comes up.
   Before writing a causal claim, ask what you would have had to measure for it to be true, and
   whether you measured it. Motives are SUSPECTED unless the person stated them.
2. **No quote, no claim.** A statement about what a bill does quotes the operative sentence and
   names the bill, version, section and link. If you cannot find the sentence, the claim does not
   go in.
3. **Facts and take stay apart.** Findings have a facts section and a separate `Take` section.
   Opinion never appears in the facts.
4. **Frontmatter on every Markdown file you write** (except this file, README, CLAUDE.md and
   tasks/QUEUE.md):
   ```yaml
   ---
   date: 2026-12-19            # when written, YYYY-MM-DD
   as_of: 2026-12-19           # the moment the content describes
   author: <model> via <tool>  # e.g. "claude-opus-5-5 via Claude Code", "gpt-5 via Codex", "Cole"
   requested_by: Cole
   evidence: [MEASURED, SUSPECTED]   # the labels used in the body
   sources: [https://...]
   supersedes: findings/<file>.md    # only when replacing an earlier conclusion
   ---
   ```
5. **Never edit a conclusion in place.** To correct a finding, write a new file with
   `supersedes:`. Name the claim that was wrong and what replaces it. Typos and broken links can
   be fixed in place.
6. **Data comes only from fetchers.** Never hand-edit files under `data/`. Every data row carries
   `source_url` and `fetched_at`. To change what is collected, change the fetcher.
7. **Never defeat a gate.** CAPTCHAs, bot challenges, age gates, terms agreements, logins and rate
   limits stop the agent. Record the blocker in `SOURCES.md` and leave the decision to a human.
   Do not spoof browsers, replay cookies or switch IPs to get around one.
8. **Never act outward.** Agents do not create accounts or API keys, post, publish, email or
   message anyone. Post drafts go in `drafts/`; Cole publishes.
9. **Same standard for every party.** Votes and text are reported the same way whoever they
   help or hurt. Absence ("Not Voting") is a fact; why someone missed a vote is UNKNOWN unless
   they said.
10. **Changes to tools, rules and playbooks go through a pull request**, and anything bigger than
    a fix starts as a file in `proposals/`. The nightly refresh workflow is the only thing that
    commits to `main` directly, and it only touches `data/`.
11. **Run `python tools/check.py` before every commit.** It must print 0 failures.
12. **Sign your work.** Commits made by an agent end with a trailer line
    `Agent: <model> via <tool>`. Each session adds one file to `journal/`.

## How a session should go

1. Read as above. Say what you are going to do.
2. Do it with the tools here. If a tool is missing or wrong, fix it on a branch, or write a
   proposal if the change is large.
3. Write results as findings (one claim set per file) or as data through a fetcher.
4. Add a journal entry: what you did, what you found, what you could not finish, and what the
   next session should do first.
5. Update `tasks/QUEUE.md`: claim, finish or add jobs.
6. Run `tools/check.py`, commit on a branch, open a pull request.

## Improving this repo

Later models will see better ways to do this. The path for that is `proposals/`: describe the
problem with evidence (for example a bill where the flags missed a provision a reporter found),
the change, and how to test it. Changes to `tools/bill_scan.py` patterns should be checked against
`evals/`: report how many known provisions the scan caught before and after. A proposal that makes
the tools work with a smaller, cheaper model is worth as much as one that adds features.
