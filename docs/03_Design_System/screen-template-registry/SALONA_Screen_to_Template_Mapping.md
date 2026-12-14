# SALONA Screen to Template Mapping

Version 1.0.0, 2026-12-14. Registry REG-05. Subject to final product owner approval.
References: Ch01 §6, Ch04 (Proposed), Ch05, Ch06, Ch07, Ch08, Ch09, Ch10 §8–10, §23 · REG-01 Colour v1.1.0 (approved) · REG-02 Typography v1.0.0 · REG-03 Tokens v1.0.0 · REG-04 Components v1.0.0 (pending approval).
Template IDs use the prefix **TP** with the brief's numbers (brief ST-01–ST-16 kept as aliases; decision SR-D01).
Application implementation and test evidence: **not available** (SR-D11). Nothing in this registry is marked passed.

32 screens. 12 IDs come from Ch06 §4.8 and are kept unchanged; 20 are proposed here because no approved ID exists (SR-D02). All IDs still need reconciling with the codebase routes (Ch06 §16.2).

| Screen ID | English | Arabic | Module | Role | Template | Components (template set) | States | Commercial information | Navigation | Exceptions | ID source | Mockup | Implementation | Verification |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SCR-SPLASH | Splash | شاشة البداية | App launch | System | — | — | 0 | None | Hidden | No template: system launch (Ch09 §4.2), SR-D12 | REG-05 proposed | — | Unknown (no app access) | Not run |
| SCR-HOME | Home | الرئيسية | Home | SH-01 | TP-01 | CR-NV-01, IN-02, CL-01, CR-NV-02, CL-14, SL-05, LD-04, LD-05, CR-SS-01, CR-SS-02, OV-02 | 6 | Listing prices with qualifiers | Visible (PN-01) | Section order awaits homepage spec (SR-D10) | Ch06 §4.8 | Main | Unknown (no app access) | Not run |
| SCR-EXPLORE | Explore | استكشاف | Explore | SH-01 | TP-02 | CR-NV-01, IN-02, CL-02, CR-NV-02, LD-05, CR-SS-01, CR-SS-02, OV-02, OV-04 | 7 | Listing prices with qualifiers | Visible (PN-02) | — | Ch06 §4.8 | Explore | Unknown (no app access) | Not run |
| SCR-SEARCH | Search results | نتائج البحث | Explore | SH-02 | TP-02 | CR-NV-01, IN-02, CL-02, CR-NV-02, LD-05, CR-SS-01, CR-SS-02, OV-02, OV-04 | 7 | Matching service price | Visible where appropriate | — | Ch06 §4.8 | Search | Unknown (no app access) | Not run |
| SCR-SALON | Salon profile | تفاصيل الصالون | Explore | SH-03 | TP-04 | CR-NV-01, CR-CT-01, CL-03, CR-TX-01, CR-TX-02, LD-03, LD-04, CR-SS-01, CR-SS-02, OV-02, OV-07, CR-NV-02 | 8 | Service prices, running total | Context-dependent | Nav vs sticky action (SR-D04); header HD-03/HD-04 (SR-D05) | Ch06 §4.8 | Salon | Unknown (no app access) | Not run |
| SCR-SERVICE | Service details | تفاصيل الخدمة | Explore | SH-03 | TP-04 | CR-NV-01, CR-CT-01, CL-03, CR-TX-01, CR-TX-02, LD-03, LD-04, CR-SS-01, CR-SS-02, OV-02, OV-07, CR-NV-02 | 8 | Price, qualifier, variants | Context-dependent | — | Ch06 §4.8 | — | Unknown (no app access) | Not run |
| SCR-SPECIALIST | Specialist profile | تفاصيل الأخصائية | Explore | SH-03 | TP-04 | CR-NV-01, CR-CT-01, CL-03, CR-TX-01, CR-TX-02, LD-03, LD-04, CR-SS-01, CR-SS-02, OV-02, OV-07, CR-NV-02 | 8 | Specialist-specific price where applicable | Context-dependent | — | Ch06 §4.8 | — | Unknown (no app access) | Not run |
| SCR-BOOK-SERVICES | Service selection | اختيار الخدمات | Booking | SH-04 | TP-07 | CR-NV-01, CL-03, CR-TX-01, CR-TX-02, CL-05, CL-15, SL-07, SL-06, LD-05, CR-SS-01, CR-SS-02, OV-02 | 8 | Running total | Hidden | May be inline on the salon profile (booking engine decides, Ch06 §5.4) | REG-05 proposed | — | Unknown (no app access) | Not run |
| SCR-BOOK-CONFIG | Service configuration | إعداد الخدمة | Booking | SH-04 | TP-08 | CL-15, CR-TX-02, BT-01, SL-07, SL-06, OV-02, CR-SS-02, CR-TX-01 | 7 | Variant price, +add-ons | Hidden | Conditional; usually a sheet (SR-D06) | REG-05 proposed | — | Unknown (no app access) | Not run |
| SCR-BOOK-SPECIALIST | Specialist selection | اختيار الأخصائية | Booking | SH-04 | TP-07 | CR-NV-01, CL-03, CR-TX-01, CR-TX-02, CL-05, CL-15, SL-07, SL-06, LD-05, CR-SS-01, CR-SS-02, OV-02 | 8 | Specialist-specific price | Hidden | Shown on the appointment screen in the mockup | REG-05 proposed | Time | Unknown (no app access) | Not run |
| SCR-BOOK-TIME | Appointment selection | اختيار الموعد | Booking | SH-04 | TP-09 | CR-NV-01, SL-10, IN-10, CR-TX-01, LD-05, CR-SS-01, CR-SS-02, OV-02 | 8 | Total in footer | Hidden | — | REG-05 proposed | Time | Unknown (no app access) | Not run |
| SCR-AUTH | Sign in | تسجيل الدخول | Authentication | SH-04 | TP-05 | CR-NV-01, IN-03, BT-01, IN-04, LD-02, CR-SS-02, OV-05 | 8 | None | Hidden | — | REG-05 proposed (Ch06 §4.3 lists authentication as canonical) | SignIn | Unknown (no app access) | Not run |
| SCR-OTP | Verification code | رمز التحقق | Authentication | SH-04 | TP-05 | CR-NV-01, IN-03, BT-01, IN-04, LD-02, CR-SS-02, OV-05 | 8 | None | Hidden | — | REG-05 proposed | — | Unknown (no app access) | Not run |
| SCR-BOOK-REVIEW | Booking review | مراجعة الحجز | Booking | SH-04 | TP-10 | CR-NV-01, CL-12, CR-TX-02, CL-14, CR-TX-01, BT-01, LD-02, CR-SS-02, CR-SS-03, OV-02 | 10 | Full commercial summary, payment arrangement | Hidden | — | REG-05 proposed | Review | Unknown (no app access) | Not run |
| SCR-BOOK-OUTCOME | Booking outcome | نتيجة الحجز | Booking | SH-05 | TP-11 | CR-SS-04, SL-04, BT-01, CR-SS-03, CR-SS-02, LD-01 | 7 | Amount or qualifier, payment arrangement | Hidden | Rescheduled copy not in Ch09 §10.2 (SR-D07) | REG-05 proposed | Confirmed | Unknown (no app access) | Not run |
| SCR-BOOKINGS | My bookings | حجوزاتي | Bookings | SH-01 | TP-12 | CR-NV-01, SL-09, CL-07, SL-04, BT-05, BT-06, OV-03, OV-02, LD-05, CR-SS-01, CR-SS-02, CR-SS-03, CR-NV-02 | 14 | Price per booking | Visible (PN-03) | — | Ch06 §4.8 | Bookings | Unknown (no app access) | Not run |
| SCR-BOOKING | Booking details | تفاصيل الحجز | Bookings | SH-03 | TP-12 | CR-NV-01, SL-09, CL-07, SL-04, BT-05, BT-06, OV-03, OV-02, LD-05, CR-SS-01, CR-SS-02, CR-SS-03, CR-NV-02 | 14 | Booked price, payment arrangement, policies | Context-dependent | Mockup is a colour review board showing four statuses at once | Ch06 §4.8 | Manage | Unknown (no app access) | Not run |
| SCR-RESCHEDULE | Reschedule | تعديل الموعد | Bookings | SH-04 | TP-09 | CR-NV-01, SL-10, IN-10, CR-TX-01, LD-05, CR-SS-01, CR-SS-02, OV-02 | 8 | Price protection (Ch09 §9.6) | Hidden | — | REG-05 proposed | — | Unknown (no app access) | Not run |
| SCR-CANCEL | Cancel booking | إلغاء الحجز | Bookings | Temporary | TP-15 | OV-02, OV-03, OV-04, OV-05, OV-06, OV-07, BT-05 | 10 | Applicable fees only where policy sets them | Underlying kept | Temporary interface; ID only if the booking engine makes it a screen | REG-05 proposed | Manage | Unknown (no app access) | Not run |
| SCR-REVIEW-SUBMIT | Review submission | تقييم الزيارة | Bookings | SH-04 | TP-06 | CR-NV-01, IN-01, BT-01, LD-02, CR-SS-02, OV-03, OV-05, IN-12, LD-06 | 10 | None | Hidden | — | REG-05 proposed | — | Unknown (no app access) | Not run |
| SCR-ACCOUNT | Account | حسابي | Account | SH-01 | TP-13 | CR-NV-01, CL-11, OV-03, OV-02, OV-05, CR-SS-02, CR-NV-02, LD-01 | 11 | None | Visible (PN-04) | — | Ch06 §4.8 | Account | Unknown (no app access) | Not run |
| SCR-PROFILE-EDIT | Personal information | المعلومات الشخصية | Account | SH-04 | TP-06 | CR-NV-01, IN-01, BT-01, LD-02, CR-SS-02, OV-03, OV-05, IN-12, LD-06 | 10 | None | Context-dependent | — | REG-05 proposed | — | Unknown (no app access) | Not run |
| SCR-FAVOURITES | Favourites | المفضلة | Account | SH-02 | TP-03 | CR-NV-01, CL-02, CL-08, CL-09, CL-10, LD-05, CR-SS-01, CR-SS-02, OV-05, OV-06 | 6 | Listing prices | Context-dependent | — | Ch06 §4.8 | — | Unknown (no app access) | Not run |
| SCR-NOTIFICATIONS | Notifications | الإشعارات | Home | SH-02 | TP-03 | CR-NV-01, CL-02, CL-08, CL-09, CL-10, LD-05, CR-SS-01, CR-SS-02, OV-05, OV-06 | 6 | None | Context-dependent | — | Ch06 §4.8 | — | Unknown (no app access) | Not run |
| SCR-SETTINGS | Settings | الإعدادات | Account | SH-06 | TP-13 | CR-NV-01, CL-11, OV-03, OV-02, OV-05, CR-SS-02, CR-NV-02, LD-01 | 11 | None | Context-dependent | — | Ch06 §4.8 | — | Unknown (no app access) | Not run |
| SCR-NOTIF-PREFS | Notification preferences | تفضيلات الإشعارات | Account | SH-06 | TP-13 | CR-NV-01, CL-11, OV-03, OV-02, OV-05, CR-SS-02, CR-NV-02, LD-01 | 11 | None | Context-dependent | — | REG-05 proposed | — | Unknown (no app access) | Not run |
| SCR-ACCOUNT-MANAGE | Account management | إدارة الحساب | Account | SH-06 | TP-13 | CR-NV-01, CL-11, OV-03, OV-02, OV-05, CR-SS-02, CR-NV-02, LD-01 | 11 | None | Context-dependent | Deletion per Ch09 §18.4 | REG-05 proposed | — | Unknown (no app access) | Not run |
| SCR-HELP | Help | المساعدة | Account | SH-06 | TP-14 | CR-NV-01, CL-14, LD-03, CR-SS-02, CR-NV-02 | 6 | None | Context-dependent | — | REG-05 proposed | — | Unknown (no app access) | Not run |
| SCR-TERMS | Terms | الشروط والأحكام | Account | SH-06 | TP-14 | CR-NV-01, CL-14, LD-03, CR-SS-02, CR-NV-02 | 6 | None | Context-dependent | — | REG-05 proposed | — | Unknown (no app access) | Not run |
| SCR-PRIVACY | Privacy | سياسة الخصوصية | Account | SH-06 | TP-14 | CR-NV-01, CL-14, LD-03, CR-SS-02, CR-NV-02 | 6 | None | Context-dependent | — | REG-05 proposed | — | Unknown (no app access) | Not run |
| SCR-GALLERY | Full-screen gallery | معرض الصور | Explore | Temporary | TP-15 | OV-02, OV-03, OV-04, OV-05, OV-06, OV-07, BT-05 | 10 | None | Hidden | OV-07; nav hidden (Ch06 §3.9) | REG-05 proposed | — | Unknown (no app access) | Not run |
| SCR-RECOVERY | Recovery | الاستعادة | All | State | TP-16 | CR-SS-02, BT-01, CR-SS-01, LD-02, CR-NV-02 | 4 | None | Context-dependent | Screen-level state, may not need its own route | REG-05 proposed | — | Unknown (no app access) | Not run |

## Journeys (Ch06 §5.15)
| Journey | Templates in order |
|---|---|
| Nearby discovery | TP-01 → TP-04 |
| Service search | TP-02 → TP-04 |
| Salon comparison | TP-02 |
| Salon evaluation | TP-04 |
| Favourite management | TP-03 |
| Service selection | TP-04 → TP-07 → TP-08 |
| Appointment selection | TP-09 |
| Booking submission | TP-05 → TP-10 → TP-11 |
| Upcoming booking access | TP-12 |
| Rescheduling | TP-12 → TP-09 → TP-11 |
| Cancellation | TP-12 → TP-15 → TP-11 |
| Rebooking | TP-12 → TP-07 → TP-09 → TP-10 → TP-11 |
| Customer support | TP-14 |
| Review submission | TP-12 → TP-06 |

The booking stages are not necessarily separate screens; the booking engine decides (Ch06 §5.4). Templates do not add booking steps.

## Primary navigation (Ch06 §3.2, unchanged)
| Tab | Arabic | Root screen | Template |
|---|---|---|---|
| PN-01 Home | الرئيسية | SCR-HOME | TP-01 |
| PN-02 Explore | استكشاف | SCR-EXPLORE | TP-02 |
| PN-03 Bookings | حجوزاتي | SCR-BOOKINGS | TP-12 |
| PN-04 Account | حسابي | SCR-ACCOUNT | TP-13 |
