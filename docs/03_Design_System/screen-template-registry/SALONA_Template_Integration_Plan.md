# SALONA Template Integration Plan

Version 1.0.0, 2026-12-14. Registry REG-05. Subject to final product owner approval.
References: Ch01 §6, Ch04 (Proposed), Ch05, Ch06, Ch07, Ch08, Ch09, Ch10 §8–10, §23 · REG-01 Colour v1.1.0 (approved) · REG-02 Typography v1.0.0 · REG-03 Tokens v1.0.0 · REG-04 Components v1.0.0 (pending approval).
Template IDs use the prefix **TP** with the brief's numbers (brief ST-01–ST-16 kept as aliases; decision SR-D01).
Application implementation and test evidence: **not available** (SR-D11). Nothing in this registry is marked passed.

## 1. Order of work
| Step | Work | Depends on | Status |
|---|---|---|---|
| 1 | Owner approves REG-05 and decides SR-D01 (ID prefix) and SR-D02 (screen IDs) | Owner | Waiting |
| 2 | Locate the app and Functional Blueprint; map real routes to SCR IDs | App access | Blocked (SR-D11) |
| 3 | Classify each app screen with the eight reconciliation classes | Step 2 | Not started |
| 4 | Build shared shells in code (see §2) behind the existing screens, no visual change first | Approval to edit code | Not started |
| 5 | Adopt templates screen by screen, booking flow first (TP-07 → TP-11) | Steps 3–4 | Not started |
| 6 | Run NS-01–36 and template acceptance criteria; record actual results | Implementation | Not run |
| 7 | Score SQI per screen (Ch10 §23); target 90 | Step 6 | Not scored |

No code, configuration or customer screen is changed by this registry. Each step that edits the app needs explicit approval.

## 2. Technical architecture
| Layer | Responsibility | Must not contain |
|---|---|---|
| ScreenShell | Safe areas, region order, scroll container, max width, keyboard avoidance | Business logic, data fetching |
| HeaderSlot (CR-NV-01) | HD-01–05 variants, back/close semantics | Routing decisions beyond the passed target |
| ContextSlot | Context region layout | Draft or booking state logic |
| ActionRegion | PA-01–06 layout, sticky behaviour, safe-area padding | Price calculation (passed in from authoritative data) |
| NavRegion (CR-NV-02) | PN-01–04, visibility flag from the route | Tab state persistence logic (navigation layer owns it) |
| OverlayHost | OV-02/03/04/05/06/07 stacking, focus trap, return focus | Content decisions |
| StateBoundary | Renders loading/empty/error/unknown with CR-SS-* | Retry policy (service layer owns it) |

Layout components receive data and callbacks; they never call services or compute prices, availability or booking state (Ch10 §2, §10.5).

## 3. Exception policy
A screen may depart from its template only when an approved functional requirement needs it. The exception records: screen ID, template, region or rule departed from, reason, governing requirement, accessibility impact, approver, expiry or review date. Exceptions are listed in the screen specification (Ch10 §8.13) and in this registry's changelog. Visual preference is not a valid reason (Ch10 §1 priority 8).

## 4. Validation scenarios
| ID | Scenario | Templates | Expected | Result |
|---|---|---|---|---|
| TV-01 | Guest opens Home, searches, opens a salon | TP-01, TP-02, TP-04 | Same canonical profile; context restored on back (NS-03–05) | Not run |
| TV-02 | Fixed-price single-service instant booking | TP-07, TP-09, TP-10, TP-11 | No configuration stage; label تأكيد الحجز; outcome confirmed | Not run |
| TV-03 | Request-based booking | TP-10, TP-11 | Label إرسال طلب الحجز; outcome request submitted, not confirmed | Not run |
| TV-04 | Service with required variant and optional add-on | TP-08 | Variant required; add-on unselected by default | Not run |
| TV-05 | Session expires on review (FX-11) | TP-05, TP-10 | Returns to review; no auto-submit | Not run |
| TV-06 | Network lost after submission (FX-12) | TP-11 | Unknown outcome; عرض حجوزاتي; no duplicate | Not run |
| TV-07 | No appointments (FX-08) | TP-12 | Empty state leads to discovery | Not run |
| TV-08 | 320 width with FX-01 long name | All | No overlap or clipped text | Not run |
| TV-09 | English LTR and Arabic RTL | All | Mirrored correctly; LTR isolates in RTL | Not run |
| TV-10 | Invalid or expired link | TP-16 | Explanation plus next action; no dead end | Not run |
