# SALONA Screen Anatomy Registry

Version 1.0.0, 2026-12-14. Registry REG-05. Subject to final product owner approval.
References: Ch01 §6, Ch04 (Proposed), Ch05, Ch06, Ch07, Ch08, Ch09, Ch10 §8–10, §23 · REG-01 Colour v1.1.0 (approved) · REG-02 Typography v1.0.0 · REG-03 Tokens v1.0.0 · REG-04 Components v1.0.0 (pending approval).
Template IDs use the prefix **TP** with the brief's numbers (brief ST-01–ST-16 kept as aliases; decision SR-D01).
Application implementation and test evidence: **not available** (SR-D11). Nothing in this registry is marked passed.

## Regions
| ID | Region | Responsibility | Typical components | Source |
|---|---|---|---|---|
| RG-01 | Header | Screen identity and navigation actions | CR-NV-01 (HD-01…05), CR-NV-03, BT-07 | Ch06 §3.7–3.8; Ch10 §9.3 |
| RG-02 | Context | Where the customer is in a task or which entity the screen is about: location, branch, active query, booking draft, step | CL-14, SL-04, LD-06 | Ch06 §7.2–7.7; Ch09 §8.3 |
| RG-03 | Discovery | Search entry, categories, filters and sorting | IN-02, CL-04, SL-01, SL-02, SL-03 | Ch06 §3.3; Ch09 §5–6 |
| RG-04 | Content | Primary customer information for the screen | CL-01, CL-02, CL-07, CL-08, CL-09, CL-10 | Ch10 §9.3 Primary content |
| RG-05 | Selection | Customer decisions between eligible options | CL-03, CL-05, CL-15, SL-06, SL-07, SL-10, IN-10 | Ch09 §8.4–8.7; Ch06 §5.11 |
| RG-06 | Configuration | Variants, add-ons and other required or optional service settings | CL-15, SL-07, SL-06, OV-01, OV-02 | Ch06 §5.11–5.12; Ch09 §8.3, §8.5 |
| RG-07 | Commercial | Prices, qualifiers, totals and payment arrangement | CR-TX-02, CL-12 | Ch09 §9.1–9.5 |
| RG-08 | Supporting | Additional relevant information: policies, hours, descriptions, help | CL-14, OV-01, CR-FD-02 | Ch10 §9.3 Supporting content; Ch06 §5.8 |
| RG-09 | Feedback | Loading, empty, error, unknown and outcome feedback | LD-01…06, CR-SS-01…04, OV-05, OV-06 | Ch07 FB-01–05, LD, ES, EP |
| RG-10 | Action | Primary commitment or next action | BT-01, BT-02, CR-TX-01 | Ch10 §9.3 Action region; Ch05 §4 |
| RG-11 | Navigation | Primary destination navigation | CR-NV-02 (PN-01…04) | Ch06 §3.2, §3.5, §3.9 |
| RG-12 | Overlay | Temporary interfaces that preserve the underlying context | OV-02, OV-03, OV-04, OV-05, OV-06, OV-07 | Ch06 §3.9, §4.1; Ch05 §10 |

Ch10 §9.3 names five regions (Header, Primary content, Supporting content, Flexible content, Action). The 12 regions refine those: Context, Discovery, Content, Selection, Configuration and Commercial split Ch10's primary and flexible content; Feedback, Navigation and Overlay are added from Ch06 and Ch07.

## Region use per template
R required · O optional · C conditional · X prohibited · – not used

| Template | Header | Context | Discovery | Content | Selection | Configuration | Commercial | Supporting | Feedback | Action | Navigation | Overlay |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TP-01 Root discovery | R | C | R | R | – | – | – | O | C | – | R | C |
| TP-02 Search and exploration | R | C | R | R | – | – | – | O | C | – | R | C |
| TP-03 Collection | R | C | O | R | – | – | – | O | C | – | C | C |
| TP-04 Entity profile | R | C | – | R | C | C | C | R | C | C | C | C |
| TP-05 Authentication | R | C | – | R | – | – | – | O | C | R | X | – |
| TP-06 Standard form | R | O | – | R | – | – | – | O | C | R | C | C |
| TP-07 Focused selection | R | C | O | O | R | C | R | C | C | R | X | C |
| TP-08 Configuration | R | C | – | – | R | R | R | O | C | R | X | C |
| TP-09 Scheduling | R | C | – | – | R | – | C | O | C | R | X | C |
| TP-10 Transaction review | R | C | – | – | – | – | R | R | C | R | X | C |
| TP-11 Transaction outcome | O | C | – | R | – | – | O | O | R | R | X | – |
| TP-12 Booking management | R | C | O | R | – | – | O | O | C | C | R | C |
| TP-13 Account and settings | R | O | – | R | – | – | – | O | C | O | C | C |
| TP-14 Supporting content | R | C | – | R | – | – | – | R | C | – | C | C |
| TP-15 Temporary interface | R | – | – | O | O | O | – | O | C | O | X | R |
| TP-16 System recovery | R | – | – | O | – | – | – | O | R | R | C | X |

## Combination rules
| ID | Rule | Source | Result |
|---|---|---|---|
| CMB-01 | Every destination has a header region (outcome and temporary interfaces use their own) | Ch06 §3.7, §3.9 | Holds for all 16 templates (specification check, not a test of an app) |
| CMB-02 | Sticky commercial or confirmation action never stacks with bottom navigation | Ch06 §3.9; SR-D04 | Holds for all 16 templates (specification check, not a test of an app) |
| CMB-03 | A commercial summary + action or confirmation region needs a commercial region | Ch09 §9.2–9.4 | Holds for all 16 templates (specification check, not a test of an app) |
| CMB-04 | Focused booking tasks, authentication and outcome prohibit bottom navigation | Ch06 §3.9 | Holds for all 16 templates (specification check, not a test of an app) |
| CMB-05 | Configuration appears only together with a selection or commercial region | Ch06 §5.11–5.12 | Holds for all 16 templates (specification check, not a test of an app) |
| CMB-06 | Temporary interfaces are overlays and never carry navigation | Ch06 §4.1 | Holds for all 16 templates (specification check, not a test of an app) |
| CMB-07 | Every template has a feedback region for its applicable states | Ch07; Ch10 §8.9 | Holds for all 16 templates (specification check, not a test of an app) |
| CMB-08 | Templates with retrieval failure also define recovery | Ch07 ER; Ch06 §6.4 | Holds for all 16 templates (specification check, not a test of an app) |

## Prohibited combinations (summary)
- Bottom navigation together with a sticky commercial or confirmation action (CMB-02, CMB-04).
- Bottom navigation inside authentication, focused booking, outcome or temporary interfaces (Ch06 §3.9).
- A commercial action without the commercial information it commits to (CMB-03; Ch06 §5.8).
- Decorative header panels, arches or extra cards around ordinary content (Ch10 §10.9, brief §47, owner preference).
- A second filled primary action in the same view (REG-01 one-fill rule).
