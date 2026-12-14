# SALONA Template State Matrix

Version 1.0.0, 2026-12-14. Registry REG-05. Subject to final product owner approval.
References: Ch01 §6, Ch04 (Proposed), Ch05, Ch06, Ch07, Ch08, Ch09, Ch10 §8–10, §23 · REG-01 Colour v1.1.0 (approved) · REG-02 Typography v1.0.0 · REG-03 Tokens v1.0.0 · REG-04 Components v1.0.0 (pending approval).
Template IDs use the prefix **TP** with the brief's numbers (brief ST-01–ST-16 kept as aliases; decision SR-D01).
Application implementation and test evidence: **not available** (SR-D11). Nothing in this registry is marked passed.

Ch10 §8.9 lists 14 state groups and says: do not invent irrelevant states merely to complete a template. ● applicable · – not applicable.

| State | Ch07 ID | TP-01 | TP-02 | TP-03 | TP-04 | TP-05 | TP-06 | TP-07 | TP-08 | TP-09 | TP-10 | TP-11 | TP-12 | TP-13 | TP-14 | TP-15 | TP-16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| default | ST-02 Ready / ST-10 Populated | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● |
| loading | ST-07 Loading | ● | ● | ● | ● | – | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | – |
| partial | ST-08 Partial | ● | ● | ● | ● | – | – | ● | – | ● | ● | – | ● | ● | ● | ● | – |
| empty | ST-11 Empty | ● | ● | ● | ● | – | – | ● | – | ● | – | – | ● | – | ● | ● | – |
| selected | ST-05 Selected | – | ● | – | ● | – | ● | ● | ● | ● | – | – | ● | ● | – | ● | – |
| disabled | ST-06 Disabled | – | – | – | ● | ● | ● | ● | ● | ● | ● | – | ● | ● | – | ● | – |
| validation error | ST-13 Validation error | – | – | – | – | ● | ● | – | ● | – | ● | – | ● | ● | – | ● | – |
| retrieval failure | ST-14 Operation error / ST-15 Offline | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | – | ● | ● | ● | ● | ● |
| processing | ST-16 Processing | – | – | – | – | ● | ● | – | – | – | ● | – | ● | ● | – | ● | ● |
| pending | ST-17 Pending | – | – | – | – | – | – | – | – | – | – | ● | ● | – | – | – | – |
| verified success | ST-18 Verified success | – | – | – | – | ● | ● | – | – | – | – | ● | ● | ● | – | – | – |
| verified failure | ST-19 Verified failure | – | – | – | – | ● | ● | – | – | – | ● | ● | ● | ● | – | – | – |
| unknown | ST-20 Unknown outcome | – | – | – | – | – | – | – | – | – | ● | ● | ● | – | – | – | – |
| recovery | ER-01…12 recovery patterns | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● |

## How states change a template
| State | Region affected | Component | Rule |
|---|---|---|---|
| loading | Content, Selection | LD-03, LD-04, LD-05 (after `loading.delay` 150ms) | Skeleton matches final layout; header and nav stay usable |
| partial | Content | Section-level CR-SS-01/02 | Show what loaded; mark what did not |
| empty | Content | CR-SS-01 (ES-01–07) | Explain and offer the next useful action |
| selected | Selection | SL-*, CL-15 | Check mark plus colour (REG-01) |
| disabled | Action, Selection | BT-01 disabled, SL-10 unavailable | Explain why when not obvious |
| validation error | Content (forms) | IN-* error, CR-SS-02 EP-01 | Inline, focus to first error |
| retrieval failure | Content or whole screen | CR-SS-02 EP-02/EP-03 → TP-16 | Retry; keep cached data marked |
| processing | Action | LD-02 | Disable repeat submission |
| pending | Feedback | SL-04, CR-SS-04 | Request is not a confirmed booking |
| verified success / failure | Feedback | CR-SS-04, SL-04 | Only after authoritative verification |
| unknown | Feedback | CR-SS-03 | Ch06 §7.13 copy; verify before retry |
| recovery | Feedback, Action | CR-SS-02, BT-01 | Never a dead end (Ch06 §6.4) |

## Booking outcome variants (TP-11, Ch09 §10.2)
| Variant | Arabic | Status meaning |
|---|---|---|
| Request submitted | تم إرسال طلب الحجز | Request exists, awaiting salon |
| Pending acceptance | بانتظار تأكيد الصالون | Pending |
| Confirmed | تم تأكيد حجزك | Appointment established |
| Rescheduled | Copy not in Ch09 §10.2 (SR-D07) | Verified amendment |
| Cancelled | تم إلغاء الحجز | Cancelled |
| Completed | تم إكمال الموعد | Visit completed |
| Verified failure | تعذر إكمال الحجز | Failure established |
| Unknown | لم نتمكن من التحقق من حالة الحجز | Unresolved; عرض حجوزاتي |
