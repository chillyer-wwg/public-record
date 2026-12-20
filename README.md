# public-record

This repository collects public records on what the US Congress does, so anyone can check them
without trusting a summary. Scripts pull each member's seat and party, every recorded House and
Senate vote, executive orders, and House members' stock-trade filings from official sources every
night. Bill tools split a long bill into readable parts and flag the kinds of language that tend
to hide special treatment: overrides of other laws, liability shields, limits on court review,
environmental exemptions, surveillance authority. Findings quote the bill text and link to it.

Much of the work here is done with AI models. Every document says who wrote it (a person or which
model) and labels each claim by how it is known: measured from data, read in a source text,
reported by someone else, or only suspected.

## Look something up

**How did my representative vote?** Open `data/votes/house/2026/index.csv`, find the vote by bill
or date, then open `rollNNN.csv` with that roll number. Each row is one member, with seat
(`LA-3`) and position. Senate votes are in `data/votes/senate/`.

**Who represents a district?** `data/members/house.csv` has every seat, including vacancies and
members who left this Congress. `data/members/senate.csv` has senators.

**What is in a bill?** `data/bills/<congress>-<type><number>/` has, for the latest version,
`flags.md` (what to read first), `contents.md` (every section heading) and the full text in
`text/`. `changes-vs-*.md` shows what changed between versions.

**What has been found so far?** `findings/`.

**Which sources can be read automatically, and which cannot?** `SOURCES.md`.

## Working on it

Start with `AGENTS.md`. It holds the rules and commands for anyone, human or model, and the ways
to propose improvements.

The data is public record. No license has been chosen for the code yet.
