# SALONA — Component Quality Register (L1)

Version 1.0.0 · 2026-12-14 · REG-06 · Subject to final product owner approval

> **Evidence notice.** No customer application, build, repository or test environment was available. Every implementation status is Unknown and every application verification is Not tested. Design Center cards and mockups are design references (EV-02) and never prove working functionality. No score in this registry was produced by self-assessment.

Ch10 §21 component audit. Component IDs from REG-04. A card is a design reference, not an implementation.

| ID | Component | Source | Spec | Design reference | Used by templates | States | Implementation | Verification | Defects | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| BT-01 | Primary button | Ch05 §3.2–3.7 | Approved | Interactive card | TP-05, TP-06, TP-08, TP-10, TP-11, TP-15, TP-16 | 6 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| BT-02 | Secondary button | Ch05 §3.2 | Approved | Interactive card | TP-06, TP-11, TP-12, TP-15 | 6 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| BT-03 | Tertiary button | Ch05 §3.2 | Approved | Interactive card | — | 6 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| BT-04 | Text action | Ch05 §3.2, §3.5 | Approved | Interactive card | TP-05, TP-10, TP-11, TP-12, TP-14, TP-15, TP-16 | 6 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| BT-05 | Destructive button | Ch05 §3.2, §3.5 | Approved | Interactive card | TP-12, TP-15 | 6 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| BT-06 | Destructive text action | Ch05 §3.2, §3.5 | Approved | Interactive card | TP-12, TP-13 | 6 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| BT-07 | Icon action | Ch05 §3.2, §3.8 | Approved | Interactive card | TP-01 | 6 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| IN-01 | Standard text input | Ch05 §4.2–4.5 | Approved | Interactive card | TP-06 | 7 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| IN-02 | Search input | Ch05 §4.6 | Approved | Interactive card | TP-01, TP-02 | 5 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| IN-03 | Phone number input | Ch05 §4.7 | Approved | Interactive card | TP-05, TP-06 | 7 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| IN-04 | OTP input | Ch05 §4.8 | Approved | Interactive card | TP-05 | 7 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| IN-05 | Email input | Ch05 §4.2, §4.14 | Approved | Interactive card | TP-06 | 7 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| IN-06 | Numeric input | Ch05 §4.2, §4.14 | Approved | Interactive card | TP-06 | 7 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| IN-07 | Multiline text input | Ch05 §4.10 | Approved | Interactive card | TP-06, TP-10 | 7 | Unknown (no app access) | Not tested | DEF-0001, DEF-0003 | Not assessed |
| IN-08 | Selection field | Ch05 §4.9 | Approved | Interactive card | TP-06 | 7 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| IN-09 | Date input | Ch05 §4.9, §7.11 | Approved | Interactive card | TP-06 | 7 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| IN-10 | Time input | Ch05 §4.9, §7.12 | Approved | Interactive card | TP-09 | 7 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| IN-11 | Checkbox and radio input | Ch05 §4.2 → §7.7–7.8 | Approved | Static card | — | 7 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| IN-12 | File and image input | Ch05 §4.2; Ch07 SS-26/27 | Approved | No Design Center card | TP-06 | 6 | Unknown (no app access) | Not tested | — | Not assessed |
| CL-01 | Salon discovery card | Ch05 §5.3 | Approved | Interactive card | TP-01 | 5 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| CL-02 | Salon search result | Ch05 §5.4 | Approved | Static card | TP-02, TP-03 | 4 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| CL-03 | Service row | Ch05 §5.5–5.6, §7.13 | Approved | Interactive card | TP-04, TP-07 | 8 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| CL-04 | Service category | Ch05 §5.2 | Approved | No Design Center card | TP-01, TP-02, TP-04, TP-07 | 3 | Unknown (no app access) | Not tested | — | Not assessed |
| CL-05 | Specialist row | Ch05 §5.7 | Approved | Static card | TP-04, TP-07, TP-09 | 6 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| CL-06 | Specialist gallery item | Ch05 §5.2 | Approved | Static card | TP-04 | 3 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| CL-07 | Upcoming booking card | Ch05 §5.8 | Approved | Interactive card | TP-01, TP-12 | 7 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| CL-08 | Previous booking row | Ch05 §5.8 | Approved | Static card | TP-03, TP-12 | 3 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| CL-09 | Review row | Ch05 §5.9 | Approved | Static card | TP-03, TP-04 | 3 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| CL-10 | Notification row | Ch05 §5.10 | Approved | Static card | TP-03 | 4 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| CL-11 | Settings row | Ch05 §5.10 | Approved | Static card | TP-13, TP-14 | 4 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| CL-12 | Pricing summary | Ch05 §5.2; Ch03 pricing | Approved | Interactive card | TP-10, TP-11, TP-12 | 3 | Unknown (no app access) | Not tested | DEF-0003, DEF-0005 | Not assessed |
| CL-13 | Promotional card | Ch05 §5.2, §5.13, §7.5 | Approved | No Design Center card | TP-01 | 3 | Unknown (no app access) | Not tested | — | Not assessed |
| CL-14 | Contextual information container | Ch05 §5.12 | Approved | Interactive card | TP-01, TP-04, TP-05, TP-07, TP-08, TP-09, TP-10, TP-11, TP-12, TP-14 | 1 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| CL-15 | Selection card | Ch05 §5.11 | Approved | Interactive card | TP-07, TP-08 | 6 | Unknown (no app access) | Not tested | — | Not assessed |
| SL-01 | Filter chip | Ch05 §7.3 | Approved | Interactive card | TP-02, TP-03, TP-07, TP-15 | 5 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| SL-02 | Selected chip | Ch05 §7.3 | Approved | Interactive card | TP-02 | 5 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| SL-03 | Removable chip | Ch05 §7.3 | Approved | Interactive card | TP-02 | 5 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| SL-04 | Status indicator | Ch05 §7.4; Ch07 ST-* | Approved | Interactive card | TP-11, TP-12 | 1 | Unknown (no app access) | Not tested | DEF-0003, DEF-0008 | Not assessed |
| SL-05 | Numerical badge | Ch05 §7.6 | Approved | Static card | TP-01, TP-03 | 1 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| SL-06 | Checkbox | Ch05 §7.7 | Approved | Interactive card | TP-06, TP-07, TP-08, TP-15 | 6 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| SL-07 | Radio button | Ch05 §7.8 | Approved | Interactive card | TP-06, TP-07, TP-08, TP-13, TP-15 | 5 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| SL-08 | Toggle | Ch05 §7.9 | Approved | Interactive card | TP-13 | 5 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| SL-09 | Segmented control | Ch05 §7.10 | Approved | Interactive card | TP-03, TP-07, TP-12 | 5 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| SL-10 | Selection tile | Ch05 §7.11–7.13 | Approved | Interactive card | TP-09 | 6 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| OV-01 | Inline expansion | Ch05 §8.2–8.3 | Approved | Interactive card | TP-04, TP-08, TP-10, TP-14 | 3 | Unknown (no app access) | Not tested | — | Not assessed |
| OV-02 | Bottom sheet | Ch05 §8.4–8.6 | Approved | Interactive card | TP-01, TP-02, TP-04, TP-07, TP-08, TP-09, TP-10, TP-12, TP-13, TP-15 | 2 | Unknown (no app access) | Not tested | DEF-0002, DEF-0003 | Not assessed |
| OV-03 | Modal dialog | Ch05 §8.7–8.8 | Approved | Interactive card | TP-06, TP-12, TP-13, TP-15 | 2 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| OV-04 | Popover | Ch05 §8.9 | Approved | Static card | TP-02, TP-15 | 2 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| OV-05 | Toast | Ch05 §8.10 | Approved | Interactive card | TP-03, TP-05, TP-06, TP-13, TP-15 | 1 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| OV-06 | Snackbar | Ch05 §8.11 | Approved | Static card | TP-03, TP-15 | 1 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| OV-07 | Full-screen modal | Ch05 §8.12 | Approved | No Design Center card | TP-04, TP-15 | 2 | Unknown (no app access) | Not tested | — | Not assessed |
| CR-FD-01 | Icon | Ch05 §6 (CD-04) | Approved | Static card | — | 1 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| CR-FD-02 | Divider | Ch02 §7.2 | Proposed | No Design Center card | TP-03, TP-04, TP-13, TP-14 | 1 | Unknown (no app access) | Not tested | — | Not assessed |
| CR-TX-01 | Sticky booking action | Ch05 §3.9 | Approved | Interactive card | TP-04, TP-07, TP-08, TP-09, TP-10 | 3 | Unknown (no app access) | Not tested | DEF-0003, DEF-0004 | Not assessed |
| CR-TX-02 | Price display | Ch03 pricing; Ch05 §5.5 | Proposed | Interactive card | TP-01, TP-02, TP-04, TP-07, TP-08, TP-09, TP-10 | 1 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| CR-CT-01 | Rating summary | Ch05 §5.3, §5.9 | Proposed | Static card | TP-01, TP-02, TP-04 | 2 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| CR-NV-01 | Header | Ch06 §3.7–3.8 | Approved | Interactive card | TP-01, TP-02, TP-03, TP-04, TP-05, TP-06, TP-07, TP-08, TP-09, TP-10, TP-12, TP-13, TP-14, TP-16 | 1 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| CR-NV-02 | Bottom navigation | Ch06 §3.2, §3.5, §8.6 | Approved | Interactive card | TP-01, TP-02, TP-04, TP-12, TP-13, TP-14, TP-16 | 4 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| CR-NV-03 | Back action | Ch05 §6.8; Ch06 | Approved | Static card | TP-16 | 3 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| LD-01 | Inline loading indicator | Ch07 loading register; §14.2 | Approved | Static card | TP-11, TP-13 | 1 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| LD-02 | Button loading indicator | Ch07 loading register; §14.2 | Approved | Static card | TP-05, TP-06, TP-10, TP-16 | 1 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| LD-03 | Text skeleton | Ch07 loading register; §14.2 | Approved | Static card | TP-04, TP-14 | 1 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| LD-04 | Image skeleton | Ch07 loading register; §14.2 | Approved | Static card | TP-01, TP-04 | 1 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| LD-05 | List skeleton | Ch07 loading register; §14.2 | Approved | Static card | TP-01, TP-02, TP-03, TP-07, TP-09, TP-12 | 1 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| LD-06 | Determinate progress indicator | Ch07 loading register; §14.2 | Approved | Static card | TP-06 | 1 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| CR-SS-01 | Empty state | Ch07 ES-01…ES-07 | Approved | Interactive card | TP-01, TP-02, TP-03, TP-04, TP-07, TP-09, TP-12, TP-16 | 1 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| CR-SS-02 | Error and recovery state | Ch07 ER-01…ER-12, EP-01…EP-03 | Approved | Interactive card | TP-01, TP-02, TP-03, TP-04, TP-05, TP-06, TP-07, TP-08, TP-09, TP-10, TP-11, TP-12, TP-13, TP-14, TP-16 | 2 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| CR-SS-03 | Unknown outcome | Ch07 ST-20; Ch06 §7.13 | Approved | Interactive card | TP-10, TP-11, TP-12 | 2 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| CR-SS-04 | Dedicated outcome | Ch07 FB-05 | Approved | Static card | TP-11 | 2 | Unknown (no app access) | Not tested | DEF-0003, DEF-0006 | Not assessed |
| SH-01 | Root screen template | Ch06 §4.1 | Approved | Static card | — | 4 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| SH-02 | Collection screen template | Ch06 §4.1 | Approved | Static card | — | 4 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| SH-03 | Entity screen template | Ch06 §4.1 | Approved | Static card | — | 4 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| SH-04 | Task screen template | Ch06 §4.1 | Approved | Static card | — | 4 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| SH-05 | Outcome screen template | Ch06 §4.1 | Approved | Static card | — | 4 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |
| SH-06 | Supporting screen template | Ch06 §4.1 | Approved | Static card | — | 4 | Unknown (no app access) | Not tested | DEF-0003 | Not assessed |

