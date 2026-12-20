---
date: 2026-12-19
as_of: 2026-11-18
author: claude-opus-5-5 via Claude Code
requested_by: Cole
evidence: [MEASURED, CODE, SUSPECTED]
sources: [https://www.congress.gov/crs_external_products/RS/HTML/97-1011.html, https://www.govinfo.gov/content/pkg/BILLS-119hr5371enr/xml/BILLS-119hr5371enr.xml, https://www.govinfo.gov/content/pkg/BILLS-119hr7148enr/xml/BILLS-119hr7148enr.xml]
---

# Members' pay has been frozen since 2009

This finding checks one claim, "they always vote to raise their own salaries", against the
Congressional Research Service report on member pay ("Salaries of Members of Congress: Recent
Actions and Historical Tables", 97-1011, updated 2026-11-18). The report was fetched and read
directly on 2026-12-19 (MEASURED).

## Facts

- A rank-and-file member earns **$174,000**, the rate set in January 2009, when pay rose 2.8%.
- "The Ethics Reform Act of 1989 established the current automatic annual adjustment formula."
  Every scheduled adjustment since January 2009 has been denied by law. The most recent denial is
  P.L. 119-37 (2025-11-12), Division C, section 210, which stopped the January 2026 increase.
- The report: "The Member pay freeze has generally been included in a larger bill—usually an
  appropriations bill—with no separate votes held on that provision."
- Had pay followed the formula since 2009, the report puts 2026 pay at $223,800.
- The next possible adjustment is 2.8% ($4,900) in January 2027. The House-reported FY2027
  legislative branch bill (H.R. 9010, section 210) would freeze it again.

## What this means for the claim

For salary, the record contradicts it: members have blocked every scheduled raise since 2009. The
same CRS sentence shows the freeze travels the way other provisions do, inside big appropriations
bills with no separate vote.

Salary is not the only way money reaches members, and the record does not say they are
indifferent to money. Places to look next, all in `SOURCES.md`: stock trades (House filings are in
`data/disclosures/`; Senate filings sit behind a terms gate), office budgets (House disbursement
CSVs), campaign money (FEC), and lobbying after leaving office (lda.gov). Which of these shows
self-dealing is not established here (SUSPECTED at most until measured).

The same law that froze 2026 pay, P.L. 119-37, also carried section 213 of its Division C, which
let senators sue the United States if their Senate data was obtained without notice, for "the
greater of statutory damages of $500,000 or the amount of actual damages" per violation (CODE,
BILLS-119hr5371enr). H.R. 7148, Division H, section 105 later repealed it: section 213 "and the
amendments made by such section, are hereby repealed and shall have no force or effect" (CODE,
BILLS-119hr7148enr). See `evals/buried_provisions/cases.csv`, case `senate-data-suit`.

## Take

(Cole's to write.)
