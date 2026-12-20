---
date: 2026-12-19
as_of: 2026-12-19
author: tools/bill_scan.py
requested_by: Cole
evidence: [MEASURED]
sources: [https://www.govinfo.gov/content/pkg/BILLS-118hr3746enr/xml/BILLS-118hr3746enr.xml]
note: HR 3746 enr (Enrolled Bill), flag hits; text matches, not judgements
---

# HR 3746 enr (Enrolled Bill): flags

Each hit is a match against a fixed pattern list in tools/bill_scan.py. A hit means "read this unit"; it does not mean the provision is harmful. Every hit, with its surrounding text, is in hits.csv.

120 units, 195 hits, 98 units with at least one hit.

## Read first: units that give special treatment and touch a watched topic

Special treatment: definition_carveout, judicial_review, liability_shield, override, preemption, right_to_sue, secrecy, zeroed_out. Topics: congress_itself, environment, named_beneficiary, surveillance.

- [u0002](text/part-001.md#u0002) 2. Table of contents (869 words) · environment, override, sunset_or_repeal
- [u0012](text/part-001.md#u0012) 123. Limitation on advance appropriations in the Senate (700 words) · congress_itself, override
- [u0116](text/part-003.md#u0116) 321. Builder Act (3221 words) · definition_carveout, environment
- [u0119](text/part-003.md#u0119) 324. Expediting completion of the Mountain Valley Pipeline (578 words) · environment, judicial_review, override

## override (19 hits in 10 units)

- [u0002](text/part-001.md#u0002) 2. Table of contents: 2 × waiver  
  > Sec. 265. Waiver.
- [u0004](text/part-001.md#u0004) 101. Discretionary spending limits: 1 × shall not be subject to  
  > (2) Limitation on transfer. Funds provided by paragraph (1) shall not be subject to any transfer authority provided by law.
- [u0012](text/part-001.md#u0012) 123. Limitation on advance appropriations in the Senate: 3 × waived, waiver  
  > (3) Supermajority waiver and appeal.
- [u0100](text/part-002.md#u0100) 265. Waiver: 4 × waive, waiver  
  > 265. Waiver.
- [u0101](text/part-002.md#u0101) 266. Exemption: 1 × shall not apply  
  > 266. Exemption. This title shall not apply to administrative actions with direct spending cost of less than—
- [u0108](text/part-003.md#u0108) 302. Pilot projects for promoting accountability by measuring work outcomes: 1 × notwithstanding any other provision of law  
  > (4) Duration. The pilot under this subsection shall be in effect for 6 fiscal years, with one year to establish benchmark data and negotiate targets and five years to measure performance against the targets, and shall supersede the requirements under section 407 for such fiscal years, notwithstanding any other provision of law.
- [u0109](text/part-003.md#u0109) 303. Elimination of small checks scheme: 1 × without regard to  
  > (6) Special rule regarding calculation of the minimum participation rate. The Secretary shall determine participation rates under this section without regard to any individual engaged in work in a family that receives no assistance under this part and less than $35 in assistance funded with qualified State expenditures (as defined in section 409(a)(7)(B)(i)).
- [u0115](text/part-003.md#u0115) 314. Waiver transparency: 2 × waiver  
  > 314. Waiver transparency. Not later than 30 days after the date of enactment of this Act, the Secretary of Agriculture shall make public all available State waiver requests, including all supporting data from the State, and agency approvals of such requests, including relevant documentation on the utilization …
- [u0119](text/part-003.md#u0119) 324. Expediting completion of the Mountain Valley Pipeline: 3 × notwithstanding any other provision of law  
  > (c) Approval and ratification and maintenance of existing authorizations. Notwithstanding any other provision of law—
- [u0120](text/part-004.md#u0120) 401. Temporary extension of public debt limit: 1 × shall not apply  
  > (a) In General. Section 3101(b) of title 31, United States Code, shall not apply for the period beginning on the date of the enactment of this Act and ending on January 1, 2025.

## judicial_review (4 hits in 1 units)

- [u0119](text/part-003.md#u0119) 324. Expediting completion of the Mountain Valley Pipeline: 4 × approves all authorizations, exclusive jurisdiction, no court shall have jurisdiction, ratifies  
  > (1) Congress hereby ratifies and approves all authorizations, permits, verifications, extensions, biological opinions, incidental take statements, and any other approvals or orders issued pursuant to Federal law necessary for the construction and initial operation at full capacity of the Mountain Valley Pipeline; and

## environment (78 hits in 3 units)

- [u0002](text/part-001.md#u0002) 2. Table of contents: 1 × pipeline  
  > Sec. 324. Expediting completion of the Mountain Valley Pipeline.
- [u0116](text/part-003.md#u0116) 321. Builder Act: 62 × categorical exclusion, environmental assessment, environmental impact statement, environmental review, national environmental policy act, nepa  
  > (a) Paragraph (2) of section 102. Section 102(2) of the National Environmental Policy Act of 1969 (42 U.S.C. 4332(2)) is amended—
- [u0119](text/part-003.md#u0119) 324. Expediting completion of the Mountain Valley Pipeline: 15 × emissions, pipeline  
  > 324. Expediting completion of the Mountain Valley Pipeline.

## surveillance (1 hits in 1 units)

- [u0052](text/part-002.md#u0052) 39. : 1 × information sharing  
  > 39. The unobligated balances of amounts made available under the heading “Department of Justice—General Administration—Justice Information Sharing Technology” in title II of division B of Public Law 116–136 are hereby permanently rescinded.

## sunset_or_repeal (88 hits in 86 units)

- [u0002](text/part-001.md#u0002) 2. Table of contents: 1 × sunset  
  > Sec. 268. Sunset.
- [u0005](text/part-001.md#u0005) 102. Special adjustments for fiscal years 2024 and 2025: 2 × shall have no force or effect  
  > (3) Reversal. If, after January 1, 2024, there are enacted into law each of the full year discretionary appropriation Acts, then the adjustment to the applicable discretionary spending limits in paragraph (1) shall have no force or effect, and the discretionary spending limits for the revised security category and revised nonsecurity category for the applicable fiscal year shall be such limits as in effect on December 31 of the applicable fiscal year.
- [u0015](text/part-002.md#u0015) 2. : 1 × rescinded  
  > 2. The unobligated balances from the following appropriations, in the following amounts and subject to the conditions specified below, are hereby permanently rescinded:
- [u0016](text/part-002.md#u0016) 3. : 1 × rescinded  
  > 3. The unobligated balances of amounts made available under the heading “Agricultural Programs—Office of the Secretary” in title I of division B of Public Law 116–136 are hereby permanently rescinded.
- [u0017](text/part-002.md#u0017) 4. : 1 × rescinded  
  > 4. The unobligated balances of amounts made available by section 751 in title VII of division N of Public Law 116–260 are hereby permanently rescinded, except for funds made available by section 601 of division HH of Public Law 117–328.
- [u0018](text/part-002.md#u0018) 5. : 1 × rescinded  
  > 5. The unobligated balances of amounts made available by section 753 in title VII of division N of Public Law 116–260 are hereby permanently rescinded.
- [u0019](text/part-002.md#u0019) 6. : 1 × rescinded  
  > 6. The unobligated balances of amounts made available by section 754 in title VII of division N of Public Law 116–260 are hereby permanently rescinded.
- [u0020](text/part-002.md#u0020) 7. : 1 × rescinded  
  > 7. The unobligated balances of amounts made available by section 762(i) in title VII of division N of Public Law 116–260 are hereby permanently rescinded.
- [u0021](text/part-002.md#u0021) 8. : 1 × rescinded  
  > 8. The unobligated balances of amounts made available by section 764(f) in title VII of division N of Public Law 116–260 are hereby permanently rescinded.
- [u0022](text/part-002.md#u0022) 9. : 1 × rescinded  
  > 9. The unobligated balances of amounts made available by section 1001 of Public Law 117–2 are hereby permanently rescinded.
- [u0023](text/part-002.md#u0023) 10. : 1 × rescinded  
  > 10. Of the unobligated balances of amounts made available by section 4027 of title IV of division A of Public Law 116–136, $200,000,000 are hereby permanently rescinded.
- [u0024](text/part-002.md#u0024) 11. : 1 × rescinded  
  > 11. Of the unobligated balances of amounts made available by section 4120 of title IV of division A of Public Law 116–136, $295,000,000 are hereby permanently rescinded.
- [u0025](text/part-002.md#u0025) 12. : 1 × rescinded  
  > 12. The unobligated balances of amounts made available by section 7301(c) of Public Law 117–2 are hereby permanently rescinded.
- [u0026](text/part-002.md#u0026) 13. : 1 × rescinded  
  > 13. The unobligated balances of amounts made available by section 104A(m) of the Community Development Banking and Financial Institutions Act of 1994 (12 U.S.C. 4701 et seq.), as added by section 522 of title V of division N of Public Law 116–260 are hereby permanently rescinded, with the exception of $284,500,000, which shall remain available for necessary expenses associated with the making of awards announced prior to the enactment of this Act.
- [u0027](text/part-002.md#u0027) 14. : 1 × rescinded  
  > 14. Of the unobligated balances of amounts made available by section 3301(a)(2)(A) of Public Law 117–2, $150,000,000 are hereby permanently rescinded.
- [u0028](text/part-002.md#u0028) 15. : 1 × rescinded  
  > 15. The unobligated balances of amounts made available by section 411 in subtitle A of title IV of division N of Public Law 116–260 are hereby permanently rescinded.
- [u0029](text/part-002.md#u0029) 16. : 1 × rescinded  
  > 16. The unobligated balances of amounts made available by subsection (a) of section 2206 of Public Law 117–2 are hereby permanently rescinded, with the exception of amounts allocated under paragraphs (6) and (7) of subsection (b) of such section.
- [u0030](text/part-002.md#u0030) 17. : 1 × rescinded  
  > 17. The unobligated balances of amounts made available by section 2001 of Public Law 117–2 are hereby permanently rescinded.
- [u0031](text/part-002.md#u0031) 18. : 1 × rescinded  
  > 18. The unobligated balances of amounts made available by section 2002 of Public Law 117–2 are hereby permanently rescinded.
- [u0032](text/part-002.md#u0032) 19. : 1 × rescinded  
  > 19. The unobligated balances of amounts made available by section 2003 of Public Law 117–2 are hereby permanently rescinded.
- [u0033](text/part-002.md#u0033) 20. : 1 × rescinded  
  > 20. The unobligated balances of amounts made available under the heading “Federal Highway Administration—Highway Infrastructure Programs” in title IV of division M of Public Law 116–260 are hereby permanently rescinded.
- [u0034](text/part-002.md#u0034) 21. : 1 × rescinded  
  > 21. The unobligated balances of amounts made available by section 7202(a) of Public Law 117–2 are hereby permanently rescinded.
- [u0035](text/part-002.md#u0035) 22. : 1 × rescinded  
  > … of amounts made available by sections 5002(b) and 5006(a)(2) of Public Law 117–2, including any amounts transferred and merged with “Small Business Administration—Disaster Loans Program Account” pursuant to section 90007(b)(2)(A) of Public Law 117–58 that remain unobligated, are hereby permanently rescinded.
- [u0036](text/part-002.md#u0036) 23. : 1 × rescinded  
  > 23. The unobligated balances of amounts made available under the heading “Independent Agencies—Small Business Administration—Disaster Loans Program Account” in title II of division B of Public Law 116–139 are hereby permanently rescinded.
- [u0037](text/part-002.md#u0037) 24. : 1 × rescinded  
  > 24. Of the unobligated balances of amounts made available by section 2118(a) of title II of division A of Public Law 116–136, as added by section 9032 of Public Law 117–2, $1,000,000,000 are hereby permanently rescinded.
- [u0038](text/part-002.md#u0038) 25. : 1 × rescinded  
  > 25. The unobligated balances of amounts made available under the heading “Department of Housing and Urban Development—Public and Indian Housing—Tenant-Based Rental Assistance” in title XII of division B of Public Law 116–136 are hereby permanently rescinded.
- [u0039](text/part-002.md#u0039) 26. : 1 × rescinded  
  > 26. The unobligated balances of amounts made available under the heading “Department of Housing and Urban Development—Public and Indian Housing—Native American Programs” in title XII of division B of Public Law 116–136 are hereby permanently rescinded.
- [u0040](text/part-002.md#u0040) 27. : 1 × rescinded  
  > 27. The unobligated balances of amounts made available under the heading “Department of Housing and Urban Development—Housing Programs—Housing for Persons with Disabilities” in title XII of division B of Public Law 116–136 are hereby permanently rescinded.
- [u0041](text/part-002.md#u0041) 28. : 1 × rescinded  
  > 28. The unobligated balances of amounts made available under the heading “Department of Housing and Urban Development—Housing Programs—Project-Based Rental Assistance” in title XII of division B of Public Law 116–136 are hereby permanently rescinded.
- [u0042](text/part-002.md#u0042) 29. : 1 × rescinded  
  > 29. The unobligated balances of amounts made available under the heading “Department of Housing and Urban Development—Housing Programs—Housing for the Elderly” in title XII of division B of Public Law 116–136 are hereby permanently rescinded.
- [u0043](text/part-002.md#u0043) 30. : 1 × rescinded  
  > 30. The unobligated balances of amounts made available by section 3208(a) of Public Law 117–2 are hereby permanently rescinded.
- [u0044](text/part-002.md#u0044) 31. : 1 × rescinded  
  > 31. The unobligated balances of amounts made available under the heading “Department of Transportation—Office of the Secretary—Salaries and Expenses” in title XII of division B of Public Law 116–136 are hereby permanently rescinded.
- [u0045](text/part-002.md#u0045) 32. : 1 × rescinded  
  > 32. The unobligated balances of amounts made available under the heading “Department of Transportation—Office of the Secretary—Essential Air Service” in title XII of division B of Public Law 116–136 are hereby permanently rescinded.
- [u0046](text/part-002.md#u0046) 33. : 1 × rescinded  
  > 33. The unobligated balances of amounts made available under the heading “Department of Transportation—Federal Aviation Administration—Grants-In-Aid for Airports” in title XII of division B of Public Law 116–136 are hereby permanently rescinded.
- [u0047](text/part-002.md#u0047) 34. : 1 × rescinded  
  > 34. The unobligated balances of amounts made available by section 7101 of Public Law 117–2 are hereby permanently rescinded.
- [u0048](text/part-002.md#u0048) 35. : 1 × rescinded  
  > 35. The unobligated balances of amounts made available by section 7102(a)(1) of Public Law 117–2 are hereby permanently rescinded.
- [u0049](text/part-002.md#u0049) 36. : 1 × rescinded  
  > 36. The unobligated balances of amounts made available by section 501(a)(1) of title V of division N of Public Law 116–260 are hereby permanently rescinded.
- [u0050](text/part-002.md#u0050) 37. : 1 × rescinded  
  > 37. The unobligated balances of amounts made available by section 9601(d)(1) of Public Law 117–2 are hereby permanently rescinded.
- [u0051](text/part-002.md#u0051) 38. : 1 × rescinded  
  > 38. The unobligated balances of amounts made available by section 4009 of Public Law 117–2 are hereby permanently rescinded.
- [u0052](text/part-002.md#u0052) 39. : 1 × rescinded  
  > 39. The unobligated balances of amounts made available under the heading “Department of Justice—General Administration—Justice Information Sharing Technology” in title II of division B of Public Law 116–136 are hereby permanently rescinded.
- [u0053](text/part-002.md#u0053) 40. : 1 × rescinded  
  > 40. Of the unobligated balances of amounts made available under the heading “Department of Defense—Procurement—Defense Production Act Purchases” in title III of division B of Public Law 116–136, $61,381,230 are hereby permanently rescinded.
- [u0054](text/part-002.md#u0054) 41. : 1 × rescinded  
  > … amounts made available under the heading “Department of State—Administration of Foreign Affairs—Diplomatic Programs” in title XI of division B of Public Law 116–136 and subsequently transferred to the Department of State’s “Educational and Cultural Exchange Programs” account are hereby permanently rescinded.
- [u0055](text/part-002.md#u0055) 42. : 1 × rescinded  
  > 42. The unobligated balances of amounts made available under the heading “Bilateral Economic Assistance—Department of State—Migration and Refugee Assistance” in title XI of division B of Public Law 116–136 are hereby permanently rescinded.
- [u0056](text/part-002.md#u0056) 43. : 1 × rescinded  
  > 43. The unobligated balances of amounts made available under the heading “Bilateral Economic Assistance—Funds Appropriated to the President—International Disaster Assistance” in title XI of division B of Public Law 116–136 are hereby permanently rescinded.
- [u0057](text/part-002.md#u0057) 44. : 1 × rescinded  
  > 44. The unobligated balances of amounts made available under the heading “Department of State—Administration of Foreign Affairs—Sudan Claims” in title IX of division K of Public Law 116–260 are hereby permanently rescinded.
- [u0058](text/part-002.md#u0058) 45. : 1 × rescinded  
  > 45. The unobligated balances of amounts made available under the heading “Bilateral Economic Assistance—Funds Appropriated to the President—Economic Support Fund” in title IX of division K of Public Law 116–260 are hereby permanently rescinded.
- [u0059](text/part-002.md#u0059) 46. : 1 × rescinded  
  > 46. The unobligated balances of amounts made available under the heading “Federal Communications Commission—Salaries and Expenses” in title V of division B of Public Law 116–136 are hereby permanently rescinded.
- [u0060](text/part-002.md#u0060) 47. : 1 × rescinded  
  > 47. The unobligated balances of amounts made available under the heading “Independent Agencies—Small Business Administration—Emergency EIDL Grants” in title II of division B of Public Law 116–139 are hereby permanently rescinded.
- [u0061](text/part-002.md#u0061) 48. : 1 × rescinded  
  > 48. The unobligated balances of amounts made available by section 323(d)(1)(B) of title III of division N of Public Law 116–260 are hereby permanently rescinded.
- [u0062](text/part-002.md#u0062) 49. : 1 × rescinded  
  > 49. The unobligated balances of amounts made available by section 323(d)(1)(E)(i) of title III of division N of Public Law 116–260 are hereby permanently rescinded.
- [u0063](text/part-002.md#u0063) 50. : 1 × rescinded  
  > 50. The unobligated balances of amounts made available by section 902(c)(5) of title IX of division N of Public Law 116–260 are hereby permanently rescinded.
- [u0064](text/part-002.md#u0064) 51. : 1 × rescinded  
  > 51. The unobligated balances of amounts made available by section 905(b) of title IX of division N of Public Law 116–260 are hereby permanently rescinded.
- [u0065](text/part-002.md#u0065) 52. : 1 × rescinded  
  > 52. The unobligated balances of amounts made available by section 5003(b)(2)(A) of Public Law 117–2 are hereby permanently rescinded.
- [u0066](text/part-002.md#u0066) 53. : 1 × rescinded  
  > 53. The unobligated balances of amounts described in the tenth proviso under the heading “Administration for Children and Families—Payments to States for the Child Care and Development Block Grant” in title III of division M of Public Law 116–260 are hereby permanently rescinded.
- [u0067](text/part-002.md#u0067) 54. : 1 × rescinded  
  > 54. The unobligated balances of amounts made available by section 2201(b) of Public Law 117–2 are hereby permanently rescinded.
- [u0068](text/part-002.md#u0068) 55. : 1 × rescinded  
  > 55. The unobligated balances of amounts made available by section 2204(d)(1) of Public Law 117–2, including any amounts made available by amendments made by such section, are hereby permanently rescinded.
- [u0069](text/part-002.md#u0069) 56. : 1 × rescinded  
  > 56. The unobligated balances of amounts made available by section 2205 of Public Law 117–2 are hereby permanently rescinded.
- [u0070](text/part-002.md#u0070) 57. : 1 × rescinded  
  > 57. The unobligated balances of amounts made available by section 2912(a) of Public Law 117–2 are hereby permanently rescinded.
- [u0071](text/part-002.md#u0071) 58. : 1 × rescinded  
  > 58. The unobligated balances of amounts made available by section 403(c) of the Social Security Act, as added by section 9201 of Public Law 117–2 are hereby permanently rescinded.
- [u0072](text/part-002.md#u0072) 59. : 1 × rescinded  
  > 59. The unobligated balances of amounts made available by section 816(f) of the Native American Programs Act of 1974 (42 U.S.C. 2992d(f)), as added by section 11004 of Public Law 117–2, are hereby permanently rescinded.
- [u0073](text/part-002.md#u0073) 60. : 1 × rescinded  
  > 60. The unobligated balances of amounts made available under the heading “Rural Development Programs—Rural Utilities Service—Distance Learning, Telemedicine, and Broadband Program” in title I of division B of Public Law 116–136 are hereby permanently rescinded.
- [u0074](text/part-002.md#u0074) 61. : 1 × rescinded  
  > 61. The unobligated balances of amounts made available by section 752 of title VII of division N of Public Law 116–260 are hereby permanently rescinded.
- [u0075](text/part-002.md#u0075) 62. : 1 × rescinded  
  > 62. The unobligated balances of amounts made available by section 1002(c) of Public Law 117–2, are hereby permanently rescinded.
- [u0076](text/part-002.md#u0076) 63. : 1 × rescinded  
  > 63. The unobligated balances of amounts made available by section 3207(a) of Public Law 117–2 are hereby permanently rescinded.
- [u0077](text/part-002.md#u0077) 64. : 1 × rescinded  
  > 64. The unobligated balances of amounts made available under the heading “Department of Energy—Energy Programs—Science” in title IV of division B of Public Law 116–136 are hereby permanently rescinded.
- [u0078](text/part-002.md#u0078) 65. : 1 × rescinded  
  > 65. The unobligated balances of amounts made available by section 6003 of Public Law 117–2 are hereby permanently rescinded.
- [u0079](text/part-002.md#u0079) 66. : 1 × rescinded  
  > 66. The unobligated balances of amounts made available by section 11002(a) of Public Law 117–2 are hereby permanently rescinded.
- [u0080](text/part-002.md#u0080) 67. : 1 × rescinded  
  > 67. The unobligated balances of amounts made available under the heading “Department of Education—Departmental Management—Program Administration” in title III of division M of Public Law 116–260 are hereby permanently rescinded.
- [u0081](text/part-002.md#u0081) 68. : 1 × rescinded  
  > 68. The unobligated balances of amounts made available by section 2007 of Public Law 117–2 are hereby permanently rescinded.
- [u0082](text/part-002.md#u0082) 69. : 1 × rescinded  
  > 69. The unobligated balances of amounts made available by section 2010 of Public Law 117–2 are hereby permanently rescinded.
- [u0083](text/part-002.md#u0083) 70. : 1 × rescinded  
  > 70. The unobligated balances of amounts made available by section 2011 of Public Law 117–2 are hereby permanently rescinded.
- [u0084](text/part-002.md#u0084) 71. : 1 × rescinded  
  > 71. The unobligated balances of amounts made available by section 11006 of Public Law 117–2 are hereby permanently rescinded.
- [u0085](text/part-002.md#u0085) 72. : 1 × rescinded  
  > 72. Of the unobligated balances of amounts made available by section 6002(a) of Public Law 117–2, all but $22,000,000 are hereby permanently rescinded.
- [u0086](text/part-002.md#u0086) 73. : 1 × rescinded  
  > 73. The unobligated balances of amounts made available by section 2101(a) of Public Law 117–2 are hereby permanently rescinded, with the exception of $1,892,718 for the Office of the Solicitor within the Departmental Management account and amounts allocated for the Office of Inspector General under paragraph (2) of subsection (b) of such section.
- [u0087](text/part-002.md#u0087) 74. : 1 × rescinded  
  > 74. The unobligated balances of amounts made available by section 2110(g) of Public Law 116–136, as amended, are hereby permanently rescinded.
- [u0088](text/part-002.md#u0088) 75. : 1 × rescinded  
  > 75. The unobligated balances of amounts made available under the heading “General Services Administration—General Activities—Federal Citizen Services Fund” in title V of division B of Public Law 116–136 are hereby permanently rescinded.
- [u0089](text/part-002.md#u0089) 76. : 1 × rescinded  
  > 76. The unobligated balances of amounts made available by section 2021 of Public Law 117–2 are hereby permanently rescinded.
- [u0090](text/part-002.md#u0090) 77. : 1 × rescinded  
  > 77. The unobligated balances of amounts made available by section 2022 of Public Law 117–2 are hereby permanently rescinded.
- [u0091](text/part-002.md#u0091) 78. : 1 × rescinded  
  > 78. The unobligated balances of amounts made available by section 2023 of Public Law 117–2 are hereby permanently rescinded.
- [u0092](text/part-002.md#u0092) 79. : 1 × rescinded  
  > 79. The unobligated balances of amounts made available by section 2(c)(2)(D)(v) of the Railroad Unemployment Insurance Act (45 U.S.C. 352(c)(2)(D)(v)), as amended, are hereby permanently rescinded.
- [u0093](text/part-002.md#u0093) 80. : 1 × rescinded  
  > 80. The unobligated balances of amounts made available by section 2904 of Public Law 117–2 are hereby permanently rescinded, with the exception of $500,000 for the Railroad Retirement Board Office of Inspector General.
- [u0094](text/part-002.md#u0094) 81. : 1 × rescinded  
  > 81. The unobligated balances of amounts made available by section 7404(a) of Public Law 117–2 are hereby permanently rescinded.
- [u0095](text/part-002.md#u0095) 251. Rescission of certain balances made available to the Internal Revenue Service: 1 × rescinded  
  > …made available for activities of the Internal Revenue Service by paragraphs (1)(A)(ii), (1)(A)(iii), (1)(B), (2), (3), (4), and (5) of section 10301 of Public Law 117–169 (commonly known as the “Inflation Reduction Act of 2022”) as of the date of the enactment of this Act, $1,389,525,000 are hereby rescinded.
- [u0103](text/part-002.md#u0103) 268. Sunset: 1 × sunset  
  > 268. Sunset. This title shall expire on December 31, 2024.
- [u0106](text/part-002.md#u0106) 271. Termination of suspension of payments on Federal student loans; resumption of accrual of interest and collections: 1 × shall cease to be effective  
  > (a) In general. Sixty days after June 30, 2023, the waivers and modifications described in subsection (c) shall cease to be effective.
- [u0112](text/part-003.md#u0112) 311. Modification of work requirement exemptions: 2 × shall cease to have effect, sunset  
  > (2) Sunset. The amendments made by subsection (a) shall cease to have effect on October 1, 2030.

## congress_itself (2 hits in 1 units)

- [u0012](text/part-001.md#u0012) 123. Limitation on advance appropriations in the Senate: 2 × senator  
  > (4) Form of point of order. A point of order under paragraph (1) may be raised by a Senator as provided in section 313(e) of the Congressional Budget Act of 1974 (2 U.S.C. 644(e)).

## named_beneficiary (1 hits in 1 units)

- [u0117](text/part-003.md#u0117) 322. Interregional Transfer Capability Determination Study: 1 × reliability corporation  
  > (b) Publication. Not later than 18 months after the date of enactment of this Act, the North American Electric Reliability Corporation shall deliver a study to Federal Energy Regulatory Commission, which shall publish the study required in subsection (a) in the Federal Register and seek public comments.

## definition_carveout (2 hits in 2 units)

- [u0098](text/part-002.md#u0098) 263. Requirements for administrative actions that affect direct spending: 1 × does not include  
  > (ii) No offset. If the written notice regarding a proposed covered discretionary administrative action that would increase direct spending does not include a proposal to offset the increased direct spending as determined in clause (i), the Director shall return the written notice to the agency for resubmission in accordance with this title.
- [u0116](text/part-003.md#u0116) 321. Builder Act: 1 × does not include  
  > (B) Exclusion. The term “major Federal action” does not include—
