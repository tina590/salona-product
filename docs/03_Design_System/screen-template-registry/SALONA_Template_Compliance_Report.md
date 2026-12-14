# SALONA Template Compliance Report

Version 1.0.0, 2026-12-14. Registry REG-05. Subject to final product owner approval.
References: Ch01 §6, Ch04 (Proposed), Ch05, Ch06, Ch07, Ch08, Ch09, Ch10 §8–10, §23 · REG-01 Colour v1.1.0 (approved) · REG-02 Typography v1.0.0 · REG-03 Tokens v1.0.0 · REG-04 Components v1.0.0 (pending approval).
Template IDs use the prefix **TP** with the brief's numbers (brief ST-01–ST-16 kept as aliases; decision SR-D01).
Application implementation and test evidence: **not available** (SR-D11). Nothing in this registry is marked passed.

## Summary
| Metric | Value |
|---|---|
| Templates | 16 (13 derived from approved chapters, 3 new structures from approved rules) |
| Templates approved by owner | 0 (registry awaiting approval) |
| Component references | 213, all resolve in REG-04 |
| REG-04 components not referenced directly | BT-03, IN-11, CR-FD-01 (used inside other components) |
| Anatomy combination rules | 8, all hold in the specification |
| Applicable template states | 130 of 224 cells (the rest are not applicable, Ch10 §8.9) |
| Screens mapped | 32 (31 to a template, 1 without: splash) |
| Screen IDs kept from Ch06 §4.8 | 12 of 12 |
| Screen IDs proposed | 20 (SR-D02) |
| Existing Design Center templates kept | 12 of 12 |
| Mockup screens reconciled | 11 (2 need template adoption: Review, Confirmed) |
| App screens reconciled | 0 (no app access) |
| Implemented | Unknown |
| Tests executed | 0. Acceptance criteria and scenarios are all Not run |
| Open decisions | 12 |

## Checks run on the specification
| Check | Result |
|---|---|
| Every component ID exists in REG-04 | Pass (scr_build.py) |
| Every width token exists in REG-03 | Pass |
| Every preview block sits in a region the template allows | Pass |
| Every NS scenario exists in Ch06 §14 | Pass |
| Booking labels match Ch09 §10.1 | Pass (text check) |
| Payment arrangement is الدفع في الصالون; no card or deposit region | Pass |
| No template adds a booking step | Pass: TP-08 and TP-12 compose existing stages only |
| Bottom navigation tabs unchanged | Pass: الرئيسية / استكشاف / حجوزاتي / حسابي |

These checks test the registry's own data. They are not tests of the application.

## Quality scores (Ch10 §18, §23)
| Score | Target | Result |
|---|---|---|
| Product Craft Score | 90 | Not scored: needs rendered app screens |
| Screen Quality Index | 90 | Not scored: needs rendered app screens and test evidence |

Design Center previews are reference renderings and are not scored as product screens, so no number is reported.

## Restrictions (brief §47)
No competing app or design system was created; no approved screen was redesigned; no screen ID was replaced; no functional requirement, booking step, payment arrangement, pricing logic, cancellation policy or navigation change was introduced; no component variant, colour or typography was invented; fixtures are labelled fictional; no customer data or app code was touched; no test is marked passed.
