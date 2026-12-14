# Chapter 06 Navigation & UX: extract
Approved. Decisions: NV-01 Direct Navigation · NV-02 Shallow Contextual Hierarchy · NV-03 Minimum Necessary Interaction · NV-04 Continuity-First. The full text is in thread message cmsg_01VQj67whmdYgmi73U3HDSo7B8Xv7QXVzLd1tqiQu6SFX7.

## Primary nav (§3.2)
PN-01 Home الرئيسية (house) · PN-02 Explore استكشاف (search) · PN-03 Bookings حجوزاتي (calendar-days) · PN-04 Account حسابي (user-round). In Arabic the order runs right to left. Favourites is a secondary destination.

## Bottom nav (§3.5, §8.6)
white · height 56–64 (baseline 60) · **Lucide icons** at 24 · label 12, weight 500 (600 when selected) · selected #171717 · unselected #737373 · icon-label gap 4 · equal-width items · optional #E5E5E5 1px divider · no elevation · dynamic safe area

## Headers (§3.7–3.8)
HD-01 Home · HD-02 Primary destination · HD-03 Child · HD-04 Contextual · HD-05 Focused task. Height 48–56 (baseline 52) · compact title 18/600 · page title 24/600 · nav icon 24 · contextual icon 20–24 · margin 16 · action spacing 8–12

## Screen classes (§4.1)
SH-01 Root · SH-02 Collection · SH-03 Entity · SH-04 Task · SH-05 Outcome · SH-06 Supporting
Screen IDs (§4.8, proposed and must be reconciled with the codebase): SCR-HOME, EXPLORE, SEARCH, SALON, SERVICE, SPECIALIST, BOOKINGS, BOOKING, ACCOUNT, FAVOURITES, NOTIFICATIONS, SETTINGS

## Nav visibility (§3.9)
Nav is hidden during the focused booking flow, on appointment selection, booking summary, authentication and the gallery. The outcome screen uses its own completion layout.

## States copy (§7.7, §7.13)
- Draft continuation: أكملي حجزك / متابعة الحجز
- Unknown outcome: جارٍ التحقق من حالة الحجز · لم نتمكن من التحقق من حالة الحجز. راجعي حجوزاتي قبل إعادة المحاولة. · عرض حجوزاتي
- Transaction states (§7.8): draft · submitting · unknown · submitted request · confirmed · failed

## Scenario matrix (§14)
NS-01…NS-36

## Outstanding (§16.2)
Nav inventory, screen inventory, routes/IDs, guest permissions, auth gates, booking stage order, draft retention/count, sync, slot hold, offline, reconciliation, analytics, targets, a11y testing, state management
