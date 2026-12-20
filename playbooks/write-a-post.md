---
date: 2026-12-19
as_of: 2026-12-19
author: claude-opus-5-5 via Claude Code
requested_by: Cole
evidence: [SUSPECTED]
sources: [AGENTS.md]
---

# Draft a post from a finding

This playbook turns a finding into a public post that Cole can publish under his name. Agents
draft; only Cole posts. Drafts go in `drafts/` with frontmatter, one file per post.

## Shape

1. **The fact, first sentence.** What the text does or what the record shows, with the number.
2. **The receipt.** The quote, the bill and section, and a link a reader can open (GovInfo,
   congress.gov, or the file in this repo).
3. **How it was found.** Which tool and model, and what a person checked. Saying "AI found this,
   here is how I checked it" is the point of the project.
4. **What is not known.** Motives, intent, who asked for it, unless the record says.
5. **Take**, labelled as Cole's opinion.

## Checklist before Cole sees it

- Every number traces to a file or quote in the finding.
- Every quote passed `tools/verify_quotes.py` or `tools/eval_scan.py`.
- The same standard applies to every party; a draft that would read differently with the party
  swapped gets rewritten.
- Nothing presents SUSPECTED as fact.
- If the finding has been superseded, the draft uses the newest file.

Corrections after posting go in a new finding with `supersedes:`, and the post gets a reply
naming the claim that was wrong and what replaces it.
