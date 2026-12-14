# SALONA Master Component Registry v1.0.0

Version 1.0.0, 2026-12-14. Subject to final product owner approval.
Registry REG-04. References: Ch05 (51 components), Ch06, Ch07, Ch08, Ch10 · REG-01 Colour v1.1.0 (approved) · REG-02 Typography v1.0.0 (pending) · REG-03 Tokens v1.0.0 (pending).
Application implementation and test evidence: **not available** (CM-D02). Design Center demos are reference renderings only.

## 1. Scope
75 components: the **51 Ch05 components with their original IDs** (BT-01–07, IN-01–12, CL-01–15, SL-01–10, OV-01–07), plus 24 from Ch05 §3.9/§6, Ch06 and Ch07 that the product needs and Ch05 does not number. Approved IDs from those chapters are kept (HD-01–05, PN-01–04, LD-01–06, ES-01–07, EP-01–03, SH-01–06). Only components with no approved ID get a CR-* ID (CM-D03). No component was redesigned and no Ch05 ID was renumbered.

## 2. Architecture
| Class | Meaning | Components |
|---|---|---|
| C01 | Design foundations | 2 |
| C02 | Basic components | 14 |
| C03 | Selection components | 12 |
| C04 | Content components | 8 |
| C05 | Navigation components | 5 |
| C06 | Transaction components | 8 |
| C07 | Temporary interfaces | 5 |
| C08 | System-state components | 15 |
| C09 | Screen templates | 6 |

Classes group components; they never replace IDs. Every component inherits REG-01 colour, REG-02 typography and REG-03 dimensions; see the Token Mapping file.

## 3. Three statuses per component (Ch10 §11.2)
- **Specification:** approved (chapter value exists) or proposed (registry decision).
- **Implementation:** unknown for every component until the app is available. A Design Center demo is not an implementation.
- **Verification:** not verified. No test has been run against an implementation.

## 4. Reuse policy (Ch05 §11, Ch10)
Before any new component: check this registry, then an existing variant, then composition, then an approved extension. Content, label or screen location never justify a new component. Different interaction semantics or accessibility needs can. Shared primitives (icon, divider, price display, rating summary) are composed, never copied.

## 5. Dashboard (actual data only)
| Metric | Value |
|---|---|
| Approved components (specification) | 72 |
| Proposed components | 3 |
| Ch05 components recovered with original IDs | 51 of 51 |
| Implemented in the app | Unknown (no app access) |
| Verified by tests | 0 |
| Components with a Design Center demo | 67 |
| Ch05 components with no demo | 6 |
| Duplicate components found | 0 (3 intentional ID overlaps, CM-D08/D09) |
| Deprecated components | 0 |
| Specified states | 296 |
| States selectable in Design Center demos | 154 (52%) |
| REG-03 token references | 346, all resolve |
| Accessibility tests executed | 0 |
| Component defects logged | None recorded (no defect tracker) |
| Regression incidents | None recorded |

## 6. Component inventory and ID mapping
| ID | Component | Arabic | Class | Ch05 §11.1 name | Design Center card | Spec | Implementation | Verification |
|---|---|---|---|---|---|---|---|---|
| BT-01 | Primary button | زر أساسي | C02 | SalonaButton | Button | approved | Unknown (app not available) | Not verified |
| BT-02 | Secondary button | زر ثانوي | C02 | SalonaButton | Button | approved | Unknown (app not available) | Not verified |
| BT-03 | Tertiary button | زر ثالثي | C02 | SalonaButton | Button | approved | Unknown (app not available) | Not verified |
| BT-04 | Text action | إجراء نصي | C02 | SalonaButton | Button | approved | Unknown (app not available) | Not verified |
| BT-05 | Destructive button | زر حذف | C02 | SalonaButton | Button | approved | Unknown (app not available) | Not verified |
| BT-06 | Destructive text action | إجراء حذف نصي | C02 | SalonaButton | Button | approved | Unknown (app not available) | Not verified |
| BT-07 | Icon action | زر أيقونة | C02 | SalonaIconButton | Button | approved | Unknown (app not available) | Not verified |
| IN-01 | Standard text input | حقل نص | C02 | SalonaTextField | TextField | approved | Unknown (app not available) | Not verified |
| IN-02 | Search input | حقل البحث | C02 | SalonaSearchField | SearchField | approved | Unknown (app not available) | Not verified |
| IN-03 | Phone number input | رقم الجوال | C06 | SalonaPhoneField | PhoneField | approved | Unknown (app not available) | Not verified |
| IN-04 | OTP input | رمز التحقق | C06 | SalonaOTPInput | OTPInput | approved | Unknown (app not available) | Not verified |
| IN-05 | Email input | البريد الإلكتروني | C02 | SalonaTextField | TextField | approved | Unknown (app not available) | Not verified |
| IN-06 | Numeric input | حقل رقمي | C02 | SalonaTextField | TextField | approved | Unknown (app not available) | Not verified |
| IN-07 | Multiline text input | نص متعدد الأسطر | C02 | SalonaTextArea | TextField | approved | Unknown (app not available) | Not verified |
| IN-08 | Selection field | حقل اختيار | C02 | SalonaSelectField | TextField | approved | Unknown (app not available) | Not verified |
| IN-09 | Date input | اختيار التاريخ | C03 | SalonaDateTile | DateSelector | approved | Unknown (app not available) | Not verified |
| IN-10 | Time input | اختيار الوقت | C03 | SalonaTimeSlot | TimeSlots | approved | Unknown (app not available) | Not verified |
| IN-11 | Checkbox and radio input | اختيارات | C03 | SalonaCheckbox / SalonaRadio | Checkbox | approved | Unknown (app not available) | Not verified |
| IN-12 | File and image input | رفع صورة | C02 | — | — | approved | Unknown (app not available) | Not verified |
| CL-01 | Salon discovery card | بطاقة صالون | C04 | SalonaDiscoveryCard | SalonDiscoveryCard | approved | Unknown (app not available) | Not verified |
| CL-02 | Salon search result | نتيجة بحث | C04 | SalonaSearchResult | SalonSearchResult | approved | Unknown (app not available) | Not verified |
| CL-03 | Service row | صف خدمة | C06 | SalonaServiceRow | ServiceRow | approved | Unknown (app not available) | Not verified |
| CL-04 | Service category | فئة الخدمات | C04 | — | — | approved | Unknown (app not available) | Not verified |
| CL-05 | Specialist row | صف المختصة | C03 | SalonaSpecialistRow | SpecialistRow | approved | Unknown (app not available) | Not verified |
| CL-06 | Specialist gallery item | معرض المختصات | C04 | — | SpecialistRow | approved | Unknown (app not available) | Not verified |
| CL-07 | Upcoming booking card | بطاقة الحجز القادم | C06 | SalonaBookingCard | BookingCard | approved | Unknown (app not available) | Not verified |
| CL-08 | Previous booking row | حجز سابق | C06 | SalonaBookingRow | BookingCard | approved | Unknown (app not available) | Not verified |
| CL-09 | Review row | صف مراجعة | C04 | SalonaReviewRow | ReviewRow | approved | Unknown (app not available) | Not verified |
| CL-10 | Notification row | صف إشعار | C04 | SalonaNotificationRow | NotificationRow | approved | Unknown (app not available) | Not verified |
| CL-11 | Settings row | صف إعدادات | C05 | SalonaSettingsRow | SettingsRow | approved | Unknown (app not available) | Not verified |
| CL-12 | Pricing summary | ملخص السعر | C06 | SalonaPriceSummary | PriceSummary | approved | Unknown (app not available) | Not verified |
| CL-13 | Promotional card | بطاقة ترويجية | C04 | — | — | approved | Unknown (app not available) | Not verified |
| CL-14 | Contextual information container | معلومة سياقية | C08 | SalonaInfoBlock | PriceSummary | approved | Unknown (app not available) | Not verified |
| CL-15 | Selection card | بطاقة اختيار | C03 | — | — | approved | Unknown (app not available) | Not verified |
| SL-01 | Filter chip | شريحة تصفية | C03 | SalonaChip | FilterChip | approved | Unknown (app not available) | Not verified |
| SL-02 | Selected chip | شريحة مختارة | C03 | SalonaChip | FilterChip | approved | Unknown (app not available) | Not verified |
| SL-03 | Removable chip | شريحة قابلة للإزالة | C03 | SalonaChip | FilterChip | approved | Unknown (app not available) | Not verified |
| SL-04 | Status indicator | مؤشر الحالة | C08 | SalonaStatus | StatusIndicator | approved | Unknown (app not available) | Not verified |
| SL-05 | Numerical badge | شارة رقمية | C08 | SalonaBadge | StatusIndicator | approved | Unknown (app not available) | Not verified |
| SL-06 | Checkbox | مربع اختيار | C03 | SalonaCheckbox | Checkbox | approved | Unknown (app not available) | Not verified |
| SL-07 | Radio button | زر اختيار | C03 | SalonaRadio | Radio | approved | Unknown (app not available) | Not verified |
| SL-08 | Toggle | مفتاح | C03 | SalonaSwitch | Toggle | approved | Unknown (app not available) | Not verified |
| SL-09 | Segmented control | تبديل العرض | C05 | SalonaSegmentedControl | SegmentedControl | approved | Unknown (app not available) | Not verified |
| SL-10 | Selection tile | خانة اختيار | C03 | SalonaDateTile / SalonaTimeSlot | DateSelector | approved | Unknown (app not available) | Not verified |
| OV-01 | Inline expansion | توسيع | C07 | — | — | approved | Unknown (app not available) | Not verified |
| OV-02 | Bottom sheet | ورقة سفلية | C07 | SalonaBottomSheet | BottomSheet | approved | Unknown (app not available) | Not verified |
| OV-03 | Modal dialog | نافذة حوار | C07 | SalonaDialog | Dialog | approved | Unknown (app not available) | Not verified |
| OV-04 | Popover | قائمة منبثقة | C07 | SalonaPopover | Popover | approved | Unknown (app not available) | Not verified |
| OV-05 | Toast | رسالة عابرة | C08 | SalonaToast | Toast | approved | Unknown (app not available) | Not verified |
| OV-06 | Snackbar | شريط إشعار | C08 | SalonaSnackbar | Toast | approved | Unknown (app not available) | Not verified |
| OV-07 | Full-screen modal | شاشة كاملة مؤقتة | C07 | — | — | approved | Unknown (app not available) | Not verified |
| CR-FD-01 | Icon | أيقونة | C01 | SalonaIcon | TokenStudio | approved | Unknown (app not available) | Not verified |
| CR-FD-02 | Divider | فاصل | C01 | — | — | proposed | Unknown (app not available) | Not verified |
| CR-TX-01 | Sticky booking action | شريط الحجز الثابت | C06 | SalonaBookingFooter | BookingFooter | approved | Unknown (app not available) | Not verified |
| CR-TX-02 | Price display | عرض السعر | C06 | — | ArabicFormatting | proposed | Unknown (app not available) | Not verified |
| CR-CT-01 | Rating summary | ملخص التقييم | C04 | — | ReviewRow | proposed | Unknown (app not available) | Not verified |
| CR-NV-01 | Header | الترويسة | C05 | — | Header | approved | Unknown (app not available) | Not verified |
| CR-NV-02 | Bottom navigation | التنقل السفلي | C05 | — | BottomNav | approved | Unknown (app not available) | Not verified |
| CR-NV-03 | Back action | رجوع | C05 | SalonaIconButton | Header | approved | Unknown (app not available) | Not verified |
| LD-01 | Inline loading indicator | مؤشر تحميل | C08 | — | SystemStates | approved | Unknown (app not available) | Not verified |
| LD-02 | Button loading indicator | تحميل الزر | C08 | — | SystemStates | approved | Unknown (app not available) | Not verified |
| LD-03 | Text skeleton | هيكل نص | C08 | — | SystemStates | approved | Unknown (app not available) | Not verified |
| LD-04 | Image skeleton | هيكل صورة | C08 | — | SystemStates | approved | Unknown (app not available) | Not verified |
| LD-05 | List skeleton | هيكل قائمة | C08 | — | SystemStates | approved | Unknown (app not available) | Not verified |
| LD-06 | Determinate progress indicator | مؤشر تقدم | C08 | — | SystemStates | approved | Unknown (app not available) | Not verified |
| CR-SS-01 | Empty state | حالة فارغة | C08 | — | SystemStates | approved | Unknown (app not available) | Not verified |
| CR-SS-02 | Error and recovery state | حالة خطأ | C08 | — | SystemStates | approved | Unknown (app not available) | Not verified |
| CR-SS-03 | Unknown outcome | نتيجة غير مؤكدة | C08 | — | SystemStates | approved | Unknown (app not available) | Not verified |
| CR-SS-04 | Dedicated outcome | شاشة النتيجة | C08 | — | ScreenTemplates | approved | Unknown (app not available) | Not verified |
| SH-01 | Root screen template | قالب جذر | C09 | — | ScreenTemplates | approved | Unknown (app not available) | Not verified |
| SH-02 | Collection screen template | قالب مجموعة | C09 | — | ScreenTemplates | approved | Unknown (app not available) | Not verified |
| SH-03 | Entity screen template | قالب كيان | C09 | — | ScreenTemplates | approved | Unknown (app not available) | Not verified |
| SH-04 | Task screen template | قالب مهمة | C09 | — | ScreenTemplates | approved | Unknown (app not available) | Not verified |
| SH-05 | Outcome screen template | قالب نتيجة | C09 | — | ScreenTemplates | approved | Unknown (app not available) | Not verified |
| SH-06 | Supporting screen template | قالب مساندة | C09 | — | ScreenTemplates | approved | Unknown (app not available) | Not verified |

## 7. Outstanding decisions
| ID | State | Item | Finding | Recommendation |
|---|---|---|---|---|
| CM-D01 | open | Functional Blueprint not available | Booking lifecycle, OTP rules, pricing logic and screen inventory are owned by the Functional Blueprint, which we have not received. Component states that depend on it are marked 'needs Blueprint'. | Share the Functional Blueprint. |
| CM-D02 | open | Customer app not available | No implementation, consumer or test evidence exists for the app. Every component is 'Not implemented (unknown)' and 'Not verified'. Design Center demos are reference renderings, not the app. | Tell us where the app lives (repo and stack). |
| CM-D03 | open | Registry IDs for components without Ch05 IDs | Icon, divider, sticky booking action, price display, rating summary, header, bottom navigation, back action, empty, error, unknown and outcome get CR-* IDs. Approved IDs (HD, PN, LD, ES, EP, SH) are kept as variants or IDs. | Approve the CR-* identifiers. |
| CM-D04 | open | Seven Ch05 components have no Design Center demo | CL-04, CL-13, CL-15, IN-12, OV-01, OV-07 and CL-06 (only inside SpecialistRow). | Approve adding demos in the next pass. |
| CM-D05 | open | Design Center cards still render v1.0 neutral colours | 34 cards use #171717 actions instead of Fresh Coral (REG-01). | Re-theme the cards in one pass (offered earlier). |
| CM-D06 | open | Bottom sheet card says motion 220–300 ms | Ch07 §5.7 sets 260 in / 200 out. | Correct the card's spec text. |
| CM-D07 | open | Textarea card min-height 72 | Ch05 §4.10 sets 96. | Correct the card. |
| CM-D08 | resolved | IN-09, IN-10 and IN-11 overlap SL-10, SL-06 and SL-07 | Ch05 keeps both IDs. The registry keeps both and maps IN-09/10/11 to the SL components that render them, so nothing is duplicated. | None. |
| CM-D09 | resolved | SL-02 selected chip is a state of SL-01 | Ch05 keeps its own ID, so it stays, sharing SL-01's implementation. | None. |
| CM-D10 | open | Partially selected checkbox | Ch05 does not define it. | Confirm it is not needed. |
| CM-D11 | open | Snackbar and popover-row dimensions | Ch05 gives none for the snackbar; the registry reuses toast tokens. | Approve or set values. |

## 8. Change governance (Ch10)
A material change records: component ID, current spec, current implementation, proposed change, reason, affected tokens, variants, states, composites and screens (from the Consumer Map), accessibility and functional impact, approvals, regression tests and their actual results, and a version bump. A local screen issue does not justify changing a global component.

## 9. Integration readiness (§40)
See SALONA_Component_Migration_Plan.md. Nothing is replaced until the app's existing components are inventoried.

## 10. Files
| File | Content |
|---|---|
| salona-component-manifest.json | Authoritative manifest; every other file is generated from it |
| SALONA_Component_Anatomy_Register.md | Required and optional parts, width, structure |
| SALONA_Component_Variant_Matrix.md | Variants, sizes, permitted and restricted combinations, properties |
| SALONA_Component_State_Matrix.md | 20 states × 75 components, with Ch07 state IDs |
| SALONA_Component_Token_Mapping.md | REG-01/02/03 per component and reverse token → component index |
| SALONA_Component_Accessibility_Register.md | Role, name, keyboard, target, text scaling, motion |
| SALONA_Component_Consumer_Map.md | Composition and reference screens |
| SALONA_Component_Test_Register.md | Planned tests and actual results |
| SALONA_Component_Migration_Plan.md | Controlled app integration |
| SALONA_Component_Compliance_Report.md | Audit with evidence |
| SALONA_Component_Changelog.md | Versions |
| generator/ | cmp_data.py (source), cmp_build.py (audit), cmp_write.py, cmp_card.py |
