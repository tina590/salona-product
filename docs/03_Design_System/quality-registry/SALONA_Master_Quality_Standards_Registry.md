# SALONA — Master Quality Standards Registry

Version 1.0.0 · 2026-12-14 · REG-06 · Subject to final product owner approval

> **Evidence notice.** No customer application, build, repository or test environment was available. Every implementation status is Unknown and every application verification is Not tested. Design Center cards and mockups are design references (EV-02) and never prove working functionality. No score in this registry was produced by self-assessment.

## 1. Purpose and authority

REG-06 is the single register for quality requirements, verification, defects and release decisions. It does not create a new quality standard: the methods are Ch10 Design Governance & Quality (§18 Product Craft Score, §21 audits, §22 acceptance, §23 Screen Quality Index, §24 gates, §25 defects, §26 testing, §33 regression, §35 release, §36 pilot). Where the REG-06 brief and Ch10 differ, Ch10 is kept and the difference is logged (Quality conflict register, §20).

## 2. Assessment levels

| Level | Name | Scope |
|---|---|---|
| L1 | Component quality | Reusable component behaviour (Ch10 §21.1 Component audit) |
| L2 | Screen quality | Complete functional destination (Screen audit) |
| L3 | Journey quality | End-to-end customer experience (Journey audit) |

## 3. Assessment statuses

Ch10 §23.5 approves five statuses. The brief's seven are a view mapped onto them (QC-01). *Not verified* is never *Failed*, and *Not applicable* is never *Missing*.

| Ch10 status | Meaning |
|---|---|
| Pass | Requirement verified with appropriate evidence |
| Fail | Requirement evaluated and not satisfied |
| Not tested | Verification has not been performed |
| Blocked | Verification cannot proceed due to dependency |
| Not applicable | Exclusion justified and recorded |

| Brief status | Recorded as (Ch10) | Rule |
|---|---|---|
| Compliant | Pass | Evidence required |
| Partially compliant | Fail | Proposed: counts as Fail for gates (QC-01) |
| Noncompliant | Fail |  |
| Missing | Fail | Proposed: required item absent (QC-01) |
| Not applicable | Not applicable | Reason required; weight redistributed (Ch10 §23.2) |
| Not verified | Not tested | Stays visible; never scored as passed |
| Blocked | Blocked | Name the dependency |

## 4. Evidence types

Every verification record names environment, build/version, platform, language, date and test conditions. A mockup or Design Center card (EV-02) is never evidence of working functionality.

| ID | Type | Ch10 §26.4 source |
|---|---|---|
| EV-01 | Approved specification | Ch10 §26.4 authorized review records |
| EV-02 | Design reference | Design Center card or mockup; never proof of working functionality |
| EV-03 | Rendered screenshot | Screenshots of actual rendered screens |
| EV-04 | Source-code inspection | Component inspection results |
| EV-05 | Computed style inspection | Component inspection results |
| EV-06 | Automated test result | Executed test results |
| EV-07 | Manual interaction test | Executed test results / screen recordings |
| EV-08 | Accessibility test | Accessibility tool results |
| EV-09 | Assistive technology test | Screen-reader testing |
| EV-10 | End-to-end journey test | Executed test results |
| EV-11 | Authoritative backend response | Transaction records from safe test environments / logs |
| EV-12 | Defect reproduction | Relevant logs, recordings |
| EV-13 | Regression verification | Executed regression results |
| EV-14 | Approved owner decision | Authorized review records |

## 5. Screen Quality Index (Ch10 §23)

Contribution = rating ÷ 5 × weight. Ratings 1–5. A dimension is excluded only when genuinely not applicable, with a written reason; its weight is redistributed proportionally across the remaining dimensions (§23.2). An unverified dimension is never counted as passed: the SQI is reported as *Incomplete* until every applicable dimension is rated with evidence. A score never compensates for a failed mandatory gate or an open P0/P1 defect.

| ID | Ch10 dimension | Brief alias (QC-02) | Weight | §22 acceptance group |
|---|---|---|---|---|
| QA-01 | Functional completeness | Functional correctness | 15 | FC |
| QA-02 | UX and usability | User experience | 10 | UX |
| QA-03 | Visual identity | Visual quality | 8 | VI |
| QA-04 | Typography and content | Typography | 7 | TY |
| QA-05 | Layout and spacing | Layout and spacing | 7 | LS |
| QA-06 | Component consistency | Component consistency | 8 | CC |
| QA-07 | Navigation and continuity | Navigation | 8 | NV |
| QA-08 | Interaction and system states | System states | 8 | ST |
| QA-09 | Arabic and localization | Arabic localization | 7 | AR |
| QA-10 | Accessibility | Accessibility | 10 | AC |
| QA-11 | Commercial and data integrity | Commercial and data accuracy | 7 | CD |
| QA-12 | Product craft | Product craftsmanship | 5 | PC |

| Rating | Meaning |
|---|---|
| 1 | Major deficiencies |
| 2 | Below required quality |
| 3 | Acceptable baseline |
| 4 | Strong implementation |
| 5 | Excellent implementation supported by evidence |

| Score ≥ | Band |
|---|---|
| 95 | Excellent quality |
| 90 | Quality target achieved |
| 80 | Refinement required |
| 70 | Significant corrections required |
| 0 | Substantial revision required |

Target: 90 (Ch10 §23.4).

## 6. Product Craft Score (Ch10 §18)

| ID | Dimension | Weight |
|---|---|---|
| PC-D1 | Visual restraint | 15 |
| PC-D2 | Information hierarchy | 15 |
| PC-D3 | Component consistency | 15 |
| PC-D4 | Typography quality | 10 |
| PC-D5 | Spacing and alignment | 10 |
| PC-D6 | Information density | 10 |
| PC-D7 | Authentic content | 10 |
| PC-D8 | Arabic visual quality | 10 |
| PC-D9 | Functional visual details | 5 |

| Rating | Meaning |
|---|---|
| 1 | Poor |
| 2 | Weak |
| 3 | Acceptable |
| 4 | Strong |
| 5 | Excellent |

| Score ≥ | Band |
|---|---|
| 90 | Visual quality target achieved |
| 80 | Strong but requires further refinement |
| 70 | Targeted improvements required |
| 0 | Substantial refinement required |

Target: 90. The score is produced by an authorized reviewer, never by the designer of the item (Ch10 §20 independent review).

## 7. Requirement inventory

| Kind | Count |
|---|---|
| Rule | 736 |
| Acceptance criterion | 567 |
| Scenario | 334 |
| Decision | 66 |
| Prohibited pattern | 64 |
| Journey | 25 |
| Release readiness item | 18 |
| Release-blocking condition | 14 |
| Change classification | 13 |
| Journey metric | 12 |
| Audit dimension | 12 |
| Release gate | 10 |
| Governing system | 6 |
| Evaluation method | 5 |

Total 1882 records from Ch01–Ch10 (1780 Approved, 102 Proposed from Ch04). 28 repeated rows inside a chapter were skipped; 25 IDs occur in two chapters and are keyed by chapter (QC-06). Full list: `salona-quality-requirements.json` and `SALONA_Requirement_Traceability_Matrix.md`.

## 8. Audits

Each audit runs against its governing registry. Results below are the current state, not a certification.

| Audit | Governing source | Current finding | Application status |
|---|---|---|---|
| Colour | REG-01 v1.1.0 | Registry contrast computed; cards still on v1 neutrals (DEF-0003) | Not tested in app |
| Typography | REG-02 v1.0.0 | Font files verified (REG-02 evidence) | Not tested in app |
| Design tokens | REG-03 v1.0.0 | Static audit of Design Center and mockups (§13) | Not tested in app |
| Components | REG-04 v1.0.0 | 75 components; 43 interactive cards; 6 Ch05 components without demo | Not tested in app |
| Templates | REG-05 v1.0.0 | Validator 0 errors (DCT-002) | Not tested in app |
| Functional | Functional Blueprint | Blueprint not available | Blocked |
| UX | Ch06, Ch09 | — | Not tested |
| Anti-generic design | Ch03 TC-P01–32, Ch10 AI-01–32 | Prohibited pattern register recovered (§9) | Not tested |
| Navigation (4 tabs) | Ch06 §4 | — | Not tested |
| System states | Ch07 | REG-05 state matrix: 130 of 224 cells applicable | Not tested |
| Arabic | Ch08, REG-02 | — | Not tested |
| Accessibility WCAG 2.2 AA | Ch08 | Computed contrast only | Not tested |
| Commercial | Ch09 | Mockup defects DEF-0004 | Not tested |
| Booking integrity | Ch09, Functional Blueprint | Blueprint not available | Blocked |
| Journeys | Ch08 AJ-01–25 | Inventory recovered (§10) | Not tested |
| Interruptions | Ch06 NS, Ch09 | 14 conditions mapped (§11) | Not tested |
| Responsive 320–1440 | Ch04, REG-05 | Preview width switching in the REG-05 card is not responsive testing | Not tested |
| Content stress | REG-05 FX-01–12 | Fictional fixtures defined | Not tested |
| Performance | Ch09, Ch10 §26 | No measurements exist; none are estimated | Not tested |
| Privacy and security | Ch08 RB-13, Ch10 G05 | — | Not tested |

## 9. Prohibited-pattern register (anti-generic audit)

| Key | Pattern | Source |
|---|---|---|
| Ch03/TC-P01 | Unapproved typefaces | Ch03 §26.6 |
| Ch03/TC-P02 | Excessive font-family variation | Ch03 §26.6 |
| Ch03/TC-P03 | Oversized ordinary page titles | Ch03 §26.6 |
| Ch03/TC-P04 | Decorative marketing typography on functional screens | Ch03 §26.6 |
| Ch03/TC-P05 | Random font sizes | Ch03 §26.6 |
| Ch03/TC-P06 | Artificial Arabic character spacing | Ch03 §26.6 |
| Ch03/TC-P07 | Synthetic font weights | Ch03 §26.6 |
| Ch03/TC-P08 | Unnecessary bold paragraphs | Ch03 §26.6 |
| Ch03/TC-P09 | Excessive uppercase labels | Ch03 §26.6 |
| Ch03/TC-P10 | Unreadable supporting information | Ch03 §26.6 |
| Ch03/TC-P11 | Disabled text colours for essential information | Ch03 §26.6 |
| Ch03/TC-P12 | Truncated commercial amounts | Ch03 §26.6 |
| Ch03/TC-P13 | Hidden price qualifiers | Ch03 §26.6 |
| Ch03/TC-P14 | Truncated booking-critical information | Ch03 §26.6 |
| Ch03/TC-P15 | Shrinking essential text to fit fixed containers | Ch03 §26.6 |
| Ch03/TC-P16 | Unnecessary welcome messages | Ch03 §26.6 |
| Ch03/TC-P17 | Generic AI-generated marketing copy | Ch03 §26.6 |
| Ch03/TC-P18 | Beauty-related guilt language | Ch03 §26.6 |
| Ch03/TC-P19 | Unsupported promotional claims | Ch03 §26.6 |
| Ch03/TC-P20 | Excessive emotional language | Ch03 §26.6 |
| Ch03/TC-P21 | Ambiguous commitment buttons | Ch03 §26.6 |
| Ch03/TC-P22 | False success messages | Ch03 §26.6 |
| Ch03/TC-P23 | False booking confirmation | Ch03 §26.6 |
| Ch03/TC-P24 | Confusing payment and booking status | Ch03 §26.6 |
| Ch03/TC-P25 | Technical errors presented without useful explanation | Ch03 §26.6 |
| Ch03/TC-P26 | Unnecessary repeated instructions | Ch03 §26.6 |
| Ch03/TC-P27 | Inconsistent Arabic terminology | Ch03 §26.6 |
| Ch03/TC-P28 | Hardcoded competing translations | Ch03 §26.6 |
| Ch03/TC-P29 | Raw localization keys | Ch03 §26.6 |
| Ch03/TC-P30 | Fabricated translations of customer content | Ch03 §26.6 |
| Ch03/TC-P31 | Unsupported price or availability claims | Ch03 §26.6 |
| Ch03/TC-P32 | Decorative emojis replacing functional icons | Ch03 §26.6 |
| Ch10/AI-01 | Decorative gradients on functional screens | Ch10 §16.3 |
| Ch10/AI-02 | Excessive nested cards | Ch10 §16.3 |
| Ch10/AI-03 | Arbitrary pastel category backgrounds | Ch10 §16.3 |
| Ch10/AI-04 | Unnecessary glassmorphism | Ch10 §16.3 |
| Ch10/AI-05 | Decorative glow effects | Ch10 §16.3 |
| Ch10/AI-06 | Oversized rounded containers | Ch10 §16.3 |
| Ch10/AI-07 | Unnecessarily large primary buttons | Ch10 §16.3 |
| Ch10/AI-08 | Full-width treatment for every action | Ch10 §16.3 |
| Ch10/AI-09 | Excessive icon containers | Ch10 §16.3 |
| Ch10/AI-10 | Decorative sparkles without purpose | Ch10 §16.3 |
| Ch10/AI-11 | Generic motivational headlines | Ch10 §16.3 |
| Ch10/AI-12 | Repetitive welcome messages | Ch10 §16.3 |
| Ch10/AI-13 | Marketing copy replacing functionality | Ch10 §16.3 |
| Ch10/AI-14 | Multiple competing primary actions | Ch10 §16.3 |
| Ch10/AI-15 | Excessive status badges | Ch10 §16.3 |
| Ch10/AI-16 | Unnecessary consumer dashboard statistics | Ch10 §16.3 |
| Ch10/AI-17 | Arbitrary section backgrounds | Ch10 §16.3 |
| Ch10/AI-18 | Excessive shadows | Ch10 §16.3 |
| Ch10/AI-19 | Unnecessary animation | Ch10 §16.3 |
| Ch10/AI-20 | Floating decorative elements | Ch10 §16.3 |
| Ch10/AI-21 | Artificially symmetrical content arrangements | Ch10 §16.3 |
| Ch10/AI-22 | Excessive empty space without purpose | Ch10 §16.3 |
| Ch10/AI-23 | Inconsistent visual density | Ch10 §16.3 |
| Ch10/AI-24 | Independent styling of equivalent components | Ch10 §16.3 |
| Ch10/AI-25 | Artificial Arabic character spacing | Ch10 §16.3 |
| Ch10/AI-26 | Generic AI illustrations in ordinary workflows | Ch10 §16.3 |
| Ch10/AI-27 | Fabricated salon photography presented as genuine | Ch10 §16.3 |
| Ch10/AI-28 | Placeholder data presented as production information | Ch10 §16.3 |
| Ch10/AI-29 | Unnecessary promotional interruptions | Ch10 §16.3 |
| Ch10/AI-30 | Copying another application's visual identity | Ch10 §16.3 |
| Ch10/AI-31 | Redesigning approved components without justification | Ch10 §16.3 |
| Ch10/AI-32 | Removing necessary information for aesthetics | Ch10 §16.3 |

## 10. Approved journey inventory (Ch08 §15)

| ID | Journey | Priority | Templates (proposed) | NS scenarios |
|---|---|---|---|---|
| AJ-01 | Launch and discover salons | Critical | TP-01 | NS-01 |
| AJ-02 | Search for services | Critical | TP-02 | NS-02 |
| AJ-03 | Apply and remove filters | High | TP-02, TP-15 | NS-06 |
| AJ-04 | Select city and neighbourhood | Critical | TP-01, TP-15 | NS-17 |
| AJ-05 | Open salon profile | Critical | TP-04 | NS-03, NS-04, NS-08 |
| AJ-06 | Review service prices and duration | Critical | TP-04, TP-07 | — |
| AJ-07 | Select services and variants | Critical | TP-07, TP-08 | NS-11, NS-12, NS-15 |
| AJ-08 | Select applicable specialist | Critical | TP-07 | NS-13 |
| AJ-09 | Select appointment | Critical | TP-09 | NS-14, NS-22 |
| AJ-10 | Authenticate or register | Critical | TP-05 | NS-09, NS-16 |
| AJ-11 | Review commercial conditions | Critical | TP-10 | NS-23 |
| AJ-12 | Confirm instant booking | Critical | TP-10, TP-11 | NS-25, NS-26 |
| AJ-13 | Submit booking request | Critical | TP-10, TP-11 | NS-25, NS-26 |
| AJ-14 | Understand actual booking status | Critical | TP-11, TP-12 | NS-27 |
| AJ-15 | Access booking management | Critical | TP-12 | NS-07 |
| AJ-16 | Reschedule | Critical | TP-12, TP-09, TP-11 | — |
| AJ-17 | Cancel | Critical | TP-12, TP-15, TP-11 | — |
| AJ-18 | Recover from booking failure | Critical | TP-11, TP-16 | NS-25 |
| AJ-19 | Reconcile unknown transaction | Critical | TP-11, TP-12 | NS-26 |
| AJ-20 | Manage favourites | High | TP-03 | — |
| AJ-21 | Change language | High | TP-13 | NS-35, NS-36 |
| AJ-22 | Manage personal information | High | TP-06, TP-13 | — |
| AJ-23 | Submit eligible review | High | TP-06, TP-12 | — |
| AJ-24 | Rebook eligible service | High | TP-12, TP-07, TP-09, TP-10, TP-11 | NS-30 |
| AJ-25 | Access support | Critical | TP-14 | — |

## 11. Interruption conditions

| Condition | Governing scenario |
|---|---|
| Application closure | NS-21 |
| Connectivity loss | NS-25 |
| Authentication expiration | NS-16 |
| Account switching | NS-32 |
| Incoming notification | NS-19 |
| Availability change | NS-22 |
| Price change | NS-23 |
| Specialist unavailability | Ch09 §8.6 |
| Branch change | Ch06 §5.12 |
| Service configuration change | NS-15 |
| Duplicate submission | NS-26 |
| Unknown transaction outcome | NS-26 |
| Application reopening | NS-21 |
| Deep-link entry | NS-08 |

## 12. Defect classification

| Severity | Name | Definition (Ch10 §25.1) | Release effect |
|---|---|---|---|
| P0 | Critical | Critical failure affecting security, privacy, commercial authorization or essential transactional correctness | Block release |
| P1 | Major | Major functional or accessibility barrier | Block affected release |
| P2 | Moderate | Moderate issue with an effective alternative or limited impact | Prioritized correction |
| P3 | Minor | Minor issue without material functional impact | Scheduled correction |

| Class | Area |
|---|---|
| FUNC | Functional requirement |
| UX | Usability |
| UI | Visual design |
| TOK | Design token |
| COMP | Shared component |
| NAV | Navigation |
| STATE | System state |
| LOC | Localization |
| A11Y | Accessibility |
| COMM | Commercial information |
| DATA | Data integrity |
| SEC | Security |
| PRIV | Privacy |
| PERF | Performance |
| DOC | Documentation |

Lifecycle: Identified → Triaged → Assigned → In progress → Corrected → Ready for retest → Verified → Closed → Reopened → Deferred.

Root-cause levels: Design token; Shared component; Screen template; Individual screen; Navigation; Functional specification; Backend integration; Localization; Shared platform; Documentation / registry. The correction is made at the highest affected level (a token defect is fixed in REG-03, not screen by screen).

### Correction workflow

1. Identify
2. Document
3. Classify
4. Reproduce
5. Investigate
6. Identify root cause
7. Propose correction
8. Obtain approval where required
9. Implement within authorized scope
10. Test
11. Conduct regression verification
12. Close or reopen

Audit mode records findings only. Implementation of a correction is a separate, authorized step; an auditor never changes the customer application during an audit.

## 13. Token compliance (REG-03 static audit)

| Scope | Lengths found | Off-scale | Source |
|---|---|---|---|
| Design Center component cards | 144 | 10 | REG-03 audit |
| Design Center bundle.css | 35 | 19 | REG-03 audit |
| Mockups canvas | 973 | 273 | REG-03 audit |

This is a static file audit of design references. Application token compliance is Not tested.

## 14. Automated checks and visual regression

Automated checks (contrast computation, validators, lint) find a subset of defects. They are never accessibility certification and never replace assistive-technology or manual testing (Ch10 §26). Visual regression needs approved baselines captured from a real build; none exist yet (`SALONA_Visual_Regression_Register.md`).

## 15. Release gates (Ch10 §24)

| Gate | Requirement | Linked RB (proposed, QC-13) | Status |
|---|---|---|---|
| G01 | Essential functionality works correctly. | — | Not verified |
| G02 | Commercial information is accurate. | RB-02 | Not verified |
| G03 | Customer authorization is preserved. | RB-03 | Not verified |
| G04 | Booking outcomes are reliable. | RB-04, RB-11 | Not verified |
| G05 | Applicable privacy and security controls are verified. | RB-13 | Not verified |
| G06 | Applicable accessibility requirements are satisfied. | RB-01, RB-05, RB-06, RB-07, RB-08, RB-09, RB-10, RB-11, RB-12 | Not verified |
| G07 | Arabic and English essential functionality is supported. | RB-14 | Not verified |
| G08 | Critical customer journeys remain operational. | RB-01, RB-07 | Not verified |
| G09 | No applicable release-blocking defects remain. | RB-01, RB-02, RB-03, RB-04, RB-05, RB-06, RB-07, RB-08, RB-09, RB-10, RB-11, RB-12, RB-13, RB-14 | Not verified |
| G10 | Supporting test evidence and approvals are recorded. | — | Not verified |

A failed or unverified mandatory gate blocks release whatever the SQI or PCS score.

## 16. Release readiness statuses

Design, implementation and release statuses are kept separate (QC-05).

| Status | Ch10 source |
|---|---|
| Not assessed |  |
| Assessment in progress |  |
| Requires correction | Ch10 §35.3 |
| Blocked | Ch10 §35.3 |
| Ready for design approval | Ch10 §19.4 Designed |
| Design approved | Ch10 §19.4 |
| Ready for implementation verification | Ch10 §19.4 Implemented |
| Implementation verified | Ch10 §19.4 Verified |
| Ready for release approval | Ch10 §35.3 eligible |
| Release approved | Ch10 §35.1 |

| Resource | Status | Basis |
|---|---|---|
| REG-01 Colour Registry v1.1.0 | Design approved | Owner approval 2026-12-14 |
| REG-02 Typography Registry v1.0.0 | Ready for design approval | Awaiting owner approval |
| REG-03 Token Registry v1.0.0 | Ready for design approval | Awaiting owner approval; Ch04 Proposed |
| REG-04 Component Registry v1.0.0 | Ready for design approval | Awaiting owner approval |
| REG-05 Screen Template Registry v1.0.0 | Ready for design approval | Awaiting owner approval; SR-D01 card open |
| REG-06 Quality Standards Registry v1.0.0 | Ready for design approval | This build; awaiting owner approval |
| Customer application | Not assessed | Repository and builds not available |
| Five-salon pilot | Not assessed | No pilot scope, salons or environment provided |

## 17. Dashboard metrics

Every metric shows numerator and denominator. No percentage is shown where the numerator has no evidence behind it.

| Metric | Value | Of | Definition |
|---|---|---|---|
| Requirements recorded | 1882 | 1882 | All ID-led rows parsed from Ch01–Ch10 plus G01–G10 |
| Requirements approved | 1780 | 1882 | Ch04 is Proposed (QC-11) |
| Requirements verified | 0 | 1882 | No application evidence |
| Requirements with a registry | 1882 | 1882 | Chapter default or §22 group |
| Requirements with a template link | 55 | 1882 | Through Ch06 NS and Ch08 AJ only |
| Acceptance criteria verified | 0 | 567 | Ch01–Ch10 acceptance criteria |
| Scenario tests executed | 0 | 334 | Scenarios need the application |
| Design Center checks passed | 4 | 4 | Executed design-reference checks only |
| Components verified | 0 | 75 | REG-04 components |
| Components with interactive card | 43 | 75 | Design reference only, not implementation |
| Screens with SQI score | 0 | 32 | Not scored: no app; self-scoring own mockups would be self-approval |
| Screens with a design reference | 13 | 32 | Mockups canvas |
| Journeys verified | 0 | 25 | Ch08 AJ-01–25 |
| Release gates verified | 0 | 10 | Ch10 §24 |
| Open defects | 8 | 8 | Design-reference and documentation defects |
| Open P0/P1 defects | 0 | 8 |  |
| Pilot areas assessed | 0 | 16 | No pilot scope |
| Open quality conflicts | 8 | 14 | QC register |

## 18. Quality Center (Design Center)

The Design Center card *Quality Center* shows every register in this folder, generated from the same data. Its assessment tool lets a reviewer select an item and build, rate each SQI or PCS dimension, mark N/A with a reason or Not verified, attach evidence references, draft defects and record tests. It calculates with the Ch10 weights and redistribution, keeps unverified dimensions visible, blocks on gates and P0/P1 defects, and never approves anything. Entries stay in the browser session and export as JSON; nothing is written back to registers without review.

## 19. Pilot readiness

See `SALONA_Pilot_Readiness_Assessment.md`: 16 areas from Ch10 §36.2, all Not assessed.

## 20. Quality conflict register

| ID | Topic | Conflict | Handling | Status |
|---|---|---|---|---|
| QC-01 | Assessment statuses | Brief §05 lists 7 statuses; Ch10 §23.5 approves 5 (Pass, Fail, Not tested, Blocked, Not applicable). | Ch10 statuses kept as the record; brief statuses shown as a mapping. Partially compliant and Missing count as Fail for gates. Owner to confirm. | Open |
| QC-02 | Score dimension names | Brief names (e.g. Functional correctness, Visual quality, Product craftsmanship) differ from Ch10 §18.1 and §23.1. Weights are identical. | Ch10 names and QA-01–12 IDs kept; brief names listed as aliases. | Documented |
| QC-03 | Gate G03 meaning | Brief: 'Access and actions respect approved permissions'. Ch10 §24: 'Customer authorization is preserved' (consent to commitments and charges). | Ch10 wording kept. Permission checks are covered by G05 and Ch06 §6.3. | Open |
| QC-04 | Severity definitions | Brief P0 adds 'inability to complete an essential operation safely'; P1 adds commercial and usability. Ch10 §25.1 definitions are narrower. | Ch10 definitions kept; Ch10 §25.1 also says mandatory requirements stay gates regardless of severity, which covers the brief's cases. | Documented |
| QC-05 | Readiness statuses | Brief §39 lists 10 readiness statuses; Ch10 §19.4 has 8 screen completion statuses and §35.3 a decision matrix. | Brief statuses adopted as a view, each mapped to its Ch10 source; design, implementation and release statuses kept separate. | Documented |
| QC-06 | Duplicate IDs across chapters | 25 IDs appear in two chapters, e.g. Ch01 QA-01–27 (acceptance) vs Ch10 QA-01–12 (audit dimensions); Ch10 §22 ST-01–12 vs Ch07 ST-01–22 states; Ch10 VI/CD/NV/UX vs Ch02/05/06 decisions. | Original IDs kept; every record uses a chapter-qualified key (e.g. Ch10/ST-01). | Documented |
| QC-07 | Ch04 LS-R IDs | Ch04 §18.4 rules LS-R01–10 reuse the IDs of §23 research references LS-R01–07. | Rules kept as LS-R01–10; references are not requirements and are excluded. | Open |
| QC-08 | Ch02 colour values | Ch02 §3.4, §3.5, §4.2, §4.5 and §17.1 values (e.g. success #21835A, warning #A66A16, action #171717) are superseded by REG-01 v1.1.0, which the owner approved on 2026-12-14. | REG-01 is the colour authority for audits. Ch02 still needs a formal amendment through Ch10 change management. | Open |
| QC-09 | Template IDs | REG-05 brief named templates ST-01–16, colliding with Ch07 states. | TP-01–16 proposed (SR-D01, decision card sent). | Open |
| QC-10 | Evidence types | Brief §06 lists 14 evidence types; Ch10 §26.4 lists 10. | Brief list adopted; each type mapped to its Ch10 §26.4 source. Design references never count as proof of function. | Documented |
| QC-11 | Ch04 status | Ch04 is 'Proposed for approval', so its 102 requirements are recorded as Proposed. | Kept as Proposed until the owner approves Ch04 (TK-D01). | Open |
| QC-12 | Missing governing sources | Functional Blueprint, product decision register, master screen register, journey specifications, app and test infrastructure are not available. | Functional requirements and implementation are recorded as unknown; nothing is inferred from appearance. | Open |
| QC-13 | Gate to release-blocking links | Ch10 §24 gates and Ch08 §17.3 RB-01–14 are not linked in either chapter. | Links proposed by meaning in the gate register; owner to confirm. | Open |
| QC-14 | Design Center section limit | The Design Center holds at most 24 sections and all were used. | Integration notes merged into section 18; the Quality Center uses section 19. DS-01 regrouping will replace this. | Documented |

## 21. Files

- SALONA_Master_Quality_Standards_Registry.md
- salona-quality-requirements.json
- SALONA_Requirement_Traceability_Matrix.md
- SALONA_Component_Quality_Register.md
- SALONA_Screen_Quality_Register.md
- SALONA_Journey_Quality_Register.md
- SALONA_Product_Craft_Assessment.md
- SALONA_Accessibility_Verification_Register.md
- SALONA_Defect_Register.md
- SALONA_Test_Register.md
- SALONA_Release_Gate_Register.md
- SALONA_Visual_Regression_Register.md
- SALONA_Pilot_Readiness_Assessment.md
- SALONA_Quality_Changelog.md
## 22. Audit of the Quality Center (brief §48)

Run on 2026-12-14 against Design Center 1.7.0 (artifact version 1797273593-8ff6), headless Chrome 1140px. This is the author's own check, not an independent review.

| Check | Result | Evidence |
|---|---|---|
| 22 in-page checks of scoring and data rules (weights, all-5 = 100, all-3 = 60, N/A redistribution, unverified stays Incomplete, no rating without evidence, gates block, unique keys) | 22 of 22 pass | Self-audit view; evidence/q_self.png |
| Generator self-checks | 0 errors | qa_build.py |
| Worked example: 10 dimensions rated 4, QA-10 Not verified, QA-11 N/A | Incomplete, 71.4 on 89.2 weight, highest possible 82.2 (hand-checked) | evidence/q_as.png |
| Views render without script errors (overview, requirements, assess, defects, gates, self-audit) | Pass | evidence/*.png |
| No fabricated data: every count derives from records; no screen scored; no scenario test executed | Confirmed by checks above | — |
| Not checked | Keyboard and screen-reader use of the card, narrow widths, the published artifact in a real browser | Not tested |


## 23. Approval

SALONA MASTER QUALITY STANDARDS REGISTRY v1.0.0, subject to final product owner approval. Not approved by its author.
