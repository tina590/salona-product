# SALONA Template Component Dependency Map

Version 1.0.0, 2026-12-14. Registry REG-05. Subject to final product owner approval.
References: Ch01 §6, Ch04 (Proposed), Ch05, Ch06, Ch07, Ch08, Ch09, Ch10 §8–10, §23 · REG-01 Colour v1.1.0 (approved) · REG-02 Typography v1.0.0 · REG-03 Tokens v1.0.0 · REG-04 Components v1.0.0 (pending approval).
Template IDs use the prefix **TP** with the brief's numbers (brief ST-01–ST-16 kept as aliases; decision SR-D01).
Application implementation and test evidence: **not available** (SR-D11). Nothing in this registry is marked passed.

Every component ID resolves in REG-04 (validated by scr_build.py, 0 errors).

## Template → components
| Template | Required | Optional | Conditional |
|---|---|---|---|
| TP-01 Root discovery | CR-NV-01, IN-02, CL-01, CR-NV-02 | CL-04, CL-07, CR-CT-01, CR-TX-02, CL-13, BT-07 | CL-14, SL-05, LD-04, LD-05, CR-SS-01, CR-SS-02, OV-02 |
| TP-02 Search and exploration | CR-NV-01, IN-02, CL-02, CR-NV-02 | CL-04, SL-01, SL-02, SL-03, CR-CT-01, CR-TX-02 | LD-05, CR-SS-01, CR-SS-02, OV-02, OV-04 |
| TP-03 Collection | CR-NV-01 | SL-01, SL-09, SL-05, CR-FD-02 | CL-02, CL-08, CL-09, CL-10, LD-05, CR-SS-01, CR-SS-02, OV-05, OV-06 |
| TP-04 Entity profile | CR-NV-01, CR-CT-01, CL-03 | CL-04, CL-05, CL-06, CL-09, CL-14, OV-01, CR-FD-02 | CR-TX-01, CR-TX-02, LD-03, LD-04, CR-SS-01, CR-SS-02, OV-02, OV-07, CR-NV-02 |
| TP-05 Authentication | CR-NV-01, IN-03, BT-01 | BT-04, CL-14 | IN-04, LD-02, CR-SS-02, OV-05 |
| TP-06 Standard form | CR-NV-01, IN-01, BT-01 | IN-03, IN-05, IN-06, IN-07, IN-08, IN-09, SL-06, SL-07, BT-02 | LD-02, CR-SS-02, OV-03, OV-05, IN-12, LD-06 |
| TP-07 Focused selection | CR-NV-01, CL-03, CR-TX-01, CR-TX-02 | CL-04, SL-09, SL-01, CL-14 | CL-05, CL-15, SL-07, SL-06, LD-05, CR-SS-01, CR-SS-02, OV-02 |
| TP-08 Configuration | CL-15, CR-TX-02, BT-01 | CL-14, OV-01, CR-NV-01 | SL-07, SL-06, OV-02, CR-SS-02, CR-TX-01 |
| TP-09 Scheduling | CR-NV-01, SL-10, IN-10, CR-TX-01 | CL-05, CL-14, CR-TX-02 | LD-05, CR-SS-01, CR-SS-02, OV-02 |
| TP-10 Transaction review | CR-NV-01, CL-12, CR-TX-02, CL-14, CR-TX-01, BT-01 | IN-07, BT-04, OV-01 | LD-02, CR-SS-02, CR-SS-03, OV-02 |
| TP-11 Transaction outcome | CR-SS-04, SL-04, BT-01 | CL-12, CL-14, BT-02, BT-04 | CR-SS-03, CR-SS-02, LD-01 |
| TP-12 Booking management | CR-NV-01, SL-09, CL-07, SL-04 | CL-08, CL-12, CL-14, BT-02, BT-04 | BT-05, BT-06, OV-03, OV-02, LD-05, CR-SS-01, CR-SS-02, CR-SS-03, CR-NV-02 |
| TP-13 Account and settings | CR-NV-01, CL-11 | SL-08, SL-07, CR-FD-02, BT-06 | OV-03, OV-02, OV-05, CR-SS-02, CR-NV-02, LD-01 |
| TP-14 Supporting content | CR-NV-01, CL-14 | OV-01, CL-11, BT-04, CR-FD-02 | LD-03, CR-SS-02, CR-NV-02 |
| TP-15 Temporary interface | OV-02 | SL-01, SL-07, SL-06, BT-01, BT-02, BT-04 | OV-03, OV-04, OV-05, OV-06, OV-07, BT-05 |
| TP-16 System recovery | CR-SS-02, BT-01 | BT-04, CR-NV-01, CR-NV-03 | CR-SS-01, LD-02, CR-NV-02 |

## Component → templates
r required · o optional · c conditional

| Component | Name | Templates |
|---|---|---|
| BT-01 | Primary button | TP-05 (r), TP-06 (r), TP-08 (r), TP-10 (r), TP-11 (r), TP-15 (o), TP-16 (r) |
| BT-02 | Secondary button | TP-06 (o), TP-11 (o), TP-12 (o), TP-15 (o) |
| BT-03 | Tertiary button | Used inside other components only |
| BT-04 | Text action | TP-05 (o), TP-10 (o), TP-11 (o), TP-12 (o), TP-14 (o), TP-15 (o), TP-16 (o) |
| BT-05 | Destructive button | TP-12 (c), TP-15 (c) |
| BT-06 | Destructive text action | TP-12 (c), TP-13 (o) |
| BT-07 | Icon action | TP-01 (o) |
| IN-01 | Standard text input | TP-06 (r) |
| IN-02 | Search input | TP-01 (r), TP-02 (r) |
| IN-03 | Phone number input | TP-05 (r), TP-06 (o) |
| IN-04 | OTP input | TP-05 (c) |
| IN-05 | Email input | TP-06 (o) |
| IN-06 | Numeric input | TP-06 (o) |
| IN-07 | Multiline text input | TP-06 (o), TP-10 (o) |
| IN-08 | Selection field | TP-06 (o) |
| IN-09 | Date input | TP-06 (o) |
| IN-10 | Time input | TP-09 (r) |
| IN-11 | Checkbox and radio input | Used inside other components only |
| IN-12 | File and image input | TP-06 (c) |
| CL-01 | Salon discovery card | TP-01 (r) |
| CL-02 | Salon search result | TP-02 (r), TP-03 (c) |
| CL-03 | Service row | TP-04 (r), TP-07 (r) |
| CL-04 | Service category | TP-01 (o), TP-02 (o), TP-04 (o), TP-07 (o) |
| CL-05 | Specialist row | TP-04 (o), TP-07 (c), TP-09 (o) |
| CL-06 | Specialist gallery item | TP-04 (o) |
| CL-07 | Upcoming booking card | TP-01 (o), TP-12 (r) |
| CL-08 | Previous booking row | TP-03 (c), TP-12 (o) |
| CL-09 | Review row | TP-03 (c), TP-04 (o) |
| CL-10 | Notification row | TP-03 (c) |
| CL-11 | Settings row | TP-13 (r), TP-14 (o) |
| CL-12 | Pricing summary | TP-10 (r), TP-11 (o), TP-12 (o) |
| CL-13 | Promotional card | TP-01 (o) |
| CL-14 | Contextual information container | TP-01 (c), TP-04 (o), TP-05 (o), TP-07 (o), TP-08 (o), TP-09 (o), TP-10 (r), TP-11 (o), TP-12 (o), TP-14 (r) |
| CL-15 | Selection card | TP-07 (c), TP-08 (r) |
| SL-01 | Filter chip | TP-02 (o), TP-03 (o), TP-07 (o), TP-15 (o) |
| SL-02 | Selected chip | TP-02 (o) |
| SL-03 | Removable chip | TP-02 (o) |
| SL-04 | Status indicator | TP-11 (r), TP-12 (r) |
| SL-05 | Numerical badge | TP-01 (c), TP-03 (o) |
| SL-06 | Checkbox | TP-06 (o), TP-07 (c), TP-08 (c), TP-15 (o) |
| SL-07 | Radio button | TP-06 (o), TP-07 (c), TP-08 (c), TP-13 (o), TP-15 (o) |
| SL-08 | Toggle | TP-13 (o) |
| SL-09 | Segmented control | TP-03 (o), TP-07 (o), TP-12 (r) |
| SL-10 | Selection tile | TP-09 (r) |
| OV-01 | Inline expansion | TP-04 (o), TP-08 (o), TP-10 (o), TP-14 (o) |
| OV-02 | Bottom sheet | TP-01 (c), TP-02 (c), TP-04 (c), TP-07 (c), TP-08 (c), TP-09 (c), TP-10 (c), TP-12 (c), TP-13 (c), TP-15 (r) |
| OV-03 | Modal dialog | TP-06 (c), TP-12 (c), TP-13 (c), TP-15 (c) |
| OV-04 | Popover | TP-02 (c), TP-15 (c) |
| OV-05 | Toast | TP-03 (c), TP-05 (c), TP-06 (c), TP-13 (c), TP-15 (c) |
| OV-06 | Snackbar | TP-03 (c), TP-15 (c) |
| OV-07 | Full-screen modal | TP-04 (c), TP-15 (c) |
| CR-FD-01 | Icon | Used inside other components only |
| CR-FD-02 | Divider | TP-03 (o), TP-04 (o), TP-13 (o), TP-14 (o) |
| CR-TX-01 | Sticky booking action | TP-04 (c), TP-07 (r), TP-08 (c), TP-09 (r), TP-10 (r) |
| CR-TX-02 | Price display | TP-01 (o), TP-02 (o), TP-04 (c), TP-07 (r), TP-08 (r), TP-09 (o), TP-10 (r) |
| CR-CT-01 | Rating summary | TP-01 (o), TP-02 (o), TP-04 (r) |
| CR-NV-01 | Header | TP-01 (r), TP-02 (r), TP-03 (r), TP-04 (r), TP-05 (r), TP-06 (r), TP-07 (r), TP-08 (o), TP-09 (r), TP-10 (r), TP-12 (r), TP-13 (r), TP-14 (r), TP-16 (o) |
| CR-NV-02 | Bottom navigation | TP-01 (r), TP-02 (r), TP-04 (c), TP-12 (c), TP-13 (c), TP-14 (c), TP-16 (c) |
| CR-NV-03 | Back action | TP-16 (o) |
| LD-01 | Inline loading indicator | TP-11 (c), TP-13 (c) |
| LD-02 | Button loading indicator | TP-05 (c), TP-06 (c), TP-10 (c), TP-16 (c) |
| LD-03 | Text skeleton | TP-04 (c), TP-14 (c) |
| LD-04 | Image skeleton | TP-01 (c), TP-04 (c) |
| LD-05 | List skeleton | TP-01 (c), TP-02 (c), TP-03 (c), TP-07 (c), TP-09 (c), TP-12 (c) |
| LD-06 | Determinate progress indicator | TP-06 (c) |
| CR-SS-01 | Empty state | TP-01 (c), TP-02 (c), TP-03 (c), TP-04 (c), TP-07 (c), TP-09 (c), TP-12 (c), TP-16 (c) |
| CR-SS-02 | Error and recovery state | TP-01 (c), TP-02 (c), TP-03 (c), TP-04 (c), TP-05 (c), TP-06 (c), TP-07 (c), TP-08 (c), TP-09 (c), TP-10 (c), TP-11 (c), TP-12 (c), TP-13 (c), TP-14 (c), TP-16 (r) |
| CR-SS-03 | Unknown outcome | TP-10 (c), TP-11 (c), TP-12 (c) |
| CR-SS-04 | Dedicated outcome | TP-11 (r) |

## Screen classes (REG-04 C09) → templates
| Class | Templates |
|---|---|
| SH-01 Root screen template | TP-01, TP-02, TP-12, TP-13 |
| SH-02 Collection screen template | TP-02, TP-03 |
| SH-03 Entity screen template | TP-04, TP-12 |
| SH-04 Task screen template | TP-05, TP-06, TP-07, TP-08, TP-09, TP-10 |
| SH-05 Outcome screen template | TP-11 |
| SH-06 Supporting screen template | TP-06, TP-13, TP-14 |
| Not a destination | TP-15, TP-16 |
