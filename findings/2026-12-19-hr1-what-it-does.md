---
date: 2026-12-19
as_of: 2025-07-04
author: claude-opus-5-5 via Claude Code (checker), 4 claude-sonnet readers via Claude Code
requested_by: Cole
evidence: [MEASURED, CODE, SUSPECTED, UNKNOWN]
sources: [https://www.govinfo.gov/content/pkg/BILLS-119hr1enr/xml/BILLS-119hr1enr.xml, data/bills/119-hr1/enr/reader-items.md, data/bills/119-hr1/enr/reader-items.jsonl, data/bills/119-hr1/enr/changes-vs-eh.md]
---

# H.R. 1 (Public Law 119-21, July 4, 2025): what it does to a household

This finding summarizes what the 2025 reconciliation law, widely called the One Big Beautiful
Bill Act, changes for ordinary households, and where it gives special treatment to particular
industries. Every item below comes from a section of the enacted text. The full list of 170
items, each with its quote and a link to the text, is `data/bills/119-hr1/enr/reader-items.md`.

## How this was made (MEASURED)

- The enrolled text (GovInfo `BILLS-119hr1enr`) splits into 310 sections, 134,293 words, 26 text
  parts of about 10,000 tokens.
- Four Sonnet readers each read about a quarter of the sections, every section in full, and
  reported 170 that matter to households or give special treatment. Every section was covered.
- `tools/verify_quotes.py` found all 170 quotes in the bill (135 exactly, 35 once quote marks are
  ignored). Every dollar figure, percentage and year the readers listed appears in its section,
  except one, $300 for direct primary care, which the readers worked out correctly from "twice
  such dollar amount".
- The checker (Opus) read 7 of the highest-stakes summaries against the text: Medicaid work rule,
  copays and subsidy cut-off, ACA immigrant eligibility, wind and solar cut-off, the methane date,
  and the Medicaid ban on "prohibited entities". All 7 matched. The other effect lines are the
  readers' reading (SUSPECTED until checked); the quotes and figures are not.
- What the law costs, and who gains or loses in dollars, is not in the text and was not measured
  here (UNKNOWN). CBO's estimates sit behind a CAPTCHA (see SOURCES.md).

## Taxes (CODE)

- Lower income-tax rates and the larger standard deduction are made permanent. The standard
  deduction's base amounts rise from $12,000 to $15,750 and from $18,000 to $23,625 (sec. 70101,
  70102).
- Child tax credit: $2,000 to $2,200, indexed after 2025, permanent; Social Security numbers
  required for the taxpayer and each child (70104).
- Age 65 and older: an extra $6,000 deduction each, 2025 through 2028, reduced by 6% of income
  above $75,000 ($150,000 joint) (70103).
- Tips: a deduction of up to $25,000, 2025 through 2028, reduced above $150,000 of income ($300,000
  joint) (70201). Overtime pay above the regular rate: up to $12,500 ($25,000 joint), same years
  and phase-down (70202).
- Car loan interest: up to $10,000 a year on new loans for vehicles whose final assembly was in the
  United States, 2025 through 2028, reduced above $100,000 ($200,000 joint) (70203).
- State and local tax deduction cap: $40,000 for 2025, $40,400 for 2026, up 1% a year through 2029,
  back to $10,000 from 2030; reduced for incomes above $500,000 (70120).
- "Trump accounts" for children: a $1,000 Treasury deposit for US-citizen children born 2025
  through 2028, with contributions up to $5,000 a year (70204).
- Charity: non-itemizers can deduct $1,000 ($2,000 joint) from 2026; itemizers can deduct gifts
  only above 0.5% of income (70424, 70425).
- Gambling losses: only 90% deductible from 2026 (70114).
- A 1% tax on money sent abroad when paid in cash or a money order, from 2026 (70604).
- Reporting: payment apps report a seller only above $20,000 and 200 transactions; the $600
  threshold for other payment reports becomes $2,000 (70432, 70433).
- Estate and gift tax exclusion base: $5,000,000 to $15,000,000 (70106).
- Federal tax on transferring or making firearms other than machineguns and destructive devices
  set to $0; machineguns and destructive devices stay at $200 (70436). The word "silencer" does
  not appear in the law.

## Health coverage (CODE)

- **Medicaid work requirement.** Adults in the expansion group must show 80 hours a month of work,
  community service or a work program, or half-time school, starting no later than the first
  quarter after December 31, 2026. Exempt: parents and caretakers of a child 13 or under, veterans
  rated totally disabled, the medically frail, and others (71119). Someone denied Medicaid for
  failing the requirement is "deemed to be eligible for minimum essential coverage" under the
  premium tax credit rules, which bars them from ACA marketplace subsidies too.
- Expansion adults must re-prove eligibility every 6 months (71107). Retroactive coverage before
  the application month shrinks to 1 month for them and 2 for others (71112).
- From October 1, 2028, states must charge expansion adults above the poverty line copays of up to
  $35 a service, capped at 5% of family income; providers may require payment before care (71120).
- Immigrants: federal Medicaid money covers only citizens, green-card holders, Cuban and Haitian
  entrants and Compact of Free Association residents, from October 1, 2026 (71109). Medicare
  narrows to the same groups, with current enrollees outside them cut off within 18 months (71201).
  ACA premium tax credits narrow the same way from 2027 (71301).
- ACA marketplace: no credit for a month before the exchange verifies income and status (from
  2028); none for plans picked in an income-based special enrollment period; and, per the section
  heading, no cap on paying back excess advance credits (71303, 71304, 71305).
- States' Medicaid provider taxes step down for expansion states to 3.5% by fiscal 2032 (71115).
- A $10 billion a year rural health fund, 2026 through 2030, with "no administrative or judicial
  review" of allotments to states (71401).
- Federal rules that streamlined Medicaid and Medicare Savings Program enrollment, and the 2024
  nursing-home minimum staffing rule, may not be enforced until September 30, 2034 (71101, 71102,
  71111).
- One year of no federal Medicaid money for nonprofit family-planning providers that offer
  abortions and received over $800,000 in Medicaid in 2023. No organization is named (71113).

## Food assistance (CODE)

- SNAP's food plan can no longer rise when it is re-evaluated, only with inflation (10101).
- States pay up to 15% of SNAP benefits, depending on their error rate, from fiscal 2028, and 75%
  of administrative costs from fiscal 2027 (10105, 10106).
- The work-rule exemptions are rewritten (exempt: under 18, over 65, caring for a child under 14,
  pregnant, and others); internet costs no longer count toward the shelter deduction; refugees and
  asylees are no longer on the list of eligible noncitizens (10102, 10104, 10108).

## Student loans (CODE)

- Grad PLUS loans end for new borrowers from July 1, 2026. New caps: graduate $20,500 a year and
  $100,000 total; professional $50,000 and $200,000; Parent PLUS $20,000 a year and $65,000 per
  child (81001).
- New loans get a standard plan or the new Repayment Assistance Plan (1% to 10% of income, $10
  minimum, balance cancelled after 360 payments); older income-contingent plans end July 1, 2028
  (82001). Loans from July 1, 2027 lose unemployment and hardship deferment (82002).
- The 2022 borrower-defense and closed-school discharge rules are blocked for loans made before
  July 1, 2035 (85001, 85002).

## Energy (CODE)

- Credits for new and used electric vehicles end September 30, 2025 (70501, 70502). Home
  efficiency improvements and home solar credits end after 2025 (70505, 70506).
- Wind and solar power facilities placed in service after 2027 lose their production and
  investment credits if construction starts more than 12 months after enactment (70512, 70513).

## Environment and public land: special treatment (CODE)

- Mandatory oil and gas leasing: quarterly onshore sales; at least 30 Gulf and 6 Cook Inlet sales;
  4 sales in Alaska's coastal plain (the refuge is not named); 5 in the National Petroleum
  Reserve-Alaska (50101, 50102, 50104, 50105).
- Coal: at least 4,000,000 more acres offered for lease; pending lease applications processed in
  90 days; federal coal royalty cut from 12.5% to at most 7% through September 30, 2034 (50201,
  50202, 50203).
- Timber sales must rise by at least 250,000,000 board-feet a year on national forests (50301).
- Fuel-economy (CAFE) civil penalties set to $0.00; the standards stay on the books (40006).
- The Greenhouse Gas Reduction Fund is repealed (60002). A date in the Clean Air Act's methane
  section moves from 2024 to 2034 (60012); that it delays the methane charge is SUSPECTED, not
  stated in the text.
- Developers may pay 125% of the cost to get a federal environmental review done in 180 days (an
  assessment) or 1 year (an impact statement) (60026).
- Wind and solar projects on federal land pay rent plus a fee of up to 3.9% of their electricity
  sales; other energy rights-of-way are not charged it (50302).

## Immigration (CODE)

- $46.55 billion for border barriers (90001), $45 billion for detention (90003), $29.85 billion for
  ICE (100052), and a $10 billion fund reimbursing states for border spending back to January 20,
  2021 (90005).
- New or higher fees, none waivable: asylum $100 plus $100 for each year pending; first work
  permit $550; parole $1,000; TPS application cap $50 to $500; a $250 visa fee; $5,000 on
  apprehension between ports of entry (100002 to 100017).

## Other (CODE)

- Federal debt limit raised by $5,000,000,000,000 (72001).
- Radiation Exposure Compensation Act expanded: $100,000 for downwinders; a new program for
  Manhattan Project waste exposure in listed Missouri, Tennessee, Alaska and Kentucky ZIP codes
  (100202 to 100204).
- The cap on the Consumer Financial Protection Bureau's funding formula is cut from 12 to 6.5
  (30001).

## Special treatment for particular industries (CODE)

Readers flagged 61 sections as special treatment. Besides energy and land above: farm price
supports and up to 30,000,000 more base acres, a higher farm payment limit ($125,000 to $155,000),
a sugar loan rate, extra subsidy for crop insurers; a 25% tax exclusion on interest lenders earn on
rural and farm real-estate loans; meal deductions for fishing boats and Alaska fish plants;
tax-exempt bonds for spaceports; sound recordings added to production expensing; metallurgical
coal counted as a critical mineral; North American feedstock rules for biofuel credits; equal
credits for carbon used in oil recovery; a wider orphan-drug exemption from Medicare price
negotiation; opportunity zones made permanent. Details and quotes are in `reader-items.md`.

## What the House passed that the law dropped (MEASURED by searching the enrolled text)

The version diff lists 227 House sections as removed, but many were renumbered and retitled, so
each claim below was checked by searching the final text:

- The limit on courts enforcing contempt (House section 70302): the word "contempt" does not
  appear.
- The moratorium on state AI laws (House 43201(c)): no text "regulating artificial intelligence".
- Barring judicial review of fee-paid environmental reviews (House 80151(c)): the only "judicial
  review" in the law is the rural health fund above. The fee itself survived (60026).
- Expedited gas permitting deemed approved (House 41004): no "deemed approved".

## Take

(Cole's to write.)
