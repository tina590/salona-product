# SALONA Existing Screen Reconciliation

Version 1.0.0, 2026-12-14. Registry REG-05. Subject to final product owner approval.
References: Ch01 §6, Ch04 (Proposed), Ch05, Ch06, Ch07, Ch08, Ch09, Ch10 §8–10, §23 · REG-01 Colour v1.1.0 (approved) · REG-02 Typography v1.0.0 · REG-03 Tokens v1.0.0 · REG-04 Components v1.0.0 (pending approval).
Template IDs use the prefix **TP** with the brief's numbers (brief ST-01–ST-16 kept as aliases; decision SR-D01).
Application implementation and test evidence: **not available** (SR-D11). Nothing in this registry is marked passed.

The customer application was not available, so no app screen could be reconciled (SR-D11). This file reconciles what does exist: the 12 Design Center templates and the 11 Design Center mockup screens. Neither is the production app.

## Reconciliation classes
| Class | Meaning |
|---|---|
| Keep | Matches the template |
| Align tokens | Uses values outside REG-01/02/03 |
| Align components | Uses a local element where a REG-04 component exists |
| Improve hierarchy | Information order or emphasis differs from the template |
| Adopt template | Missing required regions or variants |
| Fix functional defects | Behaviour contradicts Ch06/Ch09 |
| Fix accessibility defects | Fails Ch08 |
| Needs product decision | Constitution leaves it open |

## Design Center templates (ScreenTemplates card, 12)
| Existing template | Class (Ch06) | REG-05 template | Result |
|---|---|---|---|
| Homepage | SH-01 | TP-01 | Keep |
| Collection | SH-02 | TP-03 | Keep |
| Search results | SH-02 | TP-02 | Keep (header HD-04 kept) |
| Entity profile | SH-03 | TP-04 | Align components: HD-03 → HD-04 when entity actions exist (SR-D05) |
| Authentication | SH-04 | TP-05 | Keep |
| Form | SH-04 | TP-06 | Keep; density still to confirm (SR-D08) |
| Service selection | SH-04 | TP-07 | Keep (generalised to focused selection) |
| Appointment selection | SH-04 | TP-09 | Keep |
| Booking review | SH-04 | TP-10 | Adopt template: add per-section edit actions and booking-model label |
| Confirmation | SH-05 | TP-11 | Adopt template: add the other outcome variants |
| Settings | SH-06 | TP-13 | Keep |
| Supporting information | SH-06 | TP-14 | Keep |

All 12 are kept. Four brief templates had no existing counterpart: TP-08 Configuration, TP-12 Booking management, TP-15 Temporary interface, TP-16 System recovery.

## Mockup screens (Design Center canvas, 11)
Evidence: text and card usage extracted from the mockup files on 2026-12-14.

| Mockup | Screen ID | Template | Classes | Findings | Cards rendered |
|---|---|---|---|---|---|
| Main | SCR-HOME | TP-01 | Keep | White header, no arches; search, categories, nearby salons, upcoming preview, bottom nav. Section order unconfirmed (SR-D10). | SearchField, BookingCard, SalonDiscoveryCard, BottomNav, Header |
| Search | SCR-SEARCH | TP-02 | Keep | Search field, filter chips, CL-02 results, filter sheet, bottom nav visible. | SearchField, FilterChip, SalonSearchResult, BottomSheet, BottomNav, Header, SystemStates |
| Explore | SCR-EXPLORE | TP-02 | Keep | Search-led root with chips and discovery cards. | SearchField, FilterChip, SalonDiscoveryCard, BottomNav, Header |
| Salon | SCR-SALON | TP-04 | Needs product decision | Sticky booking footer without bottom nav: matches the TP-04 rule proposed in SR-D04. | Button, BookingFooter, Radio, ServiceRow, BottomSheet, Toast, Header |
| Time | SCR-BOOK-TIME | TP-09 | Keep | Date strip, time slots and specialist row on one screen (Ch06 §5.11). | Button, BookingFooter, DateSelector, TimeSlots, SpecialistRow, Header |
| Review | SCR-BOOK-REVIEW | TP-10 | Adopt template, Improve hierarchy | Shows only the instant label تأكيد الحجز; no request-based variant. Sections have no edit action (Ch09 §9.4). Payment and terms line present. | Button, BookingFooter, Checkbox, ServiceRow, Header, PriceSummary |
| Confirmed | SCR-BOOK-OUTCOME | TP-11 | Adopt template | Confirmed variant only; reference, payment and terms present. Other outcome variants not drawn. | Button, StatusIndicator, Header, PriceSummary |
| Bookings | SCR-BOOKINGS | TP-12 | Keep | Segmented control, booking cards with status. | Button, SegmentedControl, StatusIndicator, BookingCard, Popover, BottomNav, Header, SystemStates |
| Manage | SCR-BOOKING | TP-12 | Keep | Colour review board: shows four statuses together by design; a real booking shows one. | Button, StatusIndicator, BookingCard, Dialog, Header, PriceSummary |
| SignIn | SCR-AUTH | TP-05 | Keep | Phone field and primary action, nav hidden. | Button, TextField, Header |
| Account | SCR-ACCOUNT | TP-13 | Keep | Settings rows, toggle, text field. | TextField, Toggle, SettingsRow, BottomNav, Header |

## Application screens
| Screen | Status |
|---|---|
| All app screens | Needs app access. Location of the app and Functional Blueprint unknown (CM-D01, CM-D02). |
