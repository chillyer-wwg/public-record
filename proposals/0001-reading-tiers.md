---
date: 2026-12-19
as_of: 2026-12-19
author: claude-opus-5-5 via Claude Code
requested_by: Cole
evidence: [MEASURED, SUSPECTED]
sources: [evals/buried_provisions/results.csv]
---

# Proposal 0001: reading tiers in flags.md

**Problem.** `flags.md` has one priority list ("read first": a special-treatment flag plus a
watched topic). On the test set it holds about 4% of a bill's sections and caught 3 of 12 known
provisions. Sections with any special-treatment flag are about 16% of a bill and caught 9 of 12.
The three missed by both (FBI notice to Congress about probes of officeholders, the CLOUD Act's
reach to data stored abroad, the 2024 widening of who must help with FISA collection) carry only
topic words: surveillance, federal officeholders. (MEASURED, eval of 2026-12-19.)

**Change.** Replace the single list with ordered tiers:
1. special treatment + watched topic (today's list)
2. surveillance or congress_itself, with or without special treatment
3. any other special-treatment flag
4. everything else with a flag

**Test.** The tier each case lands in, and the share of sections in tiers 1 to 3, before and
after. Tier 2 was chosen after seeing the three misses, so the change should be judged on cases
added after this proposal, not on these 12 (SUSPECTED that it generalizes).

**Cost.** Tier 2 adds every unit that mentions senators, members or surveillance terms; in a large
appropriations act that may be many legislative-branch sections. Measure the share before
adopting.

**Status.** Open.
