# SALONA Component Consumer Map

Version 1.0.0, 2026-12-14. Subject to final product owner approval.
Registry REG-04. References: Ch05 (51 components), Ch06, Ch07, Ch08, Ch10 · REG-01 Colour v1.1.0 (approved) · REG-02 Typography v1.0.0 (pending) · REG-03 Tokens v1.0.0 (pending).
Application implementation and test evidence: **not available** (CM-D02). Design Center demos are reference renderings only.

Screens are the Design Center reference mockups (Main is Home). This is evidence from the reference set only; **application consumers are unknown** (CM-D02).

## Composition
| ID | Uses | Used by |
|---|---|---|
| BT-01 | LD-02, CR-FD-01 | CR-TX-01, OV-02, SH-05 |
| BT-02 | — | CL-07, CR-SS-01, CR-SS-02, CR-SS-03, OV-03 |
| BT-03 | — | — |
| BT-04 | — | CL-07, CL-08 |
| BT-05 | — | OV-03 |
| BT-06 | — | — |
| BT-07 | — | CL-01, CR-NV-01, IN-02, OV-02 |
| IN-01 | — | SH-04 |
| IN-02 | CR-FD-01, BT-07 | SH-01 |
| IN-03 | — | — |
| IN-04 | — | — |
| IN-05 | — | — |
| IN-06 | — | — |
| IN-07 | — | — |
| IN-08 | — | — |
| IN-09 | SL-10 | — |
| IN-10 | SL-10 | — |
| IN-11 | SL-06, SL-07 | — |
| IN-12 | — | — |
| CL-01 | CR-TX-02, CR-CT-01, BT-07, CR-FD-01 | SH-01 |
| CL-02 | CR-TX-02, CR-CT-01, CR-FD-02 | SH-02 |
| CL-03 | CR-TX-02, SL-10, CR-FD-02, OV-01 | SH-03 |
| CL-04 | — | — |
| CL-05 | SL-07, CR-CT-01 | SH-04 |
| CL-06 | — | — |
| CL-07 | SL-04, CR-TX-02, BT-02, BT-04, CR-FD-01 | SH-01 |
| CL-08 | SL-04, BT-04, CR-FD-02 | — |
| CL-09 | CR-CT-01, OV-01 | SH-03 |
| CL-10 | CR-FD-01, SL-05, CR-FD-02 | — |
| CL-11 | CR-FD-01, SL-08, CR-FD-02 | SH-06 |
| CL-12 | CR-TX-02, CR-FD-02, CL-14 | SH-05 |
| CL-13 | — | — |
| CL-14 | — | CL-12, CR-SS-02 |
| CL-15 | SL-07, SL-06 | — |
| SL-01 | CR-FD-01 | OV-02, SH-02 |
| SL-02 | — | — |
| SL-03 | CR-FD-01 | — |
| SL-04 | — | CL-07, CL-08 |
| SL-05 | — | CL-10, CR-NV-02 |
| SL-06 | — | CL-15, IN-11 |
| SL-07 | — | CL-05, CL-15, IN-11, OV-02 |
| SL-08 | — | CL-11 |
| SL-09 | — | — |
| SL-10 | — | CL-03, IN-09, IN-10, SH-04 |
| OV-01 | — | CL-03, CL-09 |
| OV-02 | BT-01, BT-07, SL-01, SL-07 | — |
| OV-03 | BT-05, BT-02 | — |
| OV-04 | — | — |
| OV-05 | — | — |
| OV-06 | — | — |
| OV-07 | — | — |
| CR-FD-01 | — | BT-01, CL-01, CL-07, CL-10, CL-11, CR-NV-02, CR-SS-01, CR-SS-02, IN-02, SL-01, SL-03 |
| CR-FD-02 | — | CL-02, CL-03, CL-08, CL-10, CL-11, CL-12, CR-TX-01 |
| CR-TX-01 | BT-01, CR-TX-02, CR-FD-02 | SH-03, SH-04 |
| CR-TX-02 | — | CL-01, CL-02, CL-03, CL-07, CL-12, CR-TX-01 |
| CR-CT-01 | — | CL-01, CL-02, CL-05, CL-09 |
| CR-NV-01 | CR-NV-03, BT-07 | SH-01, SH-02, SH-03, SH-04, SH-06 |
| CR-NV-02 | CR-FD-01, SL-05 | SH-01 |
| CR-NV-03 | — | CR-NV-01 |
| LD-01 | — | CR-SS-03 |
| LD-02 | — | BT-01 |
| LD-03 | — | — |
| LD-04 | — | — |
| LD-05 | — | — |
| LD-06 | — | — |
| CR-SS-01 | CR-FD-01, BT-02 | SH-02 |
| CR-SS-02 | CR-FD-01, BT-02, CL-14 | — |
| CR-SS-03 | BT-02, LD-01 | — |
| CR-SS-04 | — | SH-05 |
| SH-01 | CR-NV-01, CR-NV-02, IN-02, CL-01, CL-07 | — |
| SH-02 | CR-NV-01, CL-02, SL-01, CR-SS-01 | — |
| SH-03 | CR-NV-01, CL-03, CL-09, CR-TX-01 | — |
| SH-04 | CR-NV-01, SL-10, CL-05, CR-TX-01, IN-01 | — |
| SH-05 | CR-SS-04, CL-12, BT-01 | — |
| SH-06 | CR-NV-01, CL-11 | — |

## Consistency matrix (reference screens)
| ID | Main | Search | Explore | Salon | Time | Review | Confirmed | Bookings | Manage | Account | SignIn |
|---|---|---|---|---|---|---|---|---|---|---|---|
| BT-01 |  |  |  | ● | ● | ● | ● | ● | ● |  | ● |
| BT-02 |  |  |  | ● | ● | ● | ● | ● | ● |  | ● |
| BT-03 |  |  |  | ● | ● | ● | ● | ● | ● |  | ● |
| BT-04 |  |  |  | ● | ● | ● | ● | ● | ● |  | ● |
| BT-05 |  |  |  | ● | ● | ● | ● | ● | ● |  | ● |
| BT-06 |  |  |  | ● | ● | ● | ● | ● | ● |  | ● |
| BT-07 |  |  |  | ● | ● | ● | ● | ● | ● |  | ● |
| IN-01 |  |  |  |  |  |  |  |  |  | ● | ● |
| IN-02 | ● | ● | ● |  |  |  |  |  |  |  |  |
| IN-05 |  |  |  |  |  |  |  |  |  | ● | ● |
| IN-06 |  |  |  |  |  |  |  |  |  | ● | ● |
| IN-07 |  |  |  |  |  |  |  |  |  | ● | ● |
| IN-08 |  |  |  |  |  |  |  |  |  | ● | ● |
| IN-09 |  |  |  |  | ● |  |  |  |  |  |  |
| IN-10 |  |  |  |  | ● |  |  |  |  |  |  |
| IN-11 |  |  |  |  |  | ● |  |  |  |  |  |
| CL-01 | ● |  | ● |  |  |  |  |  |  |  |  |
| CL-02 |  | ● |  |  |  |  |  |  |  |  |  |
| CL-03 |  |  |  | ● |  | ● |  |  |  |  |  |
| CL-05 |  |  |  |  | ● |  |  |  |  |  |  |
| CL-06 |  |  |  |  | ● |  |  |  |  |  |  |
| CL-07 | ● |  |  |  |  |  |  | ● | ● |  |  |
| CL-08 | ● |  |  |  |  |  |  | ● | ● |  |  |
| CL-11 |  |  |  |  |  |  |  |  |  | ● |  |
| CL-12 |  |  |  |  |  | ● | ● |  | ● |  |  |
| CL-14 |  |  |  |  |  | ● | ● |  | ● |  |  |
| SL-01 |  | ● | ● |  |  |  |  |  |  |  |  |
| SL-02 |  | ● | ● |  |  |  |  |  |  |  |  |
| SL-03 |  | ● | ● |  |  |  |  |  |  |  |  |
| SL-04 |  |  |  |  |  |  | ● | ● | ● |  |  |
| SL-05 |  |  |  |  |  |  | ● | ● | ● |  |  |
| SL-06 |  |  |  |  |  | ● |  |  |  |  |  |
| SL-07 |  |  |  | ● |  |  |  |  |  |  |  |
| SL-08 |  |  |  |  |  |  |  |  |  | ● |  |
| SL-09 |  |  |  |  |  |  |  | ● |  |  |  |
| SL-10 |  |  |  |  | ● |  |  |  |  |  |  |
| OV-02 |  | ● |  | ● |  |  |  |  |  |  |  |
| OV-03 |  |  |  |  |  |  |  |  | ● |  |  |
| OV-04 |  |  |  |  |  |  |  | ● |  |  |  |
| OV-05 |  |  |  | ● |  |  |  |  |  |  |  |
| OV-06 |  |  |  | ● |  |  |  |  |  |  |  |
| CR-TX-01 |  |  |  | ● | ● | ● |  |  |  |  |  |
| CR-TX-02 | ● | ● |  | ● |  | ● | ● | ● | ● |  |  |
| CR-CT-01 | ● | ● | ● | ● |  |  |  |  |  |  |  |
| CR-NV-01 | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● |
| CR-NV-02 | ● | ● | ● |  |  |  |  | ● |  | ● |  |
| CR-NV-03 | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● | ● |
| LD-01 |  | ● |  |  |  |  |  | ● |  |  |  |
| LD-02 |  | ● |  |  |  |  |  | ● |  |  |  |
| LD-03 |  | ● |  |  |  |  |  | ● |  |  |  |
| LD-04 |  | ● |  |  |  |  |  | ● |  |  |  |
| LD-05 |  | ● |  |  |  |  |  | ● |  |  |  |
| LD-06 |  | ● |  |  |  |  |  | ● |  |  |  |
| CR-SS-01 |  | ● |  |  |  |  |  | ● |  |  |  |
| CR-SS-02 |  | ● |  |  |  |  |  | ● |  |  |  |
| CR-SS-03 |  | ● |  |  |  |  |  | ● |  |  |  |

## Findings
- The mockups were built before this registry as standalone HTML. They do not import shared components, so every screen re-draws its own rows and buttons. That is expected for mockups and is the main thing the app integration must avoid.
- No duplicated component types were found in the Design Center: each Ch05 ID maps to one card.
- Unverified consumer references: all app references.
