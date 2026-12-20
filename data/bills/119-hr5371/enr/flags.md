---
date: 2026-12-19
as_of: 2026-12-20
author: tools/bill_scan.py
requested_by: Cole
evidence: [MEASURED]
sources: [https://www.govinfo.gov/content/pkg/BILLS-119hr5371enr/xml/BILLS-119hr5371enr.xml]
note: HR 5371 enr (Enrolled Bill), flag hits; text matches, not judgements
---

# HR 5371 enr (Enrolled Bill): flags

Each hit is a match against a fixed pattern list in tools/bill_scan.py. A hit means "read this unit"; it does not mean the provision is harmful. Every hit, with its surrounding text, is in hits.csv.

559 units, 253 hits, 141 units with at least one hit.

## Read first: units that give special treatment and touch a watched topic

Special treatment: definition_carveout, judicial_review, liability_shield, override, preemption, right_to_sue, secrecy, zeroed_out. Topics: congress_itself, environment, named_beneficiary, surveillance.

- [u0116](text/part-003.md#u0116)  CORPORATIONS (83 words) · named_beneficiary, override
- [u0142](text/part-004.md#u0142)  COMMODITY ASSISTANCE PROGRAM (220 words) · named_beneficiary, override
- [u0152](text/part-005.md#u0152)  LIMITATION ON ADMINISTRATIVE EXPENSES (138 words) · named_beneficiary, override
- [u0163](text/part-005.md#u0163) 711.  (157 words) · named_beneficiary, override
- [u0270](text/part-007.md#u0270) 101. REQUIRING AMOUNTS REMAINING IN SENATORS' OFFICIAL PERSONNEL AND OFFICE EXPENSE ACCOUNT TO BE USED FOR DEFICIT REDUCTION OR TO REDUCE THE FEDERAL DEBT (129 words) · congress_itself, override
- [u0284](text/part-008.md#u0284) 110. REQUIRING AMOUNTS REMAINING IN MEMBERS’ REPRESENTATIONAL ALLOWANCES TO BE USED FOR DEFICIT REDUCTION OR TO REDUCE THE FEDERAL DEBT (136 words) · congress_itself, override
- [u0289](text/part-008.md#u0289) 115. PROHIBITION ON CERTAIN TECHNOLOGY (284 words) · definition_carveout, funding_rider, named_beneficiary
- [u0336](text/part-009.md#u0336) 210. LIMITATION ON COST OF LIVING ADJUSTMENTS FOR MEMBERS (39 words) · congress_itself, override
- [u0339](text/part-009.md#u0339) 213. REQUIRING SENATE NOTIFICATION FOR DISCLOSURE OF SENATE DATA (1878 words) · congress_itself, definition_carveout, liability_shield, override, right_to_sue, surveillance
- [u0504](text/part-013.md#u0504) 5002. Extension of agricultural programs (1009 words) · environment, override

## override (53 hits in 43 units)

- [u0014](text/part-001.md#u0014) 108. : 2 × waive, without regard to  
  > 108. Appropriations made and funds made available by or authority granted pursuant to this Act may be used without regard to the time limitations for submission and approval of apportionments set forth in section 1513 of title 31, United States Code, but nothing in this Act may be construed to waive any other provision of law governing the apportionment of funds.
- [u0020](text/part-001.md#u0020) 114. : 1 × shall not apply  
  > …erence in this Act that was previously designated by the Congress as an emergency requirement pursuant to section 251(b)(2)(A)(i) of the Balanced Budget and Emergency Deficit Control Act of 1985, each provision of law designating each such amount as an emergency requirement pursuant to such section shall not apply.
- [u0026](text/part-001.md#u0026) 120. : 2 × shall not apply, without regard to  
  > (b) Applicability. The prohibition under subsection (a) shall apply to all civilian positions, whether permanent, temporary, full-time, part-time, or intermittent, and without regard to the source of funding for such positions.
- [u0029](text/part-001.md#u0029) 123. : 1 × shall not apply  
  > 123. Any expiration date established by section 235(b) of the Sentencing Reform Act of 1984 (18 U.S.C. 3551 note; Public Law 98–473; 98 Stat. 2032), as such section relates to chapter 311 of title 18, United States Code, and the United States Parole Commission, shall not apply from October 1, 2025, through the date specified in section 106(3) of this Act.
- [u0031](text/part-001.md#u0031) 125. : 1 × shall not apply  
  > 125. Section 3014(a) of title 18, United States Code, shall be applied by substituting the date specified in section 106(3) of this Act for “September 30, 2025”: Provided, That notwithstanding section 119, this section shall take effect on the date of enactment of this Act and shall not apply retroactively.
- [u0088](text/part-002.md#u0088)  SALARIES AND EXPENSES: 2 × shall not apply  
  > …ral Research Service and a condition of the lease shall be that any facility shall be owned, operated, and maintained by the non-Federal entity and shall be removed upon the expiration or termination of the lease agreement: Provided further, That the limitations on alterations contained in this Act shall not apply to modernization or replacement of existing facilities at Beltsville, Maryland: Provided further, That appropriations hereunder shall be available for granting easements at the Beltsville Agricultural Research Center: Provided further, That the foregoing limitations shall not apply to replacement o…
- [u0090](text/part-002.md#u0090)  RESEARCH AND EDUCATION ACTIVITIES: 1 × shall not be subject to  
  > …the purposes, and in the amounts, specified for this account in the table titled “Community Project Funding/Congressionally Directed Spending” in the explanatory statement described in section 4 (in the matter preceding division A of this consolidated Act), to remain available until expended, which shall not be subject to section 6(c) and section 6(d) of the Research Facilities Act (7 U.S.C. 390d): Provided further, That each institution eligible to receive funds under the Evans-Allen program receives no less than $1,000,000: Provided further, That funds for education grants for Alaska Native and Native Hawaiian-ser…
- [u0093](text/part-002.md#u0093)  INTEGRATED ACTIVITIES: 1 × notwithstanding any other provision of law  
  > …ty specified in the table titled “National Institute of Food and Agriculture, Integrated Activities” in the explanatory statement described in section 4 (in the matter preceding division A of this consolidated Act), of which $8,000,000 shall remain available until September 30, 2027: Provided, That notwithstanding any other provision of law, indirect costs shall not be charged against any Extension Implementation Program Area grant awarded under the Crop Protection/Pest Management Program (7 U.S.C. 7626).
- [u0116](text/part-003.md#u0116)  CORPORATIONS: 1 × without regard to  
  > CORPORATIONS. The following corporations and agencies are hereby authorized to make expenditures, within the limits of funds and borrowing authority available to each such corporation or agency and in accord with law, and to make contracts and commitments without regard to fiscal year limitations as provided by section 104 of the Government Corporation Control Act as may be necessary in carrying out the programs set forth in the budget for the current fiscal year for such corporation or agency, except as hereinafter provided.
- [u0121](text/part-003.md#u0121)  (INCLUDING TRANSFERS OF FUNDS): 1 × notwithstanding any other provision of law  
  > …velopment and operation of agricultural cooperatives; and for cooperative agreements; $312,000,000: Provided, That of the amount made available under this heading, no less than $75,000,000, to remain available until expended, shall be used for information technology expenses: Provided further, That notwithstanding any other provision of law, funds appropriated under this heading may be used for advertising and promotional activities that support Rural Development programs: Provided further, That in addition to any other funds appropriated for purposes authorized by section 502(i) of the Housing Act of 1949 (42 U.S.C. 1472(i)), any amo…
- [u0122](text/part-003.md#u0122)  (INCLUDING TRANSFERS OF FUNDS): 1 × waiver  
  > …may charge or adjust any fees to cover the projected cost of such loan guarantees pursuant to the provisions of the Credit Reform Act of 1990 (2 U.S.C. 661 et seq.), and the interest on such loans may not be subsidized: Provided further, That applicants in communities that have a current rural area waiver under section 541 of the Housing Act of 1949 (42 U.S.C. 1490q) shall be treated as living in a rural area for purposes of section 502 guaranteed loans provided under this heading: Provided further, That of the amounts available under this paragraph for section 502 direct loans, no less than $5,000,…
- [u0140](text/part-004.md#u0140)  SPECIAL SUPPLEMENTAL NUTRITION PROGRAM FOR WOMEN, INFANTS, AND CHILDREN (WIC): 1 × waive  
  > …vities that are not fully reimbursed by other Federal Government departments or agencies unless authorized by section 17 of such Act: Provided further, That upon termination of a federally mandated vendor moratorium and subject to terms and conditions established by the Secretary, the Secretary may waive the requirement at 7 CFR 246.12(g)(6) at the request of a State agency.
- [u0142](text/part-004.md#u0142)  COMMODITY ASSISTANCE PROGRAM: 1 × notwithstanding any other provision of law  
  > …, and $10,000,000 shall be for the Farmers’ Market Nutrition Program, as authorized by section 17(m) of the Child Nutrition Act of 1966: Provided, That none of these funds shall be available to reimburse the Commodity Credit Corporation for commodities donated to the program: Provided further, That notwithstanding any other provision of law, effective with funds made available in fiscal year 2026 to support the Seniors Farmers' Market Nutrition Program, as authorized by section 4402 of the Farm Security and Rural Investment Act of 2002, such funds shall remain available through September 30, 2027: Provided further, That of the funds m…
- [u0152](text/part-005.md#u0152)  LIMITATION ON ADMINISTRATIVE EXPENSES: 1 × shall not apply  
  > …E EXPENSES. Not to exceed $106,500,000 (from assessments collected from farm credit institutions, including the Federal Agricultural Mortgage Corporation) shall be obligated during the current fiscal year for administrative expenses as authorized under 12 U.S.C. 2249: Provided, That this limitation shall not apply to expenses associated with receiverships: Provided further, That the agency may exceed this limitation by up to 10 percent with notification to the Committees on Appropriations of both Houses of Congress: Provided further, That the purposes of section 3.7(b)(2)(A)(i) of the Farm Credit Act of 1971…
- [u0154](text/part-005.md#u0154) 702. : 1 × shall not apply  
  > …e amounts reserved shall be available for obligation unless the Secretary submits written notification of the obligation to the Committees on Appropriations of both Houses of Congress: Provided further, That the limitations on the obligation of funds pending notification to Congressional Committees shall not apply to any obligation that, as determined by the Secretary, is necessary to respond to a declared state of emergency that significantly impacts the operations of the National Finance Center; or to evacuate employees of the National Finance Center to a safe haven to continue operations of the National F…
- [u0158](text/part-005.md#u0158) 706. : 1 × notwithstanding any other provision of law  
  > … may be used to acquire new information technology systems or significant upgrades, as determined by the Office of the Chief Information Officer, without the approval of the Chief Information Officer and the concurrence of the Executive Information Technology Investment Review Board: Provided, That notwithstanding any other provision of law, none of the funds appropriated or otherwise made available by this Act may be transferred to the Office of the Chief Information Officer without written notification to and the prior approval of the Committees on Appropriations of both Houses of Congress: Provided further, That notwithstanding sec…
- [u0160](text/part-005.md#u0160) 708. : 1 × notwithstanding any other provision of law  
  > 708. Notwithstanding any other provision of law, any former Rural Utilities Service borrower that has repaid or prepaid an insured, direct or guaranteed loan under the Rural Electrification Act of 1936, or any not-for-profit utility that is eligible to receive an insured or direct loan under such Act, shall be eligible for assistance under secti…
- [u0163](text/part-005.md#u0163) 711. : 1 × without regard to  
  > (1) such funds shall be available for salaries and related administrative expenses, including technical assistance, associated with the implementation of the program, without regard to the limitation on the total amount of allotments and fund transfers contained in section 11 of the Commodity Credit Corporation Charter Act (15 U.S.C. 714i); and
- [u0183](text/part-006.md#u0183) 731. : 3 × shall not apply, waiver  
  > (b) Subsection (a) shall not apply in any case or category of cases in which the Secretary of Agriculture (in this section referred to as the “Secretary”) or the designee of the Secretary finds that—
- [u0190](text/part-006.md#u0190) 738. : 1 × waive  
  > 738. The Secretary of Agriculture may waive the matching funds requirement under section 412(g) of the Agricultural Research, Extension, and Education Reform Act of 1998 (7 U.S.C. 7632(g)).
- [u0197](text/part-006.md#u0197) 745. : 1 × notwithstanding any other provision of law  
  > 745. Notwithstanding any other provision of law, no funds available to the Department of Agriculture may be used to move any staff office or any agency from the mission area in which it was located on August 1, 2018, to any other mission area or office within the Department in the absence of the enactment of specific legislation affirming such m…
- [u0207](text/part-006.md#u0207) 755. : 1 × exempted from  
  > 755. If services performed by APHIS employees are determined by the Administrator of the Animal and Plant Health Inspection Service to be in response to an animal disease or plant health emergency outbreak, any premium pay that is funded, either directly or through reimbursement, shall be exempted from the aggregate of basic pay and premium pay calculated under section 5547(b)(1) and (2) of title 5, United States Code, and any other provision of law limiting the aggregate amount of premium pay payable on a biweekly or calendar year basis.
- [u0213](text/part-006.md#u0213) 761. : 1 × notwithstanding any other provision of law  
  > 761. Notwithstanding any other provision of law, the acceptable market name of any engineered animal approved prior to the effective date of the National Bioengineered Food Disclosure Standard (February 19, 2019) shall include the words “genetically engineered” prior to the existing acceptable market name.
- [u0270](text/part-007.md#u0270) 101. REQUIRING AMOUNTS REMAINING IN SENATORS' OFFICIAL PERSONNEL AND OFFICE EXPENSE ACCOUNT TO BE USED FOR DEFICIT REDUCTION OR TO REDUCE THE FEDERAL DEBT: 1 × notwithstanding any other provision of law  
  > 101. Notwithstanding any other provision of law, any amounts appropriated under this Act under the heading “SENATE—Contingent Expenses of the Senate—senators’ official personnel and office expense account” shall be available for obligation only during the fiscal year or fiscal years for which such amounts are made available. Any unexpended balan…
- [u0284](text/part-008.md#u0284) 110. REQUIRING AMOUNTS REMAINING IN MEMBERS’ REPRESENTATIONAL ALLOWANCES TO BE USED FOR DEFICIT REDUCTION OR TO REDUCE THE FEDERAL DEBT: 1 × notwithstanding any other provision of law  
  > (a) Notwithstanding any other provision of law, any amounts appropriated under this Act for “HOUSE OF REPRESENTATIVES—Salaries and Expenses—MEMBERS’ REPRESENTATIONAL ALLOWANCES” shall be available only for fiscal year 2026. Any amount remaining after all payments are made under such allowances for fiscal year 2026 shall be deposited in the Trea…
- [u0298](text/part-008.md#u0298)  General Expenses: 1 × notwithstanding any other provision of law  
  > …cement Training Centers, and not more than $7,500 to be expended on the certification of the Chief of the Capitol Police in connection with official representation and reception expenses, $198,928,000, to be disbursed by the Chief of the Capitol Police or a duly authorized designee: Provided, That, notwithstanding any other provision of law, the cost of basic training for the Capitol Police at the Federal Law Enforcement Training Centers for fiscal year 2026 shall be paid by the Secretary of Homeland Security from funds available to the Department of Homeland Security: Provided further, That none of the amounts made available under th…
- [u0323](text/part-009.md#u0323)  Government Publishing Office Business Operations Revolving Fund: 1 × without regard to  
  > … remain available until expended, for information technology development and facilities repair: Provided, That the Government Publishing Office is hereby authorized to make such expenditures, within the limits of funds available and in accordance with law, and to make such contracts and commitments without regard to fiscal year limitations as provided by section 9104 of title 31, United States Code, as may be necessary in carrying out the programs and purposes set forth in the budget for the current fiscal year for the Government Publishing Office Business Operations Revolving Fund: Provided further, That not …
- [u0336](text/part-009.md#u0336) 210. LIMITATION ON COST OF LIVING ADJUSTMENTS FOR MEMBERS: 1 × notwithstanding any other provision of law  
  > 210. Notwithstanding any other provision of law, no adjustment shall be made under section 601(a) of the Legislative Reorganization Act of 1946 (2 U.S.C. 4501) (relating to cost of living adjustments for Members of Congress) during fiscal year 2026.
- [u0339](text/part-009.md#u0339) 213. REQUIRING SENATE NOTIFICATION FOR DISCLOSURE OF SENATE DATA: 3 × waiver, waives, without regard to  
  > (i) by inserting “(without regard to whether the Senator is acting in his or her official capacity, including acting in a personal capacity and acting through his or her campaign for elected office)” after “a Senator”;
- [u0372](text/part-010.md#u0372) 112. : 1 × shall not apply  
  > …tractor: Provided, That this section shall not be applicable to contract awards for which the lowest responsive and responsible bid of a United States contractor exceeds the lowest responsive and responsible bid of a foreign contractor by greater than 20 percent: Provided further, That this section shall not apply to contract awards for military construction on Kwajalein Atoll for which the lowest responsive and responsible bid is submitted by a Marshallese contractor.
- [u0376](text/part-010.md#u0376) 116. : 1 × notwithstanding any other provision of law  
  > 116. Notwithstanding any other provision of law, any funds made available to a military department or defense agency for the construction of military projects may be obligated for a military construction project or contract, or for any portion of such a project or contract, at any time before the end of the fourth fiscal year after the fiscal ye…
- [u0379](text/part-010.md#u0379) 119. : 1 × notwithstanding any other provision of law  
  > 119. Notwithstanding any other provision of law, funds made available in this title for operation and maintenance of family housing shall be the exclusive source of funds for repair and maintenance of all family housing units, including general or flag officer quarters: Provided, That not more than $35,000 per unit may be spent annually for the …
- [u0400](text/part-010.md#u0400)  MEDICAL SERVICES: 3 × notwithstanding any other provision of law  
  > … September 30, 2028: Provided further, That of the $75,039,000,000 that became available on October 1, 2025, previously appropriated under this heading in the Full-Year Continuing Appropriations Act, 2025 (division A of Public Law 119–4), $15,889,000,000 is hereby rescinded: Provided further, That, notwithstanding any other provision of law, the Secretary of Veterans Affairs shall establish a priority for the provision of medical treatment for veterans who have service-connected disabilities, lower income, or have special needs: Provided further, That, notwithstanding any other provision of law, the Secretary of Veterans Affairs shall…
- [u0423](text/part-011.md#u0423) 208. (INCLUDING TRANSFER OF FUNDS): 1 × notwithstanding any other provision of law  
  > 208. Notwithstanding any other provision of law, during fiscal year 2026, the Secretary of Veterans Affairs shall, from the National Service Life Insurance Fund under section 1920 of title 38, United States Code, the Veterans' Special Life Insurance Fund under section 1923 of title 38, United States Code, and the United States Government Life In…
- [u0427](text/part-011.md#u0427) 212. (INCLUDING TRANSFER OF FUNDS): 1 × notwithstanding any other provision of law  
  > 212. Notwithstanding any other provision of law, proceeds or revenues derived from enhanced-use leasing activities (including disposal) may be deposited into the “Construction, Major Projects” and “Construction, Minor Projects” accounts and be used for construction (including site acquisition and disposition), alterations, and improvements of an…
- [u0449](text/part-012.md#u0449) 234. : 2 × notwithstanding any other provision of law, shall not apply  
  > (a) Notwithstanding any other provision of law, the amounts appropriated or otherwise made available to the Department of Veterans Affairs for the “Medical Services” account may be used to provide—
- [u0451](text/part-012.md#u0451) 236. : 1 × shall not apply  
  > 236. Section 842 of Public Law 109–115 shall not apply to conversion of an activity or function of the Veterans Health Administration, Veterans Benefits Administration, or National Cemetery Administration to contractor performance by a business concern that is at least 51 percent owned by one or more Indian Tribes as defined in section 5304(e) of title…
- [u0492](text/part-013.md#u0492) 407. : 1 × shall not apply  
  > (b) Subsection (a) shall not apply to a report if—
- [u0497](text/part-013.md#u0497) 412. : 1 × shall not apply  
  > (b) The prohibition in subsection (a) shall not apply to any modification of facilities at United States Naval Station, Guantánamo Bay, Cuba.
- [u0504](text/part-013.md#u0504) 5002. Extension of agricultural programs: 1 × notwithstanding any other provision of law  
  > (1) In general. Except as otherwise provided in this section and the amendments made by this section, notwithstanding any other provision of law, the authorities (including any limitations on such authorities) provided by each provision of the Agriculture Improvement Act of 2018 (Public Law 115–334; 132 Stat. 4490) and each provision of law amended by that Act (and for mandatory programs at such funding levels) as in effect (including pursu…
- [u0508](text/part-013.md#u0508) 6201. Extension of increased inpatient hospital payment adjustment for certain low-volume hospitals: 1 × notwithstanding any other provision of law  
  > (b) Implementation. Notwithstanding any other provision of law, the Secretary of Health and Human Services may implement the amendments made by this section by program instruction or otherwise.
- [u0511](text/part-013.md#u0511) 6204. Extending acute hospital care at home waiver authorities: 1 × waiver  
  > 6204. Extending acute hospital care at home waiver authorities. Section 1866G(a)(1) of the Social Security Act (42 U.S.C. 1395cc–7(a)(1)) is amended by striking “September 30, 2025” and inserting “January 30, 2026”.
- [u0551](text/part-015.md#u0551) 7307. Improvements to Partial Claim Program of the Department of Veterans Affairs: 1 × notwithstanding any other provision of law  
  > (h) Guidance in advance of regulations. Notwithstanding any other provision of law, the Secretary may, before prescribing regulations, issue administrative guidance with respect to the Partial Claim Program under this section and the loss mitigation options prescribed under section 3732(d) of this title, including any additional terms, conditions, and requirements the Secretary d…

## liability_shield (2 hits in 1 units)

- [u0339](text/part-009.md#u0339) 213. REQUIRING SENATE NOTIFICATION FOR DISCLOSURE OF SENATE DATA: 2 × shall not be liable  
  > (C) Limitation on liability. A provider for a Senate office shall not be liable under any criminal or civil law for providing notice to a Senate office or the Office of the SAA under this paragraph.

## judicial_review (1 hits in 1 units)

- [u0023](text/part-001.md#u0023) 117. : 1 × ratified  
  > …lative Branch, Military Construction and Veterans Affairs, and Extensions Act, 2026 for the purposes of maintaining the essential level of activity to protect life and property and bringing about orderly termination of Government function, and for purposes as otherwise authorized by law, are hereby ratified and approved if otherwise in accord with the provisions of divisions A through D of the Continuing Appropriations, Agriculture, Legislative Branch, Military Construction and Veterans Affairs, and Extensions Act, 2026.

## environment (11 hits in 7 units)

- [u0060](text/part-001.md#u0060) 154. : 1 × safe drinking water act  
  > …ird paragraph under the heading “Environmental Protection Agency—State and Tribal Assistance Grants” in the Disaster Relief Supplemental Appropriations Act, 2023 (division N of Public Law 117–328), up to $54,000,000 shall be available for technical assistance and grants under section 1442(b) of the Safe Drinking Water Act (42 U.S.C. 300j–1(b)) in areas where the President declared an emergency in August of fiscal year 2022 pursuant to the Robert T. Stafford Disaster Relief and Emergency Assistance Act (42 U.S.C. 5121 et seq.): Provided, That amounts repurposed pursuant to this section that were previously designated…
- [u0080](text/part-002.md#u0080)  (INCLUDING TRANSFERS OF FUNDS): 2 × comprehensive environmental response, solid waste disposal act  
  > (INCLUDING TRANSFERS OF FUNDS). For necessary expenses of the Department of Agriculture, to comply with the Comprehensive Environmental Response, Compensation, and Liability Act (42 U.S.C. 9601 et seq.) and the Solid Waste Disposal Act (42 U.S.C. 6901 et seq.), $1,619,000, to remain available until expended: Provided, That appropriations and funds available herein to the Department for Hazardous Materials Management may be transferred to an…
- [u0119](text/part-003.md#u0119)  (LIMITATION ON EXPENSES): 2 × comprehensive environmental response, solid waste disposal act  
  > (LIMITATION ON EXPENSES). For the current fiscal year, the Commodity Credit Corporation shall not expend more than $15,000,000 for site investigation and cleanup expenses, and operations and maintenance expenses to comply with the requirement of section 107(g) of the Comprehensive Environmental Response, Compensation, and Liability Act (42 U.S.C. 9607(g)), and section 6001 of the Solid Waste Disposal Act (42 U.S.C. 6961).
- [u0209](text/part-006.md#u0209) 757. : 3 × wetland, wetlands  
  > 757. There is hereby appropriated $2,000,000, to remain available until expended, to carry out section 2103 of Public Law 115–334: Provided, That the Secretary shall prioritize the wetland compliance needs of areas with significant numbers of individual wetlands, wetland acres, and conservation compliance requests.
- [u0228](text/part-007.md#u0228) 776. : 1 × emissions  
  > …appropriated $3,000,000, to remain available until expended, for the Secretary of Agriculture to conduct a new pilot program to support on-the-ground local Energy Circuit Riders who provide professional support to rural communities for the purpose of undertaking projects that save energy and reduce emissions: Provided, That for the purpose of the new pilot program, the Secretary, acting through the Under Secretary for Rural Development, shall have the authority to provide amounts, including in the form of grants, cooperative agreements, and other financial assistance, to States, Indian Tribes, cooperat…
- [u0471](text/part-012.md#u0471) 256. : 1 × environmental assessment  
  > 256. None of the funds in this or any other Act may be used to close Department of Veterans Affairs hospitals, domiciliaries, or clinics, conduct an environmental assessment, or to diminish healthcare services at existing Veterans Health Administration medical facilities as part of a planned realignment of services until the Secretary provides to the Committees on Appropriations of both Houses of Congress a report including an analysis of how any such planned realignme…
- [u0504](text/part-013.md#u0504) 5002. Extension of agricultural programs: 1 × public lands  
  > (ii) the Expanding Public Lands Outdoor Recreation Experiences Act (Public Law 118–234; 138 Stat. 2836); and

## surveillance (3 hits in 3 units)

- [u0055](text/part-001.md#u0055) 149. : 1 × information sharing  
  > 149. Section 111(a) of the Cybersecurity Information Sharing Act of 2015 (6 U.S.C. 1510(a)) shall be applied by substituting the date specified in section 106(3) of this Act for “September 30, 2025”.
- [u0168](text/part-005.md#u0168) 716. : 1 × section 702  
  > …collection of fees available to the agencies funded by this Act, shall be available for obligation or expenditure through a reprogramming, transfer of funds, or reimbursements as authorized by the Economy Act, or in the case of the Department of Agriculture, through use of the authority provided by section 702(b) of the Department of Agriculture Organic Act of 1944 (7 U.S.C. 2257) or section 8 of Public Law 89–106 (7 U.S.C. 2263), that—
- [u0339](text/part-009.md#u0339) 213. REQUIRING SENATE NOTIFICATION FOR DISCLOSURE OF SENATE DATA: 1 × metadata  
  > (2) the term covered data means any electronic mail or other electronic or data communication, other data (including metadata), or other information;

## funding_rider (73 hits in 69 units)

- [u0071](text/part-002.md#u0071)  (INCLUDING TRANSFERS OF FUNDS): 1 × no funds made available  
  > …er, That funds made available under this heading for the Office of the Assistant Secretary for Congressional Relations and Intergovernmental Affairs shall be transferred to agencies of the Department of Agriculture funded by this Act to maintain personnel at the agency level: Provided further, That no funds made available under this heading for the Office of Assistant Secretary for Congressional Relations may be obligated after 30 days from the date of enactment of this Act, unless the Secretary has notified the Committees on Appropriations of both Houses of Congress on the allocation of these funds by USDA agency: …
- [u0141](text/part-004.md#u0141)  SUPPLEMENTAL NUTRITION ASSISTANCE PROGRAM: 1 × none of the funds made available  
  > … under this heading shall remain available through September 30, 2027: Provided further, That funds made available under this heading for section 28(d)(1), section 4(b), and section 27(a) of the Food and Nutrition Act of 2008 shall remain available through September 30, 2027: Provided further, That none of the funds made available under this heading may be obligated or expended in contravention of section 213A of the Immigration and Nationality Act (8 U.S.C. 1183A): Provided further, That funds made available under this heading may be used to enter into contracts and employ staff to conduct studies, evaluations, or to conduc…
- [u0154](text/part-005.md#u0154) 702. : 3 × none of the funds appropriated, none of the funds made available  
  > … other support systems necessary for the delivery of financial, administrative, and information technology services, including cloud adoption and migration, of primary benefit to the agencies of the Department of Agriculture, such transferred funds to remain available until expended: Provided, That none of the funds made available by this Act or any other Act shall be transferred to the Working Capital Fund without the prior approval of the agency administrator: Provided further, That none of the funds transferred to the Working Capital Fund pursuant to this section shall be available for obligation without written notificat…
- [u0156](text/part-005.md#u0156) 704. : 1 × no funds appropriated  
  > 704. No funds appropriated by this Act may be used to pay negotiated indirect cost rates on cooperative agreements or similar arrangements between the United States Department of Agriculture and nonprofit institutions in excess of 10 percent of the total direct cost of the agreement when the purpose of such cooperative arran…
- [u0158](text/part-005.md#u0158) 706. : 2 × none of the funds appropriated, none of the funds made available  
  > 706. None of the funds made available to the Department of Agriculture by this Act may be used to acquire new information technology systems or significant upgrades, as determined by the Office of the Chief Information Officer, without the approval of the Chief Information Officer and the concurrence of the Executive Information Techno…
- [u0162](text/part-005.md#u0162) 710. : 1 × none of the funds appropriated  
  > 710. None of the funds appropriated or otherwise made available by this Act may be used for first-class travel by the employees of agencies funded by this Act in contravention of sections 301–10.122 through 301–10.124 of title 41, Code of Federal Regulations.
- [u0165](text/part-005.md#u0165) 713. : 1 × none of the funds made available  
  > (a) None of the funds made available in this Act may be used to maintain or establish a computer network unless such network blocks the viewing, downloading, and exchanging of pornography.
- [u0166](text/part-005.md#u0166) 714. : 2 × none of the funds appropriated  
  > 714. Notwithstanding subsection (b) of section 14222 of Public Law 110–246 (7 U.S.C. 612c–6; in this section referred to as “section 14222”), none of the funds appropriated or otherwise made available by this or any other Act shall be used to pay the salaries and expenses of personnel to carry out a program under section 32 of the Act of August 24, 1935 (7 U.S.C. 612c; in this section referred to as “section 32”) in excess of $1,716,293,000 (exclusive of carryover app…
- [u0167](text/part-005.md#u0167) 715. : 1 × none of the funds appropriated  
  > 715. None of the funds appropriated by this or any other Act shall be used to pay the salaries and expenses of personnel who prepare or submit appropriations language as part of the President's budget submission to the Congress for programs under the jurisdiction of the Appropriations Subcommittees on Agriculture, Rural Development, …
- [u0170](text/part-005.md#u0170) 718. : 1 × none of the funds appropriated  
  > 718. None of the funds appropriated or otherwise made available to the Department of Agriculture, the Food and Drug Administration, or the Farm Credit Administration shall be used to transmit or otherwise make available reports, questions, or responses to questions that are a result of information requested for the appropriations hea…
- [u0174](text/part-005.md#u0174) 722. : 1 × none of the funds made available  
  > 722. None of the funds made available by this Act may be used to propose, promulgate, or implement any rule, or take any other action with respect to, allowing or requiring information intended for a prescribing health care professional, in the case of a drug or biological product subject to section 503(b)(1) of the Federal Food, Drug,…
- [u0178](text/part-005.md#u0178) 726. : 1 × none of the funds made available  
  > 726. None of the funds made available by this Act may be used to implement, administer, or enforce the “variety” requirements of the final rule entitled “Enhancing Retailer Standards in the Supplemental Nutrition Assistance Program (SNAP)” published by the Department of Agriculture in the Federal Register on December 15, 2016 (81 Fed. …
- [u0180](text/part-005.md#u0180) 728. : 1 × none of the funds appropriated  
  > 728. None of the funds appropriated or otherwise made available by this Act shall be available for the United States Department of Agriculture to propose, finalize or implement any regulation that would promulgate new user fees pursuant to 31 U.S.C. 9701 after the date of the enactment of this Act.
- [u0184](text/part-006.md#u0184) 732. : 1 × none of the funds appropriated  
  > 732. None of the funds appropriated by this Act may be used in any way, directly or indirectly, to influence congressional action on any legislation or appropriation matters pending before Congress, other than to communicate to Members of Congress as described in 18 U.S.C. 1913.
- [u0186](text/part-006.md#u0186) 734. : 1 × none of the funds made available  
  > 734. None of the funds made available by this Act may be used to notify a sponsor or otherwise acknowledge receipt of a submission for an exemption for investigational use of a drug or biological product under section 505(i) of the Federal Food, Drug, and Cosmetic Act (21 U.S.C. 355(i)) or section 351(a)(3) of the Public Health Service…
- [u0187](text/part-006.md#u0187) 735. : 1 × none of the funds made available  
  > 735. None of the funds made available by this or any other Act may be used to enforce the final rule promulgated by the Food and Drug Administration entitled “Standards for the Growing, Harvesting, Packing, and Holding of Produce for Human Consumption”, and published on November 27, 2015, and the proposed rule issued by the Food and Dr…
- [u0188](text/part-006.md#u0188) 736. : 1 × none of the funds made available  
  > 736. For school years 2025–2026 and 2026–2027, none of the funds made available by this Act may be used to restrict or limit the substitution of any vegetable subgroup for fruits under the school breakfast program established under section 4 of the Child Nutrition Act of 1966 (42 U.S.C. 1773).
- [u0189](text/part-006.md#u0189) 737. : 1 × none of the funds made available  
  > 737. None of the funds made available by this Act or any other Act may be used—
- [u0194](text/part-006.md#u0194) 742. : 1 × none of the funds made available  
  > 742. None of the funds made available by this Act may be used to procure raw or processed poultry products or seafood imported into the United States from the People’s Republic of China for use in the school lunch program under the Richard B. Russell National School Lunch Act (42 U.S.C. 1751 et seq.), the Child and Adult Care Food Prog…
- [u0204](text/part-006.md#u0204) 752. : 1 × none of the funds appropriated  
  > 752. None of the funds appropriated or otherwise made available by this Act may be used by the Food and Drug Administration (FDA) to issue or promote any new guidelines or regulations applicable to food manufacturers of low risk ready-to-eat (RTE) foods for Listeria monocytogenes (Lm) until the FDA considers the available new science…
- [u0208](text/part-006.md#u0208) 756. : 1 × none of the funds made available  
  > 756. None of the funds made available by this Act may be used to pay the salaries or expenses of personnel—
- [u0223](text/part-006.md#u0223) 771. : 1 × none of the funds made available  
  > 771. None of the funds made available to the Department of Agriculture in this or any other Act may be used to close or consolidate the resources or locations of any existing Agricultural Research Service laboratories and facilities without prior notification and approval of the Committees on Appropriations of both Houses of Congress.
- [u0227](text/part-007.md#u0227) 775. : 1 × none of the funds appropriated  
  > 775. None of the funds appropriated or otherwise made available by this Act may be used by the Food and Drug Administration to develop, issue, promote, or advance any final guidelines or new regulations applicable to food manufacturers for long-term population-wide sodium reduction actions until an assessment is completed on the impa…
- [u0231](text/part-007.md#u0231) 779. : 1 × none of the funds made available  
  > 779. None of the funds made available for any department or agency in this or any other appropriations Acts, including prior year Acts, shall be used to close Natural Resources Conservation Service or Rural Development mission area field offices or to permanently relocate any field-based employees of those agencies that would result in…
- [u0232](text/part-007.md#u0232) 780. : 1 × no funds appropriated  
  > 780. No funds appropriated by this Act may be used to administer or enforce the “Requirements for Additional Traceability Records for Certain Foods”, published on November 21, 2022 (87 Fed. Reg. 70910), or any other rule promulgated in accordance with section 204 of the FDA Food Safety Modernization Act (21 U.S.C. 2223), pri…
- [u0285](text/part-008.md#u0285) 111. LIMITATION ON AMOUNT AVAILABLE TO LEASE VEHICLES: 1 × none of the funds made available  
  > 111. None of the funds made available in this Act may be used by the Chief Administrative Officer of the House of Representatives to make any payments from any Members' Representational Allowance for the leasing of a vehicle, excluding mobile district offices, in an aggregate amount that exceeds $1,000 for the vehicle in any month.
- [u0289](text/part-008.md#u0289) 115. PROHIBITION ON CERTAIN TECHNOLOGY: 1 × none of the funds appropriated  
  > (a) None of the funds appropriated by this Act or otherwise made available for fiscal year 2026 for a Member, committee, officer, or employee of the House of Representatives may be obligated, awarded, or expended to procure or purchase covered information technology equipment in cases where the manufacturer, bidder, or offeror, or a…
- [u0313](text/part-008.md#u0313) 120. NO BONUSES FOR CONTRACTORS BEHIND SCHEDULE OR OVER BUDGET: 1 × none of the funds made available  
  > 120. None of the funds made available in this Act for the Architect of the Capitol may be used to make incentive or award payments to contractors for work on contracts or programs for which the contractor is behind schedule or over budget, unless the Architect of the Capitol, or agency-employed designee, determines that any such deviat…
- [u0321](text/part-008.md#u0321)  (INCLUDING TRANSFER OF FUNDS): 1 × none of the funds appropriated  
  > …States Code: Provided further, That this appropriation shall be available for the payment of obligations incurred under the appropriations for similar purposes for preceding fiscal years: Provided further, That notwithstanding the 2-year limitation under section 718 of title 44, United States Code, none of the funds appropriated or made available under this Act or any other Act for printing and binding and related services provided to Congress under chapter 7 of title 44, United States Code, may be expended to print a document, report, or publication after the 27-month period beginning on the date that such document, repor…
- [u0332](text/part-009.md#u0332) 206. LIMITATION ON TRANSFERS: 1 × none of the funds made available  
  > 206. None of the funds made available in this Act may be transferred to any department, agency, or instrumentality of the United States Government, except pursuant to a transfer made by, or transfer authority provided in, this Act or any other appropriation Act.
- [u0333](text/part-009.md#u0333) 207. GUIDED TOURS OF THE CAPITOL: 1 × none of the funds made available  
  > (a) Except as provided in subsection (b), none of the funds made available to the Architect of the Capitol in this Act may be used to eliminate or restrict guided tours of the United States Capitol which are led by employees and interns of offices of Members of Congress and other offices of the House of Representatives and Senate, unless through regulations as authorized …
- [u0334](text/part-009.md#u0334) 208. LIMITATION ON TELECOMMUNICATIONS OR VIDEO SURVEILLANCE EQUIPMENT PROCUREMENT: 1 × none of the funds appropriated  
  > (a) None of the funds appropriated or otherwise made available under this Act may be used to acquire telecommunications or video surveillance equipment produced by—
- [u0335](text/part-009.md#u0335) 209. PROHIBITION ON CERTAIN OPERATIONAL EXPENSES: 1 × none of the funds made available  
  > (a) None of the funds made available in this Act may be used to maintain or establish a computer network unless such network blocks the viewing, downloading, and exchanging of pornography.
- [u0361](text/part-010.md#u0361) 101. : 1 × none of the funds made available  
  > 101. None of the funds made available in this title shall be expended for payments under a cost-plus-a-fixed-fee contract for construction, where cost estimates exceed $25,000, to be performed within the United States, except Alaska, without the specific approval in writing of the Secretary of Defense setting forth the reasons therefor…
- [u0364](text/part-010.md#u0364) 104. : 1 × none of the funds made available  
  > 104. None of the funds made available in this title may be used to begin construction of new bases in the United States for which specific appropriations have not been made.
- [u0365](text/part-010.md#u0365) 105. : 1 × none of the funds made available  
  > 105. None of the funds made available in this title shall be used for purchase of land or land easements in excess of 100 percent of the value as determined by the Army Corps of Engineers or the Naval Facilities Engineering Command, except: (1) where there is a determination of value by a Federal court; (2) purchases negotiated by the …
- [u0366](text/part-010.md#u0366) 106. : 1 × none of the funds made available  
  > 106. None of the funds made available in this title shall be used to: (1) acquire land; (2) provide for site preparation; or (3) install utilities for any family housing, except housing for which funds have been made available in annual Acts making appropriations for military construction.
- [u0367](text/part-010.md#u0367) 107. : 1 × none of the funds made available  
  > 107. None of the funds made available in this title for minor construction may be used to transfer or relocate any activity from one base or installation to another, without prior notification to the Committees on Appropriations of both Houses of Congress.
- [u0368](text/part-010.md#u0368) 108. : 1 × none of the funds made available  
  > 108. None of the funds made available in this title may be used for the procurement of steel for any construction project or activity for which American steel producers, fabricators, and manufacturers have been denied the opportunity to compete for such steel procurement.
- [u0370](text/part-010.md#u0370) 110. : 1 × none of the funds made available  
  > 110. None of the funds made available in this title may be used to initiate a new installation overseas without prior notification to the Committees on Appropriations of both Houses of Congress.
- [u0371](text/part-010.md#u0371) 111. : 1 × none of the funds made available  
  > 111. None of the funds made available in this title may be obligated for architect and engineer contracts estimated by the Government to exceed $500,000 for projects to be accomplished in Japan, in any North Atlantic Treaty Organization member country, or in countries bordering the Arabian Gulf, unless such contracts are awarded to Uni…
- [u0372](text/part-010.md#u0372) 112. : 1 × none of the funds made available  
  > 112. None of the funds made available in this title for military construction in the United States territories and possessions in the Pacific and on Kwajalein Atoll, or in countries bordering the Arabian Gulf, may be used to award any contract estimated by the Government to exceed $1,000,000 to a foreign contractor: Provided, That this…
- [u0383](text/part-010.md#u0383) 123. : 1 × none of the funds made available  
  > 123. None of the funds made available in this title may be obligated or expended for planning and design and construction of projects at Arlington National Cemetery.
- [u0391](text/part-010.md#u0391) 131. : 1 × none of the funds made available  
  > 131. None of the funds made available by this Act may be used to carry out the closure or realignment of the United States Naval Station, Guantánamo Bay, Cuba.
- [u0411](text/part-011.md#u0411)  CONSTRUCTION, MAJOR PROJECTS: 1 × none of the funds made available  
  > …ance planning fund and the planning and design activities funded through the design fund, staffing expenses, and funds provided for the purchase, security, and maintenance of land for the National Cemetery Administration and the Veterans Health Administration through the land acquisition line item, none of the funds made available under this heading shall be used for any project that has not been notified to Congress through the budgetary process or that has not been approved by the Congress through statute, joint resolution, or in the explanatory statement accompanying such Act and presented to the President at the time of …
- [u0440](text/part-011.md#u0440) 225. : 1 × none of the funds made available  
  > 225. None of the funds made available for “Construction, Major Projects” may be used for a project in excess of the scope specified for that project in the original justification data provided to the Congress as part of the request for appropriations unless the Secretary of Veterans Affairs receives approval from the Committees on Appr…
- [u0447](text/part-012.md#u0447) 232. : 1 × none of the funds made available  
  > (1) None of the funds made available by this Act may be used to enforce or otherwise carry out any Executive action that prohibits the Secretary of Veterans Affairs from appointing an individual to occupy a vacant civil service position, or establishing a new civil service position, at the Department of Veterans Affairs with respect t…
- [u0448](text/part-012.md#u0448) 233. : 1 × none of the funds made available  
  > 233. Effective during the period beginning on October 1, 2018, and ending on January 1, 2027, none of the funds made available to the Secretary of Veterans Affairs by this or any other Act may be obligated or expended in contravention of the “Veterans Health Administration Clinical Preventive Services Guidance Statement on the Veterans Health Administration’s Screening for Breast Cancer Guidance” published on May 10, 2017,…
- [u0450](text/part-012.md#u0450) 235. : 1 × none of the funds appropriated  
  > 235. None of the funds appropriated or otherwise made available by this Act or any other Act for the Department of Veterans Affairs may be used in a manner that is inconsistent with: (1) section 842 of the Transportation, Treasury, Housing and Urban Development, the Judiciary, the District of Columbia, and Independent Agencies Approp…
- [u0454](text/part-012.md#u0454) 239. : 1 × none of the funds appropriated  
  > 239. None of the funds appropriated in this or prior appropriations Acts or otherwise made available to the Department of Veterans Affairs may be used to transfer any amounts from the Filipino Veterans Equity Compensation Fund to any other account within the Department of Veterans Affairs.
- [u0456](text/part-012.md#u0456) 241. : 1 × none of the funds appropriated  
  > 241. None of the funds appropriated or otherwise made available in this title may be used by the Secretary of Veterans Affairs to enter into an agreement related to resolving a dispute or claim with an individual that would restrict in any way the individual from speaking to Members of Congress or their staff on any topic not otherwi…
- [u0458](text/part-012.md#u0458) 243. : 1 × none of the funds appropriated  
  > (a) None of the funds appropriated or otherwise made available by this Act may be used to deny an Inspector General funded under this Act timely access to any records, documents, or other materials available to the department or agency over which that Inspector General has responsibilities under the Inspector General Act of 1978 (5 …
- [u0459](text/part-012.md#u0459) 244. : 1 × none of the funds made available  
  > 244. None of the funds made available in this Act may be used in a manner that would increase wait times for veterans who seek care at medical facilities of the Department of Veterans Affairs.
- [u0460](text/part-012.md#u0460) 245. : 1 × none of the funds appropriated  
  > 245. None of the funds appropriated or otherwise made available by this Act to the Veterans Health Administration may be used in fiscal year 2026 to convert any program which received specific purpose funds in fiscal year 2025 to a general purpose funded program unless the Secretary of Veterans Affairs submits written notification of…
- [u0462](text/part-012.md#u0462) 247. : 1 × none of the funds appropriated  
  > (a) None of the funds appropriated or otherwise made available by this Act may be used to conduct research commencing on or after July 1, 2025, that uses any canine, feline, or non-human primate unless the Secretary of Veterans Affairs approves such research specifically and in writing pursuant to subsection (b).
- [u0473](text/part-012.md#u0473) 258. : 1 × none of the funds appropriated  
  > (a) None of the funds appropriated by this Act or otherwise made available for fiscal year 2026 for the Department of Veterans Affairs may be obligated, awarded, or expended to procure or purchase covered information technology equipment in cases where the manufacturer, bidder, or offeror, or any subsidiary or parent entity of the m…
- [u0474](text/part-012.md#u0474) 259. : 1 × none of the funds made available  
  > 259. During the period beginning on October 1, 2025 and ending on September 30, 2026, none of the funds made available by this Act may be used to administer, implement, or enforce the final rule issued by the Secretary of Veterans Affairs relating to “Change in Rates VA Pays for Special Modes of Transportation” (88 Fed. Reg. 10032) and published on February 16, 2023.
- [u0475](text/part-012.md#u0475) 260. : 1 × none of the funds appropriated  
  > 260. None of the funds appropriated or otherwise made available by this Act may be used to pay award or incentive fees for contractors whose performance has been judged to be below satisfactory, behind schedule, over budget, or has failed to meet the basic requirements of a contract, unless the Agency determines that any such deviati…
- [u0479](text/part-012.md#u0479) 264. : 1 × none of the funds made available  
  > 264. None of the funds made available by this Act may be used to reduce the staffing, hours of operation, or services of the Veterans Crisis Line or any other suicide prevention program of the Department of Veterans Affairs.
- [u0487](text/part-012.md#u0487) 402. : 1 × none of the funds made available  
  > 402. None of the funds made available in this Act may be used for any program, project, or activity, when it is made known to the Federal entity or official to which the funds are made available that the program, project, or activity is not in compliance with any Federal law relating to risk assessment, the protection of private proper…
- [u0490](text/part-013.md#u0490) 405. : 1 × none of the funds made available  
  > 405. None of the funds made available in this Act may be transferred to any department, agency, or instrumentality of the United States Government except pursuant to a transfer made by, or transfer authority provided in, this or any other appropriations Act.
- [u0491](text/part-013.md#u0491) 406. : 1 × none of the funds made available  
  > 406. None of the funds made available in this Act may be used for a project or program named for an individual serving as a Member, Delegate, or Resident Commissioner of the United States House of Representatives.
- [u0493](text/part-013.md#u0493) 408. : 1 × none of the funds made available  
  > (a) None of the funds made available in this Act may be used to maintain or establish a computer network unless such network blocks the viewing, downloading, and exchanging of pornography.
- [u0494](text/part-013.md#u0494) 409. : 1 × none of the funds made available  
  > 409. None of the funds made available in this Act may be used by an agency of the executive branch to pay for first-class travel by an employee of the agency in contravention of sections 301–10.122 through 301–10.124 of title 41, Code of Federal Regulations.
- [u0495](text/part-013.md#u0495) 410. : 1 × none of the funds made available  
  > 410. None of the funds made available in this Act may be used to execute a contract for goods or services, including construction services, where the contractor has not complied with Executive Order No. 12989.
- [u0496](text/part-013.md#u0496) 411. : 1 × none of the funds made available  
  > 411. None of the funds made available by this Act may be used in contravention of section 101(e)(8) of title 10, United States Code.
- [u0497](text/part-013.md#u0497) 412. : 1 × none of the funds appropriated  
  > (a) In general. None of the funds appropriated or otherwise made available to the Department of Defense in this Act may be used to construct, renovate, or expand any facility in the United States, its territories, or possessions to house any individual detained at United States Naval Station, Guantánamo Bay, Cuba, for the purposes of detention …
- [u0498](text/part-013.md#u0498) 413. : 1 × none of the funds made available  
  > 413. None of the funds made available by this Act may be used by the Secretary of Veterans Affairs under section 5502 of title 38, United States Code, in any case arising out of the administration by the Secretary of laws and benefits under such title, to report a person who is deemed mentally incapacitated, mentally incompetent, or to…
- [u0499](text/part-013.md#u0499) 414. : 1 × none of the funds appropriated  
  > 414. None of the funds appropriated by this Act may be used in any way, directly or indirectly, to influence congressional action on any legislation or appropriation matter pending before Congress, other than to communicate to Members of Congress as described in 18 U.S.C. 1913.

## sunset_or_repeal (17 hits in 10 units)

- [u0026](text/part-001.md#u0026) 120. : 2 × rescinded, shall have no force or effect  
  > (e) Notwithstanding section 106(1), any reduction in force proposed, noticed, initiated, executed, implemented, or otherwise taken by an Executive Agency between October 1, 2025, and the date of enactment, shall have no force or effect.
- [u0219](text/part-006.md#u0219) 767. : 2 × rescinded  
  > 767. Of the unobligated balances from prior year appropriations made available for conservation activities under the heading “Natural Resources Conservation Service—Conservation Operations”, $30,000,000 are hereby rescinded: Provided, That no amounts may be rescinded from amounts that were designated by the Congress as an emergency requirement pursuant to a concurrent resolution on the budget or the Balanced Budget and Emergency Deficit Control Act of 1985.
- [u0220](text/part-006.md#u0220) 768. : 2 × rescinded  
  > 768. Of the unobligated balances from prior year appropriations made available for the “National Institute of Food and Agriculture—Research and Education Activities”, $22,000,000 are hereby rescinded: Provided, That no amounts may be rescinded from amounts that were designated by the Congress as an emergency requirement pursuant to a concurrent resolution on the budget or the Balanced Budget and Emergency Deficit Control Act of 1985.
- [u0221](text/part-006.md#u0221) 769. : 2 × rescinded  
  > … and Broadband Program” for the cost to continue a broadband loan and grant pilot program established by section 779 of division A of the Consolidated Appropriations Act, 2018 (Public Law 115–141) under the Rural Electrification Act of 1936, as amended (7 U.S.C. 901 et seq.), $20,000,000 are hereby rescinded: Provided, That no amounts may be rescinded from amounts that were designated by the Congress as an emergency requirement pursuant to a concurrent resolution on the budget or the Balanced Budget and Emergency Deficit Control Act of 1985.
- [u0222](text/part-006.md#u0222) 770. : 2 × rescinded  
  > 770. Of the unobligated balances from prior year appropriations made available in the “Working Capital Fund”, $78,000,000 are hereby permanently rescinded: Provided, That no amounts may be rescinded from amounts that were designated by the Congress as an emergency requirement pursuant to a concurrent resolution on the budget or the Balanced Budget and Emergency Deficit Control Act of 1985.
- [u0236](text/part-007.md#u0236) 784. : 1 × rescinded  
  > 784. Of the unobligated balances available in the Department of the Treasury, Treasury Forfeiture Fund, established by section 9703 of title 31, United States Code, $350,000,000 shall be permanently rescinded not later than September 30, 2026.
- [u0400](text/part-010.md#u0400)  MEDICAL SERVICES: 1 × rescinded  
  > …00,000 shall remain available until September 30, 2028: Provided further, That of the $75,039,000,000 that became available on October 1, 2025, previously appropriated under this heading in the Full-Year Continuing Appropriations Act, 2025 (division A of Public Law 119–4), $15,889,000,000 is hereby rescinded: Provided further, That, notwithstanding any other provision of law, the Secretary of Veterans Affairs shall establish a priority for the provision of medical treatment for veterans who have service-connected disabilities, lower income, or have special needs: Provided further, That, notwithstanding…
- [u0402](text/part-011.md#u0402)  MEDICAL SUPPORT AND COMPLIANCE: 1 × rescinded  
  > …,000,000 shall remain available until September 30, 2028: Provided further, That, of the $12,700,000,000 that became available on October 1, 2025, previously appropriated under this heading in the Full-Year Continuing Appropriations Act, 2025 (division A of Public Law 119–4), $610,000,000 is hereby rescinded.
- [u0434](text/part-011.md#u0434) 219. (INCLUDING TRANSFER OF FUNDS): 1 × is repealed  
  > …Demonstration Fund upon written notification by the Secretary of Veterans Affairs to the Committees on Appropriations of both Houses of Congress: Provided further, That section 220 of title II of division A of Public Law 118–42, as continued by section 1101(a)(10) of division A of Public Law 119–4, is repealed.
- [u0533](text/part-014.md#u0533) 6509. Sunset dates: 3 × shall cease to be effective, sunset  
  > 6509. Sunset dates.

## congress_itself (59 hits in 16 units)

- [u0184](text/part-006.md#u0184) 732. : 1 × members of congress  
  > 732. None of the funds appropriated by this Act may be used in any way, directly or indirectly, to influence congressional action on any legislation or appropriation matters pending before Congress, other than to communicate to Members of Congress as described in 18 U.S.C. 1913.
- [u0268](text/part-007.md#u0268)  SENATORS' OFFICIAL PERSONNEL AND OFFICE EXPENSE ACCOUNT: 2 × senators  
  > SENATORS' OFFICIAL PERSONNEL AND OFFICE EXPENSE ACCOUNT. For Senators' Official Personnel and Office Expense Account, $645,431,000, of which $32,272,000 shall remain available until September 30, 2028, and of which $7,000,000 shall be allocated solely for the purpose of providing financial compensation to S…
- [u0270](text/part-007.md#u0270) 101. REQUIRING AMOUNTS REMAINING IN SENATORS' OFFICIAL PERSONNEL AND OFFICE EXPENSE ACCOUNT TO BE USED FOR DEFICIT REDUCTION OR TO REDUCE THE FEDERAL DEBT: 1 × senators  
  > 101. Notwithstanding any other provision of law, any amounts appropriated under this Act under the heading “SENATE—Contingent Expenses of the Senate—senators’ official personnel and office expense account” shall be available for obligation only during the fiscal year or fiscal years for which such amounts are made available. Any unexpended balances under such allowances remaining after the end of the period of availability shall be returned to the Treas…
- [u0275](text/part-007.md#u0275)  Allowance for compensation of interns in member offices: 1 × member of the house  
  > …ranch Appropriations Act, 2019 (2 U.S.C. 5322a) for the compensation of interns who serve in the offices of Members of the House of Representatives, $20,638,800, to remain available from January 3, 2026 until January 2, 2027: Provided, That notwithstanding section 120(b) of such Act, an office of a Member of the House of Representatives may use not more than $46,800 of the allowance available under this heading during legislative year 2026.
- [u0284](text/part-008.md#u0284) 110. REQUIRING AMOUNTS REMAINING IN MEMBERS’ REPRESENTATIONAL ALLOWANCES TO BE USED FOR DEFICIT REDUCTION OR TO REDUCE THE FEDERAL DEBT: 1 × member of the house  
  > (c) As used in this section, the term Member of the House of Representatives means a Representative in, or a Delegate or Resident Commissioner to, the Congress.
- [u0302](text/part-008.md#u0302)  Salaries and Expenses: 4 × members of congress  
  > …00 shall be for cyber-security related expenses: Provided, That the Director shall use not less than $500,000 of the amount made available under this heading for (1) improving technical systems, processes, and models for the purpose of improving the transparency of estimates of budgetary effects to Members of Congress, employees of Members of Congress, and the public, and (2) to increase the availability of models, economic assumptions, and data for Members of Congress, employees of Members of Congress, and the public: Provided further, That of the amounts made available under this heading for cyber-security rel…
- [u0306](text/part-008.md#u0306)  Senate Office Buildings: 2 × senate office  
  > Senate Office Buildings. For all necessary expenses for the maintenance, care and operation of Senate office buildings; and furniture and furnishings to be expended under the control and supervision of the Architect of the Capitol, $122,635,000, of which $16,900,000 shall remain available until September 30, 203…
- [u0321](text/part-008.md#u0321)  (INCLUDING TRANSFER OF FUNDS): 1 × members of congress  
  > (INCLUDING TRANSFER OF FUNDS). For authorized publishing of congressional information and the distribution of congressional information in any format; publishing of Government publications authorized by law to be distributed to Members of Congress; and publishing, and distribution of Government publications authorized by law to be distributed without charge to the recipient, $80,000,000: Provided, That this appropriation shall not be available for paper copies of the permanent edition of the Congressional Record for individual Representative…
- [u0322](text/part-008.md#u0322)  (INCLUDING TRANSFER OF FUNDS): 1 × members of congress  
  > (INCLUDING TRANSFER OF FUNDS). For expenses of the public information programs of the Office of Superintendent of Documents necessary to provide for the cataloging and indexing of Government publications in any format, and their distribution to the public, Members of Congress, other Government agencies, and designated depository and international exchange libraries as authorized by law, $42,852,000: Provided, That amounts of not more than $2,000,000 from current year appropriations are authorized for producing and disseminating Congressional serial sets and other relate…
- [u0329](text/part-009.md#u0329) 203. RATES OF COMPENSATION AND DESIGNATION: 1 × senators  
  > …uch Act, the rate of compensation and the designation in this Act shall be the permanent law with respect thereto: Provided, That the provisions in this Act for the various items of official expenses of Members, officers, and committees of the Senate and House of Representatives, and clerk hire for Senators and Members of the House of Representatives shall be the permanent law with respect thereto.
- [u0333](text/part-009.md#u0333) 207. GUIDED TOURS OF THE CAPITOL: 1 × members of congress  
  > (a) Except as provided in subsection (b), none of the funds made available to the Architect of the Capitol in this Act may be used to eliminate or restrict guided tours of the United States Capitol which are led by employees and interns of offices of Members of Congress and other offices of the House of Representatives and Senate, unless through regulations as authorized by section 402(b)(8) of the Capitol Visitor Center Act of 2008 (2 U.S.C. 2242(b)(8)).
- [u0336](text/part-009.md#u0336) 210. LIMITATION ON COST OF LIVING ADJUSTMENTS FOR MEMBERS: 1 × members of congress  
  > 210. Notwithstanding any other provision of law, no adjustment shall be made under section 601(a) of the Legislative Reorganization Act of 1946 (2 U.S.C. 4501) (relating to cost of living adjustments for Members of Congress) during fiscal year 2026.
- [u0338](text/part-009.md#u0338) 212. (INCLUDING TRANSFER OF FUNDS): 2 × senator, senators  
  > (a) For an additional amount for “SENATE—Contingent Expenses of the Senate—Senators’ Official Personnel and Office Expense Account”, $75,000,000, which shall be allocated to each personal office in an equal amount, for payments for security enhancements and services under section 4 of Senate Resolution 294 (96th Congress), agreed to April 29, 1980, as amended by S. Res. 413 (119th…
- [u0339](text/part-009.md#u0339) 213. REQUIRING SENATE NOTIFICATION FOR DISCLOSURE OF SENATE DATA: 38 × members of congress, senate office, senator  
  > (8) the term Senate data, with respect to a Senate office—
- [u0456](text/part-012.md#u0456) 241. : 1 × members of congress  
  > 241. None of the funds appropriated or otherwise made available in this title may be used by the Secretary of Veterans Affairs to enter into an agreement related to resolving a dispute or claim with an individual that would restrict in any way the individual from speaking to Members of Congress or their staff on any topic not otherwise prohibited from disclosure by Federal law or required by Executive order to be kept secret in the interest of national defense or the conduct of foreign affairs.
- [u0499](text/part-013.md#u0499) 414. : 1 × members of congress  
  > 414. None of the funds appropriated by this Act may be used in any way, directly or indirectly, to influence congressional action on any legislation or appropriation matter pending before Congress, other than to communicate to Members of Congress as described in 18 U.S.C. 1913.

## named_beneficiary (24 hits in 13 units)

- [u0065](text/part-002.md#u0065) 159. : 1 × challenge corporation  
  > 159. The fifth and sixth provisos under the heading “Millennium Challenge Corporation” in title III of division F of Public Law 118–47 shall be amended by striking “December 31, 2024” and inserting “December 31, 2026” each place it appears.
- [u0106](text/part-003.md#u0106)  (INCLUDING TRANSFERS OF FUNDS): 1 × credit corporation  
  > … enhancements or upgrades, and (e) an assessment of whether the investment continues to meet business needs as intended as well as alternatives to the investment: Provided further, That the Secretary is authorized to use the services, facilities, and authorities (but not the funds) of the Commodity Credit Corporation to make program payments for all programs administered by the Agency: Provided further, That other funds made available to the Agency for authorized activities may be advanced to and merged with this account: Provided further, That of the amount appropriated under this heading, $696,594,000 shall b…
- [u0116](text/part-003.md#u0116)  CORPORATIONS: 1 × government corporation  
  > …orations and agencies are hereby authorized to make expenditures, within the limits of funds and borrowing authority available to each such corporation or agency and in accord with law, and to make contracts and commitments without regard to fiscal year limitations as provided by section 104 of the Government Corporation Control Act as may be necessary in carrying out the programs set forth in the budget for the current fiscal year for such corporation or agency, except as hereinafter provided.
- [u0118](text/part-003.md#u0118)  (INCLUDING TRANSFERS OF FUNDS): 6 × credit corporation  
  > (INCLUDING TRANSFERS OF FUNDS). For the current fiscal year, such sums as may be necessary to reimburse the Commodity Credit Corporation for net realized losses sustained, but not previously reimbursed, pursuant to section 2 of the Act of August 17, 1961 (15 U.S.C. 713a–11): Provided, That of the funds available to the Commodity Credit Corporation under section 11 of the Commodity Credit Corporation Charter Act (15 U.S.C. 714i) for …
- [u0119](text/part-003.md#u0119)  (LIMITATION ON EXPENSES): 1 × credit corporation  
  > (LIMITATION ON EXPENSES). For the current fiscal year, the Commodity Credit Corporation shall not expend more than $15,000,000 for site investigation and cleanup expenses, and operations and maintenance expenses to comply with the requirement of section 107(g) of the Comprehensive Environmental Response, Compensation, and Liability Act (42 U.S.C. 9607(g)), and section 6001 of the Soli…
- [u0142](text/part-004.md#u0142)  COMMODITY ASSISTANCE PROGRAM: 1 × credit corporation  
  > …(2) of the Compact of Free Association Amendments Act of 2003 (Public Law 108–188), and $10,000,000 shall be for the Farmers’ Market Nutrition Program, as authorized by section 17(m) of the Child Nutrition Act of 1966: Provided, That none of these funds shall be available to reimburse the Commodity Credit Corporation for commodities donated to the program: Provided further, That notwithstanding any other provision of law, effective with funds made available in fiscal year 2026 to support the Seniors Farmers' Market Nutrition Program, as authorized by section 4402 of the Farm Security and Rural Investment Act of…
- [u0148](text/part-004.md#u0148)  MCGOVERN-DOLE INTERNATIONAL FOOD FOR EDUCATION AND CHILD NUTRITION PROGRAM GRANTS: 1 × credit corporation  
  > …OVERN-DOLE INTERNATIONAL FOOD FOR EDUCATION AND CHILD NUTRITION PROGRAM GRANTS. For necessary expenses to carry out the provisions of section 3107 of the Farm Security and Rural Investment Act of 2002 (7 U.S.C. 1736o–1), $240,000,000, to remain available until expended: Provided, That the Commodity Credit Corporation is authorized to provide the services, facilities, and authorities for the purpose of implementing such section, subject to reimbursement from amounts provided herein: Provided further, That of the amount made available under this heading, not more than 10 percent, but not less than $24,000,000, sh…
- [u0149](text/part-004.md#u0149)  (INCLUDING TRANSFERS OF FUNDS): 2 × credit corporation  
  > (INCLUDING TRANSFERS OF FUNDS). For administrative expenses to carry out the Commodity Credit Corporation's Export Guarantee Program, GSM 102 and GSM 103, $6,063,000, to cover common overhead expenses as permitted by section 11 of the Commodity Credit Corporation Charter Act and in conformity with the Federal Credit Reform Act of 1990, which shall be paid to the appropriation for “Foreign Agricultural …
- [u0152](text/part-005.md#u0152)  LIMITATION ON ADMINISTRATIVE EXPENSES: 1 × mortgage corporation  
  > LIMITATION ON ADMINISTRATIVE EXPENSES. Not to exceed $106,500,000 (from assessments collected from farm credit institutions, including the Federal Agricultural Mortgage Corporation) shall be obligated during the current fiscal year for administrative expenses as authorized under 12 U.S.C. 2249: Provided, That this limitation shall not apply to expenses associated with receiverships: Provided further, That the agency may exceed this limitation by up to 10 percent with notifica…
- [u0163](text/part-005.md#u0163) 711. : 2 × credit corporation  
  > … amended by the Agricultural Act of 2014 (Public Law 113–79) or by a successor to that Act, other than by title I or subtitle A of title III of such Act, or programs for which indefinite amounts were provided in that Act, that is authorized or required to be carried out using funds of the Commodity Credit Corporation—
- [u0289](text/part-008.md#u0289) 115. PROHIBITION ON CERTAIN TECHNOLOGY: 1 × military company  
  > (1) The Chinese Military Company List of the Department of Defense.
- [u0334](text/part-009.md#u0334) 208. LIMITATION ON TELECOMMUNICATIONS OR VIDEO SURVEILLANCE EQUIPMENT PROCUREMENT: 5 × communications corporation, technologies company, technology company, zte corporation  
  > (1) Huawei Technologies Company, ZTE Corporation, Hytera Communications Corporation, Hangzhou Hikvision Digital Technology Company, or Dahua Technology Company (or any subsidiary or affiliate of such entities); or
- [u0473](text/part-012.md#u0473) 258. : 1 × military company  
  > (1) the Department of Defense’s Chinese Military Company List;

## right_to_sue (1 hits in 1 units)

- [u0339](text/part-009.md#u0339) 213. REQUIRING SENATE NOTIFICATION FOR DISCLOSURE OF SENATE DATA: 1 × may bring a civil action  
  > (2) Cause of action. Any Senator whose Senate data, or the Senate data of whose Senate office, has been acquired, subpoenaed, searched, accessed, or disclosed in violation of this section may bring a civil action against the United States if the violation was committed by an officer, employee, or agent of the United States or of any Federal department or agency.

## definition_carveout (8 hits in 5 units)

- [u0175](text/part-005.md#u0175) 723. : 1 × shall not include  
  > 723. For the purposes of determining eligibility or level of program assistance for Rural Housing Service programs the Secretary shall not include incarcerated prison populations.
- [u0233](text/part-007.md#u0233) 781. : 3 × does not include, excludes  
  > (C) Exclusions. Such term does not include—
- [u0289](text/part-008.md#u0289) 115. PROHIBITION ON CERTAIN TECHNOLOGY: 1 × does not include  
  > (2) does not include services that use such equipment, including cloud services.
- [u0318](text/part-008.md#u0318)  SALARIES AND EXPENSES: 1 × does not include  
  > …er, That a non-confidential CRS product includes any written product containing research or analysis that is currently available for general congressional access on the CRS Congressional Intranet, or that would be made available on the CRS Congressional Intranet in the normal course of business and does not include material prepared in response to Congressional requests for confidential analysis or research.
- [u0339](text/part-009.md#u0339) 213. REQUIRING SENATE NOTIFICATION FOR DISCLOSURE OF SENATE DATA: 2 × does not include, shall not include  
  > (4) the term legal process does not include a subpoena issued in accordance with the Rules of Procedure of the Select Committee on Ethics of the Senate;

## zeroed_out (1 hits in 1 units)

- [u0528](text/part-014.md#u0528) 6504. Authority to assess and use OTC monograph fees: 1 × $0  
  > (E) $0 for fiscal year 2030.
