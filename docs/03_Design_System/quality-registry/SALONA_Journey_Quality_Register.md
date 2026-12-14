# SALONA — Journey Quality Register (L3)

Version 1.0.0 · 2026-12-14 · REG-06 · Subject to final product owner approval

> **Evidence notice.** No customer application, build, repository or test environment was available. Every implementation status is Unknown and every application verification is Not tested. Design Center cards and mockups are design references (EV-02) and never prove working functionality. No score in this registry was produced by self-assessment.

Journeys from Ch08 §15.1 (AJ-01–25). Template mapping is proposed from REG-05 and needs owner confirmation.

| ID | Journey | Priority | Templates | Screens | NS scenarios | Status | Evidence |
|---|---|---|---|---|---|---|---|
| AJ-01 | Launch and discover salons | Critical | TP-01 | SCR-HOME | NS-01 | Not tested | None |
| AJ-02 | Search for services | Critical | TP-02 | SCR-EXPLORE, SCR-SEARCH | NS-02 | Not tested | None |
| AJ-03 | Apply and remove filters | High | TP-02, TP-15 | SCR-CANCEL, SCR-EXPLORE, SCR-GALLERY, SCR-SEARCH | NS-06 | Not tested | None |
| AJ-04 | Select city and neighbourhood | Critical | TP-01, TP-15 | SCR-CANCEL, SCR-GALLERY, SCR-HOME | NS-17 | Not tested | None |
| AJ-05 | Open salon profile | Critical | TP-04 | SCR-SALON, SCR-SERVICE, SCR-SPECIALIST | NS-03, NS-04, NS-08 | Not tested | None |
| AJ-06 | Review service prices and duration | Critical | TP-04, TP-07 | SCR-BOOK-SERVICES, SCR-BOOK-SPECIALIST, SCR-SALON, SCR-SERVICE, SCR-SPECIALIST | — | Not tested | None |
| AJ-07 | Select services and variants | Critical | TP-07, TP-08 | SCR-BOOK-CONFIG, SCR-BOOK-SERVICES, SCR-BOOK-SPECIALIST | NS-11, NS-12, NS-15 | Not tested | None |
| AJ-08 | Select applicable specialist | Critical | TP-07 | SCR-BOOK-SERVICES, SCR-BOOK-SPECIALIST | NS-13 | Not tested | None |
| AJ-09 | Select appointment | Critical | TP-09 | SCR-BOOK-TIME, SCR-RESCHEDULE | NS-14, NS-22 | Not tested | None |
| AJ-10 | Authenticate or register | Critical | TP-05 | SCR-AUTH, SCR-OTP | NS-09, NS-16 | Not tested | None |
| AJ-11 | Review commercial conditions | Critical | TP-10 | SCR-BOOK-REVIEW | NS-23 | Not tested | None |
| AJ-12 | Confirm instant booking | Critical | TP-10, TP-11 | SCR-BOOK-OUTCOME, SCR-BOOK-REVIEW | NS-25, NS-26 | Not tested | None |
| AJ-13 | Submit booking request | Critical | TP-10, TP-11 | SCR-BOOK-OUTCOME, SCR-BOOK-REVIEW | NS-25, NS-26 | Not tested | None |
| AJ-14 | Understand actual booking status | Critical | TP-11, TP-12 | SCR-BOOK-OUTCOME, SCR-BOOKING, SCR-BOOKINGS | NS-27 | Not tested | None |
| AJ-15 | Access booking management | Critical | TP-12 | SCR-BOOKING, SCR-BOOKINGS | NS-07 | Not tested | None |
| AJ-16 | Reschedule | Critical | TP-12, TP-09, TP-11 | SCR-BOOK-OUTCOME, SCR-BOOK-TIME, SCR-BOOKING, SCR-BOOKINGS, SCR-RESCHEDULE | — | Not tested | None |
| AJ-17 | Cancel | Critical | TP-12, TP-15, TP-11 | SCR-BOOK-OUTCOME, SCR-BOOKING, SCR-BOOKINGS, SCR-CANCEL, SCR-GALLERY | — | Not tested | None |
| AJ-18 | Recover from booking failure | Critical | TP-11, TP-16 | SCR-BOOK-OUTCOME, SCR-RECOVERY | NS-25 | Not tested | None |
| AJ-19 | Reconcile unknown transaction | Critical | TP-11, TP-12 | SCR-BOOK-OUTCOME, SCR-BOOKING, SCR-BOOKINGS | NS-26 | Not tested | None |
| AJ-20 | Manage favourites | High | TP-03 | SCR-FAVOURITES, SCR-NOTIFICATIONS | — | Not tested | None |
| AJ-21 | Change language | High | TP-13 | SCR-ACCOUNT, SCR-ACCOUNT-MANAGE, SCR-NOTIF-PREFS, SCR-SETTINGS | NS-35, NS-36 | Not tested | None |
| AJ-22 | Manage personal information | High | TP-06, TP-13 | SCR-ACCOUNT, SCR-ACCOUNT-MANAGE, SCR-NOTIF-PREFS, SCR-PROFILE-EDIT, SCR-REVIEW-SUBMIT, SCR-SETTINGS | — | Not tested | None |
| AJ-23 | Submit eligible review | High | TP-06, TP-12 | SCR-BOOKING, SCR-BOOKINGS, SCR-PROFILE-EDIT, SCR-REVIEW-SUBMIT | — | Not tested | None |
| AJ-24 | Rebook eligible service | High | TP-12, TP-07, TP-09, TP-10, TP-11 | SCR-BOOK-OUTCOME, SCR-BOOK-REVIEW, SCR-BOOK-SERVICES, SCR-BOOK-SPECIALIST, SCR-BOOK-TIME, SCR-BOOKING, SCR-BOOKINGS, SCR-RESCHEDULE | NS-30 | Not tested | None |
| AJ-25 | Access support | Critical | TP-14 | SCR-HELP, SCR-PRIVACY, SCR-TERMS | — | Not tested | None |

## Interruptions to test on every Critical journey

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

