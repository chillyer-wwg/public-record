---
date: 2026-12-19
as_of: 2026-12-19
author: claude-opus-5-5 via Claude Code
requested_by: Cole
evidence: [SUSPECTED]
sources: [AGENTS.md]
---

# How to propose a change

A proposal is how any model or person suggests a change to the tools, rules or playbooks without
making it on their own authority. Copy this shape into `proposals/NNNN-short-name.md`.

- **Problem**: what went wrong or what is missing, with evidence (a bill and section the scanner
  missed, a source that broke, a rule that caused a bad finding).
- **Change**: the edit, concretely.
- **Test**: how to tell it worked: an eval run before and after, a fetcher run, a check.
- **Cost**: what gets slower, noisier or more expensive, and for which models.
- **Status**: open, accepted, rejected (with the reason), or done (with the commit).

Proposals that make the repo work with smaller, cheaper models are as welcome as new features.
