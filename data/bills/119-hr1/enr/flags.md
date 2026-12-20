---
date: 2026-12-19
as_of: 2026-12-19
author: tools/bill_scan.py
requested_by: Cole
evidence: [MEASURED]
sources: [https://www.govinfo.gov/content/pkg/BILLS-119hr1enr/xml/BILLS-119hr1enr.xml]
note: HR 1 enr (Enrolled Bill), flag hits; text matches, not judgements
---

# HR 1 enr (Enrolled Bill): flags

Each hit is a match against a fixed pattern list in tools/bill_scan.py. A hit means "read this unit"; it does not mean the provision is harmful. Every hit, with its surrounding text, is in hits.csv.

310 units, 584 hits, 146 units with at least one hit.

## Read first: units that give special treatment and touch a watched topic

Special treatment: definition_carveout, judicial_review, liability_shield, override, preemption, right_to_sue, secrecy, zeroed_out. Topics: congress_itself, environment, named_beneficiary, surveillance.

- [u0001](text/part-001.md#u0001) 1. Table of contents (3375 words) · environment, liability_shield, override
- [u0075](text/part-006.md#u0075) 50203. Leases for known recoverable coal resources (164 words) · definition_carveout, environment
- [u0077](text/part-006.md#u0077) 50301. Timber sales and long-term contracting for the Forest Service and the Bureau of Land Management (700 words) · definition_carveout, environment
- [u0078](text/part-006.md#u0078) 50302. Renewable energy fees on Federal land (953 words) · definition_carveout, environment
- [u0079](text/part-006.md#u0079) 50303. Renewable energy revenue sharing (502 words) · definition_carveout, environment
- [u0135](text/part-008.md#u0135) 70202. No tax on overtime (956 words) · definition_carveout, surveillance
- [u0136](text/part-008.md#u0136) 70203. No tax on car loan interest (1491 words) · definition_carveout, environment, override
- [u0139](text/part-010.md#u0139) 70302. Full expensing of domestic research and experimental expenditures (2200 words) · environment, override
- [u0144](text/part-010.md#u0144) 70307. Special depreciation allowance for qualified production property (1309 words) · definition_carveout, environment, override
- [u0199](text/part-015.md#u0199) 70510. Modifications of zero-emission nuclear power production credit (147 words) · environment, override
- [u0201](text/part-016.md#u0201) 70512. Termination and restrictions on clean electricity production credit (6371 words) · definition_carveout, environment, liability_shield, override
- [u0203](text/part-017.md#u0203) 70514. Phase-out and restrictions on advanced manufacturing production credit (921 words) · definition_carveout, environment, override
- [u0205](text/part-017.md#u0205) 70521. Extension and modification of clean fuel production credit (1324 words) · environment, override

## override (217 hits in 73 units)

- [u0001](text/part-001.md#u0001) 1. Table of contents: 1 × waiver  
  > Sec. 71117. Requirements regarding waiver of uniform tax requirement for Medicaid provider tax.
- [u0003](text/part-001.md#u0003) 10102. Modifications to SNAP work requirements for able-bodied adults: 2 × shall not apply, waiver  
  > (3) Exceptions. Paragraph (2) shall not apply to an individual if the individual is—
- [u0018](text/part-002.md#u0018) 10308. Adjusted gross income limitation: 1 × shall not apply  
  > (B) Exception. In the case of an excepted payment or benefit, the limitation established by paragraph (1) shall not apply to a person or legal entity during a crop, fiscal, or program year, as appropriate, if greater than or equal to 75 percent of the average gross income of the person or legal entity derives from farming, ranching, or silviculture activities.
- [u0058](text/part-005.md#u0058) 40002. Spectrum auctions: 2 × shall not apply  
  > (A) between the frequencies of 3.1 gigahertz and 3.45 gigahertz, such authority shall not apply; and
- [u0113](text/part-007.md#u0113) 70001. References to the Internal Revenue Code of 1986, etc: 1 × shall not apply  
  > (b) Certain rules regarding effect of rate changes not applicable. Section 15 of the Internal Revenue Code of 1986 shall not apply to any change in rate of tax by reason of any provision of, or amendment made by, this title.
- [u0116](text/part-007.md#u0116) 70103. Termination of deduction for personal exemptions other than temporary senior deduction: 1 × shall not apply  
  > (I) In general. Clause (i) shall not apply with respect to a qualified individual unless the taxpayer includes such qualified individual's social security number on the return of tax for the taxable year.
- [u0117](text/part-007.md#u0117) 70104. Extension and enhancement of increased child tax credit: 1 × without regard to  
  > (5) Maximum amount of refundable credit. The amount determined under subsection (d)(1)(A) with respect to any qualifying child shall not exceed $1,400, and such subsection shall be applied without regard to paragraph (4) of this subsection.
- [u0118](text/part-007.md#u0118) 70105. Extension and enhancement of deduction for qualified business income: 1 × without regard to  
  > (A) the amount of such deduction determined without regard to this subsection, or
- [u0121](text/part-007.md#u0121) 70108. Extension and modification of limitation on deduction for qualified residence interest: 1 × shall not apply  
  > (III) Mortgage insurance premiums treated as interest. Clause (iv) of subparagraph (E) shall not apply.
- [u0123](text/part-007.md#u0123) 70110. Termination of miscellaneous itemized deductions other than educator expenses: 2 × without regard to  
  > (A) without regard to the dollar limitation,
- [u0124](text/part-007.md#u0124) 70111. Limitation on tax benefit of itemized deductions: 4 × without regard to  
  > (a) In general. In the case of an individual, the amount of the itemized deductions otherwise allowable for the taxable year (determined without regard to this section) shall be reduced by 2/37 of the lesser of—
- [u0132](text/part-008.md#u0132) 70119. Extension and modification of exclusion from gross income of student loans discharged on account of death or disability: 1 × shall not apply  
  > (i) In general. Subparagraph (A) shall not apply with respect to any discharge during any taxable year unless the taxpayer includes the taxpayer's social security number on the return of tax for such taxable year.
- [u0134](text/part-008.md#u0134) 70201. No tax on tips: 1 × without regard to  
  > (B) by inserting “, and in the case of food or beverage establishments, as in effect on January 1, 2007” after “without regard to section 3(m) of such Act”.
- [u0136](text/part-008.md#u0136) 70203. No tax on car loan interest: 1 × without regard to  
  > (I) In general. The amount which is otherwise allowable as a deduction under subsection (a) as qualified passenger vehicle loan interest (determined without regard to this clause and after the application of clause (i)) shall be reduced (but not below zero) by $200 for each $1,000 (or portion thereof) by which the modified adjusted gross income of the taxpayer for the taxable year exceeds $100,000 ($200,000 in the case of a joint return).
- [u0137](text/part-009.md#u0137) 70204. Trump accounts and contribution pilot program: 12 × exempt from, shall not apply, without regard to  
  > (3) Timing of contributions. Section 219(f)(3) shall not apply to any contribution made to a Trump account for any taxable year ending before the calendar year in which the account beneficiary attains age 18.
- [u0139](text/part-010.md#u0139) 70302. Full expensing of domestic research and experimental expenditures: 6 × shall not apply  
  > …al expenditures which would (but for subsection (a)) be chargeable to capital account but not chargeable to property of a character which is subject to the allowance under section 167 (relating to allowance for depreciation, etc.) or section 611 (relating to allowance for depletion), subsection (a) shall not apply and the taxpayer shall—
- [u0141](text/part-010.md#u0141) 70304. Extension and enhancement of paid family and medical leave credit: 3 × shall not apply, without regard to  
  > (3) Rate of payment determined without regard to whether leave is taken. For purposes of determining the applicable percentage with respect to paragraph (1)(B), the rate of payment under the insurance policy shall be determined without regard to whether any qualifying employees were on family and medical leave during the taxable year.
- [u0144](text/part-010.md#u0144) 70307. Special depreciation allowance for qualified production property: 2 × without regard to  
  > (I) such property was not used in a qualified production activity (determined without regard to the second sentence of subparagraph (D)) by any person at any time during the period beginning on January 1, 2021, and ending on May 12, 2025,
- [u0146](text/part-010.md#u0146) 70309. Spaceports are treated like airports under exempt facility bond rules: 1 × shall not apply  
  > (4) Manufacturing facilities and industrial parks allowed. With respect to spaceports, subsection (c)(2)(E) shall not apply to spaceport property described in paragraph (1)(A).
- [u0154](text/part-011.md#u0154) 70341. Coordination of business interest limitation with interest capitalization provisions: 1 × without regard to  
  > (i) the limitation under paragraph (1) shall apply to business interest without regard to whether the taxpayer would otherwise deduct such business interest or capitalize such business interest under an interest capitalization provision, and
- [u0158](text/part-011.md#u0158) 70353. Restoration of limitation on downward attribution of stock ownership in applying constructive ownership rules: 2 × without regard to  
  > (1) this subpart (other than sections 951A, 951(b), and 957) shall be applied with respect to such shareholder (separately from, and in addition to, the application of this subpart without regard to this section)—
- [u0165](text/part-012.md#u0165) 70411. Tax credit for contributions of individuals to scholarship granting organizations: 1 × exempt from  
  > (i) is described in section 501(c)(3) and exempt from tax under section 501(a), and
- [u0172](text/part-013.md#u0172) 70422. Permanent enhancement of low-income housing tax credit: 1 × shall not apply  
  > (B) Special rule where minimum percent of buildings is financed with tax-exempt bonds subject to volume cap. For purposes of subparagraph (A), paragraph (1) shall not apply to any portion of the credit allowable under subsection (a) with respect to a building if—
- [u0175](text/part-013.md#u0175) 70425. 0.5 percent floor on deduction of contributions made by individuals: 3 × without regard to  
  > (I) 0.5-percent floor. Any charitable contribution otherwise allowable (without regard to this subparagraph) as a deduction under this section shall be allowed only to the extent that the aggregate of such contributions exceeds 0.5 percent of the taxpayer's contribution base for the taxable year. The preceding sentence shall be applied—
- [u0176](text/part-014.md#u0176) 70426. 1-percent floor on deduction of charitable contributions made by corporations: 2 × without regard to  
  > (A) In general. Any charitable contribution otherwise allowable (without regard to this subparagraph) as a deduction under this section for any taxable year, other than any contribution to which subparagraph (B) or (C) applies, shall be allowed only to the extent that the aggregate of such contributions—
- [u0178](text/part-014.md#u0178) 70428. Nonprofit community development activities in remote native villages: 1 × exempt from  
  > (2) all income derived from such subsidiary from such transferred trade or business shall be exempt from taxation under such Code.
- [u0182](text/part-014.md#u0182) 70432. Repeal of revision to de minimis rules for third party network transactions: 1 × shall not apply  
  > (B) Exception if third party network transactions made in prior year were reportable. Subparagraph (A) shall not apply with respect to payments to any participating payee during any calendar year if one or more payments in settlement of third party network transactions made by the payor to the participating payee during the preceding calendar year were reportable payments.
- [u0184](text/part-014.md#u0184) 70434. Treatment of certain qualified sound recording productions: 4 × shall not apply, without regard to  
  > (C) Qualified sound recording production. Paragraph (1) shall not apply to so much of the aggregate cost of any qualified sound recording production, or to so much of the aggregate, cumulative cost of all such qualified sound recording productions in the taxable year, as exceeds $150,000.
- [u0185](text/part-014.md#u0185) 70435. Exclusion of interest on loans secured by rural or agricultural real property: 1 × exempt from  
  > (1) by treating any qualified real estate loan for purposes of subsection (a)(2) thereof as an obligation the interest on which is wholly exempt from the taxes imposed by this subtitle,
- [u0187](text/part-014.md#u0187) 70437. Treatment of capital gains from the sale of certain farmland property: 4 × shall not apply, without regard to  
  > (1) Date for payment of installments. If an election is made under subsection (a), the first installment shall be paid on the due date (determined without regard to any extension of time for filing the return) for the return of tax for the taxable year in which the sale or exchange occurs and each succeeding installment shall be paid on the due date (as so determined) for the return of tax for the taxable year following the taxable year with respect to which t…
- [u0196](text/part-015.md#u0196) 70507. Termination of energy efficient commercial buildings deduction: 1 × shall not apply  
  > (i) Termination. This section shall not apply with respect to property the construction of which begins after June 30, 2026.
- [u0199](text/part-015.md#u0199) 70510. Modifications of zero-emission nuclear power production credit: 1 × without regard to  
  > (B) Other prohibited foreign entities. No credit shall be determined under subsection (a) for any taxable year beginning after the date which is 2 years after the date of enactment of this paragraph if the taxpayer is a foreign-influenced entity (as defined in section 7701(a)(51)(D), without regard to clause (i)(II) thereof).
- [u0201](text/part-016.md#u0201) 70512. Termination and restrictions on clean electricity production credit: 13 × shall not apply, without regard to  
  > (A) In general. This section shall not apply with respect to any applicable facility placed in service after December 31, 2027.
- [u0202](text/part-017.md#u0202) 70513. Termination and restrictions on clean electricity investment credit: 9 × shall not apply, without regard to  
  > (A) In general. This section shall not apply to any qualified property placed in service by the taxpayer after December 31, 2027, which is part of an applicable facility.
- [u0203](text/part-017.md#u0203) 70514. Phase-out and restrictions on advanced manufacturing production credit: 4 × shall not apply, without regard to  
  > (I) the amount determined under paragraph (1) with respect to such mineral, as determined without regard to this subparagraph, multiplied by
- [u0205](text/part-017.md#u0205) 70521. Extension and modification of clean fuel production credit: 4 × shall not apply, without regard to  
  > (4) Coordination of credits. With respect to any gallon of sustainable aviation fuel in a qualified mixture, this subsection shall not apply to any such gallon for which a credit under section 45Z is allowable (as determined without regard to subsection (a)(1)(A) of such section).
- [u0206](text/part-017.md#u0206) 70522. Restrictions on carbon oxide sequestration credit: 1 × without regard to  
  > (B) a foreign-influenced entity (as defined in section 7701(a)(51)(D), determined without regard to clause (i)(II) thereof).
- [u0208](text/part-017.md#u0208) 70524. Income from hydrogen storage, carbon capture, advanced nuclear, hydropower, and geothermal energy added to qualifying income of certain publicly traded partnerships: 2 × without regard to  
  > (iii) in the case of a qualified facility (as defined in section 45Q(d), without regard to any date by which construction of the facility or equipment is required to begin) not less than 50 percent of the total carbon oxide production of which is qualified carbon oxide (as defined in section 45Q(c))—
- [u0209](text/part-017.md#u0209) 70525. Allow for payments to certain individuals who dye fuel: 1 × exempt from  
  > (B) which is exempt from taxation under section 4082(a).
- [u0214](text/part-018.md#u0214) 70604. Excise tax on certain remittance transfers: 2 × shall not apply, without regard to  
  > (d) Nonapplication to certain noncash remittance transfers. Subsection (a) shall not apply to any remittance transfer for which the funds being transferred are—
- [u0215](text/part-018.md#u0215) 70605. Enforcement provisions with respect to COVID-related employee retention credits: 1 × shall not apply  
  > (3) Restriction to documents used in connection with returns or claims for refund. Paragraph (1) shall not apply with respect to any COVID–ERTC document unless such document constitutes, or relates to, a return or claim for refund.
- [u0220](text/part-018.md#u0220) 71103. Reducing duplicate enrollment under the Medicaid and CHIP programs: 8 × waiver  
  > (A) beginning not later than January 1, 2027, in the case of 1 of the 50 States and the District of Columbia, for a process to regularly obtain address information for individuals enrolled under such plan (or a waiver of such plan) in accordance with subsection (vv); and
- [u0221](text/part-018.md#u0221) 71104. Ensuring deceased individuals do not remain enrolled: 5 × waiver  
  > …not less frequently than quarterly, review the Death Master File (as such term is defined in section 203(d) of the Bipartisan Budget Act of 2013) or a successor system that provides such information needed to determine whether any individuals enrolled for medical assistance under the State plan (or waiver of such plan) are deceased.
- [u0223](text/part-018.md#u0223) 71106. Payment reduction related to certain erroneous excess payments under Medicaid: 2 × waived, waiver  
  > (ii) The amount waived under clause (i) for a fiscal year may not exceed an amount equal to the erroneous excess payments for medical assistance described in subparagraph (D)(i)(II) made for such fiscal year that exceed the allowable error rate of 0.03.
- [u0224](text/part-018.md#u0224) 71107. Eligibility redeterminations: 3 × shall not apply, waiver  
  > (i) In general. Subject to clause (ii), with respect to redeterminations of eligibility for medical assistance under a State plan (or waiver of such plan) scheduled on or after the first day of the first quarter that begins after December 31, 2026, a State shall make such a redetermination once every 6 months for the following individuals:
- [u0225](text/part-018.md#u0225) 71108. Revising home equity limit for determining eligibility for long-term care services under the Medicaid program: 1 × without regard to  
  > (ii) A State may elect, without regard to the requirements of section 1902(a)(1) (relating to statewideness) and section 1902(a)(10)(B) (relating to comparability), to apply subparagraph (A), in the case of an individual’s home that is not described in clause (i), by substituting for the amount specified in such subparagraph, an amount tha…
- [u0229](text/part-019.md#u0229) 71112. Reducing State Medicaid costs: 1 × waiver  
  > …ndividual for any period prior to the month in which the individual made application for such assistance (or application was made on behalf of the individual), provide that such assistance is not made available to such individual for items and services included under the State child health plan (or waiver of such plan) that are furnished before the second month preceding the month in which such individual made application (or application was made on behalf of such individual) for assistance.
- [u0230](text/part-019.md#u0230) 71113. Federal payments to prohibited entities: 2 × exempt from, waiver  
  > (a) In general. No Federal funds that are considered direct spending and provided to carry out a State plan under title XIX of the Social Security Act or a waiver of such a plan shall be used to make payments to a prohibited entity for items and services furnished during the 1-year period beginning on the date of the enactment of this Act, including any payments made directly to the prohibited entity or under a contract or other arrangement between a State a…
- [u0232](text/part-019.md#u0232) 71115. Provider taxes: 1 × waiver  
  > (I) Expansion State. The term expansion State means a State that, beginning on January 1, 2014, or on any date thereafter, elects to provide medical assistance to all individuals described in section 1902(a)(10)(A)(i)(VIII) under the State plan under this title or under a waiver of such plan.
- [u0233](text/part-019.md#u0233) 71116. State directed payments: 3 × waiver  
  > …the Social Security Act (42 U.S.C. 1396a(a)(10)(A)(i)(VIII)) that is equivalent to minimum essential coverage (as described in section 5000A(f)(1)(A) of the Internal Revenue Code of 1986 and determined in accordance with standards prescribed by the Secretary in regulations) under the State plan (or waiver of such plan) of such State under title XIX of such Act, 100 percent of the specified total published Medicare payment rate (or, in the absence of a specified total published Medicare payment rate, the payment rate under a Medicaid State plan (or under a waiver of such plan)); or
- [u0234](text/part-019.md#u0234) 71117. Requirements regarding waiver of uniform tax requirement for Medicaid provider tax: 1 × waiver  
  > 71117. Requirements regarding waiver of uniform tax requirement for Medicaid provider tax.
- [u0235](text/part-019.md#u0235) 71118. Requiring budget neutrality for Medicaid demonstration projects under section 1115: 1 × waiver  
  > … subsection (a) to promote the objectives of title XIX in a State (in this subsection referred to as a “Medicaid demonstration project”) unless the Chief Actuary for the Centers for Medicare & Medicaid Services certifies that such project, or, in the case of a renewal, the duration of the preceding waiver, is not expected to result in an increase in the amount of Federal expenditures compared to the amount that such expenditures would otherwise be in the absence of such project. For purposes of this subsection, expenditures for the coverage of populations and services that the State could have other…
- [u0236](text/part-020.md#u0236) 71119. Requirement for States to establish Medicaid community engagement requirements for certain individuals: 20 × exempt from, shall not be subject to, waived, waiver  
  > (1) In general. Except as provided in paragraph (11), beginning not later than the first day of the first quarter that begins after December 31, 2026, or, at the option of the State under a waiver or demonstration project under section 1115 or the State plan, such earlier date as the State may specify, subject to the succeeding provisions of this subsection, a State shall provide, as a condition of eligibility for medical assistance for an applicable individual, that such individual is requi…
- [u0237](text/part-020.md#u0237) 71120. Modifying cost sharing requirements for certain expansion individuals under the Medicaid program: 1 × waiver  
  > (B) is described in such subsection and otherwise enrolled under a waiver of the State plan that provides coverage that is equivalent to minimum essential coverage (as described in section 5000A(f)(1)(A) of the Internal Revenue Code of 1986 and determined in accordance with standards prescribed by the Secretary in regulations) to all individuals described in section 1902…
- [u0238](text/part-020.md#u0238) 71121. Making certain adjustments to coverage of home or community-based services under Medicaid: 20 × waiver  
  > (A) In general. Beginning July 1, 2028, notwithstanding paragraph (1), the Secretary may approve a waiver that is standalone from any other waiver approved under this subsection to include as medical assistance under the State plan of such State payment for part or all of the cost of home or community-based services (other than room and board (as described in paragraph (1))) approved by the Secretary w…
- [u0244](text/part-021.md#u0244) 71303. Requiring verification of eligibility for premium tax credit: 2 × waive, waiver  
  > (E) Waiver for certain special enrollment periods. The Secretary may waive the application of subparagraph (A) in the case of an individual who enrolls in a qualified health plan through an Exchange for 1 or more months of the taxable year during a special enrollment period provided by the Exchange on the basis of a change in the family size of the individual.
- [u0249](text/part-021.md#u0249) 71308. Treatment of direct primary care service arrangements: 2 × without regard to  
  > …ent means, with respect to any individual, an arrangement under which such individual is provided medical care (as defined in section 213(d)) consisting solely of primary care services provided by primary care practitioners (as defined in section 1833(x)(2)(A) of the Social Security Act, determined without regard to clause (ii) thereof), if the sole compensation for such care is a fixed periodic fee.
- [u0250](text/part-021.md#u0250) 71401. Rural Health Transformation Program: 1 × waiver  
  > …ibutable to an intergovernmental transfer, certified public expenditure, or any other expenditure to finance the non-Federal share of expenditures required under any provision of law, including under the State plan established under this title, the State plan established under title XIX, or under a waiver of such plans; and
- [u0254](text/part-022.md#u0254) 81001. Establishment of loan limits for graduate and professional students and parent borrowers; termination of graduate and professional PLUS loans: 3 × shall not apply, without regard to  
  > …ph (8) and notwithstanding any provision of this part or part B, beginning on July 1, 2026, for each dependent student, the total maximum aggregate amount of Federal Direct PLUS loans that may be borrowed on behalf of that dependent student by all parents of that dependent student shall be $65,000, without regard to any amounts repaid, forgiven, canceled, or otherwise discharged on any such loan.
- [u0276](text/part-024.md#u0276) 90101. FEHB improvements: 1 × shall not be subject to  
  > (1) in subsection (a)(2), by inserting before the period at the end the following: “, except that the amounts required to be set aside under subsection (b)(2) shall not be subject to the limitations that may be specified annually by Congress”; and
- [u0280](text/part-024.md#u0280) 100002. Asylum fee: 2 × waived, waiver  
  > (e) No fee waiver. Fees required to be paid under this section shall not be waived or reduced.
- [u0281](text/part-024.md#u0281) 100003. Employment authorization document fees: 6 × waived, waiver  
  > (5) No fee waiver. Fees required to be paid under this subsection shall not be waived or reduced.
- [u0282](text/part-024.md#u0282) 100004. Immigration parole fee: 3 × shall not be subject to, waived, waiver  
  > (b) Exceptions. An alien shall not be subject to the fee otherwise required under subsection (a) if the alien establishes, to the satisfaction of the Secretary of Homeland Security, on an individual, case-by-case basis, that the alien is being paroled because—
- [u0284](text/part-024.md#u0284) 100006. Temporary protected status fee: 2 × waived, waiver  
  > (iv) No fee waiver. Fees required to be paid under this subparagraph shall not be waived or reduced.
- [u0285](text/part-024.md#u0285) 100007. Visa integrity fee: 2 × waived, waiver  
  > (5) No fee waiver. Fees required to be paid under this subsection shall not be waived or reduced.
- [u0286](text/part-024.md#u0286) 100008. Form I–94 fee: 2 × waived, waiver  
  > (d) No fee waiver. Fees required to be paid under this section shall not be waived or reduced.
- [u0287](text/part-024.md#u0287) 100009. Annual asylum fee: 2 × waived, waiver  
  > (d) No fee waiver. Fees required to be paid under this section shall not be waived or reduced.
- [u0288](text/part-024.md#u0288) 100010. Fee relating to renewal and extension of employment authorization for parolees: 2 × waived, waiver  
  > (d) No fee waiver. Fees required to be paid under this section shall not be waived or reduced.
- [u0289](text/part-024.md#u0289) 100011. Fee relating to renewal or extension of employment authorization for asylum applicants: 2 × waived, waiver  
  > (d) No fee waiver. Fees required to be paid under this section shall not be waived or reduced.
- [u0290](text/part-024.md#u0290) 100012. Fee relating to renewal and extension of employment authorization for aliens granted temporary protected status: 2 × waived, waiver  
  > (d) No fee waiver. Fees required to be paid under this section shall not be waived or reduced.
- [u0291](text/part-025.md#u0291) 100013. Fees relating to applications for adjustment of status: 5 × shall not apply, waiver  
  > (b) Fee for filing application for waiver of grounds of inadmissibility.
- [u0293](text/part-025.md#u0293) 100015. Electronic Visa Update System fee: 2 × waived, waiver  
  > (d) No fee waiver. Fees required to be paid under this section shall not be waived or reduced.
- [u0294](text/part-025.md#u0294) 100016. Fee for aliens ordered removed in absentia: 3 × shall not apply, waived, waiver  
  > (c) Exception. The fee described in this section shall not apply to any alien who was ordered removed in absentia if such order was rescinded pursuant to section 240(b)(5)(C) (8 U.S.C. 1229a(b)(5)(C)).

## liability_shield (11 hits in 4 units)

- [u0001](text/part-001.md#u0001) 1. Table of contents: 1 × safe harbor  
  > Sec. 71306. Permanent extension of safe harbor for absence of deductible for telehealth services.
- [u0201](text/part-016.md#u0201) 70512. Termination and restrictions on clean electricity production credit: 4 × safe harbor  
  > (iii) Safe harbor tables.
- [u0232](text/part-019.md#u0232) 71115. Provider taxes: 4 × hold harmless  
  > (a) Change in threshold for hold harmless provision of broad-based health care related taxes. Section 1903(w)(4) of the Social Security Act (42 U.S.C. 1396b(w)(4)) is amended—
- [u0247](text/part-021.md#u0247) 71306. Permanent extension of safe harbor for absence of deductible for telehealth services: 2 × safe harbor  
  > 71306. Permanent extension of safe harbor for absence of deductible for telehealth services.

## environment (231 hits in 32 units)

- [u0001](text/part-001.md#u0001) 1. Table of contents: 18 × clean air act, coal, emission, emissions, environmental review, mining, oil and gas  
  > Sec. 40010. Treatment of unobligated funds for alternative fuel and low-emission aviation technology.
- [u0038](text/part-003.md#u0038) 10606. Horticulture: 1 × pesticide  
  > (f) Multiple crop and pesticide use survey. Section 10109(c) of the Agriculture Improvement Act of 2018 (Public Law 115–334; 132 Stat. 4907) is amended by adding at the end the following:
- [u0066](text/part-005.md#u0066) 40010. Treatment of unobligated funds for alternative fuel and low-emission aviation technology: 1 × emission  
  > 40010. Treatment of unobligated funds for alternative fuel and low-emission aviation technology. Out of the amounts made available by section 40007(a) of title IV of Public Law 117–169 (49 U.S.C. 44504 note), any unobligated balances of such amounts are hereby rescinded.
- [u0068](text/part-005.md#u0068) 50101. Onshore oil and gas leasing: 20 × lease sale, lease sales, national environmental policy act, oil and gas  
  > 50101. Onshore oil and gas leasing.
- [u0069](text/part-006.md#u0069) 50102. Offshore oil and gas leasing: 29 × lease sale, lease sales, oil and gas  
  > 50102. Offshore oil and gas leasing.
- [u0071](text/part-006.md#u0071) 50104. Alaska oil and gas leasing: 19 × environmental impact statement, lease sale, lease sales, oil and gas  
  > 50104. Alaska oil and gas leasing.
- [u0072](text/part-006.md#u0072) 50105. National Petroleum Reserve–Alaska: 19 × environmental impact statement, lease sale, lease sales, oil and gas  
  > (1) NPR–A final environmental impact statement. The term NPR–A final environmental impact statement means the final environmental impact statement published by the Bureau of Land Management entitled “National Petroleum Reserve in Alaska Integrated Activity Plan Final Environmental Impact Statement” and dated June 2020, including the errata shee…
- [u0073](text/part-006.md#u0073) 50201. Coal leasing: 14 × coal, environmental review, lease sale, mining  
  > 50201. Coal leasing.
- [u0074](text/part-006.md#u0074) 50202. Coal royalty: 2 × coal  
  > 50202. Coal royalty.
- [u0075](text/part-006.md#u0075) 50203. Leases for known recoverable coal resources: 4 × coal, national monument, national wildlife refuge  
  > 50203. Leases for known recoverable coal resources. Notwithstanding section 2(a)(3)(A) of the Mineral Leasing Act (30 U.S.C. 201(a)(3)(A)) and section 202(a) of the Federal Land Policy and Management Act of 1976 (43 U.S.C. 1712(a)), not later than 90 days after the date of enactment of this Act, the Secretary of the Interior shall make av…
- [u0076](text/part-006.md#u0076) 50204. Authorization to mine Federal coal: 8 × coal, mining, national environmental policy act, nepa  
  > 50204. Authorization to mine Federal coal.
- [u0077](text/part-006.md#u0077) 50301. Timber sales and long-term contracting for the Forest Service and the Bureau of Land Management: 15 × national forest, public lands  
  > (A) Forest plan. The term forest plan means a land and resource management plan prepared by the Secretary for a unit of the National Forest System pursuant to section 6 of the Forest and Rangeland Renewable Resources Planning Act of 1974 (16 U.S.C. 1604).
- [u0078](text/part-006.md#u0078) 50302. Renewable energy fees on Federal land: 10 × national forest, public land, public lands  
  > (3) National Forest System.
- [u0079](text/part-006.md#u0079) 50303. Renewable energy revenue sharing: 10 × national forest, public land, public lands  
  > (A) public land administered by the Secretary; and
- [u0087](text/part-007.md#u0087) 60001. Rescission of funding for clean heavy-duty vehicles: 1 × clean air act  
  > 60001. Rescission of funding for clean heavy-duty vehicles. The unobligated balances of amounts made available to carry out section 132 of the Clean Air Act (42 U.S.C. 7432) are rescinded.
- [u0088](text/part-007.md#u0088) 60002. Repeal of Greenhouse Gas Reduction Fund: 1 × clean air act  
  > 60002. Repeal of Greenhouse Gas Reduction Fund. Section 134 of the Clean Air Act (42 U.S.C. 7434) is repealed and the unobligated balances of amounts made available to carry out that section (as in effect on the day before the date of enactment of this Act) are rescinded.
- [u0089](text/part-007.md#u0089) 60003. Rescission of funding for diesel emissions reductions: 1 × emissions  
  > 60003. Rescission of funding for diesel emissions reductions. The unobligated balances of amounts made available to carry out section 60104 of Public Law 117–169 (136 Stat. 2067) are rescinded.
- [u0092](text/part-007.md#u0092) 60006. Rescission of funding for the low emissions electricity program: 2 × clean air act, emissions  
  > 60006. Rescission of funding for the low emissions electricity program. The unobligated balances of amounts made available to carry out section 135 of the Clean Air Act (42 U.S.C. 7435) are rescinded.
- [u0093](text/part-007.md#u0093) 60007. Rescission of funding for section 211(o) of the Clean Air Act: 1 × clean air act  
  > 60007. Rescission of funding for section 211(o) of the Clean Air Act. The unobligated balances of amounts made available to carry out section 60108 of Public Law 117–169 (136 Stat. 2070) are rescinded.
- [u0098](text/part-007.md#u0098) 60012. Rescission of funding for methane emissions and waste reduction incentive program for petroleum and natural gas systems: 3 × clean air act, emissions  
  > 60012. Rescission of funding for methane emissions and waste reduction incentive program for petroleum and natural gas systems.
- [u0099](text/part-007.md#u0099) 60013. Rescission of funding for greenhouse gas air pollution plans and implementation grants: 1 × clean air act  
  > 60013. Rescission of funding for greenhouse gas air pollution plans and implementation grants. The unobligated balances of amounts made available to carry out section 137 of the Clean Air Act (42 U.S.C. 7437) are rescinded.
- [u0102](text/part-007.md#u0102) 60016. Rescission of funding for environmental and climate justice block grants: 1 × clean air act  
  > 60016. Rescission of funding for environmental and climate justice block grants. The unobligated balances of amounts made available to carry out section 138 of the Clean Air Act (42 U.S.C. 7438) are rescinded.
- [u0109](text/part-007.md#u0109) 60023. Rescission of environmental review implementation funds: 1 × environmental review  
  > 60023. Rescission of environmental review implementation funds. The unobligated balances of amounts made available to carry out section 178 of title 23, United States Code, are rescinded.
- [u0112](text/part-007.md#u0112) 60026. Project sponsor opt-in fees for environmental reviews: 17 × environmental assessment, environmental impact statement, environmental review, national environmental policy act  
  > 60026. Project sponsor opt-in fees for environmental reviews. Title I of the National Environmental Policy Act of 1969 (42 U.S.C. 4331 et seq.) is amended by adding at the end the following:
- [u0136](text/part-008.md#u0136) 70203. No tax on car loan interest: 1 × clean air act  
  > (v) which is treated as a motor vehicle for purposes of title II of the Clean Air Act, and
- [u0139](text/part-010.md#u0139) 70302. Full expensing of domestic research and experimental expenditures: 1 × oil and gas  
  > (2) Exploration expenditures. This section shall not apply to any expenditure paid or incurred for the purpose of ascertaining the existence, location, extent, or quality of any deposit of ore or other mineral (including oil and gas).
- [u0144](text/part-010.md#u0144) 70307. Special depreciation allowance for qualified production property: 1 × comprehensive environmental response  
  > …ced in service date under certain circumstances. The Secretary may extend the date under subparagraph (A)(vii) with respect to any property that meets the requirements of clauses (i) through (vi) of subparagraph (A) if the Secretary determines that an act of God (as defined in section 101(1) of the Comprehensive Environmental Response, Compensation, and Liability Act of 1980) prevents the taxpayer from placing such property in service before such date.
- [u0199](text/part-015.md#u0199) 70510. Modifications of zero-emission nuclear power production credit: 1 × emission  
  > 70510. Modifications of zero-emission nuclear power production credit.
- [u0201](text/part-016.md#u0201) 70512. Termination and restrictions on clean electricity production credit: 4 × emissions, mining  
  > (e) Emissions rates tables. Section 45Y(b)(2)(C) is amended by adding at the end the following new clause:
- [u0203](text/part-017.md#u0203) 70514. Phase-out and restrictions on advanced manufacturing production credit: 10 × coal  
  > (C) Phase out for applicable critical minerals other than metallurgical coal.
- [u0205](text/part-017.md#u0205) 70521. Extension and modification of clean fuel production credit: 12 × emission, emissions  
  > (b) Prohibition on negative emission rates.
- [u0308](text/part-026.md#u0308) 100203. Claims relating to uranium mining: 2 × mining  
  > 100203. Claims relating to uranium mining.

## surveillance (4 hits in 3 units)

- [u0042](text/part-004.md#u0042) 20003. Enhancement of Department of Defense resources for integrated air and missile defense: 1 × intercept  
  > (5) $5,600,000,000 for development of space-based and boost phase intercept capabilities;
- [u0135](text/part-008.md#u0135) 70202. No tax on overtime: 2 × section 702  
  > (A) Statement furnished to secretary. Section 6041(a), as amended by section 70201(e)(1)(A), is amended by inserting “and a separate accounting of any amount of qualified overtime compensation (as defined in section 225(c))” after “occupation of the person receiving such tips”.
- [u0272](text/part-023.md#u0272) 90004. Border security, technology, and screening: 1 × biometric  
  > (4) Necessary expenses, including the deployment of technology, relating to the biometric entry and exit system under section 7208 of the Intelligence Reform and Terrorism Prevention Act of 2004 (8 U.S.C. 1365b).

## funding_rider (4 hits in 4 units)

- [u0270](text/part-023.md#u0270) 90002. U.S. Customs and Border Protection personnel, fleet vehicles, and facilities: 1 × none of the funds made available  
  > (b) Restriction. None of the funds made available by subsection (a) may be used to recruit, hire, or train personnel for the duties of processing coordinators after October 31, 2028.
- [u0272](text/part-023.md#u0272) 90004. Border security, technology, and screening: 1 × none of the funds made available  
  > (b) Restrictions. None of the funds made available under subsection (a) may be used for the procurement or deployment of surveillance towers along the southwest border and northern border that have not been tested and accepted by U.S. Customs and Border Protection to deliver autonomous capabilities.
- [u0273](text/part-023.md#u0273) 90005. State and local assistance: 1 × none of the funds made available  
  > (2) Terms and Conditions. None of the funds made available under subparagraph (B) or (C) of paragraph (1) shall be subject to the requirements of section 2004(e)(1) or section 2008(a)(12) of the Homeland Security Act of 2002 (6 U.S.C. 605(e)(1), 609(a)(12)).
- [u0300](text/part-026.md#u0300) 100054. Appropriation for the Department of Justice: 1 × no funds made available  
  > (B) Limitations. No funds made available under this subsection shall be made available to community violence intervention and prevention initiative programs.

## sunset_or_repeal (56 hits in 45 units)

- [u0010](text/part-002.md#u0010) 10201. Rescission of amounts for forestry: 1 × rescinded  
  > 10201. Rescission of amounts for forestry. The unobligated balances of amounts appropriated by the following provisions of Public Law 117–169 are rescinded:
- [u0033](text/part-003.md#u0033) 10601. Conservation: 1 × rescinded  
  > (g) Rescission. The unobligated balances of amounts appropriated by section 21001(a) of Public Law 117–169 (136 Stat. 2015) are rescinded.
- [u0054](text/part-004.md#u0054) 30002. Rescission of funds for Green and Resilient Retrofit Program for Multifamily Housing: 1 × rescinded  
  > …een and Resilient Retrofit Program for Multifamily Housing. The unobligated balances of amounts made available under section 30002(a) of the Act entitled “An Act to provide for reconciliation pursuant to title II of S. Con. Res. 14”, approved August 16, 2022 (Public Law 117–169; 136 Stat. 2027) are rescinded.
- [u0064](text/part-005.md#u0064) 40008. Rescission of certain amounts for the National Oceanic and Atmospheric Administration: 1 × rescinded  
  > 40008. Rescission of certain amounts for the National Oceanic and Atmospheric Administration. Any unobligated balances of amounts appropriated or otherwise made available by sections 40001, 40002, 40003, and 40004 of Public Law 117–169 (136 Stat. 2028) are hereby rescinded.
- [u0066](text/part-005.md#u0066) 40010. Treatment of unobligated funds for alternative fuel and low-emission aviation technology: 1 × rescinded  
  > 40010. Treatment of unobligated funds for alternative fuel and low-emission aviation technology. Out of the amounts made available by section 40007(a) of title IV of Public Law 117–169 (49 U.S.C. 44504 note), any unobligated balances of such amounts are hereby rescinded.
- [u0067](text/part-005.md#u0067) 40011. Rescission of amounts appropriated to Public Wireless Supply Chain Innovation Fund: 1 × rescinded  
  > 40011. Rescission of amounts appropriated to Public Wireless Supply Chain Innovation Fund. Of the unobligated balances of amounts made available under section 106(a) of the CHIPS Act of 2022 (Public Law 117–167; 136 Stat. 1392), $850,000,000 are permanently rescinded.
- [u0068](text/part-005.md#u0068) 50101. Onshore oil and gas leasing: 2 × is repealed  
  > (1) Onshore oil and gas royalty rates. Subsection (a) of section 50262 of Public Law 117–169 (136 Stat. 2056) is repealed, and any provision of law amended or repealed by that subsection is restored or revived as if that subsection had not been enacted into law.
- [u0069](text/part-006.md#u0069) 50102. Offshore oil and gas leasing: 1 × is repealed  
  > (1) Repeal. Section 50261 of Public Law 117–169 (136 Stat. 2056) is repealed, and any provision of law amended or repealed by that section is restored or revived as if that section had not been enacted into law.
- [u0070](text/part-006.md#u0070) 50103. Royalties on extracted methane: 1 × is repealed  
  > 50103. Royalties on extracted methane. Section 50263 of Public Law 117–169 (30 U.S.C. 1727) is repealed.
- [u0080](text/part-006.md#u0080) 50304. Rescission of National Park Service and Bureau of Land Management funds: 1 × rescinded  
  > 50304. Rescission of National Park Service and Bureau of Land Management funds. There are rescinded the unobligated balances of amounts made available by the following sections of Public Law 117–169 (commonly known as the “Inflation Reduction Act of 2022”) (136 Stat. 1818):
- [u0082](text/part-006.md#u0082) 50401. Strategic Petroleum Reserve: 1 × is repealed  
  > (c) Repeal of strategic petroleum reserve drawdown and sale mandate. Section 20003 of Public Law 115–97 (42 U.S.C. 6241 note) is repealed.
- [u0083](text/part-006.md#u0083) 50402. Repeals; rescissions: 3 × is repealed, rescinded  
  > (a) Repeal and rescission. Section 50142 of Public Law 117–169 (136 Stat. 2044) (commonly known as the “Inflation Reduction Act of 2022”) is repealed and the unobligated balance of amounts made available under that section (as in effect on the day before the date of enactment of this Act) is rescinded.
- [u0087](text/part-007.md#u0087) 60001. Rescission of funding for clean heavy-duty vehicles: 1 × rescinded  
  > 60001. Rescission of funding for clean heavy-duty vehicles. The unobligated balances of amounts made available to carry out section 132 of the Clean Air Act (42 U.S.C. 7432) are rescinded.
- [u0088](text/part-007.md#u0088) 60002. Repeal of Greenhouse Gas Reduction Fund: 2 × is repealed, rescinded  
  > 60002. Repeal of Greenhouse Gas Reduction Fund. Section 134 of the Clean Air Act (42 U.S.C. 7434) is repealed and the unobligated balances of amounts made available to carry out that section (as in effect on the day before the date of enactment of this Act) are rescinded.
- [u0089](text/part-007.md#u0089) 60003. Rescission of funding for diesel emissions reductions: 1 × rescinded  
  > 60003. Rescission of funding for diesel emissions reductions. The unobligated balances of amounts made available to carry out section 60104 of Public Law 117–169 (136 Stat. 2067) are rescinded.
- [u0090](text/part-007.md#u0090) 60004. Rescission of funding to address air pollution: 1 × rescinded  
  > 60004. Rescission of funding to address air pollution. The unobligated balances of amounts made available to carry out section 60105 of Public Law 117–169 (136 Stat. 2067) are rescinded.
- [u0091](text/part-007.md#u0091) 60005. Rescission of funding to address air pollution at schools: 1 × rescinded  
  > 60005. Rescission of funding to address air pollution at schools. The unobligated balances of amounts made available to carry out section 60106 of Public Law 117–169 (136 Stat. 2069) are rescinded.
- [u0092](text/part-007.md#u0092) 60006. Rescission of funding for the low emissions electricity program: 1 × rescinded  
  > 60006. Rescission of funding for the low emissions electricity program. The unobligated balances of amounts made available to carry out section 135 of the Clean Air Act (42 U.S.C. 7435) are rescinded.
- [u0093](text/part-007.md#u0093) 60007. Rescission of funding for section 211(o) of the Clean Air Act: 1 × rescinded  
  > 60007. Rescission of funding for section 211(o) of the Clean Air Act. The unobligated balances of amounts made available to carry out section 60108 of Public Law 117–169 (136 Stat. 2070) are rescinded.
- [u0094](text/part-007.md#u0094) 60008. Rescission of funding for implementation of the American Innovation and Manufacturing Act: 1 × rescinded  
  > 60008. Rescission of funding for implementation of the American Innovation and Manufacturing Act. The unobligated balances of amounts made available to carry out section 60109 of Public Law 117–169 (136 Stat. 2071) are rescinded.
- [u0095](text/part-007.md#u0095) 60009. Rescission of funding for enforcement technology and public information: 1 × rescinded  
  > 60009. Rescission of funding for enforcement technology and public information. The unobligated balances of amounts made available to carry out section 60110 of Public Law 117–169 (136 Stat. 2071) are rescinded.
- [u0096](text/part-007.md#u0096) 60010. Rescission of funding for greenhouse gas corporate reporting: 1 × rescinded  
  > 60010. Rescission of funding for greenhouse gas corporate reporting. The unobligated balances of amounts made available to carry out section 60111 of Public Law 117–169 (136 Stat. 2072) are rescinded.
- [u0097](text/part-007.md#u0097) 60011. Rescission of funding for environmental product declaration assistance: 1 × rescinded  
  > 60011. Rescission of funding for environmental product declaration assistance. The unobligated balances of amounts made available to carry out section 60112 of Public Law 117–169 (42 U.S.C. 4321 note; 136 Stat. 2072) are rescinded.
- [u0098](text/part-007.md#u0098) 60012. Rescission of funding for methane emissions and waste reduction incentive program for petroleum and natural gas systems: 1 × rescinded  
  > (a) Rescission. The unobligated balances of amounts made available to carry out subsections (a) and (b) of section 136 of the Clean Air Act (42 U.S.C. 7436) are rescinded.
- [u0099](text/part-007.md#u0099) 60013. Rescission of funding for greenhouse gas air pollution plans and implementation grants: 1 × rescinded  
  > 60013. Rescission of funding for greenhouse gas air pollution plans and implementation grants. The unobligated balances of amounts made available to carry out section 137 of the Clean Air Act (42 U.S.C. 7437) are rescinded.
- [u0100](text/part-007.md#u0100) 60014. Rescission of funding for environmental protection agency efficient, accurate, and timely reviews: 1 × rescinded  
  > 60014. Rescission of funding for environmental protection agency efficient, accurate, and timely reviews. The unobligated balances of amounts made available to carry out section 60115 of Public Law 117–169 (136 Stat. 2077) are rescinded.
- [u0101](text/part-007.md#u0101) 60015. Rescission of funding for low-embodied carbon labeling for construction materials: 1 × rescinded  
  > 60015. Rescission of funding for low-embodied carbon labeling for construction materials. The unobligated balances of amounts made available to carry out section 60116 of Public Law 117–169 (42 U.S.C. 4321 note; 136 Stat. 2077) are rescinded.
- [u0102](text/part-007.md#u0102) 60016. Rescission of funding for environmental and climate justice block grants: 1 × rescinded  
  > 60016. Rescission of funding for environmental and climate justice block grants. The unobligated balances of amounts made available to carry out section 138 of the Clean Air Act (42 U.S.C. 7438) are rescinded.
- [u0103](text/part-007.md#u0103) 60017. Rescission of funding for ESA recovery plans: 1 × rescinded  
  > 60017. Rescission of funding for ESA recovery plans. The unobligated balances of amounts made available to carry out section 60301 of Public Law 117–169 (136 Stat. 2079) are rescinded.
- [u0104](text/part-007.md#u0104) 60018. Rescission of funding for environmental and climate data collection: 1 × rescinded  
  > 60018. Rescission of funding for environmental and climate data collection. The unobligated balances of amounts made available to carry out section 60401 of Public Law 117–169 (136 Stat. 2079) are rescinded.
- [u0105](text/part-007.md#u0105) 60019. Rescission of neighborhood access and equity grant program: 1 × rescinded  
  > 60019. Rescission of neighborhood access and equity grant program. The unobligated balances of amounts made available to carry out section 177 of title 23, United States Code, are rescinded.
- [u0106](text/part-007.md#u0106) 60020. Rescission of funding for Federal building assistance: 1 × rescinded  
  > 60020. Rescission of funding for Federal building assistance. The unobligated balances of amounts made available to carry out section 60502 of Public Law 117–169 (136 Stat. 2083) are rescinded.
- [u0107](text/part-007.md#u0107) 60021. Rescission of funding for low-carbon materials for Federal buildings: 1 × rescinded  
  > 60021. Rescission of funding for low-carbon materials for Federal buildings. The unobligated balances of amounts made available to carry out section 60503 of Public Law 117–169 (136 Stat. 2083) are rescinded.
- [u0108](text/part-007.md#u0108) 60022. Rescission of funding for GSA emerging and sustainable technologies: 1 × rescinded  
  > 60022. Rescission of funding for GSA emerging and sustainable technologies. The unobligated balances of amounts made available to carry out section 60504 of Public Law 117–169 (136 Stat. 2083) are rescinded.
- [u0109](text/part-007.md#u0109) 60023. Rescission of environmental review implementation funds: 1 × rescinded  
  > 60023. Rescission of environmental review implementation funds. The unobligated balances of amounts made available to carry out section 178 of title 23, United States Code, are rescinded.
- [u0110](text/part-007.md#u0110) 60024. Rescission of low-carbon transportation materials grants: 1 × rescinded  
  > 60024. Rescission of low-carbon transportation materials grants. The unobligated balances of amounts made available to carry out section 179 of title 23, United States Code, are rescinded.
- [u0129](text/part-008.md#u0129) 70116. Extension and enhancement of savers credit allowed for ABLE contributions: 1 × is repealed  
  > (2) Coordination with SECURE 2.0 Act of 2022 amendment. Paragraph (1) of section 103(e) of the SECURE 2.0 Act of 2022 is repealed, and the Internal Revenue Code of 1986 shall be applied and administered as though such paragraph were never enacted.
- [u0171](text/part-013.md#u0171) 70421. Permanent renewal and enhancement of opportunity zones: 6 × sunset, termination date  
  > (1) Determination period. Section 1400Z-1(c)(2)(B) is amended by striking “beginning on the date of the enactment of the Tax Cuts and Jobs Act” and inserting “beginning on the decennial determination date”.
- [u0210](text/part-017.md#u0210) 70531. Modifications to de minimis entry privilege for commercial shipments: 1 × is repealed  
  > (2) Conforming repeal. Subsection (c) of such section 321, as added by subsection (a) of this section, is repealed.
- [u0255](text/part-022.md#u0255) 82001. Loan repayment: 2 × is repealed, sunset  
  > (A) Sunset of repayment plans available before July 1, 2026. Paragraphs (1) through (4) of this subsection shall only apply to loans made under this part before July 1, 2026.
- [u0256](text/part-022.md#u0256) 82002. Deferment; forbearance: 2 × sunset  
  > (a) Sunset of economic hardship and unemployment deferments. Section 455(f) of the Higher Education Act of 1965 (20 U.S.C. 1087e(f)) is amended—
- [u0260](text/part-023.md#u0260) 83001. Eligibility: 1 × sunset  
  > (2) Sunset. Section 401(b)(1)(D) of the Higher Education Act of 1965 (20 U.S.C. 1070a(b)(1)(D)) is amended—
- [u0294](text/part-025.md#u0294) 100016. Fee for aliens ordered removed in absentia: 1 × rescinded  
  > (c) Exception. The fee described in this section shall not apply to any alien who was ordered removed in absentia if such order was rescinded pursuant to section 240(b)(5)(C) (8 U.S.C. 1229a(b)(5)(C)).
- [u0298](text/part-026.md#u0298) 100052. Appropriation for U.S. Immigration and Customs Enforcement: 1 × termination date  
  > (i) the commencement and termination dates of the required service period (or provisions for the determination of such dates);
- [u0303](text/part-026.md#u0303) 100057. Appropriation for the United States Secret Service: 1 × termination date  
  > (A) the commencement and termination dates of the required service period (or provisions for the determination of such dates);

## named_beneficiary (12 hits in 7 units)

- [u0022](text/part-002.md#u0022) 10312. Sugar program updates: 2 × credit corporation  
  > (b) Adjustments to Commodity Credit Corporation storage rates. Section 167 of the Federal Agriculture Improvement and Reform Act of 1996 (7 U.S.C. 7287) is amended—
- [u0032](text/part-003.md#u0032) 10507. Poultry insurance pilot program: 1 × the corporation  
  > (2) Stakeholder engagement. The Corporation shall engage with poultry industry stakeholders in establishing the pilot program under paragraph (1).
- [u0033](text/part-003.md#u0033) 10601. Conservation: 1 × credit corporation  
  > (a) Availability of funding. Of the funds of the Commodity Credit Corporation, the Secretary shall use to carry out the program, to the maximum extent practicable—
- [u0034](text/part-003.md#u0034) 10602. Supplemental agricultural trade promotion program: 1 × credit corporation  
  > (b) Funding. Of the funds of the Commodity Credit Corporation, the Secretary of Agriculture shall make available to carry out this section $285,000,000 for fiscal year 2027 and each fiscal year thereafter.
- [u0036](text/part-003.md#u0036) 10604. Research: 4 × credit corporation  
  > (iv) Further funding. Not later than 30 days after the date of enactment of this clause, of the funds of the Commodity Credit Corporation, the Secretary shall transfer to the Foundation to carry out this section $37,000,000, to remain available until expended.
- [u0038](text/part-003.md#u0038) 10606. Horticulture: 1 × credit corporation  
  > (3) Further mandatory funding. Of the funds of the Commodity Credit Corporation, the Secretary shall use to carry out this section $5,000,000 for fiscal year 2026, to remain available until expended.
- [u0039](text/part-003.md#u0039) 10607. Miscellaneous: 2 × credit corporation  
  > (C) Fiscal years 2026 through 2030. Of the funds of the Commodity Credit Corporation, the Secretary shall make available to carry out this section $233,000,000 for each of fiscal years 2026 through 2030, of which—

## definition_carveout (42 hits in 27 units)

- [u0003](text/part-001.md#u0003) 10102. Modifications to SNAP work requirements for able-bodied adults: 2 × does not include  
  > (ii) Exclusions. The term noncontiguous State does not include Guam or the Virgin Islands of the United States.
- [u0028](text/part-003.md#u0028) 10503. Administrative and operating expense adjustments: 1 × does not include  
  > (II) does not include a contract for—
- [u0058](text/part-005.md#u0058) 40002. Spectrum auctions: 1 × does not include  
  > (B) does not include—
- [u0075](text/part-006.md#u0075) 50203. Leases for known recoverable coal resources: 1 × shall not include  
  > …s after the date of enactment of this Act, the Secretary of the Interior shall make available for lease known recoverable coal resources of not less than 4,000,000 additional acres on Federal land located in the 48 contiguous States and Alaska subject to the jurisdiction of the Secretary, but which shall not include any Federal land within—
- [u0077](text/part-006.md#u0077) 50301. Timber sales and long-term contracting for the Forest Service and the Bureau of Land Management: 1 × does not include  
  > (ii) Exclusions. The term National Forest System does not include any forest reserve not created from the public domain.
- [u0078](text/part-006.md#u0078) 50302. Renewable energy fees on Federal land: 1 × does not include  
  > (B) Exclusion. The term National Forest System does not include any forest reserve not created from the public domain.
- [u0079](text/part-006.md#u0079) 50303. Renewable energy revenue sharing: 1 × does not include  
  > (B) Exclusion. The term National Forest System does not include any forest reserve not created from the public domain.
- [u0132](text/part-008.md#u0132) 70119. Extension and modification of exclusion from gross income of student loans discharged on account of death or disability: 1 × does not include  
  > (A) In general. In the case of an individual, gross income does not include any amount which (but for this subsection) would be includible in gross income for such taxable year by reason of the discharge (in whole or in part) of any loan described in subparagraph (B), if such discharge was—
- [u0134](text/part-008.md#u0134) 70201. No tax on tips: 1 × shall not include  
  > (2) Exclusions. Such term shall not include any amount received by an individual unless—
- [u0135](text/part-008.md#u0135) 70202. No tax on overtime: 1 × shall not include  
  > (2) Exclusions. Such term shall not include any qualified tip (as defined in section 224(d)).
- [u0136](text/part-008.md#u0136) 70203. No tax on car loan interest: 4 × shall not include  
  > (A) In general. In the case of taxable years beginning after December 31, 2024, and before January 1, 2029, for purposes of this subsection the term personal interest shall not include qualified passenger vehicle loan interest.
- [u0137](text/part-009.md#u0137) 70204. Trump accounts and contribution pilot program: 4 × does not include, shall not include  
  > Such term shall not include any industry or sector-specific index, but may include an index based on market capitalization.
- [u0141](text/part-010.md#u0141) 70304. Extension and enhancement of paid family and medical leave credit: 1 × shall not include  
  > (ii) Substantial and legitimate business reason. For purposes of clause (i), the term substantial and legitimate business reason shall not include the operation of a separate line of business, the rate of wages or category of jobs for employees (or any similar basis), or the application of State or local laws relating to family and medical leave, but may include the grouping of employees of a common law employer.
- [u0144](text/part-010.md#u0144) 70307. Special depreciation allowance for qualified production property: 3 × shall not include  
  > (C) Exclusion of office space, etc. The term qualified production property shall not include that portion of any nonresidential real property which is used for offices, administrative services, lodging, parking, sales activities, research activities, software development or engineering activities, or other functions unrelated to the manufacturing, production, or refining of tangible person…
- [u0154](text/part-011.md#u0154) 70341. Coordination of business interest limitation with interest capitalization provisions: 1 × shall not include  
  > (b) Certain capitalized interest not treated as business interest. Section 163(j)(5) is amended by adding at the end the following new sentence: “Such term shall not include any interest which is capitalized under section 263(g) or 263A(f).”.
- [u0165](text/part-012.md#u0165) 70411. Tax credit for contributions of individuals to scholarship granting organizations: 1 × shall not include  
  > (a) In general. In the case of an individual, gross income shall not include any amounts provided to such individual or any dependent of such individual pursuant to a scholarship for qualified elementary or secondary education expenses of an eligible student which is provided by a scholarship granting organization.
- [u0181](text/part-014.md#u0181) 70431. Expansion of qualified small business stock gain exclusion: 1 × shall not include  
  > (1) In general. In the case of a taxpayer other than a corporation, gross income shall not include—
- [u0185](text/part-014.md#u0185) 70435. Exclusion of interest on loans secured by rural or agricultural real property: 2 × shall not include  
  > (a) In general. Gross income shall not include 25 percent of the interest received by a qualified lender on any qualified real estate loan.
- [u0201](text/part-016.md#u0201) 70512. Termination and restrictions on clean electricity production credit: 1 × shall not include  
  > (E) Material assistance from prohibited foreign entities. The term qualified facility shall not include any facility for which construction begins after December 31, 2025, if the construction of such facility includes any material assistance from a prohibited foreign entity (as defined in section 7701(a)(52)).
- [u0202](text/part-017.md#u0202) 70513. Termination and restrictions on clean electricity investment credit: 2 × shall not include  
  > (6) Material assistance from prohibited foreign entities. The terms qualified facility and qualified interconnection property shall not include any facility or property the construction, reconstruction, or erection of which begins after December 31, 2025, if the construction, reconstruction, or erection of such facility or property includes any material assistance from a prohibited foreign entity (as defined in section 7701(a)(52)).
- [u0203](text/part-017.md#u0203) 70514. Phase-out and restrictions on advanced manufacturing production credit: 1 × shall not include  
  > (C) Material assistance from prohibited foreign entities. In the case of taxable years beginning after the date of enactment of this subparagraph, the term eligible component shall not include any property which includes any material assistance from a prohibited foreign entity (as defined in section 7701(a)(52), as applied by substituting “used in a product sold before January 1, 2027” for “used in a product sold before January 1, 2030” in subparagraph (D)(iv)(II)(bb) thereof).
- [u0215](text/part-018.md#u0215) 70605. Enforcement provisions with respect to COVID-related employee retention credits: 1 × shall not include  
  > (2) Exception for certified professional employer organizations. The term COVID–ERTC promoter shall not include a certified professional employer organization (as defined in section 7705 of the Internal Revenue Code of 1986).
- [u0234](text/part-019.md#u0234) 71117. Requirements regarding waiver of uniform tax requirement for Medicaid provider tax: 1 × excludes  
  > (III) The tax excludes or imposes a lower tax rate on a taxpayer or tax rate group (as so defined) based on or defined by any description that results in the same effect as described in subclause (I) or (II) for a taxpayer or tax rate group. Characteristics that may indicate such type of exclusion include the use of term…
- [u0244](text/part-021.md#u0244) 71303. Requiring verification of eligibility for premium tax credit: 3 × shall not include  
  > (A) In general. The term coverage month shall not include, with respect to any individual covered by a qualified health plan enrolled in through an Exchange, any month beginning before the Exchange verifies, using applicable enrollment information that shall be provided or verified by the applicant, such individual's eligibility—
- [u0245](text/part-021.md#u0245) 71304. Disallowing premium tax credit in case of certain coverage enrolled in during special enrollment period: 1 × shall not include  
  > (iii) Exception in case of certain special enrollment periods. Such term shall not include any plan enrolled in during a special enrollment period provided for by an Exchange—
- [u0249](text/part-021.md#u0249) 71308. Treatment of direct primary care service arrangements: 2 × shall not include  
  > (II) Limitation. With respect to any individual for any month, such term shall not include any arrangement if the aggregate fees for all direct primary care service arrangements (determined without regard to this subclause) with respect to such individual for such month exceed $150 (twice such dollar amount in the case of an individual with any direct primary care service arrangement (as…
- [u0255](text/part-022.md#u0255) 82001. Loan repayment: 2 × does not include  
  > …the adjusted gross income (as such term is defined in section 62 of the Internal Revenue Code of 1986) of the borrower (and the borrower’s spouse, as applicable) for the most recent taxable year, except that, in the case of a married borrower who files a separate Federal income tax return, the term does not include the adjusted gross income of the borrower’s spouse.

## zeroed_out (7 hits in 5 units)

- [u0062](text/part-005.md#u0062) 40006. Corporate average fuel economy civil penalties: 2 × $0.00  
  > (1) in subsection (b), in the matter preceding paragraph (1), by striking “$5” and inserting “$0.00”; and
- [u0186](text/part-014.md#u0186) 70436. Reduction of transfer and manufacturing taxes for certain devices: 2 × $0  
  > (2) $0 for any firearm transferred which is not described in paragraph (1).
- [u0202](text/part-017.md#u0202) 70513. Termination and restrictions on clean electricity investment credit: 1 × inserting “0 percent  
  > (1) in subparagraph (A)(ii), by striking “2 percent” and inserting “0 percent”, and
- [u0237](text/part-020.md#u0237) 71120. Modifying cost sharing requirements for certain expansion individuals under the Medicaid program: 1 × $0  
  > (A) In general. Subject to subparagraph (B) and subsection (j), in the case of a specified individual, the State plan shall, beginning October 1, 2028, provide for the imposition of such deductions, cost sharing, or similar charges determined appropriate by the State (in an amount greater than $0) with respect to certain care, items, or services furnished to such an individual, as determined by the State.
- [u0255](text/part-022.md#u0255) 82001. Loan repayment: 1 × $0  
  > (i) the date on which the outstanding balance of principal and interest due on all of the loans of the borrower that are repaid pursuant to the Repayment Assistance Plan is $0; or
