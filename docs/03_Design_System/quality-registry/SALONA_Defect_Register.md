# SALONA — Defect Register

Version 1.0.0 · 2026-12-14 · REG-06 · Subject to final product owner approval

21 fields per defect (Ch10 §25). These defects were found in design references and documentation; none is an application defect, because the application was not available.

## DEF-0001 · P3 · COMP/TOK

| Field | Value |
|---|---|
| ID | DEF-0001 |
| Class | COMP/TOK |
| Severity | P3 |
| Screen | — |
| Component | IN-07 |
| Template | — |
| Module | Design Center |
| Build | Design Center 1.6.0 (artifact version 1797272784-5105) |
| Platform | Web reference (headless Chrome) |
| Language | AR/EN |
| Description | Multiline input in the TextField card uses min-height 72. |
| Expected | Ch05 IN-07 textarea minimum height 96 (REG-03 textarea.min-height). |
| Actual | 72 in the card stylesheet. |
| Reproduction | Open components/TextField/preview.html; inspect the textarea min-height. |
| Evidence | REG-03 token audit (token-registry/SALONA_Token_Compliance_Report.md); CM-D07 |
| Impact | Reference shows a smaller field than approved; could be copied into code. |
| Root cause | Shared component (reference card) |
| Proposed correction | Set 96 when cards are re-themed (CM-D07). |
| Owner | Design system |
| Status | Identified |
| Retest | Not run |

Governing requirement: Ch05 IN-07; REG-03

## DEF-0002 · P3 · DOC

| Field | Value |
|---|---|
| ID | DEF-0002 |
| Class | DOC |
| Severity | P3 |
| Screen | — |
| Component | OV-02 |
| Template | — |
| Module | Design Center |
| Build | Design Center 1.6.0 (artifact version 1797272784-5105) |
| Platform | Web reference |
| Language | EN |
| Description | Bottom sheet card text states motion 220–300 ms. |
| Expected | REG-03 motion.sheet.enter 260 ms / exit 200 ms (Ch07). |
| Actual | Text range 220–300. |
| Reproduction | Read components/BottomSheet/README.md. |
| Evidence | REG-04 compliance report; CM-D06 |
| Impact | Conflicting motion guidance. |
| Root cause | Documentation / registry |
| Proposed correction | Replace with 260/200 (CM-D06). |
| Owner | Design system |
| Status | Identified |
| Retest | Not run |

Governing requirement: Ch07 motion; REG-03

## DEF-0003 · P2 · UI/TOK

| Field | Value |
|---|---|
| ID | DEF-0003 |
| Class | UI/TOK |
| Severity | P2 |
| Screen | — |
| Component | 34 component cards |
| Template | — |
| Module | Design Center |
| Build | Design Center 1.6.0 (artifact version 1797272784-5105) |
| Platform | Web reference |
| Language | AR/EN |
| Description | Component cards still render the Ch02 v1.0 neutral palette. |
| Expected | REG-01 v1.1.0 Fresh Coral (approved 2026-12-14). |
| Actual | Cards read v1 tokens.css; 10 also hardcode v1 hexes. |
| Reproduction | Open BottomNav, Button, Checkbox… cards; compare action colour with #F5835B. |
| Evidence | REG-04 compliance report (CM-D05) |
| Impact | Reference library shows unapproved colours; risk of wrong implementation. |
| Root cause | Design token (reference token file) |
| Proposed correction | Re-theme all cards in one pass (offered; awaiting go-ahead). |
| Owner | Design system |
| Status | Triaged |
| Retest | Not run |

Governing requirement: REG-01; VI-QA01

## DEF-0004 · P2 · COMM/UX

| Field | Value |
|---|---|
| ID | DEF-0004 |
| Class | COMM/UX |
| Severity | P2 |
| Screen | SCR-BOOK-REVIEW |
| Component | CR-TX-01 |
| Template | TP-10 |
| Module | Booking (mockup) |
| Build | Mockups canvas (artifact version 1797269561-8db5) |
| Platform | Web reference |
| Language | AR |
| Description | Review mockup shows only the instant-booking label. |
| Expected | Label depends on the booking model: تأكيد الحجز or إرسال طلب الحجز (Ch09 §10.1); model clear before submission. |
| Actual | Only تأكيد الحجز drawn. |
| Reproduction | Open the Review screen in the mockups canvas. |
| Evidence | Text extracted from mockups/project/Review.dc.html on 2026-12-14 |
| Impact | Design reference incomplete for request-based salons. |
| Root cause | Individual screen (mockup) |
| Proposed correction | Add the request-based variant per TP-10. |
| Owner | Design |
| Status | Identified |
| Retest | Not run |

Governing requirement: Ch09 §10.1; PE-QA; TP-10

## DEF-0005 · P3 · UX

| Field | Value |
|---|---|
| ID | DEF-0005 |
| Class | UX |
| Severity | P3 |
| Screen | SCR-BOOK-REVIEW |
| Component | CL-12 |
| Template | TP-10 |
| Module | Booking (mockup) |
| Build | Mockups canvas (artifact version 1797269561-8db5) |
| Platform | Web reference |
| Language | AR |
| Description | Review sections have no edit action. |
| Expected | Each editable section allows modification without resetting the booking (Ch09 §9.4). |
| Actual | No تعديل action per section. |
| Reproduction | Open the Review screen. |
| Evidence | Text extracted from Review.dc.html |
| Impact | Customer may restart instead of editing. |
| Root cause | Individual screen (mockup) |
| Proposed correction | Add per-section edit (PA-01) per TP-10. |
| Owner | Design |
| Status | Identified |
| Retest | Not run |

Governing requirement: Ch09 §9.4

## DEF-0006 · P3 · STATE

| Field | Value |
|---|---|
| ID | DEF-0006 |
| Class | STATE |
| Severity | P3 |
| Screen | SCR-BOOK-OUTCOME |
| Component | CR-SS-04 |
| Template | TP-11 |
| Module | Booking (mockup) |
| Build | Mockups canvas (artifact version 1797269561-8db5) |
| Platform | Web reference |
| Language | AR |
| Description | Outcome mockup shows only the confirmed variant. |
| Expected | Request submitted, pending, confirmed, failure and unknown variants (Ch09 §10.2; Ch06 §7.13). |
| Actual | Confirmed only. |
| Reproduction | Open the Confirmed screen. |
| Evidence | Text extracted from Confirmed.dc.html |
| Impact | Other outcomes lack a reviewed design. |
| Root cause | Individual screen (mockup) |
| Proposed correction | Draw variants per TP-11 (the REG-05 card already previews them). |
| Owner | Design |
| Status | Identified |
| Retest | Not run |

Governing requirement: Ch09 §10.2

## DEF-0007 · P3 · DOC

| Field | Value |
|---|---|
| ID | DEF-0007 |
| Class | DOC |
| Severity | P3 |
| Screen | — |
| Component | — |
| Template | — |
| Module | Constitution |
| Build | Module 00 Ch04, Ch01, Ch07, Ch10 |
| Platform | Documentation |
| Language | EN |
| Description | Identifier collisions inside the constitution (QC-06, QC-07). |
| Expected | Stable unique identifiers (Ch10 §11.1). |
| Actual | 25 IDs used in two chapters; LS-R used twice inside Ch04. |
| Reproduction | See SALONA_Requirement_Traceability_Matrix.md collisions table. |
| Evidence | Parser output qa_parse.py over constitution files |
| Impact | Ambiguous references in audits and defects. |
| Root cause | Documentation / registry |
| Proposed correction | Use chapter-qualified keys; owner may renumber in Module 00. |
| Owner | Product owner |
| Status | Triaged |
| Retest | Not run |

Governing requirement: Ch10 GOV-R; Ch10 §11.1

## DEF-0008 · P2 · A11Y/TOK

| Field | Value |
|---|---|
| ID | DEF-0008 |
| Class | A11Y/TOK |
| Severity | P2 |
| Screen | — |
| Component | SL-04 |
| Template | — |
| Module | Colour |
| Build | Ch02 v1.0 palette |
| Platform | Computed contrast |
| Language | — |
| Description | Ch02 warning #A66A16 on white measures 4.47:1, below 4.5:1 for normal text. |
| Expected | 4.5:1 (Ch02 §10.1). |
| Actual | 4.47:1 (U-C4). |
| Reproduction | Compute contrast #A66A16 / #FFFFFF. |
| Evidence | Design Center 1.0.0 finding U-C4; REG-01 contrast table |
| Impact | Warning text could fail contrast. |
| Root cause | Design token |
| Proposed correction | REG-01 v1.1.0 sets warning #946414 (approved 2026-12-14). |
| Owner | Design system |
| Status | Corrected |
| Retest | Registry contrast recomputed; implementation retest Not run |

Governing requirement: Ch02 §10.1; VI-QA06

