# SALONA Component Compliance Report

Version 1.0.0, 2026-12-14. Subject to final product owner approval.
Registry REG-04. References: Ch05 (51 components), Ch06, Ch07, Ch08, Ch10 · REG-01 Colour v1.1.0 (approved) · REG-02 Typography v1.0.0 (pending) · REG-03 Tokens v1.0.0 (pending).
Application implementation and test evidence: **not available** (CM-D02). Design Center demos are reference renderings only.

Audit run 2026-12-14 with generator/cmp_build.py over the manifest, REG-03, the Design Center working copy (38 cards) and the Ch05–Ch07 sources. The app could not be audited.

## §41 checklist
| Check | Result | Evidence |
|---|---|---|
| Complete approved coverage | Pass | 51 of 51 Ch05 IDs; Ch05 §11 total is 51 |
| Original IDs preserved | Pass | No Ch05 ID renumbered; HD, PN, LD, ES, EP, SH kept |
| Correct token references | Pass | 346 REG-03 references resolve |
| Anatomy, dimensions, typography, colours | Pass at specification level | Copied from Ch05 tables; colours point to REG-01 |
| Complete variants and states | Partial | 154 of 296 specified states are selectable in demos |
| Functional demonstrations | Partial | 67 components have a Design Center demo; 6 Ch05 components have none |
| Arabic and English | Pass in demos | All 34 cards have an Arabic/English switch |
| Accessibility behaviour | Not verified | Roles and keyboard rules specified; no implementation to test |
| Responsive adaptation | Partial | Registry card previews 320–1440; component cards are fixed-width demos |
| No unnecessary duplication | Pass | IN-09/10/11 and SL-02 overlaps are intentional (CM-D08/D09) |
| Traceable implementation references | Not possible | App not available |
| Test evidence | Not available | All component tests Not run |

## Design Center findings
- Ch05 components with no demo: IN-12 File and image input, CL-04 Service category, CL-13 Promotional card, CL-15 Selection card, OV-01 Inline expansion, OV-07 Full-screen modal.
- All component cards read tokens.css, which still holds the v1.0 neutral colours (black actions), not Fresh Coral. These cards also hardcode v1.0 hex values: BottomNav, Button, Checkbox, DateSelector, FilterChip, Radio, StatusIndicator, TextField, TimeSlots, Toggle.
- Textarea min-height 72 vs Ch05 96 (REG-03 audit).
- Bottom sheet card states motion as 220–300 ms; Ch07 sets 260 / 200.
- Hover is specified for buttons but not selectable in the Button demo (pointer-only state).

## Specified states not selectable in demos
| ID | Card | Missing |
|---|---|---|
| BT-01 | Button | hover |
| BT-02 | Button | hover |
| BT-03 | Button | hover |
| BT-04 | Button | hover |
| BT-05 | Button | hover |
| BT-06 | Button | hover |
| BT-07 | Button | hover |
| IN-01 | TextField | loading |
| IN-02 | SearchField | disabled |
| IN-03 | PhoneField | readonly, disabled, loading |
| IN-04 | OTPInput | focused, readonly, disabled |
| IN-05 | TextField | loading |
| IN-06 | TextField | loading |
| IN-07 | TextField | loading |
| IN-08 | TextField | loading |
| IN-09 | DateSelector | focused, filled, error, readonly, disabled |
| IN-10 | TimeSlots | focused, filled, readonly, disabled |
| IN-11 | Checkbox | filled, error, readonly, loading |
| CL-01 | SalonDiscoveryCard | pressed, focused, loading, empty |
| CL-02 | SalonSearchResult | pressed, focused, loading |
| CL-03 | ServiceRow | focused, pressed, unavailable, loading, disabled |
| CL-05 | SpecialistRow | focused, unavailable, disabled |
| CL-06 | SpecialistRow | pressed, focused |
| CL-07 | BookingCard | processing, unknown, focused, pressed |
| CL-08 | BookingCard | pressed, focused |
| CL-10 | NotificationRow | pressed, focused, empty |
| CL-11 | SettingsRow | pressed, focused, disabled |
| CL-12 | PriceSummary | loading, error |
| SL-01 | FilterChip | pressed, focused |
| SL-02 | FilterChip | pressed, focused |
| SL-03 | FilterChip | pressed, focused |
| SL-06 | Checkbox | pressed, error |
| SL-07 | Radio | pressed, disabled |
| SL-08 | Toggle | pressed |
| SL-09 | SegmentedControl | pressed, focused, disabled |
| SL-10 | DateSelector | pressed, focused, unavailable |
| OV-02 | BottomSheet | focused |
| OV-03 | Dialog | focused |
| OV-04 | Popover | focused |
| CR-CT-01 | ReviewRow | empty |
| CR-NV-02 | BottomNav | focused, pressed |
| CR-NV-03 | Header | pressed |
| LD-01 | SystemStates | loading |
| LD-02 | SystemStates | loading |
| LD-03 | SystemStates | loading |
| LD-04 | SystemStates | loading |
| LD-05 | SystemStates | loading |
| LD-06 | SystemStates | loading |
| CR-SS-01 | SystemStates | empty |
| CR-SS-02 | SystemStates | error, recovery |
| CR-SS-03 | SystemStates | unknown, processing |
| CR-SS-04 | ScreenTemplates | confirmed, pending |
| SH-01 | ScreenTemplates | loading, empty, error |
| SH-02 | ScreenTemplates | loading, empty, error |
| SH-03 | ScreenTemplates | loading, empty, error |
| SH-04 | ScreenTemplates | loading, empty, error |
| SH-05 | ScreenTemplates | loading, empty, error |
| SH-06 | ScreenTemplates | loading, empty, error |

## §42 restriction check
| Restriction | Result |
|---|---|
| Competing library | No. One registry over the existing Design Center. |
| Redesigned components | No. Specs are Ch05's. |
| Invented IDs where approved ones exist | No. CR-* only where no ID exists. |
| Arbitrary colours, dimensions, typography, radii, shadows | None added. Values resolve from REG-01/02/03. |
| Duplicate components | None. |
| Arbitrary variants | None. Variants are Ch05/Ch06/Ch07 lists. |
| Non-functional controls | The registry card exposes only controls that change the rendering. |
| Smaller interaction areas | No. |
| Booking, pricing, commercial rules | Not redefined; deferred to the Functional Blueprint. |
| Navigation architecture | Unchanged (PN-01–04). |
| Production data or app | Not touched. |
| Unexecuted tests marked passed | None. |

## Outstanding
- **CM-D01** (open): Functional Blueprint not available
- **CM-D02** (open): Customer app not available
- **CM-D03** (open): Registry IDs for components without Ch05 IDs
- **CM-D04** (open): Seven Ch05 components have no Design Center demo
- **CM-D05** (open): Design Center cards still render v1.0 neutral colours
- **CM-D06** (open): Bottom sheet card says motion 220–300 ms
- **CM-D07** (open): Textarea card min-height 72
- **CM-D10** (open): Partially selected checkbox
- **CM-D11** (open): Snackbar and popover-row dimensions
