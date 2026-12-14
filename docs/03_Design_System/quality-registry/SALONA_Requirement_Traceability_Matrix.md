# SALONA — Requirement Traceability Matrix

Version 1.0.0 · 2026-12-14 · REG-06 · Subject to final product owner approval

> **Evidence notice.** No customer application, build, repository or test environment was available. Every implementation status is Unknown and every application verification is Not tested. Design Center cards and mockups are design references (EV-02) and never prove working functionality. No score in this registry was produced by self-assessment.

Chain: constitution requirement → functional requirement → registry → token → component → template → screen → journey → acceptance criterion → test → evidence → defect. Functional requirements are blank until the Functional Blueprint exists (QC-12). Token and component links are held in REG-03/REG-04/REG-05 and resolved through the template column.

## Coverage

| Chapter | Records | With template link | Verified |
|---|---|---|---|
| Ch01 Design Foundations | 119 | 0 | 0 |
| Ch02 Visual Identity | 96 | 0 | 0 |
| Ch03 Typography & Content | 160 | 0 | 0 |
| Ch04 Layout & Spacing | 102 | 0 | 0 |
| Ch05 Component Design | 126 | 0 | 0 |
| Ch06 Navigation & UX | 162 | 30 | 0 |
| Ch07 Interaction & System States | 230 | 0 | 0 |
| Ch08 Arabic & Accessibility | 278 | 25 | 0 |
| Ch09 Product Experience | 256 | 0 | 0 |
| Ch10 Design Governance & Quality | 353 | 0 | 0 |

## Cross-chapter ID collisions (QC-06)

| ID | Keys |
|---|---|
| QA-01 | Ch01/QA-01, Ch10/QA-01 |
| QA-02 | Ch01/QA-02, Ch10/QA-02 |
| QA-03 | Ch01/QA-03, Ch10/QA-03 |
| QA-04 | Ch01/QA-04, Ch10/QA-04 |
| QA-05 | Ch01/QA-05, Ch10/QA-05 |
| QA-06 | Ch01/QA-06, Ch10/QA-06 |
| QA-07 | Ch01/QA-07, Ch10/QA-07 |
| QA-08 | Ch01/QA-08, Ch10/QA-08 |
| QA-09 | Ch01/QA-09, Ch10/QA-09 |
| QA-10 | Ch01/QA-10, Ch10/QA-10 |
| QA-11 | Ch01/QA-11, Ch10/QA-11 |
| QA-12 | Ch01/QA-12, Ch10/QA-12 |
| VI-01 | Ch02/VI-01, Ch10/VI-01 |
| VI-02 | Ch02/VI-02, Ch10/VI-02 |
| VI-04 | Ch02/VI-04, Ch10/VI-04 |
| CD-01 | Ch05/CD-01, Ch10/CD-01 |
| CD-02 | Ch05/CD-02, Ch10/CD-02 |
| CD-03 | Ch05/CD-03, Ch10/CD-03 |
| CD-04 | Ch05/CD-04, Ch10/CD-04 |
| CD-05 | Ch05/CD-05, Ch10/CD-05 |
| CD-06 | Ch05/CD-06, Ch10/CD-06 |
| NV-01 | Ch06/NV-01, Ch10/NV-01 |
| NV-02 | Ch06/NV-02, Ch10/NV-02 |
| NV-03 | Ch06/NV-03, Ch10/NV-03 |
| NV-04 | Ch06/NV-04, Ch10/NV-04 |

## Ch01 Design Foundations

| Key | Kind | Requirement | Source | Status | Registry | Templates | Journeys | Test | Verification | Defects |
|---|---|---|---|---|---|---|---|---|---|---|
| Ch01/DF-F01 | Rule | Prioritize functionality over decoration. | Ch01 §4.1 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-F02 | Rule | Preserve all approved functional requirements regardless of visual complexity. | Ch01 §4.1 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-F03 | Rule | Use familiar interaction patterns unless an alternative provides a demonstrated benefit. | Ch01 §4.1 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-F04 | Rule | Maintain customer control throughout all journeys. | Ch01 §4.1 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-F05 | Rule | Prioritize useful information over promotional content. | Ch01 §4.1 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-F06 | Rule | Reuse established design patterns and components across equivalent tasks. | Ch01 §4.1 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-F07 | Rule | Do not introduce features solely to create visual novelty or artificial engagement. | Ch01 §4.1 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-F08 | Rule | Treat accessibility as a foundational requirement, not a later enhancement. | Ch01 §4.1 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-S01 | Rule | Remove visual elements that do not support the current task or an approved objective. | Ch01 §4.2 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-S02 | Rule | Use white as the default background in light mode. | Ch01 §4.2 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-S03 | Rule | Introduce supporting neutral surfaces only when they improve functional separation or comprehension. | Ch01 §4.2 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-S04 | Rule | Reserve brand colours for purposeful brand expression, interactions and approved visual treatments. | Ch01 §4.2 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-S05 | Rule | Avoid decorative gradients in functional interface components. | Ch01 §4.2 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-S06 | Rule | Use shadows only when elevation communicates a meaningful relationship. | Ch01 §4.2 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-S07 | Rule | Use borders only when separation, structure or interaction affordance requires them. | Ch01 §4.2 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-S08 | Rule | Prefer natural content organization over unnecessary cards and nested containers. | Ch01 §4.2 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-S09 | Rule | Use controlled, component-specific corner radii. | Ch01 §4.2 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-S10 | Rule | Use icons only when they communicate meaning, improve recognition or support navigation. | Ch01 §4.2 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-S11 | Rule | Reserve badges for meaningful distinctions and system statuses. | Ch01 §4.2 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-S12 | Rule | Use imagery and illustrations only when they improve communication or serve an approved brand purpose. | Ch01 §4.2 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-S13 | Rule | Use animations primarily for feedback, transitions and spatial understanding. | Ch01 §4.2 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-S14 | Rule | Avoid unnecessary variation in typography, colour, component size and visual styling. | Ch01 §4.2 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-S15 | Rule | Use whitespace to establish relationships and separation rather than artificially filling screens. | Ch01 §4.2 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-I01 | Rule | Keep primary and frequently used actions discoverable. | Ch01 §4.3 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-I02 | Rule | Do not require additional interaction to discover essential information. | Ch01 §4.3 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-I03 | Rule | Do not request information already available to the system unless confirmation is necessary. | Ch01 §4.3 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-I04 | Rule | Do not introduce intermediate screens without a functional reason. | Ch01 §4.3 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-I05 | Rule | Avoid unnecessary selections, confirmations and interruptions. | Ch01 §4.3 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-I06 | Rule | Preserve relevant customer selections when navigating backwards. | Ch01 §4.3 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-I07 | Rule | Use sensible defaults without restricting customer control. | Ch01 §4.3 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-I08 | Rule | Reveal secondary information progressively when appropriate. | Ch01 §4.3 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-I09 | Rule | Do not hide material prices, conditions, restrictions or commitments. | Ch01 §4.3 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-I10 | Rule | Use concise, actionable language to communicate decisions and next steps. | Ch01 §4.3 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-I11 | Rule | Never use misleading emphasis or interaction patterns to pressure customers into unwanted decisions. | Ch01 §4.3 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-V01 | Rule | Establish content priority before creating the visual layout. | Ch01 §4.4 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-V02 | Rule | Make the purpose of every screen immediately identifiable. | Ch01 §4.4 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-V03 | Rule | Distinguish essential information from supporting information. | Ch01 §4.4 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-V04 | Rule | Apply equivalent visual treatment to elements of equivalent importance. | Ch01 §4.4 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-V05 | Rule | Avoid competing elements with equal visual dominance within the same decision area. | Ch01 §4.4 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-V06 | Rule | Use typography as the primary mechanism for establishing information hierarchy. | Ch01 §4.4 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-V07 | Rule | Use size, weight, alignment and positioning before introducing additional colours or decoration. | Ch01 §4.4 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-V08 | Rule | Use proximity to establish relationships between information. | Ch01 §4.4 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-V09 | Rule | Maintain greater separation between unrelated content groups. | Ch01 §4.4 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-V10 | Rule | Align comparable information to facilitate scanning and comparison. | Ch01 §4.4 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-V11 | Rule | Position supporting labels close to their corresponding information. | Ch01 §4.4 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-V12 | Rule | Use colour selectively to reinforce importance and system state. | Ch01 §4.4 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-V13 | Rule | Never communicate essential meaning through colour alone. | Ch01 §4.4 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-V14 | Rule | Maintain appropriate contrast and readability at every hierarchy level. | Ch01 §4.4 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-V15 | Rule | Preserve a meaningful visual, Arabic and accessible reading order. | Ch01 §4.4 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-V16 | Rule | Maintain one visually dominant action per decision area. | Ch01 §4.4 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-V17 | Rule | Apply restrained visual treatment to supporting actions. | Ch01 §4.4 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-V18 | Rule | Distinguish destructive actions from constructive actions. | Ch01 §4.4 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-T01 | Rule | Use only approved typography styles and design tokens. | Ch01 §4.5 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-T02 | Rule | Reserve the largest typography styles for genuinely important information. | Ch01 §4.5 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-T03 | Rule | Use regular font weight for standard and supporting content by default. | Ch01 §4.5 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-T04 | Rule | Avoid bold paragraphs, exaggerated headings and unnecessary changes in font weight. | Ch01 §4.5 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-T05 | Rule | Never reduce text below approved readable sizes to fit a container. | Ch01 §4.5 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-T06 | Rule | Avoid introductory paragraphs on routine functional screens. | Ch01 §4.5 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-T07 | Rule | Do not repeat screen titles or identical information without a justified purpose. | Ch01 §4.5 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-T08 | Rule | Use concise, specific action labels and descriptions. | Ch01 §4.5 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-T09 | Rule | Avoid unnecessary labels when the associated information is sufficiently clear. | Ch01 §4.5 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-T10 | Rule | Never truncate critical prices, booking details, service attributes or conditions. | Ch01 §4.5 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-T11 | Rule | Allow Arabic content to wrap and expand naturally. | Ch01 §4.5 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-T12 | Rule | Use progressive disclosure for lengthy secondary content. | Ch01 §4.5 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-D01 | Rule | Assign an appropriate information density level to every screen. | Ch01 §4.6 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-D02 | Rule | Maximize useful information rather than total visible content. | Ch01 §4.6 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-D03 | Rule | Avoid unnecessary scrolling caused by oversized elements or inefficient layouts. | Ch01 §4.6 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-D04 | Rule | Maintain sufficient separation between unrelated information. | Ch01 §4.6 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-D05 | Rule | Remove redundant padding and decoration before reducing text size. | Ch01 §4.6 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-D06 | Rule | Remove unnecessary containers before removing useful information. | Ch01 §4.6 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-D07 | Rule | Maintain consistent density across equivalent components. | Ch01 §4.6 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-D08 | Rule | Use compact layouts for repeated functional information and comparison tasks. | Ch01 §4.6 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-D09 | Rule | Avoid large or full-width buttons for minor repeated actions. | Ch01 §4.6 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-D10 | Rule | Avoid fixed-height containers that create unnecessary whitespace or content clipping. | Ch01 §4.6 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-D11 | Rule | Keep service prices, durations and related attributes within their corresponding information groups. | Ch01 §4.6 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-D12 | Rule | Do not allow decorative imagery to displace essential functionality. | Ch01 §4.6 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-D13 | Rule | Prioritize useful content within the initial visible screen area. | Ch01 §4.6 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-D14 | Rule | Adapt density to device dimensions, content complexity and accessibility settings. | Ch01 §4.6 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-D15 | Rule | Use additional screen space to display useful content or improve layout, not automatically enlarge components. | Ch01 §4.6 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-D16 | Rule | Never increase density at the expense of readability, touch accessibility or customer comprehension. | Ch01 §4.6 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-C01 | Rule | Use approved shared components rather than independently styling individual screens. | Ch01 §4.7 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-C02 | Rule | Component dimensions must follow the approved design token system. | Ch01 §4.7 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-C03 | Rule | Select the smallest appropriate approved component variant for the task. | Ch01 §4.7 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-C04 | Rule | Distinguish visual component dimensions from interactive touch target dimensions. | Ch01 §4.7 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-C05 | Rule | Ensure touch targets satisfy applicable platform requirements and do not overlap. | Ch01 §4.7 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-C06 | Rule | Allow components to expand with longer content and accessibility text settings. | Ch01 §4.7 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-C07 | Rule | Do not introduce unapproved typography, colours, shadows, radii or component variants. | Ch01 §4.7 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-C08 | Rule | Preserve functional completeness and consistent behaviour across screen sizes. | Ch01 §4.7 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/QA-01 | Acceptance criterion | The screen has a clearly defined customer task and functional purpose. | Ch01 §9.1 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/QA-02 | Acceptance criterion | All approved functional requirements remain intact. | Ch01 §9.1 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/QA-03 | Acceptance criterion | Every interface element has a meaningful purpose. | Ch01 §9.1 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/QA-04 | Acceptance criterion | The screen follows the approved visual and component system. | Ch01 §9.1 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/QA-05 | Acceptance criterion | Essential information is immediately discoverable at the appropriate decision point. | Ch01 §9.1 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/QA-06 | Acceptance criterion | The content hierarchy is clear and documented. | Ch01 §9.1 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/QA-07 | Acceptance criterion | The primary action is distinguishable from supporting actions. | Ch01 §9.1 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/QA-08 | Acceptance criterion | Secondary information is progressively disclosed where appropriate. | Ch01 §9.1 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/QA-09 | Acceptance criterion | Related information is visually grouped and consistently aligned. | Ch01 §9.1 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/QA-10 | Acceptance criterion | Unnecessary containers, padding and decoration have been removed. | Ch01 §9.1 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/QA-11 | Acceptance criterion | The screen uses an appropriate information density level. | Ch01 §9.1 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/QA-12 | Acceptance criterion | The initial visible area contains useful information or functional controls. | Ch01 §9.1 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/QA-13 | Acceptance criterion | Repeated components use efficient and consistent layouts. | Ch01 §9.1 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/QA-14 | Acceptance criterion | No unnecessary interaction steps or repeated information requests exist. | Ch01 §9.1 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/QA-15 | Acceptance criterion | Customer selections and control are preserved throughout the journey. | Ch01 §9.1 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/QA-16 | Acceptance criterion | Essential prices, conditions and booking information remain transparent. | Ch01 §9.1 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/QA-17 | Acceptance criterion | Text meets applicable readability and contrast requirements. | Ch01 §9.1 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/QA-18 | Acceptance criterion | Arabic content and bidirectional text render correctly. | Ch01 §9.1 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/QA-19 | Acceptance criterion | Visual and accessible reading orders are meaningful. | Ch01 §9.1 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/QA-20 | Acceptance criterion | Touch targets meet applicable platform requirements and do not overlap. | Ch01 §9.1 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/QA-21 | Acceptance criterion | Colour is not the sole means of communicating essential information. | Ch01 §9.1 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/QA-22 | Acceptance criterion | Critical information is not clipped or truncated. | Ch01 §9.1 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/QA-23 | Acceptance criterion | Layouts adapt appropriately to screen dimensions and enlarged text. | Ch01 §9.1 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/QA-24 | Acceptance criterion | No unapproved design tokens or component variants are present. | Ch01 §9.1 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/QA-25 | Acceptance criterion | Applicable accessibility and functional requirements pass verification. | Ch01 §9.1 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/QA-26 | Acceptance criterion | Any design exception is documented and explicitly approved. | Ch01 §9.1 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/QA-27 | Acceptance criterion | Customers can understand the screen, locate essential information and complete the intended task. | Ch01 §9.1 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-01 | Decision | Functional Minimalism with High Information Efficiency | Ch01 §10.3 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-02 | Decision | Simplicity and visual restraint | Ch01 §10.3 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-03 | Decision | Controlled visual and information hierarchy | Ch01 §10.3 | Approved | All registries (foundations) | — | — | — | Not tested | — |
| Ch01/DF-04 | Decision | Adaptive information density and efficient component composition | Ch01 §10.3 | Approved | All registries (foundations) | — | — | — | Not tested | — |

## Ch02 Visual Identity

| Key | Kind | Requirement | Source | Status | Registry | Templates | Journeys | Test | Verification | Defects |
|---|---|---|---|---|---|---|---|---|---|---|
| Ch02/VS-01 | Governing system | Neutral-First Colour System | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VS-02 | Governing system | Semantic Minimalism | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VS-03 | Governing system | Flat White Canvas System | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VS-04 | Governing system | Controlled Geometry System | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VS-05 | Governing system | Zero-Elevation Default | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VS-06 | Governing system | Authentic Content-First Imagery | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-C01 | Rule | Use centralized colour tokens across all interfaces. | Ch02 | Approved | REG-01 Colour | — | — | — | Not tested | — |
| Ch02/VI-C02 | Rule | Neutral colours must dominate functional interfaces. | Ch02 | Approved | REG-01 Colour | — | — | — | Not tested | — |
| Ch02/VI-C03 | Rule | Preserve the approved Salona brand identity. | Ch02 | Approved | REG-01 Colour | — | — | — | Not tested | — |
| Ch02/VI-C04 | Rule | Use brand colours only for defined functional or brand purposes. | Ch02 | Approved | REG-01 Colour | — | — | — | Not tested | — |
| Ch02/VI-C05 | Rule | Maintain consistent colour meanings across equivalent components and states. | Ch02 | Approved | REG-01 Colour | — | — | — | Not tested | — |
| Ch02/VI-C06 | Rule | Apply semantic colours primarily through restrained functional indicators. | Ch02 | Approved | REG-01 Colour | — | — | — | Not tested | — |
| Ch02/VI-C07 | Rule | Use neutral text and white backgrounds for routine status messages. | Ch02 | Approved | REG-01 Colour | — | — | — | Not tested | — |
| Ch02/VI-C08 | Rule | Match semantic emphasis to the importance and urgency of the message. | Ch02 | Approved | REG-01 Colour | — | — | — | Not tested | — |
| Ch02/VI-C09 | Rule | Never use colour alone to communicate essential meaning. | Ch02 | Approved | REG-01 Colour | — | — | — | Not tested | — |
| Ch02/VI-C10 | Rule | Distinguish active, inactive, selected, focused and error states appropriately. | Ch02 | Approved | REG-01 Colour | — | — | — | Not tested | — |
| Ch02/VI-C11 | Rule | Maintain accessible contrast for all applicable colour combinations. | Ch02 | Approved | REG-01 Colour | — | — | — | Not tested | — |
| Ch02/VI-C12 | Rule | Do not use inactive colours for active controls or essential information. | Ch02 | Approved | REG-01 Colour | — | — | — | Not tested | — |
| Ch02/VI-C13 | Rule | Do not introduce arbitrary colours or unauthorized colour tokens. | Ch02 | Approved | REG-01 Colour | — | — | — | Not tested | — |
| Ch02/VI-S01 | Rule | White is the default light-mode canvas. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-S02 | Rule | Every additional surface must have a defined functional purpose. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-S03 | Rule | Prefer continuous content composition over unnecessary isolated containers. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-S04 | Rule | Use the simplest effective content separation treatment. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-S05 | Rule | Use neutral supporting surfaces only where they improve organization or recognition. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-S06 | Rule | Keep navigation integrated with the main interface. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-S07 | Rule | Reserve floating surfaces for temporary interaction layers. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-S08 | Rule | Use approved overlay treatments for modal interactions. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-S09 | Rule | Maintain neutral surroundings for photographic content. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-S10 | Rule | Do not automatically invert the light-mode palette to create dark mode. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-G01 | Rule | Use approved radius tokens and component mappings. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-G02 | Rule | Maintain consistent geometry across equivalent components. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-G03 | Rule | Use moderate radii for ordinary functional controls. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-G04 | Rule | Reserve circular and capsule geometry for justified component variants. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-G05 | Rule | Borders must communicate grouping, separation, interaction or state. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-G06 | Rule | Ordinary content remains borderless by default. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-G07 | Rule | Prefer subtle separators for repeated information. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-G08 | Rule | Essential interactive boundaries must satisfy applicable contrast requirements. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-G09 | Rule | Focus and selection indicators must remain visible and accessible. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-G10 | Rule | Geometry and border changes must not clip content or cause unintended layout shifts. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-G11 | Rule | Native platform exceptions must be documented where necessary. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-E01 | Rule | Ordinary components use zero elevation by default. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-E02 | Rule | Shadows must communicate a meaningful functional layer. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-E03 | Rule | Use only approved elevation tokens. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-E04 | Rule | Avoid unnecessary combinations of shadows, borders and tinted surfaces. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-E05 | Rule | Do not use decorative glow, heavy shadows or coloured shadows as standard treatments. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-I01 | Rule | Every image must serve a functional or approved brand purpose. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-I02 | Rule | Actual salon and service imagery must be authentic and representative. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-I03 | Rule | Use approved image proportions and geometry. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-I04 | Rule | Maintain consistent treatment across equivalent image components. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-I05 | Rule | Preserve relevant subjects during cropping and prohibit distortion. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-I06 | Rule | Do not apply decorative shadows or unnecessary borders to photographs. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-I07 | Rule | Avoid essential text overlays unless readability can be maintained. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-I08 | Rule | Never misrepresent stock or AI-generated imagery as actual salon content. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-I09 | Rule | Optimize image delivery and reserve appropriate layout dimensions. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-I10 | Rule | Use approved missing-image treatments. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-I11 | Rule | Obtain appropriate permissions for identifiable photographs. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-I12 | Rule | Provide appropriate accessible image alternatives. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-I13 | Rule | Reduce imagery during transactional tasks unless functionally useful. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-I14 | Rule | Use consistent, restrained category imagery and illustrations. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-I15 | Rule | Provide expanded image viewing when required for meaningful inspection. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-QA01 | Acceptance criterion | All colours reference approved design tokens. | Ch02 | Approved | REG-01 Colour | — | — | — | Not tested | — |
| Ch02/VI-QA02 | Acceptance criterion | Neutral colours dominate the functional interface. | Ch02 | Approved | REG-01 Colour | — | — | — | Not tested | — |
| Ch02/VI-QA03 | Acceptance criterion | The approved brand identity is preserved. | Ch02 | Approved | REG-01 Colour | — | — | — | Not tested | — |
| Ch02/VI-QA04 | Acceptance criterion | Colour meanings remain consistent. | Ch02 | Approved | REG-01 Colour | — | — | — | Not tested | — |
| Ch02/VI-QA05 | Acceptance criterion | Routine statuses use restrained semantic treatments. | Ch02 | Approved | REG-01 Colour | — | — | — | Not tested | — |
| Ch02/VI-QA06 | Acceptance criterion | Applicable foreground and background contrast requirements are met. | Ch02 | Approved | REG-01 Colour | — | — | — | Not tested | DEF-0008 |
| Ch02/VI-QA07 | Acceptance criterion | Essential information does not rely on colour alone. | Ch02 | Approved | REG-01 Colour | — | — | — | Not tested | — |
| Ch02/VI-QA08 | Acceptance criterion | The screen uses the approved default canvas. | Ch02 | Approved | REG-01 Colour | — | — | — | Not tested | — |
| Ch02/VI-QA09 | Acceptance criterion | Every supporting surface has a functional purpose. | Ch02 | Approved | REG-01 Colour | — | — | — | Not tested | — |
| Ch02/VI-QA10 | Acceptance criterion | Content uses the simplest effective grouping treatment. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-QA11 | Acceptance criterion | Navigation is visually integrated. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-QA12 | Acceptance criterion | Modal and temporary layers are clearly distinguishable. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-QA13 | Acceptance criterion | All corner radii follow approved component mappings. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-QA14 | Acceptance criterion | Equivalent components maintain consistent geometry. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-QA15 | Acceptance criterion | Borders serve a functional purpose. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-QA16 | Acceptance criterion | Essential interactive boundaries remain recognizable and accessible. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-QA17 | Acceptance criterion | Focus and selection states are clearly identifiable. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-QA18 | Acceptance criterion | Ordinary content uses zero elevation. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-QA19 | Acceptance criterion | Floating components use appropriate approved elevation. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-QA20 | Acceptance criterion | Every image has a defined purpose. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-QA21 | Acceptance criterion | Actual salon and service photographs are authentic. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-QA22 | Acceptance criterion | Image proportions, cropping and geometry follow approved standards. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-QA23 | Acceptance criterion | Images preserve relevant subject information without distortion. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-QA24 | Acceptance criterion | Missing imagery uses approved fallbacks. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-QA25 | Acceptance criterion | Image delivery is appropriately optimized. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-QA26 | Acceptance criterion | Appropriate image permissions are established. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-QA27 | Acceptance criterion | Informative images have suitable accessible alternatives. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-QA28 | Acceptance criterion | Illustrations remain restrained and relevant. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-QA29 | Acceptance criterion | No prohibited visual patterns appear without documented approval. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-QA30 | Acceptance criterion | All visual exceptions are recorded and approved. | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-01 | Decision | Neutral-First Colour System | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-01-S | Decision | Semantic Minimalism | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-02 | Decision | Flat White Canvas System | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-03-G | Decision | Controlled Geometry System | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-03-E | Decision | Zero-Elevation Default | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |
| Ch02/VI-04 | Decision | Authentic Content-First Imagery System | Ch02 | Approved | REG-03 Tokens (geometry, elevation, imagery) | — | — | — | Not tested | — |

## Ch03 Typography & Content

| Key | Kind | Requirement | Source | Status | Registry | Templates | Journeys | Test | Verification | Defects |
|---|---|---|---|---|---|---|---|---|---|---|
| Ch03/TC-01 | Decision | Unified Typeface System | Ch03 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-02 | Decision | Functional Typography Scale | Ch03 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-03 | Decision | Adaptive Content System | Ch03 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-04 | Decision | Minimum Necessary Content System | Ch03 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-P01 | Prohibited pattern | Unapproved typefaces | Ch03 §26.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-P02 | Prohibited pattern | Excessive font-family variation | Ch03 §26.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-P03 | Prohibited pattern | Oversized ordinary page titles | Ch03 §26.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-P04 | Prohibited pattern | Decorative marketing typography on functional screens | Ch03 §26.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-P05 | Prohibited pattern | Random font sizes | Ch03 §26.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-P06 | Prohibited pattern | Artificial Arabic character spacing | Ch03 §26.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-P07 | Prohibited pattern | Synthetic font weights | Ch03 §26.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-P08 | Prohibited pattern | Unnecessary bold paragraphs | Ch03 §26.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-P09 | Prohibited pattern | Excessive uppercase labels | Ch03 §26.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-P10 | Prohibited pattern | Unreadable supporting information | Ch03 §26.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-P11 | Prohibited pattern | Disabled text colours for essential information | Ch03 §26.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-P12 | Prohibited pattern | Truncated commercial amounts | Ch03 §26.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-P13 | Prohibited pattern | Hidden price qualifiers | Ch03 §26.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-P14 | Prohibited pattern | Truncated booking-critical information | Ch03 §26.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-P15 | Prohibited pattern | Shrinking essential text to fit fixed containers | Ch03 §26.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-P16 | Prohibited pattern | Unnecessary welcome messages | Ch03 §26.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-P17 | Prohibited pattern | Generic AI-generated marketing copy | Ch03 §26.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-P18 | Prohibited pattern | Beauty-related guilt language | Ch03 §26.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-P19 | Prohibited pattern | Unsupported promotional claims | Ch03 §26.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-P20 | Prohibited pattern | Excessive emotional language | Ch03 §26.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-P21 | Prohibited pattern | Ambiguous commitment buttons | Ch03 §26.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-P22 | Prohibited pattern | False success messages | Ch03 §26.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-P23 | Prohibited pattern | False booking confirmation | Ch03 §26.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-P24 | Prohibited pattern | Confusing payment and booking status | Ch03 §26.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-P25 | Prohibited pattern | Technical errors presented without useful explanation | Ch03 §26.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-P26 | Prohibited pattern | Unnecessary repeated instructions | Ch03 §26.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-P27 | Prohibited pattern | Inconsistent Arabic terminology | Ch03 §26.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-P28 | Prohibited pattern | Hardcoded competing translations | Ch03 §26.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-P29 | Prohibited pattern | Raw localization keys | Ch03 §26.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-P30 | Prohibited pattern | Fabricated translations of customer content | Ch03 §26.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-P31 | Prohibited pattern | Unsupported price or availability claims | Ch03 §26.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-P32 | Prohibited pattern | Decorative emojis replacing functional icons | Ch03 §26.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R01 | Rule | IBM Plex Sans Arabic remains the approved Arabic typeface. | Ch03 §28.1 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R02 | Rule | IBM Plex Sans remains the approved English typeface. | Ch03 §28.1 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R03 | Rule | Font families must remain consistent across applicable screens. | Ch03 §28.1 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R04 | Rule | Font sizes must use the approved typography scale. | Ch03 §28.1 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R05 | Rule | Font weights must follow the approved hierarchy. | Ch03 §28.1 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R06 | Rule | Weight 700 must remain exceptional. | Ch03 §28.1 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R07 | Rule | Functional information takes precedence over decorative typography. | Ch03 §28.1 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R08 | Rule | Primary and supporting information must remain distinguishable. | Ch03 §28.1 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R09 | Rule | Text colours must use approved semantic roles. | Ch03 §28.1 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R10 | Rule | Essential information must remain readable. | Ch03 §28.1 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R11 | Rule | Arabic remains the primary design language. | Ch03 §28.2 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R12 | Rule | English must provide equivalent approved functionality. | Ch03 §28.2 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R13 | Rule | Arabic shaping must remain natural. | Ch03 §28.2 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R14 | Rule | Artificial Arabic character spacing is prohibited. | Ch03 §28.2 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R15 | Rule | Mixed-language information must preserve meaning and direction. | Ch03 §28.2 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R16 | Rule | Numerical values must preserve their exact sequence. | Ch03 §28.2 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R17 | Rule | Localization resources must remain centralized. | Ch03 §28.2 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R18 | Rule | Approved terminology must remain consistent. | Ch03 §28.2 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R19 | Rule | Dynamic Arabic content must support natural grammatical forms. | Ch03 §28.2 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R20 | Rule | Original business and customer content must not be unnecessarily altered. | Ch03 §28.2 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R21 | Rule | Every text element must communicate a meaningful purpose. | Ch03 §28.3 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R22 | Rule | Interface labels must remain concise and functional. | Ch03 §28.3 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R23 | Rule | Generic marketing headings must not replace functionality. | Ch03 §28.3 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R24 | Rule | Button labels must describe actual actions. | Ch03 §28.3 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R25 | Rule | Text must adapt to realistic content lengths. | Ch03 §28.3 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R26 | Rule | Essential commercial information must not be truncated. | Ch03 §28.3 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R27 | Rule | Price qualifiers must remain associated with their amounts. | Ch03 §28.3 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R28 | Rule | Material booking information must remain complete. | Ch03 §28.3 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R29 | Rule | Essential instructions must not be hidden in low-contrast captions. | Ch03 §28.3 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R30 | Rule | Longer necessary information must not be removed solely for visual simplicity. | Ch03 §28.3 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R31 | Rule | Booking confirmation requires authoritative verification. | Ch03 §28.4 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R32 | Rule | Request submission must remain distinct from confirmation. | Ch03 §28.4 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R33 | Rule | Payment status must remain distinct from booking status. | Ch03 §28.4 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R34 | Rule | Estimated amounts must remain appropriately qualified. | Ch03 §28.4 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R35 | Rule | Material commercial changes require explicit understandable communication. | Ch03 §28.4 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R36 | Rule | Error messages must reflect actual conditions. | Ch03 §28.4 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R37 | Rule | Recovery instructions must be actionable. | Ch03 §28.4 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R38 | Rule | Unknown outcomes must not be represented as verified failure or success. | Ch03 §28.4 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R39 | Rule | Notifications must reflect authoritative information. | Ch03 §28.4 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R40 | Rule | Manipulative or guilt-based language is prohibited. | Ch03 §28.4 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R41 | Rule | Typography must support applicable text enlargement. | Ch03 §28.5 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R42 | Rule | Text must maintain applicable contrast requirements. | Ch03 §28.5 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R43 | Rule | Components must adapt to enlarged and wrapped text. | Ch03 §28.5 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R44 | Rule | Required labels must remain available during input. | Ch03 §28.5 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R45 | Rule | Errors must remain appropriately associated with affected controls. | Ch03 §28.5 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R46 | Rule | Meaning must not depend exclusively on colour. | Ch03 §28.5 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R47 | Rule | Essential numerical information must be accessibly communicated. | Ch03 §28.5 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R48 | Rule | Shared typography tokens must be maintained centrally. | Ch03 §28.5 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R49 | Rule | Individual screens must not independently redefine typography standards. | Ch03 §28.5 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-R50 | Rule | Actual typography rendering must be evaluated before verification. | Ch03 §28.5 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TS-01 | Scenario | Arabic first launch | Ch03 §28.5 | Approved | REG-02 Typography | — | — | TST-Ch03-TS-01 | Not tested | — |
| Ch03/TS-02 | Scenario | English language selection | Ch03 §28.5 | Approved | REG-02 Typography | — | — | TST-Ch03-TS-02 | Not tested | — |
| Ch03/TS-03 | Scenario | Font unavailable | Ch03 §28.5 | Approved | REG-02 Typography | — | — | TST-Ch03-TS-03 | Not tested | — |
| Ch03/TS-04 | Scenario | Long salon name | Ch03 §28.5 | Approved | REG-02 Typography | — | — | TST-Ch03-TS-04 | Not tested | — |
| Ch03/TS-05 | Scenario | Long selected service name | Ch03 §28.5 | Approved | REG-02 Typography | — | — | TST-Ch03-TS-05 | Not tested | — |
| Ch03/TS-06 | Scenario | Mixed Arabic and English brand | Ch03 §28.5 | Approved | REG-02 Typography | — | — | TST-Ch03-TS-06 | Not tested | — |
| Ch03/TS-07 | Scenario | Large booking amount | Ch03 §28.5 | Approved | REG-02 Typography | — | — | TST-Ch03-TS-07 | Not tested | — |
| Ch03/TS-08 | Scenario | Starting-price service | Ch03 §28.5 | Approved | REG-02 Typography | — | — | TST-Ch03-TS-08 | Not tested | — |
| Ch03/TS-09 | Scenario | Estimated price range | Ch03 §28.5 | Approved | REG-02 Typography | — | — | TST-Ch03-TS-09 | Not tested | — |
| Ch03/TS-10 | Scenario | Consultation-based service | Ch03 §28.5 | Approved | REG-02 Typography | — | — | TST-Ch03-TS-10 | Not tested | — |
| Ch03/TS-11 | Scenario | Additional charge | Ch03 §28.5 | Approved | REG-02 Typography | — | — | TST-Ch03-TS-11 | Not tested | — |
| Ch03/TS-12 | Scenario | Long cancellation policy | Ch03 §28.5 | Approved | REG-02 Typography | — | — | TST-Ch03-TS-12 | Not tested | — |
| Ch03/TS-13 | Scenario | Enlarged system text | Ch03 §28.5 | Approved | REG-02 Typography | — | — | TST-Ch03-TS-13 | Not tested | — |
| Ch03/TS-14 | Scenario | Long customer review | Ch03 §28.5 | Approved | REG-02 Typography | — | — | TST-Ch03-TS-14 | Not tested | — |
| Ch03/TS-15 | Scenario | Missing required translation | Ch03 §28.5 | Approved | REG-02 Typography | — | — | TST-Ch03-TS-15 | Not tested | — |
| Ch03/TS-16 | Scenario | Incorrect verification code | Ch03 §28.5 | Approved | REG-02 Typography | — | — | TST-Ch03-TS-16 | Not tested | — |
| Ch03/TS-17 | Scenario | No available appointments | Ch03 §28.5 | Approved | REG-02 Typography | — | — | TST-Ch03-TS-17 | Not tested | — |
| Ch03/TS-18 | Scenario | Appointment retrieval fails | Ch03 §28.5 | Approved | REG-02 Typography | — | — | TST-Ch03-TS-18 | Not tested | — |
| Ch03/TS-19 | Scenario | Instant booking confirmed | Ch03 §28.5 | Approved | REG-02 Typography | — | — | TST-Ch03-TS-19 | Not tested | — |
| Ch03/TS-20 | Scenario | Booking request submitted | Ch03 §28.5 | Approved | REG-02 Typography | — | — | TST-Ch03-TS-20 | Not tested | — |
| Ch03/TS-21 | Scenario | Booking outcome unknown | Ch03 §28.5 | Approved | REG-02 Typography | — | — | TST-Ch03-TS-21 | Not tested | — |
| Ch03/TS-22 | Scenario | Pay-at-salon booking | Ch03 §28.5 | Approved | REG-02 Typography | — | — | TST-Ch03-TS-22 | Not tested | — |
| Ch03/TS-23 | Scenario | Phone number in Arabic | Ch03 §28.5 | Approved | REG-02 Typography | — | — | TST-Ch03-TS-23 | Not tested | — |
| Ch03/TS-24 | Scenario | Booking reference | Ch03 §28.5 | Approved | REG-02 Typography | — | — | TST-Ch03-TS-24 | Not tested | — |
| Ch03/TS-25 | Scenario | Multiple selected services | Ch03 §28.5 | Approved | REG-02 Typography | — | — | TST-Ch03-TS-25 | Not tested | — |
| Ch03/TS-26 | Scenario | Small mobile viewport | Ch03 §28.5 | Approved | REG-02 Typography | — | — | TST-Ch03-TS-26 | Not tested | — |
| Ch03/TS-27 | Scenario | Disabled action | Ch03 §28.5 | Approved | REG-02 Typography | — | — | TST-Ch03-TS-27 | Not tested | — |
| Ch03/TS-28 | Scenario | Read-only commercial information | Ch03 §28.5 | Approved | REG-02 Typography | — | — | TST-Ch03-TS-28 | Not tested | — |
| Ch03/TS-29 | Scenario | Promotional message | Ch03 §28.5 | Approved | REG-02 Typography | — | — | TST-Ch03-TS-29 | Not tested | — |
| Ch03/TS-30 | Scenario | Customer declines optional communication | Ch03 §28.5 | Approved | REG-02 Typography | — | — | TST-Ch03-TS-30 | Not tested | — |
| Ch03/TC-QA01 | Acceptance criterion | Approved Arabic typeface is applied. | Ch03 §30.1 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA02 | Acceptance criterion | Approved English typeface is applied. | Ch03 §30.1 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA03 | Acceptance criterion | Appropriate fallback fonts are configured. | Ch03 §30.1 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA04 | Acceptance criterion | Unsupported synthetic font treatments are absent. | Ch03 §30.1 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA05 | Acceptance criterion | Arabic text shaping is correct. | Ch03 §30.1 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA06 | Acceptance criterion | Approved font sizes are applied. | Ch03 §30.2 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA07 | Acceptance criterion | Approved font weights are applied. | Ch03 §30.2 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA08 | Acceptance criterion | Line heights support natural reading. | Ch03 §30.2 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA09 | Acceptance criterion | Page and section titles are distinguishable. | Ch03 §30.2 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA10 | Acceptance criterion | Supporting text remains readable. | Ch03 §30.2 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA11 | Acceptance criterion | Excessive emphasis is absent. | Ch03 §30.2 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA12 | Acceptance criterion | Component typography follows approved specifications. | Ch03 §30.2 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA13 | Acceptance criterion | Long Arabic names are evaluated. | Ch03 §30.3 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA14 | Acceptance criterion | Mixed-language content renders correctly. | Ch03 §30.3 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA15 | Acceptance criterion | Essential content is not truncated. | Ch03 §30.3 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA16 | Acceptance criterion | Price qualifiers remain visible. | Ch03 §30.3 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA17 | Acceptance criterion | Booking dates and times remain complete. | Ch03 §30.3 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA18 | Acceptance criterion | Components adapt to wrapped text. | Ch03 §30.3 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA19 | Acceptance criterion | Enlarged text preserves functionality. | Ch03 §30.3 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA20 | Acceptance criterion | Arabic wording is natural and concise. | Ch03 §30.4 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA21 | Acceptance criterion | English wording is clear and equivalent. | Ch03 §30.4 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA22 | Acceptance criterion | Approved terminology is consistent. | Ch03 §30.4 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA23 | Acceptance criterion | Generic marketing content is absent from functional screens. | Ch03 §30.4 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA24 | Acceptance criterion | Button labels communicate actual actions. | Ch03 §30.4 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA25 | Acceptance criterion | Optional and mandatory choices are distinguishable. | Ch03 §30.4 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA26 | Acceptance criterion | Error messages are understandable. | Ch03 §30.4 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA27 | Acceptance criterion | Recovery instructions are useful. | Ch03 §30.4 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA28 | Acceptance criterion | Manipulative language is absent. | Ch03 §30.4 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA29 | Acceptance criterion | Fixed prices are accurately presented. | Ch03 §30.5 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA30 | Acceptance criterion | Starting prices remain appropriately qualified. | Ch03 §30.5 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA31 | Acceptance criterion | Estimated prices are not presented as final. | Ch03 §30.5 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA32 | Acceptance criterion | Consultation-based pricing is understandable. | Ch03 §30.5 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA33 | Acceptance criterion | Additional charges are explicitly communicated. | Ch03 §30.5 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA34 | Acceptance criterion | Instant booking and requests remain distinct. | Ch03 §30.5 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA35 | Acceptance criterion | Payment and booking status remain distinct. | Ch03 §30.5 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA36 | Acceptance criterion | Unknown outcomes use appropriate wording. | Ch03 §30.5 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA37 | Acceptance criterion | Applicable text contrast requirements pass. | Ch03 §30.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA38 | Acceptance criterion | Screen-reader labels remain meaningful. | Ch03 §30.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA39 | Acceptance criterion | Numerical values are accessibly communicated. | Ch03 §30.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA40 | Acceptance criterion | Localization resources remain centralized. | Ch03 §30.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA41 | Acceptance criterion | Raw localization keys are absent. | Ch03 §30.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA42 | Acceptance criterion | Required Arabic and English content is complete. | Ch03 §30.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA43 | Acceptance criterion | Applicable text enlargement is verified. | Ch03 §30.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |
| Ch03/TC-QA44 | Acceptance criterion | Actual rendered typography has been inspected. | Ch03 §30.6 | Approved | REG-02 Typography | — | — | — | Not tested | — |

## Ch04 Layout & Spacing

| Key | Kind | Requirement | Source | Status | Registry | Templates | Journeys | Test | Verification | Defects |
|---|---|---|---|---|---|---|---|---|---|---|
| Ch04/LS-S01 | Rule | All routine spacing must use approved tokens. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-S02 | Rule | Use a four-unit base spacing system. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-S03 | Rule | Maintain consistent horizontal screen margins. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-S04 | Rule | Use 16 units as the standard mobile horizontal margin. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-S05 | Rule | Related content must receive smaller separation than unrelated content. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-S06 | Rule | Use 24 units as the standard section separation. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-S07 | Rule | Avoid spacing introduced solely for decorative purposes. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-S08 | Rule | Preserve sufficient space for readable and accessible interactions. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-S09 | Rule | Do not introduce unnecessary component padding. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-S10 | Rule | Use whitespace before adding unnecessary containers. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-G01 | Rule | Use approved responsive grid structures. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-G02 | Rule | Align equivalent components to consistent content boundaries. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-G03 | Rule | Use logical start and end alignment. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-G04 | Rule | Preserve meaningful information relationships through alignment. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-G05 | Rule | Align comparable numerical information consistently. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-G06 | Rule | Use multi-column layouts only when content remains usable. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-G07 | Rule | Allow grid columns to adapt to available width. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-G08 | Rule | Avoid arbitrary absolute positioning for ordinary content. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-G09 | Rule | Document optical adjustments where required. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-C01 | Rule | Every screen must have a defined functional composition. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-C02 | Rule | Use reusable structural screen templates. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-C03 | Rule | Omit interface regions without a functional purpose. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-C04 | Rule | Prioritize useful information in the initial viewport. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-C05 | Rule | Use content-driven heights rather than fixed screen heights. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-C06 | Rule | Select compact component variants where appropriate. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-C07 | Rule | Keep primary actions accessible at relevant decision points. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-C08 | Rule | Do not allow persistent controls to conceal essential content. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-C09 | Rule | Avoid unnecessary simultaneous sticky regions. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-C10 | Rule | Maintain structural consistency across equivalent screens. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-R01 | Rule | Layouts must respond to actual available window dimensions. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-R02 | Rule | Preserve essential information across responsive layouts. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-R03 | Rule | Do not automatically enlarge all components on wider screens. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-R04 | Rule | Use controlled maximum widths for forms and long-form text. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-R05 | Rule | Allow content to reflow when text sizes increase. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-R06 | Rule | Avoid unnecessary horizontal scrolling. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-R07 | Rule | Reduce columns before compromising text readability. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-R08 | Rule | Preserve meaningful visual and accessible reading order. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-R09 | Rule | Test layouts at narrow and expanded widths. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-R10 | Rule | Responsive changes must not remove approved functionality. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-A01 | Rule | Distinguish visual dimensions from interactive dimensions. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-A02 | Rule | Meet applicable touch target requirements and internal platform targets. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-A03 | Rule | Interactive areas must not overlap. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-A04 | Rule | Respect dynamically calculated system safe areas. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-A05 | Rule | Do not hard-code device-specific inset dimensions. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-A06 | Rule | Avoid duplicate safe-area padding. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-A07 | Rule | Focused form fields must remain accessible when the keyboard appears. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-A08 | Rule | Sticky and fixed controls must respect system insets. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-A09 | Rule | Preserve accessible interaction and navigation across device dimensions. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-B01 | Rule | Scrolling must reveal meaningful information. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-B02 | Rule | Avoid unnecessary nested scrolling. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-B03 | Rule | Preserve relevant scroll positions when returning to previous screens. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-B04 | Rule | Horizontal scrolling must have a documented functional purpose. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-B05 | Rule | Reserve space for persistent interface elements. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-B06 | Rule | Preserve RTL content organization and navigation. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-B07 | Rule | Mirror directional elements only where semantically appropriate. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-B08 | Rule | Preserve numerical and mixed-language direction. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-QA01 | Acceptance criterion | All routine spacing follows approved tokens. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-QA02 | Acceptance criterion | Horizontal screen margins are consistent. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-QA03 | Acceptance criterion | Related information is visually grouped. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-QA04 | Acceptance criterion | Section spacing reflects meaningful information relationships. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-QA05 | Acceptance criterion | No unnecessary padding or decorative whitespace exists. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-QA06 | Acceptance criterion | Equivalent components align consistently. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-QA07 | Acceptance criterion | Grid layouts adapt to available screen width. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-QA08 | Acceptance criterion | The initial viewport prioritizes useful content. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-QA09 | Acceptance criterion | Screen composition follows the relevant functional template. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-QA10 | Acceptance criterion | Component dimensions reflect their content and purpose. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-QA11 | Acceptance criterion | Essential information remains complete. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-QA12 | Acceptance criterion | Text remains readable across supported device widths. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-QA13 | Acceptance criterion | Interactive areas meet applicable requirements. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-QA14 | Acceptance criterion | Adjacent touch targets do not overlap. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-QA15 | Acceptance criterion | Responsive layouts preserve functionality. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-QA16 | Acceptance criterion | Enlarged accessibility text can reflow naturally. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-QA17 | Acceptance criterion | No essential text is clipped by fixed-height containers. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-QA18 | Acceptance criterion | System safe areas are correctly respected. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-QA19 | Acceptance criterion | Safe-area padding is not applied twice. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-QA20 | Acceptance criterion | Active input fields remain accessible when the keyboard appears. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-QA21 | Acceptance criterion | Fixed controls do not obscure essential information. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-QA22 | Acceptance criterion | Scroll behaviour supports efficient task completion. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-QA23 | Acceptance criterion | Relevant scroll positions are preserved where appropriate. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-QA24 | Acceptance criterion | Arabic and mixed-direction layouts render correctly. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-QA25 | Acceptance criterion | No unauthorized layout tokens or component dimensions are used. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-QA26 | Acceptance criterion | No prohibited layout patterns appear without approved justification. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-QA27 | Acceptance criterion | The layout remains usable across supported orientations and window sizes. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-QA28 | Acceptance criterion | All applicable accessibility requirements pass verification. | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-01-A | Decision | Four-unit base spacing system | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-01-B | Decision | Centralized spacing tokens | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-01-C | Decision | Standard 16-unit mobile margin | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-01-D | Decision | Standard 24-unit section spacing | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-01-E | Decision | Compact component padding | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-02-A | Decision | Responsive 4, 8 and 12-column grids | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-02-B | Decision | Logical RTL-first alignment | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-02-C | Decision | Proximity-first information grouping | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-03-A | Decision | Reusable screen composition templates | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-03-B | Decision | Content-driven screen heights | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-03-C | Decision | Compact and medium component dimension foundations | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-03-D | Decision | Controlled sticky and fixed regions | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-04-A | Decision | Responsive window-width classifications | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-04-B | Decision | Controlled maximum content widths | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-04-C | Decision | Dynamic safe-area handling | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-04-D | Decision | Adaptive keyboard behaviour | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-04-E | Decision | Accessible responsive reflow | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |
| Ch04/LS-04-F | Decision | Mandatory layout acceptance audit | Ch04 | Proposed | REG-03 Tokens; REG-05 Templates | — | — | — | Not tested | — |

## Ch05 Component Design

| Key | Kind | Requirement | Source | Status | Registry | Templates | Journeys | Test | Verification | Defects |
|---|---|---|---|---|---|---|---|---|---|---|
| Ch05/CD-01 | Decision | Compact Action System | Ch05 §2.1 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-02 | Decision | Minimum-Friction Input System | Ch05 §2.1 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-03 | Decision | Content-First Container System | Ch05 §2.1 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-04 | Decision | Functional Outline Icon System | Ch05 §2.1 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-05 | Decision | Controlled Selection System | Ch05 §2.1 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-06 | Decision | Minimum Interruption System | Ch05 §2.1 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R01 | Rule | Every interface component must use an approved reusable component or documented variant. | Ch05 §13.1 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R02 | Rule | Components must reference the centralized design token system. | Ch05 §13.1 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R03 | Rule | Equivalent functions must use consistent presentation and behaviour. | Ch05 §13.1 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R04 | Rule | Components must remain compact without compromising usability. | Ch05 §13.1 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R05 | Rule | Component dimensions must adapt to content and accessibility requirements. | Ch05 §13.1 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R06 | Rule | Ordinary components must remain flat and neutral. | Ch05 §13.1 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R07 | Rule | Visual emphasis must correspond to functional importance. | Ch05 §13.1 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R08 | Rule | New variants require documented approval. | Ch05 §13.1 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R09 | Rule | Use approved action hierarchy and button variants. | Ch05 §13.2 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R10 | Rule | Reserve large and full-width buttons for justified tasks. | Ch05 §13.2 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R11 | Rule | Repeated items must use compact contextual actions. | Ch05 §13.2 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R12 | Rule | Labels must describe the actual action. | Ch05 §13.2 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R13 | Rule | Disabled actions must have a functional justification. | Ch05 §13.2 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R14 | Rule | Persistent actions must not conceal essential content. | Ch05 §13.2 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R15 | Rule | Consequential actions must communicate their actual effects. | Ch05 §13.2 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R16 | Rule | Loading actions must prevent unintended duplicate submissions. | Ch05 §13.2 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R17 | Rule | Collect only information required by approved functionality. | Ch05 §13.3 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R18 | Rule | Standard inputs must use persistent labels. | Ch05 §13.3 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R19 | Rule | Placeholders must not replace essential instructions. | Ch05 §13.3 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R20 | Rule | Use appropriate input modes, autofill and paste support. | Ch05 §13.3 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R21 | Rule | Distinguish required, optional, read-only and disabled information. | Ch05 §13.3 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R22 | Rule | Validate information at appropriate interaction moments. | Ch05 §13.3 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R23 | Rule | Communicate validation errors through associated text. | Ch05 §13.3 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R24 | Rule | Preserve valid information after recoverable failures. | Ch05 §13.3 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R25 | Rule | Do not request previously collected information unnecessarily. | Ch05 §13.3 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R26 | Rule | OTP components must support efficient and accessible complete-code entry. | Ch05 §13.3 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R27 | Rule | Prefer open content and flat lists before enclosing cards. | Ch05 §13.4 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R28 | Rule | Every card must represent a meaningful entity or functional group. | Ch05 §13.4 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R29 | Rule | Avoid unnecessary nested containers. | Ch05 §13.4 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R30 | Rule | Preserve complete essential prices and booking information. | Ch05 §13.4 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R31 | Rule | Use authentic imagery where it improves customer evaluation. | Ch05 §13.4 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R32 | Rule | Missing optional content must not create unnecessary empty areas. | Ch05 §13.4 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R33 | Rule | Presentation components must reflect actual product data. | Ch05 §13.4 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R34 | Rule | Use Lucide as the primary functional icon library. | Ch05 §13.5 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R35 | Rule | Maintain the approved outline style, dimensions and stroke geometry. | Ch05 §13.5 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R36 | Rule | Use one consistent icon mapping per product concept. | Ch05 §13.5 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R37 | Rule | Icons must serve a recognizable functional purpose. | Ch05 §13.5 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R38 | Rule | Decorative icon containers must not be introduced by default. | Ch05 §13.5 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R39 | Rule | Filled icons must communicate meaningful states. | Ch05 §13.5 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R40 | Rule | Directional icons must adapt appropriately to RTL. | Ch05 §13.5 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R41 | Rule | Use the appropriate control for each selection requirement. | Ch05 §13.6 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R42 | Rule | Distinguish interactive controls from informational badges. | Ch05 §13.6 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R43 | Rule | Selection states must remain recognizable without colour alone. | Ch05 §13.6 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R44 | Rule | Do not automatically select paid optional add-ons or optional consent. | Ch05 §13.6 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R45 | Rule | Promotional labels and numerical badges must reflect verified information. | Ch05 §13.6 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R46 | Rule | Unavailable appointment options must not be selectable. | Ch05 §13.6 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R47 | Rule | Selection must not imply confirmed booking without verification. | Ch05 §13.6 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R48 | Rule | Selection-based calculations must follow approved pricing and booking logic. | Ch05 §13.6 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R49 | Rule | Use the simplest suitable presentation component. | Ch05 §13.7 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R50 | Rule | Overlays must preserve useful customer context. | Ch05 §13.7 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R51 | Rule | Sheet and modal dimensions must adapt to actual content. | Ch05 §13.7 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R52 | Rule | Confirmation dialogs must be reserved for justified decisions. | Ch05 §13.7 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R53 | Rule | Provide predictable and accessible dismissal mechanisms. | Ch05 §13.7 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R54 | Rule | Dismissal must not imply transactional approval. | Ch05 §13.7 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R55 | Rule | Avoid unnecessary stacked overlays. | Ch05 §13.7 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R56 | Rule | Critical information must remain persistently accessible. | Ch05 §13.7 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R57 | Rule | Undo actions must correspond to genuinely reversible operations. | Ch05 §13.7 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R58 | Rule | Distinguish visual component dimensions from interactive dimensions. | Ch05 §13.8 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R59 | Rule | Interactive targets must satisfy applicable accessibility requirements. | Ch05 §13.8 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R60 | Rule | Adjacent interactive areas must not overlap. | Ch05 §13.8 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R61 | Rule | Interactive components must provide accessible names, roles and states. | Ch05 §13.8 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R62 | Rule | Focus indicators must remain visible. | Ch05 §13.8 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R63 | Rule | Support enlarged accessibility text and responsive reflow. | Ch05 §13.8 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R64 | Rule | Maintain correct Arabic and mixed-direction behaviour. | Ch05 §13.8 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R65 | Rule | Respect system safe areas and keyboard insets. | Ch05 §13.8 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R66 | Rule | Respect reduced-motion preferences. | Ch05 §13.8 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R67 | Rule | Component feedback must reflect actual system conditions. | Ch05 §13.8 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R68 | Rule | Never display unverified transaction success. | Ch05 §13.8 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R69 | Rule | Unknown transaction results must receive appropriate verification and recovery. | Ch05 §13.8 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-R70 | Rule | Visual consistency must never override accessibility or functional correctness. | Ch05 §13.8 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA01 | Acceptance criterion | Component belongs to the approved library. | Ch05 §15.1 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA02 | Acceptance criterion | Visual properties reference approved tokens. | Ch05 §15.1 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA03 | Acceptance criterion | Equivalent components remain consistent. | Ch05 §15.1 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA04 | Acceptance criterion | Component dimensions suit their functional purpose. | Ch05 §15.1 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA05 | Acceptance criterion | Geometry, colours and typography follow approved standards. | Ch05 §15.1 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA06 | Acceptance criterion | Decorative elements have not introduced unnecessary complexity. | Ch05 §15.1 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA07 | Acceptance criterion | Primary and secondary action hierarchy is clear. | Ch05 §15.2 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA08 | Acceptance criterion | Button dimensions and widths suit their context. | Ch05 §15.2 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA09 | Acceptance criterion | Labels communicate the actual action. | Ch05 §15.2 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA10 | Acceptance criterion | Disabled and loading states behave correctly. | Ch05 §15.2 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA11 | Acceptance criterion | Consequential actions communicate their effects. | Ch05 §15.2 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA12 | Acceptance criterion | Persistent actions do not conceal essential content. | Ch05 §15.2 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA13 | Acceptance criterion | Only necessary information is requested. | Ch05 §15.3 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA14 | Acceptance criterion | Labels remain visible and accessible. | Ch05 §15.3 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA15 | Acceptance criterion | Input modes, keyboard behaviour and autofill are appropriate. | Ch05 §15.3 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA16 | Acceptance criterion | Required and optional fields are distinguishable. | Ch05 §15.3 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA17 | Acceptance criterion | Validation occurs at appropriate moments. | Ch05 §15.3 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA18 | Acceptance criterion | Errors include accurate and useful explanations. | Ch05 §15.3 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA19 | Acceptance criterion | Entered information survives recoverable failures. | Ch05 §15.3 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA20 | Acceptance criterion | OTP entry and paste behaviour function correctly. | Ch05 §15.3 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA21 | Acceptance criterion | Containers have meaningful purposes. | Ch05 §15.4 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA22 | Acceptance criterion | Ordinary lists remain flat. | Ch05 §15.4 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA23 | Acceptance criterion | No unnecessary nested cards exist. | Ch05 §15.4 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA24 | Acceptance criterion | Essential information is complete and readable. | Ch05 §15.4 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA25 | Acceptance criterion | Photographs and displayed attributes are authentic. | Ch05 §15.4 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA26 | Acceptance criterion | Icon mappings follow the approved library. | Ch05 §15.4 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA27 | Acceptance criterion | Icon sizes and stroke treatments remain consistent. | Ch05 §15.4 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA28 | Acceptance criterion | Selection controls behave according to their intended purpose. | Ch05 §15.5 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA29 | Acceptance criterion | Selected states remain distinguishable. | Ch05 §15.5 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA30 | Acceptance criterion | Paid extras and optional consent are not preselected. | Ch05 §15.5 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA31 | Acceptance criterion | Appointment availability reflects actual system information. | Ch05 §15.5 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA32 | Acceptance criterion | Pricing calculations and qualifiers remain accurate. | Ch05 §15.5 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA33 | Acceptance criterion | Status indicators and badges reflect actual data. | Ch05 §15.5 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA34 | Acceptance criterion | Overlays use appropriate presentation patterns. | Ch05 §15.5 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA35 | Acceptance criterion | Temporary interfaces adapt to their content. | Ch05 §15.5 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA36 | Acceptance criterion | Dismissal preserves appropriate committed information. | Ch05 §15.5 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA37 | Acceptance criterion | No unnecessary overlay stacking exists. | Ch05 §15.5 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA38 | Acceptance criterion | Critical feedback remains available. | Ch05 §15.5 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA39 | Acceptance criterion | Applicable interactive target requirements are met. | Ch05 §15.6 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA40 | Acceptance criterion | Adjacent interaction areas do not overlap. | Ch05 §15.6 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA41 | Acceptance criterion | Interactive elements have accessible names, roles and states. | Ch05 §15.6 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA42 | Acceptance criterion | Focus indicators and modal focus management work correctly. | Ch05 §15.6 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA43 | Acceptance criterion | Applicable contrast requirements are satisfied. | Ch05 §15.6 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA44 | Acceptance criterion | Enlarged text does not cause clipping or loss of functionality. | Ch05 §15.6 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA45 | Acceptance criterion | Arabic and mixed-direction layouts render correctly. | Ch05 §15.6 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA46 | Acceptance criterion | Safe areas and keyboard insets are correctly handled. | Ch05 §15.6 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA47 | Acceptance criterion | Reduced-motion preferences are supported. | Ch05 §15.6 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA48 | Acceptance criterion | Transactional feedback matches verified system states. | Ch05 §15.6 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA49 | Acceptance criterion | Recovery states prevent unintended duplicate transactions. | Ch05 §15.6 | Approved | REG-04 Components | — | — | — | Not tested | — |
| Ch05/CD-QA50 | Acceptance criterion | All exceptions and unresolved implementation requirements are documented. | Ch05 §15.6 | Approved | REG-04 Components | — | — | — | Not tested | — |

## Ch06 Navigation & UX

| Key | Kind | Requirement | Source | Status | Registry | Templates | Journeys | Test | Verification | Defects |
|---|---|---|---|---|---|---|---|---|---|---|
| Ch06/NV-01 | Decision | Direct Navigation with Minimum Friction | Ch06 §2.1 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/NV-02 | Decision | Shallow, Contextual Screen Hierarchy | Ch06 §2.1 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/NV-03 | Decision | Minimum Necessary Interaction System | Ch06 §2.1 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/NV-04 | Decision | Continuity-First Experience System | Ch06 §2.1 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-M01 | Journey metric | Task completion rate | Ch06 §9.2 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-M02 | Journey metric | Time to completion | Ch06 §9.2 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-M03 | Journey metric | Navigation transitions | Ch06 §9.2 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-M04 | Journey metric | Interaction count | Ch06 §9.2 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-M05 | Journey metric | Manual input count | Ch06 §9.2 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-M06 | Journey metric | Backtracking frequency | Ch06 §9.2 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-M07 | Journey metric | Error recovery rate | Ch06 §9.2 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-M08 | Journey metric | Abandonment rate | Ch06 §9.2 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-M09 | Journey metric | Repeated information requests | Ch06 §9.2 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-M10 | Journey metric | Customer effort score | Ch06 §9.2 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-M11 | Journey metric | Context restoration success | Ch06 §9.2 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-M12 | Journey metric | Duplicate transaction incidents | Ch06 §9.2 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R01 | Rule | Maintain one consistent primary navigation architecture. | Ch06 §11.1 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R02 | Rule | Primary destinations must reflect distinct customer objectives. | Ch06 §11.1 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R03 | Rule | Equivalent destinations must use consistent labels and icons. | Ch06 §11.1 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R04 | Rule | Secondary destinations must remain discoverable. | Ch06 §11.1 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R05 | Rule | Navigation components must reuse approved design tokens. | Ch06 §11.1 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R06 | Rule | Focused tasks must have appropriate exit mechanisms. | Ch06 §11.1 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R07 | Rule | New primary destinations require documented product approval. | Ch06 §11.1 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R08 | Rule | Every screen must have a stable identity and classification. | Ch06 §11.2 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R09 | Rule | Maintain shallow navigation where functionally appropriate. | Ch06 §11.2 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R10 | Rule | Eliminate unnecessary intermediate screens. | Ch06 §11.2 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R11 | Rule | Use one canonical implementation per destination. | Ch06 §11.2 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R12 | Rule | Support multiple relevant entry points. | Ch06 §11.2 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R13 | Rule | Back navigation must preserve originating context. | Ch06 §11.2 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R14 | Rule | Back, close and home actions must have distinct meanings. | Ch06 §11.2 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R15 | Rule | Every destination must provide appropriate navigation or recovery. | Ch06 §11.2 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R16 | Rule | Every interaction must serve a meaningful requirement. | Ch06 §11.3 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R17 | Rule | Journeys must adapt to actual customer and service conditions. | Ch06 §11.3 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R18 | Rule | Omit conditional stages when they are not applicable. | Ch06 §11.3 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R19 | Rule | Reuse valid previously collected information. | Ch06 §11.3 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R20 | Rule | Minimize unnecessary manual data entry. | Ch06 §11.3 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R21 | Rule | Present information at the appropriate decision moment. | Ch06 §11.3 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R22 | Rule | Progressive disclosure must not conceal essential conditions. | Ch06 §11.3 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R23 | Rule | Authentication must not create unnecessary discovery barriers. | Ch06 §11.3 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R24 | Rule | Request device permissions in relevant contexts. | Ch06 §11.3 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R25 | Rule | Provide alternatives to optional permissions where possible. | Ch06 §11.3 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R26 | Rule | Defaults must remain transparent and appropriate. | Ch06 §11.3 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R27 | Rule | Paid optional add-ons and optional consent must not be preselected. | Ch06 §11.3 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R28 | Rule | Consolidate related decisions where usability improves. | Ch06 §11.3 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R29 | Rule | Returning customers should receive relevant approved shortcuts. | Ch06 §11.3 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R30 | Rule | Avoid redundant confirmation steps. | Ch06 §11.3 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R31 | Rule | Customer control must take precedence over conversion optimization. | Ch06 §11.3 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R32 | Rule | Valid links should open intended authorized destinations. | Ch06 §11.4 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R33 | Rule | Authentication should preserve intended destinations where permitted. | Ch06 §11.4 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R34 | Rule | Private destinations require authoritative access control. | Ch06 §11.4 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R35 | Rule | Invalid, expired or unavailable destinations require recovery paths. | Ch06 §11.4 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R36 | Rule | Preserve meaningful customer progress during ordinary interruptions. | Ch06 §11.5 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R37 | Rule | Keep navigation, discovery, draft and transactional contexts distinct. | Ch06 §11.5 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R38 | Rule | Preserve relevant search and sorting context. | Ch06 §11.5 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R39 | Rule | Restore meaningful positions where practical. | Ch06 §11.5 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R40 | Rule | Maintain appropriate context across primary tabs. | Ch06 §11.5 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R41 | Rule | Preserve eligible unfinished booking selections. | Ch06 §11.5 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R42 | Rule | Booking drafts must remain distinct from submitted transactions. | Ch06 §11.5 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R43 | Rule | Revalidate time-sensitive information after restoration. | Ch06 §11.5 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R44 | Rule | Preserve unrelated valid choices when affected information changes. | Ch06 §11.5 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R45 | Rule | Communicate changed prices and unavailable options. | Ch06 §11.5 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R46 | Rule | Provide appropriate options to resume or discard eligible drafts. | Ch06 §11.5 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R47 | Rule | Recoverable network failures must not unnecessarily erase valid input. | Ch06 §11.5 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R48 | Rule | Unknown transaction outcomes require appropriate reconciliation. | Ch06 §11.5 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R49 | Rule | Prevent unintended duplicate transactional submissions. | Ch06 §11.5 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R50 | Rule | Never represent stale availability as verified current information. | Ch06 §11.5 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R51 | Rule | Maintain strict isolation between customer accounts. | Ch06 §11.5 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R52 | Rule | Sensitive information must follow approved security policies. | Ch06 §11.5 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R53 | Rule | Persistence and expiration must follow approved retention requirements. | Ch06 §11.5 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R54 | Rule | Restoration must not automatically create commercial commitments. | Ch06 §11.5 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R55 | Rule | Navigation must support correct Arabic and mixed-direction interaction. | Ch06 §11.6 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R56 | Rule | Current navigation and selection states must be accessible. | Ch06 §11.6 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R57 | Rule | Navigation must respect accessible touch targets and safe areas. | Ch06 §11.6 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R58 | Rule | Navigation must support text enlargement and responsive reflow. | Ch06 §11.6 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R59 | Rule | Journey performance must be measured using actual evidence. | Ch06 §11.6 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R60 | Rule | Navigation and journey changes must comply with approved functional modules. | Ch06 §11.6 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R61 | Rule | New mandatory steps require documented justification. | Ch06 §11.6 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-R62 | Rule | Accessibility and transactional correctness must take precedence over efficiency targets. | Ch06 §11.6 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA01 | Acceptance criterion | Primary destinations have distinct purposes. | Ch06 §13.1 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA02 | Acceptance criterion | Navigation follows approved visual specifications. | Ch06 §13.1 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA03 | Acceptance criterion | Equivalent screens use consistent headers. | Ch06 §13.1 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA04 | Acceptance criterion | Active destinations are clearly identifiable. | Ch06 §13.1 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA05 | Acceptance criterion | Secondary destinations are discoverable. | Ch06 §13.1 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA06 | Acceptance criterion | Screens have stable identities and classifications. | Ch06 §13.1 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA07 | Acceptance criterion | Navigation depth suits the task. | Ch06 §13.1 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA08 | Acceptance criterion | Shared destinations reuse canonical implementations. | Ch06 §13.1 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA09 | Acceptance criterion | Back, close and home actions behave correctly. | Ch06 §13.1 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA10 | Acceptance criterion | Focused tasks provide appropriate exits. | Ch06 §13.1 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA11 | Acceptance criterion | Every journey has a clear customer objective. | Ch06 §13.2 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA12 | Acceptance criterion | Unnecessary interactions have been removed. | Ch06 §13.2 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA13 | Acceptance criterion | Conditional stages only appear when applicable. | Ch06 §13.2 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA14 | Acceptance criterion | Valid existing customer information is reused. | Ch06 §13.2 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA15 | Acceptance criterion | Manual entry is minimized. | Ch06 §13.2 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA16 | Acceptance criterion | Essential commercial information remains visible. | Ch06 §13.2 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA17 | Acceptance criterion | Authentication follows approved requirements. | Ch06 §13.2 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA18 | Acceptance criterion | Permissions are requested in appropriate contexts. | Ch06 §13.2 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA19 | Acceptance criterion | Defaults do not create unauthorized commitments. | Ch06 §13.2 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA20 | Acceptance criterion | Paid extras and optional consent are not preselected. | Ch06 §13.2 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA21 | Acceptance criterion | Related decisions are efficiently presented. | Ch06 §13.2 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA22 | Acceptance criterion | Returning customer shortcuts remain accurate and relevant. | Ch06 §13.2 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA23 | Acceptance criterion | Redundant confirmations are eliminated. | Ch06 §13.2 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA24 | Acceptance criterion | Authorized direct links open intended destinations. | Ch06 §13.3 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA25 | Acceptance criterion | Authentication preserves appropriate originating context. | Ch06 §13.3 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA26 | Acceptance criterion | Private destination access is protected. | Ch06 §13.3 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA27 | Acceptance criterion | Invalid destinations provide relevant recovery. | Ch06 §13.3 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA28 | Acceptance criterion | Search context survives ordinary navigation. | Ch06 §13.3 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA29 | Acceptance criterion | Tab switching preserves appropriate information. | Ch06 §13.3 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA30 | Acceptance criterion | Valid booking drafts survive eligible interruptions. | Ch06 §13.3 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA31 | Acceptance criterion | Drafts and confirmed appointments remain distinguishable. | Ch06 §13.3 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA32 | Acceptance criterion | Time-sensitive information is revalidated. | Ch06 §13.3 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA33 | Acceptance criterion | Changed commercial information is communicated. | Ch06 §13.3 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA34 | Acceptance criterion | Unrelated valid choices remain intact. | Ch06 §13.3 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA35 | Acceptance criterion | Recoverable network failures preserve valid input. | Ch06 §13.3 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA36 | Acceptance criterion | Customers can resume or discard eligible drafts. | Ch06 §13.3 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA37 | Acceptance criterion | Unknown booking outcomes receive appropriate reconciliation. | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA38 | Acceptance criterion | Duplicate transactions are prevented. | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA39 | Acceptance criterion | Cached information is not misrepresented as current availability. | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA40 | Acceptance criterion | Private information remains isolated between accounts. | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA41 | Acceptance criterion | Persistence follows security and retention requirements. | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA42 | Acceptance criterion | Navigation supports RTL and mixed-language content. | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA43 | Acceptance criterion | Accessible interaction targets and focus behaviour are supported. | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA44 | Acceptance criterion | Enlarged text does not remove required functionality. | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA45 | Acceptance criterion | Navigation and recovery preserve informed customer control. | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA46 | Acceptance criterion | Functional product requirements are satisfied. | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA47 | Acceptance criterion | Journey performance measurements use actual evidence. | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/UX-QA48 | Acceptance criterion | Exceptions and unresolved implementation requirements are documented. | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | — | — | — | Not tested | — |
| Ch06/NS-01 | Scenario | Open application as guest | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | TP-01 | AJ-01 | TST-Ch06-NS-01 | Not tested | — |
| Ch06/NS-02 | Scenario | Search for service | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | TP-02 | AJ-02 | TST-Ch06-NS-02 | Not tested | — |
| Ch06/NS-03 | Scenario | Open salon from Home | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | TP-01, TP-04 | AJ-05 | TST-Ch06-NS-03 | Not tested | — |
| Ch06/NS-04 | Scenario | Open same salon from Explore | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | TP-02, TP-04 | AJ-05 | TST-Ch06-NS-04 | Not tested | — |
| Ch06/NS-05 | Scenario | Return from salon to search | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | TP-02, TP-15 | — | TST-Ch06-NS-05 | Not tested | — |
| Ch06/NS-06 | Scenario | Compare multiple salons | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | TP-02, TP-15 | AJ-03 | TST-Ch06-NS-06 | Not tested | — |
| Ch06/NS-07 | Scenario | Switch primary tabs | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | TP-01, TP-02, TP-03 | AJ-15 | TST-Ch06-NS-07 | Not tested | — |
| Ch06/NS-08 | Scenario | Open shared salon link | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | TP-04, TP-16 | AJ-05 | TST-Ch06-NS-08 | Not tested | — |
| Ch06/NS-09 | Scenario | Open protected booking link | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | TP-05, TP-12, TP-16 | AJ-10 | TST-Ch06-NS-09 | Not tested | — |
| Ch06/NS-10 | Scenario | Open expired offer | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | TP-04, TP-16 | — | TST-Ch06-NS-10 | Not tested | — |
| Ch06/NS-11 | Scenario | Book fixed-price service | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | TP-07, TP-08 | AJ-07 | TST-Ch06-NS-11 | Not tested | — |
| Ch06/NS-12 | Scenario | Book service requiring variant | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | TP-08 | AJ-07 | TST-Ch06-NS-12 | Not tested | — |
| Ch06/NS-13 | Scenario | Book at single eligible branch | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | TP-07 | AJ-08 | TST-Ch06-NS-13 | Not tested | — |
| Ch06/NS-14 | Scenario | Return to earlier booking stage | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | TP-07, TP-09 | AJ-09 | TST-Ch06-NS-14 | Not tested | — |
| Ch06/NS-15 | Scenario | Modify selected service | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | TP-07, TP-08 | AJ-07 | TST-Ch06-NS-15 | Not tested | — |
| Ch06/NS-16 | Scenario | Authenticate during booking | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | TP-05, TP-10 | AJ-10 | TST-Ch06-NS-16 | Not tested | — |
| Ch06/NS-17 | Scenario | Refuse optional location permission | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | — | AJ-04 | TST-Ch06-NS-17 | Not tested | — |
| Ch06/NS-18 | Scenario | Refuse optional notifications | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | — | — | TST-Ch06-NS-18 | Not tested | — |
| Ch06/NS-19 | Scenario | Receive incoming call | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | — | — | TST-Ch06-NS-19 | Not tested | — |
| Ch06/NS-20 | Scenario | Switch to another application | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | — | — | TST-Ch06-NS-20 | Not tested | — |
| Ch06/NS-21 | Scenario | Close and reopen application | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | — | — | TST-Ch06-NS-21 | Not tested | — |
| Ch06/NS-22 | Scenario | Resume unavailable appointment | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | TP-09 | AJ-09 | TST-Ch06-NS-22 | Not tested | — |
| Ch06/NS-23 | Scenario | Resume changed price | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | TP-10 | AJ-11 | TST-Ch06-NS-23 | Not tested | — |
| Ch06/NS-24 | Scenario | Resume unavailable service | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | — | — | TST-Ch06-NS-24 | Not tested | — |
| Ch06/NS-25 | Scenario | Lose connection before submission | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | TP-10, TP-16 | AJ-12, AJ-13, AJ-18 | TST-Ch06-NS-25 | Not tested | — |
| Ch06/NS-26 | Scenario | Lose connection after submission | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | TP-10, TP-11 | AJ-12, AJ-13, AJ-19 | TST-Ch06-NS-26 | Not tested | — |
| Ch06/NS-27 | Scenario | Return after confirmed booking | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | TP-11, TP-12 | AJ-14 | TST-Ch06-NS-27 | Not tested | — |
| Ch06/NS-28 | Scenario | Resume unfinished booking | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | TP-01 | — | TST-Ch06-NS-28 | Not tested | — |
| Ch06/NS-29 | Scenario | Discard eligible draft | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | TP-01 | — | TST-Ch06-NS-29 | Not tested | — |
| Ch06/NS-30 | Scenario | Rebook previous service | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | TP-12 | AJ-24 | TST-Ch06-NS-30 | Not tested | — |
| Ch06/NS-31 | Scenario | Log out | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | TP-05, TP-13 | — | TST-Ch06-NS-31 | Not tested | — |
| Ch06/NS-32 | Scenario | Switch customer account | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | TP-05, TP-13 | — | TST-Ch06-NS-32 | Not tested | — |
| Ch06/NS-33 | Scenario | Use enlarged Arabic text | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | TP-06, TP-14 | — | TST-Ch06-NS-33 | Not tested | — |
| Ch06/NS-34 | Scenario | Use screen reader | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | TP-03, TP-06, TP-14 | — | TST-Ch06-NS-34 | Not tested | — |
| Ch06/NS-35 | Scenario | Use English interface | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | TP-13 | AJ-21 | TST-Ch06-NS-35 | Not tested | — |
| Ch06/NS-36 | Scenario | Use Arabic interface | Ch06 §13.4 | Approved | REG-05 Templates; REG-04 navigation components | TP-13 | AJ-21 | TST-Ch06-NS-36 | Not tested | — |

## Ch07 Interaction & System States

| Key | Kind | Requirement | Source | Status | Registry | Templates | Journeys | Test | Verification | Defects |
|---|---|---|---|---|---|---|---|---|---|---|
| Ch07/IS-01 | Decision | Quiet Responsiveness System | Ch07 §2.1 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-02 | Decision | Functional Motion System | Ch07 §2.1 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-03 | Decision | Progressive Content Loading System | Ch07 §2.1 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-04 | Decision | Contextual Empty State System | Ch07 §2.1 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-05 | Decision | Recovery-First Error System | Ch07 §2.1 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-06 | Decision | Verified Outcome System | Ch07 §2.1 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R01 | Rule | Every meaningful interaction must provide appropriate acknowledgement. | Ch07 §15.1 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R02 | Rule | Use the lowest sufficient feedback presentation. | Ch07 §15.1 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R03 | Rule | Equivalent interactions must produce consistent responses. | Ch07 §15.1 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R04 | Rule | Ordinary selections should communicate through component state. | Ch07 §15.1 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R05 | Rule | Avoid unnecessary dialogs and temporary notifications. | Ch07 §15.1 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R06 | Rule | Preserve appropriate component geometry during state changes. | Ch07 §15.1 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R07 | Rule | Distinguish immediate acknowledgement from authoritative completion. | Ch07 §15.1 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R08 | Rule | Optimistic updates are limited to eligible reversible operations. | Ch07 §15.1 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R09 | Rule | Failed optimistic updates require authoritative reconciliation. | Ch07 §15.1 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R10 | Rule | Haptic feedback must remain restrained and optional. | Ch07 §15.1 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R11 | Rule | Custom interaction sounds are disabled by default. | Ch07 §15.1 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R12 | Rule | Every animation must have a functional purpose. | Ch07 §15.2 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R13 | Rule | Use centralized duration and easing tokens. | Ch07 §15.2 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R14 | Rule | Use the smallest sufficient movement. | Ch07 §15.2 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R15 | Rule | Motion must not block meaningful customer actions. | Ch07 §15.2 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R16 | Rule | Directional motion must respect language and platform conventions. | Ch07 §15.2 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R17 | Rule | Preserve natural customer-controlled scrolling and gestures. | Ch07 §15.2 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R18 | Rule | Avoid automatic movement of ordinary content. | Ch07 §15.2 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R19 | Rule | Respect reduced-motion preferences. | Ch07 §15.2 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R20 | Rule | Functional feedback must remain available without animation. | Ch07 §15.2 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R21 | Rule | New motion patterns require documented functional justification. | Ch07 §15.2 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R22 | Rule | Loading feedback must represent actual retrieval or processing. | Ch07 §15.3 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R23 | Rule | Display available independent content progressively. | Ch07 §15.3 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R24 | Rule | Skeletons must approximate final component geometry. | Ch07 §15.3 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R25 | Rule | Placeholder components must remain noninteractive. | Ch07 §15.3 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R26 | Rule | Preserve relevant existing information during refresh. | Ch07 §15.3 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R27 | Rule | Obsolete responses must not overwrite current results. | Ch07 §15.3 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R28 | Rule | Previous information must not be misrepresented as current. | Ch07 §15.3 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R29 | Rule | Progress percentages must reflect measurable progress. | Ch07 §15.3 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R30 | Rule | Static skeletons are the default. | Ch07 §15.3 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R31 | Rule | Independent image failures must not unnecessarily block tasks. | Ch07 §15.3 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R32 | Rule | Full-screen loading requires functional justification. | Ch07 §15.3 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R33 | Rule | Loading presentation thresholds must not determine transactional failure. | Ch07 §15.3 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R34 | Rule | Empty states must represent established absence. | Ch07 §15.4 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R35 | Rule | Distinguish loading, empty, error and authorization conditions. | Ch07 §15.4 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R36 | Rule | Use the smallest sufficient empty state presentation. | Ch07 §15.4 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R37 | Rule | Use restrained neutral iconography where useful. | Ch07 §15.4 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R38 | Rule | Provide meaningful next actions where available. | Ch07 §15.4 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R39 | Rule | Omit unnecessary empty optional homepage sections. | Ch07 §15.4 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R40 | Rule | Preserve search and relevant filter context. | Ch07 §15.4 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R41 | Rule | Preserve valid booking selections during availability recovery. | Ch07 §15.4 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R42 | Rule | Missing information must remain distinct from confirmed absence. | Ch07 §15.4 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R43 | Rule | Alternative availability must never be invented. | Ch07 §15.4 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R44 | Rule | Error messages must describe actual established conditions. | Ch07 §15.5 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R45 | Rule | Error severity must match the affected task. | Ch07 §15.5 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R46 | Rule | Provide relevant and safe recovery. | Ch07 §15.5 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R47 | Rule | Preserve valid customer information. | Ch07 §15.5 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R48 | Rule | Independent failures must not block unrelated functionality. | Ch07 §15.5 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R49 | Rule | Revalidate affected booking dependencies. | Ch07 §15.5 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R50 | Rule | Prevent commitments to unverified prices or availability. | Ch07 §15.5 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R51 | Rule | Commercial changes must be transparently communicated. | Ch07 §15.5 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R52 | Rule | Additional charges require explicit customer authorization. | Ch07 §15.5 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R53 | Rule | Retry behaviour must reflect operation safety. | Ch07 §15.5 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R54 | Rule | Unknown operations require transaction-aware reconciliation. | Ch07 §15.5 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R55 | Rule | Prevent unintended duplicate submissions. | Ch07 §15.5 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R56 | Rule | Protect private information during error recovery. | Ch07 §15.5 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R57 | Rule | Critical errors must remain appropriately accessible. | Ch07 §15.5 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R58 | Rule | Transactional success requires authoritative verification. | Ch07 §15.6 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R59 | Rule | Submitted booking requests must remain distinct from confirmed appointments. | Ch07 §15.6 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R60 | Rule | Routine pending states must remain neutral. | Ch07 §15.6 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R61 | Rule | Booking and financial statuses must remain independent. | Ch07 §15.6 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R62 | Rule | Applicable price qualifiers must remain visible after confirmation. | Ch07 §15.6 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R63 | Rule | Booking references must remain complete and accurate. | Ch07 §15.6 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R64 | Rule | Rescheduling must communicate the verified new appointment. | Ch07 §15.6 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R65 | Rule | Cancellation must reflect actual applicable consequences. | Ch07 §15.6 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R66 | Rule | Appointment completion must follow approved lifecycle logic. | Ch07 §15.6 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R67 | Rule | Post-service actions must follow customer eligibility. | Ch07 §15.6 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R68 | Rule | Important transaction outcomes must remain persistently accessible. | Ch07 §15.6 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R69 | Rule | Back navigation must not recreate completed submissions. | Ch07 §15.6 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R70 | Rule | Relevant booking states must synchronize across affected destinations. | Ch07 §15.6 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R71 | Rule | Notifications must communicate accurate transactional information. | Ch07 §15.6 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R72 | Rule | Feedback must not depend solely on colour, sound or vibration. | Ch07 §15.7 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R73 | Rule | System states must support accessible focus and announcements. | Ch07 §15.7 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R74 | Rule | Essential messages must remain readable at enlarged text sizes. | Ch07 §15.7 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R75 | Rule | All system-state components must reuse shared design tokens. | Ch07 §15.7 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R76 | Rule | System terminology must use centralized localization resources. | Ch07 §15.7 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R77 | Rule | Implementation must comply with the approved functional blueprint. | Ch07 §15.7 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R78 | Rule | Unverified technical capabilities must not be presented as implemented functionality. | Ch07 §15.7 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R79 | Rule | Design timing targets require representative implementation testing. | Ch07 §15.7 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-R80 | Rule | Security, accessibility and transactional integrity take precedence over visual effects. | Ch07 §15.7 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA01 | Acceptance criterion | Meaningful actions receive appropriate feedback. | Ch07 §17.1 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA02 | Acceptance criterion | Ordinary selections use direct component feedback. | Ch07 §17.1 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA03 | Acceptance criterion | Feedback prominence matches functional importance. | Ch07 §17.1 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA04 | Acceptance criterion | Pressed states preserve appropriate layout geometry. | Ch07 §17.1 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA05 | Acceptance criterion | Local acknowledgement remains distinct from completed operations. | Ch07 §17.1 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA06 | Acceptance criterion | Optimistic updates reconcile with authoritative results. | Ch07 §17.1 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA07 | Acceptance criterion | Motion uses approved duration and easing tokens. | Ch07 §17.1 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA08 | Acceptance criterion | Directional transitions support RTL and LTR. | Ch07 §17.1 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA09 | Acceptance criterion | Overlay entrance and exit behaviour is predictable. | Ch07 §17.1 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA10 | Acceptance criterion | Scrolling remains customer-controlled. | Ch07 §17.1 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA11 | Acceptance criterion | Unnecessary decorative motion is removed. | Ch07 §17.1 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA12 | Acceptance criterion | Reduced-motion alternatives remain functional. | Ch07 §17.1 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA13 | Acceptance criterion | Loading patterns reflect actual operations. | Ch07 §17.2 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA14 | Acceptance criterion | Independent content appears progressively. | Ch07 §17.2 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA15 | Acceptance criterion | Skeleton geometry matches final content. | Ch07 §17.2 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA16 | Acceptance criterion | Placeholder elements are noninteractive. | Ch07 §17.2 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA17 | Acceptance criterion | Refresh preserves relevant existing content. | Ch07 §17.2 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA18 | Acceptance criterion | Obsolete responses are disregarded. | Ch07 §17.2 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA19 | Acceptance criterion | Appointment availability is authoritatively retrieved. | Ch07 §17.2 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA20 | Acceptance criterion | Processing controls prevent duplicate submission. | Ch07 §17.2 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA21 | Acceptance criterion | Progress values represent measurable progress. | Ch07 §17.2 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA22 | Acceptance criterion | Failed secondary retrieval preserves unrelated functionality. | Ch07 §17.2 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA23 | Acceptance criterion | Loading failures provide appropriate recovery. | Ch07 §17.2 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA24 | Acceptance criterion | Loading does not falsely imply operation success. | Ch07 §17.2 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA25 | Acceptance criterion | Empty states represent established absence. | Ch07 §17.3 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA26 | Acceptance criterion | Loading, empty and failed retrieval remain distinct. | Ch07 §17.3 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA27 | Acceptance criterion | Empty state presentation matches the affected context. | Ch07 §17.3 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA28 | Acceptance criterion | Empty state copy is concise and specific. | Ch07 §17.3 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA29 | Acceptance criterion | Relevant next actions remain available. | Ch07 §17.3 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA30 | Acceptance criterion | Unnecessary empty optional sections are omitted. | Ch07 §17.3 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA31 | Acceptance criterion | Search and filter context is preserved. | Ch07 §17.3 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA32 | Acceptance criterion | Valid booking selections survive availability recovery. | Ch07 §17.3 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA33 | Acceptance criterion | Alternative availability is not invented. | Ch07 §17.3 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA34 | Acceptance criterion | Error severity matches the actual problem. | Ch07 §17.4 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA35 | Acceptance criterion | Error messages identify established conditions. | Ch07 §17.4 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA36 | Acceptance criterion | Field errors are appropriately associated. | Ch07 §17.4 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA37 | Acceptance criterion | Valid customer information remains preserved. | Ch07 §17.4 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA38 | Acceptance criterion | Partial failures do not block unrelated functionality. | Ch07 §17.4 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA39 | Acceptance criterion | Booking conflicts invalidate only affected decisions. | Ch07 §17.4 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA40 | Acceptance criterion | Changed prices receive appropriate review. | Ch07 §17.4 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA41 | Acceptance criterion | Additional charges require explicit authorization. | Ch07 §17.4 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA42 | Acceptance criterion | Retry behaviour is appropriate and safe. | Ch07 §17.4 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA43 | Acceptance criterion | Unknown transactions receive reconciliation. | Ch07 §17.4 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA44 | Acceptance criterion | Duplicate bookings are prevented. | Ch07 §17.4 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA45 | Acceptance criterion | Authorization recovery protects private information. | Ch07 §17.4 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA46 | Acceptance criterion | Successful outcomes reflect actual verification. | Ch07 §17.5 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA47 | Acceptance criterion | Pending requests and confirmed appointments are distinguishable. | Ch07 §17.5 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA48 | Acceptance criterion | Outcome screens contain relevant transaction details. | Ch07 §17.5 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA49 | Acceptance criterion | Booking references remain accurate and complete. | Ch07 §17.5 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA50 | Acceptance criterion | Price qualifiers remain visible. | Ch07 §17.5 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA51 | Acceptance criterion | Booking and payment states remain independent. | Ch07 §17.5 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA52 | Acceptance criterion | Rescheduling displays actual updated appointment. | Ch07 §17.5 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA53 | Acceptance criterion | Cancellation displays applicable verified consequences. | Ch07 §17.5 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA54 | Acceptance criterion | Completed appointments follow lifecycle requirements. | Ch07 §17.5 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA55 | Acceptance criterion | Post-service actions respect eligibility. | Ch07 §17.5 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA56 | Acceptance criterion | Important outcomes remain persistently accessible. | Ch07 §17.5 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA57 | Acceptance criterion | Back navigation cannot duplicate completed submissions. | Ch07 §17.5 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA58 | Acceptance criterion | Status information remains consistent across relevant destinations. | Ch07 §17.5 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA59 | Acceptance criterion | State components use shared tokens. | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA60 | Acceptance criterion | System messages use approved localization resources. | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA61 | Acceptance criterion | Important feedback remains accessible without colour. | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA62 | Acceptance criterion | Assistive technologies receive meaningful state information. | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA63 | Acceptance criterion | Keyboard and interaction focus remain appropriate. | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA64 | Acceptance criterion | Enlarged text remains readable and functional. | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA65 | Acceptance criterion | Motion and loading are tested on representative devices. | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA66 | Acceptance criterion | Functional product requirements are satisfied. | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA67 | Acceptance criterion | Technical limitations and unsupported capabilities are documented. | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/IS-QA68 | Acceptance criterion | Transactional and accessibility requirements are verified before release. | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch07/SS-01 | Scenario | Tap ordinary button | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-01 | Not tested | — |
| Ch07/SS-02 | Scenario | Select service | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-02 | Not tested | — |
| Ch07/SS-03 | Scenario | Remove service | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-03 | Not tested | — |
| Ch07/SS-04 | Scenario | Save favourite | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-04 | Not tested | — |
| Ch07/SS-05 | Scenario | Favourite saving fails | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-05 | Not tested | — |
| Ch07/SS-06 | Scenario | Change preference repeatedly | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-06 | Not tested | — |
| Ch07/SS-07 | Scenario | Open child screen in Arabic | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-07 | Not tested | — |
| Ch07/SS-08 | Scenario | Return to previous screen | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-08 | Not tested | — |
| Ch07/SS-09 | Scenario | Open bottom sheet | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-09 | Not tested | — |
| Ch07/SS-10 | Scenario | Dismiss bottom sheet | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-10 | Not tested | — |
| Ch07/SS-11 | Scenario | Expand service description | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-11 | Not tested | — |
| Ch07/SS-12 | Scenario | Enable reduced motion | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-12 | Not tested | — |
| Ch07/SS-13 | Scenario | Initial homepage loading | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-13 | Not tested | — |
| Ch07/SS-14 | Scenario | One homepage section loads first | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-14 | Not tested | — |
| Ch07/SS-15 | Scenario | Search for service | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-15 | Not tested | — |
| Ch07/SS-16 | Scenario | Rapidly modify search query | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-16 | Not tested | — |
| Ch07/SS-17 | Scenario | Apply filter during retrieval | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-17 | Not tested | — |
| Ch07/SS-18 | Scenario | Search refresh fails | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-18 | Not tested | — |
| Ch07/SS-19 | Scenario | Salon photograph fails | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-19 | Not tested | — |
| Ch07/SS-20 | Scenario | Reviews fail independently | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-20 | Not tested | — |
| Ch07/SS-21 | Scenario | Load service list | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-21 | Not tested | — |
| Ch07/SS-22 | Scenario | Load appointment availability | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-22 | Not tested | — |
| Ch07/SS-23 | Scenario | Switch date during retrieval | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-23 | Not tested | — |
| Ch07/SS-24 | Scenario | Request returns no appointments | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-24 | Not tested | — |
| Ch07/SS-25 | Scenario | Appointment request fails | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-25 | Not tested | — |
| Ch07/SS-26 | Scenario | Upload photograph | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-26 | Not tested | — |
| Ch07/SS-27 | Scenario | Upload transfer completes | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-27 | Not tested | — |
| Ch07/SS-28 | Scenario | Additional search page fails | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-28 | Not tested | — |
| Ch07/SS-29 | Scenario | New customer opens favourites | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-29 | Not tested | — |
| Ch07/SS-30 | Scenario | No upcoming bookings | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-30 | Not tested | — |
| Ch07/SS-31 | Scenario | No unread notifications | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-31 | Not tested | — |
| Ch07/SS-32 | Scenario | No matching search results | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-32 | Not tested | — |
| Ch07/SS-33 | Scenario | Filters exclude all results | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-33 | Not tested | — |
| Ch07/SS-34 | Scenario | Empty optional homepage section | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-34 | Not tested | — |
| Ch07/SS-35 | Scenario | Invalid mobile number | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-35 | Not tested | — |
| Ch07/SS-36 | Scenario | Incorrect verification code | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-36 | Not tested | — |
| Ch07/SS-37 | Scenario | Verification code expires | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-37 | Not tested | — |
| Ch07/SS-38 | Scenario | Session expires during booking | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-38 | Not tested | — |
| Ch07/SS-39 | Scenario | Connection fails before booking | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-39 | Not tested | — |
| Ch07/SS-40 | Scenario | Selected time becomes unavailable | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-40 | Not tested | — |
| Ch07/SS-41 | Scenario | Specialist becomes unavailable | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-41 | Not tested | — |
| Ch07/SS-42 | Scenario | Service price changes | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-42 | Not tested | — |
| Ch07/SS-43 | Scenario | Offer expires | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-43 | Not tested | — |
| Ch07/SS-44 | Scenario | Additional charge proposed | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-44 | Not tested | — |
| Ch07/SS-45 | Scenario | Profile save fails | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-45 | Not tested | — |
| Ch07/SS-46 | Scenario | Review submission fails | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-46 | Not tested | — |
| Ch07/SS-47 | Scenario | Customer submits booking twice | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-47 | Not tested | — |
| Ch07/SS-48 | Scenario | Booking confirmed | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-48 | Not tested | — |
| Ch07/SS-49 | Scenario | Booking request submitted | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-49 | Not tested | — |
| Ch07/SS-50 | Scenario | Salon declines request | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-50 | Not tested | — |
| Ch07/SS-51 | Scenario | Connection fails after submission | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-51 | Not tested | — |
| Ch07/SS-52 | Scenario | Booking result remains unknown | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-52 | Not tested | — |
| Ch07/SS-53 | Scenario | Reconciliation finds confirmed booking | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-53 | Not tested | — |
| Ch07/SS-54 | Scenario | Reconciliation finds submitted request | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-54 | Not tested | — |
| Ch07/SS-55 | Scenario | Booking failure verified | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-55 | Not tested | — |
| Ch07/SS-56 | Scenario | Rescheduling succeeds | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-56 | Not tested | — |
| Ch07/SS-57 | Scenario | Rescheduling fails | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-57 | Not tested | — |
| Ch07/SS-58 | Scenario | Cancellation succeeds | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-58 | Not tested | — |
| Ch07/SS-59 | Scenario | Cancellation outcome unknown | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-59 | Not tested | — |
| Ch07/SS-60 | Scenario | Pay-at-salon booking confirmed | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-60 | Not tested | — |
| Ch07/SS-61 | Scenario | Estimated-price booking confirmed | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-61 | Not tested | — |
| Ch07/SS-62 | Scenario | Appointment completed | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-62 | Not tested | — |
| Ch07/SS-63 | Scenario | Review eligibility unavailable | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-63 | Not tested | — |
| Ch07/SS-64 | Scenario | Rebooking selected | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-64 | Not tested | — |
| Ch07/SS-65 | Scenario | Back after confirmation | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-65 | Not tested | — |
| Ch07/SS-66 | Scenario | Reopen application after booking | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-66 | Not tested | — |
| Ch07/SS-67 | Scenario | Open historical notification | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-67 | Not tested | — |
| Ch07/SS-68 | Scenario | Copy booking reference | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-68 | Not tested | — |
| Ch07/SS-69 | Scenario | Unauthorized booking link | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-69 | Not tested | — |
| Ch07/SS-70 | Scenario | Screen reader encounters error | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-70 | Not tested | — |
| Ch07/SS-71 | Scenario | Screen reader receives success | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-71 | Not tested | — |
| Ch07/SS-72 | Scenario | Enlarge Arabic text | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-72 | Not tested | — |
| Ch07/SS-73 | Scenario | Enable reduced motion during loading | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-73 | Not tested | — |
| Ch07/SS-74 | Scenario | Feature under maintenance | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-74 | Not tested | — |
| Ch07/SS-75 | Scenario | Optional application update | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-75 | Not tested | — |
| Ch07/SS-76 | Scenario | Mandatory application update | Ch07 §17.6 | Approved | REG-04 states; REG-05 state matrix | — | — | TST-Ch07-SS-76 | Not tested | — |

## Ch08 Arabic & Accessibility

| Key | Kind | Requirement | Source | Status | Registry | Templates | Journeys | Test | Verification | Defects |
|---|---|---|---|---|---|---|---|---|---|---|
| Ch08/AA-01 | Decision | Native Arabic Experience System | Ch08 §2.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-02 | Decision | Direction-Aware Interface System | Ch08 §2.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-03 | Decision | Saudi-Native Localization System | Ch08 §2.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-04 | Decision | Accessible Visual Minimalism System | Ch08 §2.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-05 | Decision | Accessible Interaction System | Ch08 §2.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-06 | Decision | Inclusive Design and Verification System | Ch08 §2.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AE-01 | Evaluation method | Design review | Ch08 §14.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AE-02 | Evaluation method | Automated evaluation | Ch08 §14.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AE-03 | Evaluation method | Manual evaluation | Ch08 §14.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AE-04 | Evaluation method | Assistive technology testing | Ch08 §14.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AE-05 | Evaluation method | Inclusive customer evaluation | Ch08 §14.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AJ-01 | Journey | Launch and discover salons | Ch08 §15.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | TP-01 | AJ-01 | — | Not tested | — |
| Ch08/AJ-02 | Journey | Search for services | Ch08 §15.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | TP-02 | AJ-02 | — | Not tested | — |
| Ch08/AJ-03 | Journey | Apply and remove filters | Ch08 §15.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | TP-02, TP-15 | AJ-03 | — | Not tested | — |
| Ch08/AJ-04 | Journey | Select city and neighbourhood | Ch08 §15.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | TP-01, TP-15 | AJ-04 | — | Not tested | — |
| Ch08/AJ-05 | Journey | Open salon profile | Ch08 §15.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | TP-04 | AJ-05 | — | Not tested | — |
| Ch08/AJ-06 | Journey | Review service prices and duration | Ch08 §15.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | TP-04, TP-07 | AJ-06 | — | Not tested | — |
| Ch08/AJ-07 | Journey | Select services and variants | Ch08 §15.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | TP-07, TP-08 | AJ-07 | — | Not tested | — |
| Ch08/AJ-08 | Journey | Select applicable specialist | Ch08 §15.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | TP-07 | AJ-08 | — | Not tested | — |
| Ch08/AJ-09 | Journey | Select appointment | Ch08 §15.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | TP-09 | AJ-09 | — | Not tested | — |
| Ch08/AJ-10 | Journey | Authenticate or register | Ch08 §15.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | TP-05 | AJ-10 | — | Not tested | — |
| Ch08/AJ-11 | Journey | Review commercial conditions | Ch08 §15.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | TP-10 | AJ-11 | — | Not tested | — |
| Ch08/AJ-12 | Journey | Confirm instant booking | Ch08 §15.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | TP-10, TP-11 | AJ-12 | — | Not tested | — |
| Ch08/AJ-13 | Journey | Submit booking request | Ch08 §15.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | TP-10, TP-11 | AJ-13 | — | Not tested | — |
| Ch08/AJ-14 | Journey | Understand actual booking status | Ch08 §15.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | TP-11, TP-12 | AJ-14 | — | Not tested | — |
| Ch08/AJ-15 | Journey | Access booking management | Ch08 §15.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | TP-12 | AJ-15 | — | Not tested | — |
| Ch08/AJ-16 | Journey | Reschedule | Ch08 §15.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | TP-12, TP-09, TP-11 | AJ-16 | — | Not tested | — |
| Ch08/AJ-17 | Journey | Cancel | Ch08 §15.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | TP-12, TP-15, TP-11 | AJ-17 | — | Not tested | — |
| Ch08/AJ-18 | Journey | Recover from booking failure | Ch08 §15.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | TP-11, TP-16 | AJ-18 | — | Not tested | — |
| Ch08/AJ-19 | Journey | Reconcile unknown transaction | Ch08 §15.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | TP-11, TP-12 | AJ-19 | — | Not tested | — |
| Ch08/AJ-20 | Journey | Manage favourites | Ch08 §15.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | TP-03 | AJ-20 | — | Not tested | — |
| Ch08/AJ-21 | Journey | Change language | Ch08 §15.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | TP-13 | AJ-21 | — | Not tested | — |
| Ch08/AJ-22 | Journey | Manage personal information | Ch08 §15.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | TP-06, TP-13 | AJ-22 | — | Not tested | — |
| Ch08/AJ-23 | Journey | Submit eligible review | Ch08 §15.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | TP-06, TP-12 | AJ-23 | — | Not tested | — |
| Ch08/AJ-24 | Journey | Rebook eligible service | Ch08 §15.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | TP-12, TP-07, TP-09, TP-10, TP-11 | AJ-24 | — | Not tested | — |
| Ch08/AJ-25 | Journey | Access support | Ch08 §15.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | TP-14 | AJ-25 | — | Not tested | — |
| Ch08/AT-AR01 | Scenario | Arabic launch | Ch08 §16.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-AR01 | Not tested | — |
| Ch08/AT-AR02 | Scenario | Arabic typography | Ch08 §16.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-AR02 | Not tested | — |
| Ch08/AT-AR03 | Scenario | English salon name | Ch08 §16.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-AR03 | Not tested | — |
| Ch08/AT-AR04 | Scenario | Multilingual review | Ch08 §16.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-AR04 | Not tested | — |
| Ch08/AT-AR05 | Scenario | Saudi mobile number | Ch08 §16.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-AR05 | Not tested | — |
| Ch08/AT-AR06 | Scenario | Verification code | Ch08 §16.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-AR06 | Not tested | — |
| Ch08/AT-AR07 | Scenario | Saudi riyal symbol | Ch08 §16.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-AR07 | Not tested | — |
| Ch08/AT-AR08 | Scenario | Estimated price | Ch08 §16.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-AR08 | Not tested | — |
| Ch08/AT-AR09 | Scenario | Calendar navigation | Ch08 §16.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-AR09 | Not tested | — |
| Ch08/AT-AR10 | Scenario | Arabic error | Ch08 §16.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-AR10 | Not tested | — |
| Ch08/AT-AR11 | Scenario | Arabic plurals | Ch08 §16.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-AR11 | Not tested | — |
| Ch08/AT-AR12 | Scenario | Enlarged Arabic text | Ch08 §16.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-AR12 | Not tested | — |
| Ch08/AT-AR13 | Scenario | Language switching | Ch08 §16.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-AR13 | Not tested | — |
| Ch08/AT-AR14 | Scenario | RTL keyboard interaction | Ch08 §16.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-AR14 | Not tested | — |
| Ch08/AT-V01 | Scenario | Primary text contrast | Ch08 §16.2 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-V01 | Not tested | — |
| Ch08/AT-V02 | Scenario | Secondary text on grey | Ch08 §16.2 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-V02 | Not tested | — |
| Ch08/AT-V03 | Scenario | Semantic icon | Ch08 §16.2 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-V03 | Not tested | — |
| Ch08/AT-V04 | Scenario | Functional input border | Ch08 §16.2 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-V04 | Not tested | — |
| Ch08/AT-V05 | Scenario | Grayscale | Ch08 §16.2 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-V05 | Not tested | — |
| Ch08/AT-V06 | Scenario | Colour vision simulation | Ch08 §16.2 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-V06 | Not tested | — |
| Ch08/AT-V07 | Scenario | Web text at 200% | Ch08 §16.2 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-V07 | Not tested | — |
| Ch08/AT-V08 | Scenario | Native accessibility text sizes | Ch08 §16.2 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-V08 | Not tested | — |
| Ch08/AT-V09 | Scenario | Narrow viewport | Ch08 §16.2 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-V09 | Not tested | — |
| Ch08/AT-V10 | Scenario | Text-spacing overrides | Ch08 §16.2 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-V10 | Not tested | — |
| Ch08/AT-V11 | Scenario | Text over imagery | Ch08 §16.2 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-V11 | Not tested | — |
| Ch08/AT-V12 | Scenario | Keyboard focus | Ch08 §16.2 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-V12 | Not tested | — |
| Ch08/AT-V13 | Scenario | Disabled action | Ch08 §16.2 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-V13 | Not tested | — |
| Ch08/AT-V14 | Scenario | System contrast preference | Ch08 §16.2 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-V14 | Not tested | — |
| Ch08/AT-I01 | Scenario | Compact service action | Ch08 §16.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-I01 | Not tested | — |
| Ch08/AT-I02 | Scenario | Adjacent controls | Ch08 §16.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-I02 | Not tested | — |
| Ch08/AT-I03 | Scenario | Icon-only controls | Ch08 §16.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-I03 | Not tested | — |
| Ch08/AT-I04 | Scenario | Service selection | Ch08 §16.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-I04 | Not tested | — |
| Ch08/AT-I05 | Scenario | Specialist selection | Ch08 §16.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-I05 | Not tested | — |
| Ch08/AT-I06 | Scenario | Date and time selection | Ch08 §16.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-I06 | Not tested | — |
| Ch08/AT-I07 | Scenario | Keyboard-only navigation | Ch08 §16.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-I07 | Not tested | — |
| Ch08/AT-I08 | Scenario | Open modal | Ch08 §16.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-I08 | Not tested | — |
| Ch08/AT-I09 | Scenario | Close modal | Ch08 §16.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-I09 | Not tested | — |
| Ch08/AT-I10 | Scenario | Gesture alternative | Ch08 §16.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-I10 | Not tested | — |
| Ch08/AT-I11 | Scenario | Invalid input | Ch08 §16.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-I11 | Not tested | — |
| Ch08/AT-I12 | Scenario | OTP interaction | Ch08 §16.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-I12 | Not tested | — |
| Ch08/AT-I13 | Scenario | Software keyboard | Ch08 §16.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-I13 | Not tested | — |
| Ch08/AT-I14 | Scenario | Sticky footer | Ch08 §16.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-I14 | Not tested | — |
| Ch08/AT-I15 | Scenario | Gallery | Ch08 §16.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-I15 | Not tested | — |
| Ch08/AT-I16 | Scenario | Reduced motion | Ch08 §16.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-I16 | Not tested | — |
| Ch08/AT-T01 | Scenario | Accessible booking confirmation | Ch08 §16.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-T01 | Not tested | — |
| Ch08/AT-T02 | Scenario | Pending booking request | Ch08 §16.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-T02 | Not tested | — |
| Ch08/AT-T03 | Scenario | Estimated amount | Ch08 §16.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-T03 | Not tested | — |
| Ch08/AT-T04 | Scenario | Additional charge | Ch08 §16.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-T04 | Not tested | — |
| Ch08/AT-T05 | Scenario | Changed price | Ch08 §16.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-T05 | Not tested | — |
| Ch08/AT-T06 | Scenario | Unavailable appointment | Ch08 §16.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-T06 | Not tested | — |
| Ch08/AT-T07 | Scenario | Processing | Ch08 §16.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-T07 | Not tested | — |
| Ch08/AT-T08 | Scenario | Unknown result | Ch08 §16.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-T08 | Not tested | — |
| Ch08/AT-T09 | Scenario | Confirmed booking | Ch08 §16.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-T09 | Not tested | — |
| Ch08/AT-T10 | Scenario | Cancellation | Ch08 §16.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-T10 | Not tested | — |
| Ch08/AT-T11 | Scenario | Rescheduling | Ch08 §16.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-T11 | Not tested | — |
| Ch08/AT-T12 | Scenario | Copy reference | Ch08 §16.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-T12 | Not tested | — |
| Ch08/AT-T13 | Scenario | Pay at salon | Ch08 §16.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-T13 | Not tested | — |
| Ch08/AT-T14 | Scenario | Back after confirmation | Ch08 §16.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-T14 | Not tested | — |
| Ch08/AT-S01 | Scenario | Slow connection | Ch08 §16.5 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-S01 | Not tested | — |
| Ch08/AT-S02 | Scenario | Interrupted connection | Ch08 §16.5 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-S02 | Not tested | — |
| Ch08/AT-S03 | Scenario | Lower-performance device | Ch08 §16.5 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-S03 | Not tested | — |
| Ch08/AT-S04 | Scenario | Bright viewing environment | Ch08 §16.5 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-S04 | Not tested | — |
| Ch08/AT-S05 | Scenario | One-handed usage | Ch08 §16.5 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-S05 | Not tested | — |
| Ch08/AT-S06 | Scenario | Keyboard open | Ch08 §16.5 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-S06 | Not tested | — |
| Ch08/AT-S07 | Scenario | Application interrupted | Ch08 §16.5 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-S07 | Not tested | — |
| Ch08/AT-S08 | Scenario | Incoming call | Ch08 §16.5 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-S08 | Not tested | — |
| Ch08/AT-S09 | Scenario | Device rotation | Ch08 §16.5 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-S09 | Not tested | — |
| Ch08/AT-S10 | Scenario | Language changes during booking | Ch08 §16.5 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | TST-Ch08-AT-S10 | Not tested | — |
| Ch08/RB-01 | Release-blocking condition | Essential journey cannot be completed using supported assistive interaction. | Ch08 §17.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/RB-02 | Release-blocking condition | Essential pricing cannot be understood. | Ch08 §17.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/RB-03 | Release-blocking condition | Additional charges cannot be explicitly authorized. | Ch08 §17.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/RB-04 | Release-blocking condition | Pending and confirmed bookings cannot be distinguished. | Ch08 §17.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/RB-05 | Release-blocking condition | Authentication creates an inaccessible essential barrier. | Ch08 §17.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/RB-06 | Release-blocking condition | Customer becomes trapped in a component. | Ch08 §17.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/RB-07 | Release-blocking condition | Essential cancellation or rescheduling is inaccessible. | Ch08 §17.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/RB-08 | Release-blocking condition | Overlays or focus obstruction prevent essential interaction. | Ch08 §17.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/RB-09 | Release-blocking condition | Enlarged text conceals essential information or actions. | Ch08 §17.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/RB-10 | Release-blocking condition | Interaction ambiguity creates unsafe accidental activation. | Ch08 §17.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/RB-11 | Release-blocking condition | Unknown transaction outcome is inaccessible or misleading. | Ch08 §17.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/RB-12 | Release-blocking condition | Essential error recovery is inaccessible. | Ch08 §17.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/RB-13 | Release-blocking condition | Private customer information is exposed. | Ch08 §17.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/RB-14 | Release-blocking condition | Essential Arabic functionality fails due to direction or language defects. | Ch08 §17.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R01 | Rule | Arabic is Salona's primary design language. | Ch08 §18.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R02 | Rule | Arabic screens must be designed and evaluated first. | Ch08 §18.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R03 | Rule | English must provide equivalent approved functionality. | Ch08 §18.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R04 | Rule | Both languages must use shared components. | Ch08 §18.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R05 | Rule | Approved language-specific typography must be used. | Ch08 §18.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R06 | Rule | Interface strings must use centralized localization resources. | Ch08 §18.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R07 | Rule | Natural equivalent wording takes precedence over literal translation. | Ch08 §18.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R08 | Rule | Actual brand and personal identities must be preserved. | Ch08 §18.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R09 | Rule | Explicit customer language preferences must be respected. | Ch08 §18.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R10 | Rule | Language changes must preserve eligible customer context. | Ch08 §18.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R11 | Rule | Language changes must not alter business functionality. | Ch08 §18.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R12 | Rule | Missing translations must follow controlled fallback behaviour. | Ch08 §18.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R13 | Rule | Interface direction must follow the selected language. | Ch08 §18.2 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R14 | Rule | Direction-dependent layout must use logical positioning. | Ch08 §18.2 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R15 | Rule | Directional navigation icons must mirror appropriately. | Ch08 §18.2 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R16 | Rule | Nondirectional icons must retain their intended appearance. | Ch08 §18.2 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R17 | Rule | Photographs and brand assets must preserve orientation. | Ch08 §18.2 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R18 | Rule | Numbers and identifiers must preserve exact sequences. | Ch08 §18.2 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R19 | Rule | Mixed-language content must use appropriate bidirectional isolation. | Ch08 §18.2 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R20 | Rule | Appointment presentation must preserve chronological meaning. | Ch08 §18.2 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R21 | Rule | Language must not alter search ranking. | Ch08 §18.2 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R22 | Rule | Maps must preserve geographical meaning. | Ch08 §18.2 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R23 | Rule | Arabic shaping must remain correct. | Ch08 §18.2 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R24 | Rule | Visual and assistive reading orders must remain meaningful. | Ch08 §18.2 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R25 | Rule | Use the approved Saudi regional configuration. | Ch08 §18.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R26 | Rule | Use consistent default numerical formatting. | Ch08 §18.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R27 | Rule | Normalize supported Arabic numeral inputs. | Ch08 §18.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R28 | Rule | Preserve actual monetary amounts and currency. | Ch08 §18.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R29 | Rule | Follow official Saudi riyal symbol guidance. | Ch08 §18.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R30 | Rule | Provide accessible currency fallback. | Ch08 §18.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R31 | Rule | Preserve all applicable price qualifiers. | Ch08 §18.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R32 | Rule | Use the Gregorian primary booking calendar. | Ch08 §18.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R33 | Rule | Supporting Hijri information must remain accurate. | Ch08 §18.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R34 | Rule | Appointment dates and times must remain unambiguous. | Ch08 §18.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R35 | Rule | Display the applicable salon-local appointment time. | Ch08 §18.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R36 | Rule | Normalize supported Saudi mobile formats. | Ch08 §18.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R37 | Rule | Manual location selection must remain available. | Ch08 §18.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R38 | Rule | Display verified branch locations and distances. | Ch08 §18.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R39 | Rule | Use metric measurements. | Ch08 §18.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R40 | Rule | Seasonal operating information must reflect actual schedules. | Ch08 §18.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R41 | Rule | Cultural communication must remain natural and professional. | Ch08 §18.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R42 | Rule | Localization must respect customer privacy. | Ch08 §18.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R43 | Rule | WCAG 2.2 AA is the approved web accessibility target. | Ch08 §18.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R44 | Rule | Apply relevant text contrast requirements. | Ch08 §18.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R45 | Rule | Apply relevant non-text contrast requirements. | Ch08 §18.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R46 | Rule | Validate actual foreground and background combinations. | Ch08 §18.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R47 | Rule | Essential information must remain readable. | Ch08 §18.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R48 | Rule | Very light greys must not represent active essential text. | Ch08 §18.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R49 | Rule | Semantic meaning must not depend on colour alone. | Ch08 §18.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R50 | Rule | Functional boundaries must remain identifiable. | Ch08 §18.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R51 | Rule | Focus indicators must remain visible. | Ch08 §18.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R52 | Rule | Text enlargement must preserve essential functionality. | Ch08 §18.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R53 | Rule | Essential pricing and booking information must remain complete. | Ch08 §18.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R54 | Rule | Arabic text must preserve natural shaping. | Ch08 §18.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R55 | Rule | Applicable reflow and text-spacing requirements must be satisfied. | Ch08 §18.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R56 | Rule | Essential text over imagery requires verified contrast. | Ch08 §18.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R57 | Rule | Disabled styling must represent genuinely inactive controls. | Ch08 §18.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R58 | Rule | Visual and interactive dimensions must remain distinct where necessary. | Ch08 §18.5 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R59 | Rule | Touch targets must follow approved platform standards. | Ch08 §18.5 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R60 | Rule | Adjacent interaction areas must not create ambiguity. | Ch08 §18.5 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R61 | Rule | Controls must expose meaningful accessible names. | Ch08 §18.5 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R62 | Rule | Semantic roles must reflect actual functionality. | Ch08 §18.5 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R63 | Rule | Relevant control states must be programmatically available. | Ch08 §18.5 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R64 | Rule | Essential journeys must support applicable keyboard and assistive interaction. | Ch08 §18.5 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R65 | Rule | Focus must be managed appropriately. | Ch08 §18.5 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R66 | Rule | Essential functionality must provide applicable gesture alternatives. | Ch08 §18.5 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R67 | Rule | Forms must have persistent accessible labels. | Ch08 §18.5 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R68 | Rule | Validation errors must be associated with affected inputs. | Ch08 §18.5 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R69 | Rule | Authentication must support applicable accessible mechanisms. | Ch08 §18.5 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R70 | Rule | Meaningful images require appropriate alternatives. | Ch08 §18.5 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R71 | Rule | Calendar controls must communicate actual date and availability. | Ch08 §18.5 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R72 | Rule | System announcements must remain accurate and proportionate. | Ch08 §18.5 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R73 | Rule | Important transaction information must remain accessible. | Ch08 §18.5 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R74 | Rule | Accessibility must be integrated throughout development. | Ch08 §18.6 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R75 | Rule | Essential journeys require end-to-end accessibility testing. | Ch08 §18.6 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R76 | Rule | Automated testing must be supplemented by manual evaluation. | Ch08 §18.6 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R77 | Rule | Arabic and English require independent evaluation. | Ch08 §18.6 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R78 | Rule | Representative supported devices must be tested. | Ch08 §18.6 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R79 | Rule | Applicable assistive technologies must be evaluated. | Ch08 §18.6 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R80 | Rule | Inclusive research must respect consent and privacy. | Ch08 §18.6 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R81 | Rule | Accessibility must take precedence over decorative preferences. | Ch08 §18.6 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R82 | Rule | Defect severity must reflect actual customer impact. | Ch08 §18.6 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R83 | Rule | Release-blocking accessibility defects must be resolved. | Ch08 §18.6 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R84 | Rule | Corrections must be retested. | Ch08 §18.6 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R85 | Rule | Accessibility evaluation requires traceable evidence. | Ch08 §18.6 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R86 | Rule | Shared component defects must be corrected centrally. | Ch08 §18.6 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R87 | Rule | Product updates require appropriate regression testing. | Ch08 §18.6 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R88 | Rule | AI-generated interfaces require equivalent quality verification. | Ch08 §18.6 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R89 | Rule | Accessibility compliance must not be claimed without sufficient evidence. | Ch08 §18.6 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-R90 | Rule | Applicable functional and security requirements remain authoritative. | Ch08 §18.6 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA01 | Acceptance criterion | Arabic is correctly established as the primary design experience. | Ch08 §20.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA02 | Acceptance criterion | English provides equivalent approved functionality. | Ch08 §20.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA03 | Acceptance criterion | Both languages use shared components. | Ch08 §20.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA04 | Acceptance criterion | Approved IBM Plex typography is implemented. | Ch08 §20.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA05 | Acceptance criterion | Arabic letter shaping and diacritics are correct. | Ch08 §20.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA06 | Acceptance criterion | Interface content uses centralized localization resources. | Ch08 §20.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA07 | Acceptance criterion | Approved terminology is consistent. | Ch08 §20.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA08 | Acceptance criterion | Language switching preserves eligible context. | Ch08 §20.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA09 | Acceptance criterion | Actual brand and customer content is preserved. | Ch08 §20.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA10 | Acceptance criterion | Missing translation behaviour is controlled. | Ch08 §20.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA11 | Acceptance criterion | Numerical formatting follows approved Saudi configuration. | Ch08 §20.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA12 | Acceptance criterion | Saudi riyal presentation is verified. | Ch08 §20.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA13 | Acceptance criterion | Pricing qualifiers remain complete. | Ch08 §20.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA14 | Acceptance criterion | Date and time formatting is unambiguous. | Ch08 §20.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA15 | Acceptance criterion | Actual appointment time zone is preserved. | Ch08 §20.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA16 | Acceptance criterion | Saudi mobile normalization is correct. | Ch08 §20.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA17 | Acceptance criterion | Manual location selection works. | Ch08 §20.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA18 | Acceptance criterion | Seasonal operating information is accurate. | Ch08 §20.1 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA19 | Acceptance criterion | RTL and LTR direction is correctly established. | Ch08 §20.2 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA20 | Acceptance criterion | Logical positioning is used appropriately. | Ch08 §20.2 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA21 | Acceptance criterion | Directional icons mirror correctly. | Ch08 §20.2 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA22 | Acceptance criterion | Nondirectional assets remain unchanged. | Ch08 §20.2 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA23 | Acceptance criterion | Phone numbers and identifiers preserve sequence. | Ch08 §20.2 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA24 | Acceptance criterion | Mixed-language text retains correct meaning. | Ch08 §20.2 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA25 | Acceptance criterion | Calendars preserve chronological relationships. | Ch08 §20.2 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA26 | Acceptance criterion | Appointment ordering remains chronological. | Ch08 §20.2 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA27 | Acceptance criterion | Search ranking is preserved. | Ch08 §20.2 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA28 | Acceptance criterion | Physical geography is preserved. | Ch08 §20.2 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA29 | Acceptance criterion | Normal text meets applicable contrast requirements. | Ch08 §20.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA30 | Acceptance criterion | Large text meets applicable contrast requirements. | Ch08 §20.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA31 | Acceptance criterion | Essential non-text elements meet applicable contrast requirements. | Ch08 §20.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA32 | Acceptance criterion | Neutral palette usage follows approved roles. | Ch08 §20.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA33 | Acceptance criterion | Information does not depend on colour alone. | Ch08 §20.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA34 | Acceptance criterion | Active controls remain visually identifiable. | Ch08 §20.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA35 | Acceptance criterion | Input labels and placeholders remain readable. | Ch08 §20.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA36 | Acceptance criterion | Focus indicators remain visible. | Ch08 §20.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA37 | Acceptance criterion | Enlarged text preserves essential content. | Ch08 §20.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA38 | Acceptance criterion | Applicable web reflow requirements are satisfied. | Ch08 §20.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA39 | Acceptance criterion | Applicable text-spacing requirements are satisfied. | Ch08 §20.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA40 | Acceptance criterion | Text over imagery maintains applicable contrast. | Ch08 §20.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA41 | Acceptance criterion | Disabled styling is correctly applied. | Ch08 §20.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA42 | Acceptance criterion | Colour vision accessibility is evaluated. | Ch08 §20.3 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA43 | Acceptance criterion | Touch targets meet approved platform standards. | Ch08 §20.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA44 | Acceptance criterion | Compact controls retain accessible interaction areas. | Ch08 §20.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA45 | Acceptance criterion | Interaction targets do not overlap ambiguously. | Ch08 §20.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA46 | Acceptance criterion | Controls have meaningful accessible names. | Ch08 §20.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA47 | Acceptance criterion | Roles and states reflect actual functionality. | Ch08 §20.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA48 | Acceptance criterion | Assistive navigation follows meaningful order. | Ch08 §20.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA49 | Acceptance criterion | Keyboard interaction supports essential journeys. | Ch08 §20.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA50 | Acceptance criterion | Focus remains appropriately visible and accessible. | Ch08 §20.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA51 | Acceptance criterion | Modals manage and restore focus. | Ch08 §20.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA52 | Acceptance criterion | Forms provide persistent labels. | Ch08 §20.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA53 | Acceptance criterion | Validation errors are programmatically associated. | Ch08 §20.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA54 | Acceptance criterion | Authentication supports applicable accessible input mechanisms. | Ch08 §20.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA55 | Acceptance criterion | Essential gestures have accessible alternatives. | Ch08 §20.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA56 | Acceptance criterion | Image galleries support accessible navigation. | Ch08 §20.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA57 | Acceptance criterion | Calendar controls expose actual date and state. | Ch08 §20.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA58 | Acceptance criterion | Transactional announcements are accurate. | Ch08 §20.4 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA59 | Acceptance criterion | Representative supported devices are tested. | Ch08 §20.5 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA60 | Acceptance criterion | Arabic and English are independently evaluated. | Ch08 §20.5 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA61 | Acceptance criterion | Relevant assistive technology testing is completed. | Ch08 §20.5 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA62 | Acceptance criterion | Automated and manual evidence is recorded. | Ch08 §20.5 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA63 | Acceptance criterion | Inclusive customer evaluation is completed as applicable. | Ch08 §20.5 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA64 | Acceptance criterion | Critical booking journeys are independently operable. | Ch08 §20.5 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA65 | Acceptance criterion | Commercial information is accessible. | Ch08 §20.5 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA66 | Acceptance criterion | Unknown transaction outcomes have accessible recovery. | Ch08 §20.5 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA67 | Acceptance criterion | Cancellation and rescheduling remain accessible. | Ch08 §20.5 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA68 | Acceptance criterion | Release-blocking defects are resolved. | Ch08 §20.5 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA69 | Acceptance criterion | Corrections are retested. | Ch08 §20.5 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |
| Ch08/AA-QA70 | Acceptance criterion | Outstanding limitations are documented. | Ch08 §20.5 | Approved | REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility) | — | — | — | Not tested | — |

## Ch09 Product Experience

| Key | Kind | Requirement | Source | Status | Registry | Templates | Journeys | Test | Verification | Defects |
|---|---|---|---|---|---|---|---|---|---|---|
| Ch09/PE-01 | Decision | Value-First Experience System | Ch09 §2.1 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-02 | Decision | Decision-First Discovery System | Ch09 §2.1 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-03 | Decision | Confidence-First Booking System | Ch09 §2.1 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-04 | Decision | Quiet Personalization System | Ch09 §2.1 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-05 | Decision | Continuity-Driven Retention System | Ch09 §2.1 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-06 | Decision | Trust Through Transparency System | Ch09 §2.1 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R01 | Rule | Demonstrate value through actual functionality. | Ch09 §22.1 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R02 | Rule | Provide immediate meaningful discovery. | Ch09 §22.1 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R03 | Rule | Avoid mandatory introductory carousels. | Ch09 §22.1 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R04 | Rule | Do not require unnecessary registration before discovery. | Ch09 §22.1 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R05 | Rule | Request information only for a defined purpose. | Ch09 §22.1 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R06 | Rule | Request permissions contextually. | Ch09 §22.1 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R07 | Rule | Provide appropriate permission alternatives. | Ch09 §22.1 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R08 | Rule | Preserve eligible context during authentication. | Ch09 §22.1 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R09 | Rule | Avoid unnecessary preference questionnaires. | Ch09 §22.1 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R10 | Rule | Basic functionality must be understandable without tutorials. | Ch09 §22.1 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R11 | Rule | Discovery must prioritize actual customer intent. | Ch09 §22.2 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R12 | Rule | Homepage and Explore must remain distinct. | Ch09 §22.2 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R13 | Rule | Search must be directly accessible. | Ch09 §22.2 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R14 | Rule | Filters must remain relevant and understandable. | Ch09 §22.2 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R15 | Rule | Applied filters must remain editable. | Ch09 §22.2 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R16 | Rule | Search must not silently disregard customer criteria. | Ch09 §22.2 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R17 | Rule | Listings must support natural comparison. | Ch09 §22.2 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R18 | Rule | Relevant service-specific pricing must be displayed where available. | Ch09 §22.2 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R19 | Rule | Discovery information must use authoritative sources. | Ch09 §22.2 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R20 | Rule | Ratings and review counts must be accurate. | Ch09 §22.2 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R21 | Rule | Availability must be verified before claiming availability. | Ch09 §22.2 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R22 | Rule | Photography must accurately represent its purpose. | Ch09 §22.2 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R23 | Rule | Progressive disclosure must not conceal material information. | Ch09 §22.2 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R24 | Rule | Search context must be preserved where eligible. | Ch09 §22.2 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R25 | Rule | Booking must adapt to actual required decisions. | Ch09 §22.3 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R26 | Rule | Unnecessary selection steps must be omitted. | Ch09 §22.3 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R27 | Rule | Automatically resolved material choices must remain visible. | Ch09 §22.3 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R28 | Rule | Selected services and configuration must be understandable. | Ch09 §22.3 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R29 | Rule | Optional paid services must not be preselected. | Ch09 §22.3 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R30 | Rule | Appointment availability must be authoritative. | Ch09 §22.3 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R31 | Rule | Selected appointments must not be falsely represented as reserved. | Ch09 §22.3 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R32 | Rule | Booking review must support appropriate modification. | Ch09 §22.3 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R33 | Rule | Payment arrangements must remain clear. | Ch09 §22.3 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R34 | Rule | Cancellation and rescheduling conditions must remain accessible. | Ch09 §22.3 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R35 | Rule | Instant booking and requests must remain distinct. | Ch09 §22.3 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R36 | Rule | Recoverable failures must preserve unaffected valid selections. | Ch09 §22.3 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R37 | Rule | Booking confirmation requires authoritative verification. | Ch09 §22.3 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R38 | Rule | Important booking outcomes must remain persistently accessible. | Ch09 §22.3 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R39 | Rule | Prices must preserve actual values and qualifiers. | Ch09 §22.4 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R40 | Rule | Mandatory charges must be disclosed before commitment. | Ch09 §22.4 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R41 | Rule | Estimated prices must not be presented as final amounts. | Ch09 §22.4 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R42 | Rule | Applicable price protection must be respected. | Ch09 §22.4 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R43 | Rule | Material commercial changes require customer review. | Ch09 §22.4 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R44 | Rule | Additional charges require explicit authorization. | Ch09 §22.4 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R45 | Rule | Payment status must remain distinct from booking status. | Ch09 §22.4 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R46 | Rule | Artificial commercial urgency is prohibited. | Ch09 §22.4 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R47 | Rule | Conversion must not override informed authorization. | Ch09 §22.4 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R48 | Rule | Customer rejection of optional commercial changes must be respected. | Ch09 §22.4 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R49 | Rule | Personalization must provide identifiable customer value. | Ch09 §22.5 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R50 | Rule | Personalization must use actual relevant signals. | Ch09 §22.5 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R51 | Rule | Current explicit intent takes precedence over historical behaviour. | Ch09 §22.5 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R52 | Rule | Contextual sections require meaningful content. | Ch09 §22.5 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R53 | Rule | Viewing history must reflect actual activity. | Ch09 §22.5 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R54 | Rule | Favourites must remain customer-controlled. | Ch09 §22.5 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R55 | Rule | Recommendations require a defensible relevance basis. | Ch09 §22.5 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R56 | Rule | Personalization must not silently restrict discovery. | Ch09 §22.5 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R57 | Rule | Account-specific information must remain isolated. | Ch09 §22.5 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R58 | Rule | Personalization must respect approved privacy requirements. | Ch09 §22.5 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R59 | Rule | Personalization failure must not prevent essential functionality. | Ch09 §22.5 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R60 | Rule | Advanced AI features require demonstrated customer value. | Ch09 §22.5 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R61 | Rule | Retention must provide genuine customer value. | Ch09 §22.6 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R62 | Rule | Repeat booking must reduce unnecessary effort. | Ch09 §22.6 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R63 | Rule | Historical booking information must be revalidated. | Ch09 §22.6 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R64 | Rule | Historical prices must not be treated as current commitments. | Ch09 §22.6 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R65 | Rule | Repeat booking requires explicit authorization. | Ch09 §22.6 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R66 | Rule | Previous optional paid additions must not be silently committed. | Ch09 §22.6 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R67 | Rule | Completed appointments must be authoritatively established. | Ch09 §22.6 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R68 | Rule | Reviews must remain optional. | Ch09 §22.6 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R69 | Rule | Retention reminders require appropriate communication eligibility. | Ch09 §22.6 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R70 | Rule | Notification fatigue must be actively prevented. | Ch09 §22.6 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R71 | Rule | Customers must retain appropriate reminder controls. | Ch09 §22.6 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R72 | Rule | Retention must not depend exclusively on discounts. | Ch09 §22.6 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R73 | Rule | Preferred salon relationships must be respected. | Ch09 §22.6 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R74 | Rule | Recurrence assumptions must be validated. | Ch09 §22.6 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R75 | Rule | Retention reporting must distinguish correlation from incremental impact. | Ch09 §22.6 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R76 | Rule | Salon identity must be accurately represented. | Ch09 §22.7 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R77 | Rule | Verification claims require defined evidence. | Ch09 §22.7 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R78 | Rule | Missing information must not be fabricated. | Ch09 §22.7 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R79 | Rule | Unknown and failed states must remain distinct. | Ch09 §22.7 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R80 | Rule | Reviews and ratings must accurately represent eligible feedback. | Ch09 §22.7 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R81 | Rule | Legitimate negative feedback must not be selectively suppressed. | Ch09 §22.7 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R82 | Rule | Sponsored content must be identifiable. | Ch09 §22.7 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R83 | Rule | Eligible booking management actions must remain accessible. | Ch09 §22.7 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R84 | Rule | Cancellation must not be unnecessarily obstructed. | Ch09 §22.7 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R85 | Rule | Privacy controls must remain understandable. | Ch09 §22.7 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R86 | Rule | Salon access to customer information must be authorized. | Ch09 §22.7 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R87 | Rule | Account deletion must follow an accessible approved process. | Ch09 §22.7 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R88 | Rule | Support must preserve relevant authorized context. | Ch09 §22.7 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R89 | Rule | Customer communication must reflect actual system states. | Ch09 §22.7 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R90 | Rule | Optional marketing must remain separate from transactional communication. | Ch09 §22.7 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R91 | Rule | Manipulative interaction patterns are prohibited. | Ch09 §22.7 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R92 | Rule | Arabic-first and accessibility requirements remain mandatory. | Ch09 §22.7 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R93 | Rule | Product experience improvements require actual evidence. | Ch09 §22.7 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-R94 | Rule | Functional, commercial, legal and security specifications remain authoritative. | Ch09 §22.7 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PX-F01 | Scenario | First launch | Ch09 §24.1 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-F01 | Not tested | — |
| Ch09/PX-F02 | Scenario | Guest browsing | Ch09 §24.1 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-F02 | Not tested | — |
| Ch09/PX-F03 | Scenario | Location declined | Ch09 §24.1 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-F03 | Not tested | — |
| Ch09/PX-F04 | Scenario | Notification declined | Ch09 §24.1 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-F04 | Not tested | — |
| Ch09/PX-F05 | Scenario | First search | Ch09 §24.1 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-F05 | Not tested | — |
| Ch09/PX-F06 | Scenario | Authentication required | Ch09 §24.1 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-F06 | Not tested | — |
| Ch09/PX-F07 | Scenario | No customer history | Ch09 §24.1 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-F07 | Not tested | — |
| Ch09/PX-F08 | Scenario | Language change | Ch09 §24.1 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-F08 | Not tested | — |
| Ch09/PX-D01 | Scenario | Search salon name | Ch09 §24.2 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-D01 | Not tested | — |
| Ch09/PX-D02 | Scenario | Search service | Ch09 §24.2 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-D02 | Not tested | — |
| Ch09/PX-D03 | Scenario | Search location | Ch09 §24.2 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-D03 | Not tested | — |
| Ch09/PX-D04 | Scenario | Apply price filter | Ch09 §24.2 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-D04 | Not tested | — |
| Ch09/PX-D05 | Scenario | Apply availability filter | Ch09 §24.2 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-D05 | Not tested | — |
| Ch09/PX-D06 | Scenario | Combine filters | Ch09 §24.2 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-D06 | Not tested | — |
| Ch09/PX-D07 | Scenario | Clear filters | Ch09 §24.2 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-D07 | Not tested | — |
| Ch09/PX-D08 | Scenario | No matching results | Ch09 §24.2 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-D08 | Not tested | — |
| Ch09/PX-D09 | Scenario | Return from profile | Ch09 §24.2 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-D09 | Not tested | — |
| Ch09/PX-D10 | Scenario | Rating unavailable | Ch09 §24.2 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-D10 | Not tested | — |
| Ch09/PX-D11 | Scenario | Distance unavailable | Ch09 §24.2 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-D11 | Not tested | — |
| Ch09/PX-D12 | Scenario | Sponsored placement | Ch09 §24.2 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-D12 | Not tested | — |
| Ch09/PX-D13 | Scenario | Estimated price | Ch09 §24.2 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-D13 | Not tested | — |
| Ch09/PX-D14 | Scenario | Reference image | Ch09 §24.2 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-D14 | Not tested | — |
| Ch09/PX-B01 | Scenario | Single eligible branch | Ch09 §24.3 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-B01 | Not tested | — |
| Ch09/PX-B02 | Scenario | No variants | Ch09 §24.3 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-B02 | Not tested | — |
| Ch09/PX-B03 | Scenario | Optional addition | Ch09 §24.3 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-B03 | Not tested | — |
| Ch09/PX-B04 | Scenario | Remove service | Ch09 §24.3 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-B04 | Not tested | — |
| Ch09/PX-B05 | Scenario | Change specialist | Ch09 §24.3 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-B05 | Not tested | — |
| Ch09/PX-B06 | Scenario | Change service | Ch09 §24.3 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-B06 | Not tested | — |
| Ch09/PX-B07 | Scenario | Select appointment | Ch09 §24.3 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-B07 | Not tested | — |
| Ch09/PX-B08 | Scenario | Slot becomes unavailable | Ch09 §24.3 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-B08 | Not tested | — |
| Ch09/PX-B09 | Scenario | Fixed-price booking | Ch09 §24.3 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-B09 | Not tested | — |
| Ch09/PX-B10 | Scenario | Starting-price booking | Ch09 §24.3 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-B10 | Not tested | — |
| Ch09/PX-B11 | Scenario | Estimated booking | Ch09 §24.3 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-B11 | Not tested | — |
| Ch09/PX-B12 | Scenario | Consultation service | Ch09 §24.3 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-B12 | Not tested | — |
| Ch09/PX-B13 | Scenario | Price change | Ch09 §24.3 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-B13 | Not tested | — |
| Ch09/PX-B14 | Scenario | Instant confirmation | Ch09 §24.3 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-B14 | Not tested | — |
| Ch09/PX-B15 | Scenario | Request submission | Ch09 §24.3 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-B15 | Not tested | — |
| Ch09/PX-B16 | Scenario | Unknown transaction | Ch09 §24.3 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-B16 | Not tested | — |
| Ch09/PX-B17 | Scenario | Pay at salon | Ch09 §24.3 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-B17 | Not tested | — |
| Ch09/PX-B18 | Scenario | Return after submission | Ch09 §24.3 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-B18 | Not tested | — |
| Ch09/PX-P01 | Scenario | New customer | Ch09 §24.4 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-P01 | Not tested | — |
| Ch09/PX-P02 | Scenario | Previously viewed salon | Ch09 §24.4 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-P02 | Not tested | — |
| Ch09/PX-P03 | Scenario | Add favourite | Ch09 §24.4 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-P03 | Not tested | — |
| Ch09/PX-P04 | Scenario | Remove favourite | Ch09 §24.4 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-P04 | Not tested | — |
| Ch09/PX-P05 | Scenario | New explicit search | Ch09 §24.4 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-P05 | Not tested | — |
| Ch09/PX-P06 | Scenario | Change city | Ch09 §24.4 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-P06 | Not tested | — |
| Ch09/PX-P07 | Scenario | No eligible recommendation | Ch09 §24.4 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-P07 | Not tested | — |
| Ch09/PX-P08 | Scenario | Personalization unavailable | Ch09 §24.4 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-P08 | Not tested | — |
| Ch09/PX-P09 | Scenario | Clear history | Ch09 §24.4 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-P09 | Not tested | — |
| Ch09/PX-P10 | Scenario | Account switch | Ch09 §24.4 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-P10 | Not tested | — |
| Ch09/PX-R01 | Scenario | Completed previous visit | Ch09 §24.5 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-R01 | Not tested | — |
| Ch09/PX-R02 | Scenario | Rebook unchanged service | Ch09 §24.5 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-R02 | Not tested | — |
| Ch09/PX-R03 | Scenario | Previous price changed | Ch09 §24.5 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-R03 | Not tested | — |
| Ch09/PX-R04 | Scenario | Specialist unavailable | Ch09 §24.5 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-R04 | Not tested | — |
| Ch09/PX-R05 | Scenario | Previous service discontinued | Ch09 §24.5 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-R05 | Not tested | — |
| Ch09/PX-R06 | Scenario | Previous offer expired | Ch09 §24.5 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-R06 | Not tested | — |
| Ch09/PX-R07 | Scenario | Upcoming appointment exists | Ch09 §24.5 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-R07 | Not tested | — |
| Ch09/PX-R08 | Scenario | Customer disables marketing | Ch09 §24.5 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-R08 | Not tested | — |
| Ch09/PX-R09 | Scenario | Review invitation | Ch09 §24.5 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-R09 | Not tested | — |
| Ch09/PX-R10 | Scenario | Negative experience | Ch09 §24.5 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-R10 | Not tested | — |
| Ch09/PX-R11 | Scenario | Several eligible campaigns | Ch09 §24.5 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-R11 | Not tested | — |
| Ch09/PX-R12 | Scenario | Repeat booking measured | Ch09 §24.5 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-R12 | Not tested | — |
| Ch09/PX-T01 | Scenario | Salon verification | Ch09 §24.6 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-T01 | Not tested | — |
| Ch09/PX-T02 | Scenario | Missing business information | Ch09 §24.6 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-T02 | Not tested | — |
| Ch09/PX-T03 | Scenario | Additional service proposed | Ch09 §24.6 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-T03 | Not tested | — |
| Ch09/PX-T04 | Scenario | Additional service rejected | Ch09 §24.6 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-T04 | Not tested | — |
| Ch09/PX-T05 | Scenario | Legitimate negative review | Ch09 §24.6 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-T05 | Not tested | — |
| Ch09/PX-T06 | Scenario | Cancellation eligible | Ch09 §24.6 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-T06 | Not tested | — |
| Ch09/PX-T07 | Scenario | Cancellation fee applies | Ch09 §24.6 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-T07 | Not tested | — |
| Ch09/PX-T08 | Scenario | Account deletion | Ch09 §24.6 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-T08 | Not tested | — |
| Ch09/PX-T09 | Scenario | Salon accesses customer information | Ch09 §24.6 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-T09 | Not tested | — |
| Ch09/PX-T10 | Scenario | Support opened from booking | Ch09 §24.6 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-T10 | Not tested | — |
| Ch09/PX-T11 | Scenario | Old notification opened | Ch09 §24.6 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-T11 | Not tested | — |
| Ch09/PX-T12 | Scenario | Unsupported support SLA | Ch09 §24.6 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-T12 | Not tested | — |
| Ch09/PX-T13 | Scenario | Private account changes | Ch09 §24.6 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-T13 | Not tested | — |
| Ch09/PX-T14 | Scenario | Customer rights conflict with conversion | Ch09 §24.6 | Approved | Functional Blueprint (not available); REG-05 | — | — | TST-Ch09-PX-T14 | Not tested | — |
| Ch09/PE-QA01 | Acceptance criterion | First launch provides meaningful product content. | Ch09 §25.1 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA02 | Acceptance criterion | No artificial launch delay exists. | Ch09 §25.1 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA03 | Acceptance criterion | No unnecessary registration precedes browsing. | Ch09 §25.1 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA04 | Acceptance criterion | Search and categories are clearly identifiable. | Ch09 §25.1 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA05 | Acceptance criterion | Permissions are requested contextually. | Ch09 §25.1 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA06 | Acceptance criterion | Manual location selection is available. | Ch09 §25.1 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA07 | Acceptance criterion | No mandatory preference questionnaire exists. | Ch09 §25.1 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA08 | Acceptance criterion | Authentication preserves eligible progress. | Ch09 §25.1 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA09 | Acceptance criterion | Empty personalized sections are appropriately omitted. | Ch09 §25.1 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA10 | Acceptance criterion | First-time usability is evaluated. | Ch09 §25.1 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA11 | Acceptance criterion | Homepage and Explore have distinct purposes. | Ch09 §25.2 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA12 | Acceptance criterion | Search supports approved discovery intentions. | Ch09 §25.2 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA13 | Acceptance criterion | Filters are relevant and understandable. | Ch09 §25.2 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA14 | Acceptance criterion | Applied filters remain editable. | Ch09 §25.2 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA15 | Acceptance criterion | Listings support natural comparison. | Ch09 §25.2 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA16 | Acceptance criterion | Relevant service prices are visible. | Ch09 §25.2 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA17 | Acceptance criterion | Price qualifiers remain complete. | Ch09 §25.2 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA18 | Acceptance criterion | Ratings and reviews are accurate. | Ch09 §25.2 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA19 | Acceptance criterion | Availability is authoritative. | Ch09 §25.2 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA20 | Acceptance criterion | Photographs are accurately represented. | Ch09 §25.2 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA21 | Acceptance criterion | Search context is preserved. | Ch09 §25.2 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA22 | Acceptance criterion | Promotions do not obstruct ordinary discovery. | Ch09 §25.2 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA23 | Acceptance criterion | Booking adapts to actual required decisions. | Ch09 §25.3 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA24 | Acceptance criterion | Unnecessary selection steps are omitted. | Ch09 §25.3 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA25 | Acceptance criterion | Selected services and durations are communicated. | Ch09 §25.3 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA26 | Acceptance criterion | Hybrid pricing remains understandable. | Ch09 §25.3 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA27 | Acceptance criterion | Optional paid additions are unselected initially. | Ch09 §25.3 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA28 | Acceptance criterion | Relevant service dependencies are validated. | Ch09 §25.3 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA29 | Acceptance criterion | Appointment availability is verified. | Ch09 §25.3 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA30 | Acceptance criterion | Valid selections remain editable. | Ch09 §25.3 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA31 | Acceptance criterion | Payment arrangements are clearly stated. | Ch09 §25.3 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA32 | Acceptance criterion | Cancellation conditions are understandable. | Ch09 §25.3 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA33 | Acceptance criterion | Instant and request-based booking remain distinct. | Ch09 §25.3 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA34 | Acceptance criterion | Commercial changes receive appropriate authorization. | Ch09 §25.3 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA35 | Acceptance criterion | Recoverable failures preserve valid progress. | Ch09 §25.3 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA36 | Acceptance criterion | Outcomes reflect authoritative transaction states. | Ch09 §25.3 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA37 | Acceptance criterion | Unknown transactions have safe reconciliation. | Ch09 §25.3 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA38 | Acceptance criterion | Duplicate transaction prevention is evaluated. | Ch09 §25.3 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA39 | Acceptance criterion | Personalized content uses actual context. | Ch09 §25.4 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA40 | Acceptance criterion | Recently viewed reflects actual activity. | Ch09 §25.4 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA41 | Acceptance criterion | Favourites remain customer-controlled. | Ch09 §25.4 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA42 | Acceptance criterion | Current intent overrides historical preferences. | Ch09 §25.4 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA43 | Acceptance criterion | Recommendations have legitimate relevance. | Ch09 §25.4 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA44 | Acceptance criterion | General discovery remains available. | Ch09 §25.4 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA45 | Acceptance criterion | Personalization failure does not prevent booking. | Ch09 §25.4 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA46 | Acceptance criterion | Private customer history is isolated. | Ch09 §25.4 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA47 | Acceptance criterion | Supported preference controls are accessible. | Ch09 §25.4 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA48 | Acceptance criterion | No unnecessary AI functionality is introduced. | Ch09 §25.4 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA49 | Acceptance criterion | Previous eligible bookings are accessible. | Ch09 §25.5 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA50 | Acceptance criterion | Rebooking reduces unnecessary decisions. | Ch09 §25.5 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA51 | Acceptance criterion | Previous information is revalidated. | Ch09 §25.5 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA52 | Acceptance criterion | New booking prices are accurate. | Ch09 §25.5 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA53 | Acceptance criterion | Each new booking requires authorization. | Ch09 §25.5 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA54 | Acceptance criterion | Upcoming appointments suppress redundant prompts. | Ch09 §25.5 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA55 | Acceptance criterion | Reviews remain optional. | Ch09 §25.5 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA56 | Acceptance criterion | Marketing and transactional communication remain distinct. | Ch09 §25.5 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA57 | Acceptance criterion | Notification preferences are respected. | Ch09 §25.5 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA58 | Acceptance criterion | Notification frequency controls are established. | Ch09 §25.5 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA59 | Acceptance criterion | No unnecessary loyalty complexity exists. | Ch09 §25.5 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA60 | Acceptance criterion | Commercial impact reporting uses accurate definitions. | Ch09 §25.5 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA61 | Acceptance criterion | Salon identities are accurately represented. | Ch09 §25.6 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA62 | Acceptance criterion | Verification claims are substantiated. | Ch09 §25.6 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA63 | Acceptance criterion | Missing information is not fabricated. | Ch09 §25.6 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA64 | Acceptance criterion | Additional charges require authorization. | Ch09 §25.6 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA65 | Acceptance criterion | Booking information remains persistently accessible. | Ch09 §25.6 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA66 | Acceptance criterion | Review moderation follows approved policy. | Ch09 §25.6 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA67 | Acceptance criterion | Sponsored placements are identifiable. | Ch09 §25.6 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA68 | Acceptance criterion | Eligible booking actions remain accessible. | Ch09 §25.6 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA69 | Acceptance criterion | Cancellation is not unnecessarily obstructed. | Ch09 §25.6 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA70 | Acceptance criterion | Privacy controls are understandable. | Ch09 §25.6 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA71 | Acceptance criterion | Salon data access is appropriately restricted. | Ch09 §25.6 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA72 | Acceptance criterion | Account deletion follows approved policy. | Ch09 §25.6 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA73 | Acceptance criterion | Support preserves authorized context. | Ch09 §25.6 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA74 | Acceptance criterion | Customer communications remain accurate. | Ch09 §25.6 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA75 | Acceptance criterion | Manipulative interaction patterns are absent. | Ch09 §25.6 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA76 | Acceptance criterion | Arabic-first standards are satisfied. | Ch09 §25.7 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA77 | Acceptance criterion | English provides equivalent approved functionality. | Ch09 §25.7 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA78 | Acceptance criterion | Accessible customer journeys are verified. | Ch09 §25.7 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA79 | Acceptance criterion | Shared components and approved tokens are reused. | Ch09 §25.7 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |
| Ch09/PE-QA80 | Acceptance criterion | Actual product evidence supports experience approval. | Ch09 §25.7 | Approved | REG-05; Functional Blueprint | — | — | — | Not tested | — |

## Ch10 Design Governance & Quality

| Key | Kind | Requirement | Source | Status | Registry | Templates | Journeys | Test | Verification | Defects |
|---|---|---|---|---|---|---|---|---|---|---|
| Ch10/DG-01 | Decision | Single Source of Truth System | Ch10 §2.1 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/DG-02 | Decision | Specification-Driven Design System | Ch10 §2.1 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/DG-03 | Decision | Component-First Architecture | Ch10 §2.1 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/DG-04 | Decision | Human-Centred Product Craft Standard | Ch10 §2.1 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/DG-05 | Decision | Evidence-Based Quality Assurance System | Ch10 §2.1 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/DG-06 | Decision | Controlled Product Evolution System | Ch10 §2.1 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/AI-01 | Prohibited pattern | Decorative gradients on functional screens | Ch10 §16.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/AI-02 | Prohibited pattern | Excessive nested cards | Ch10 §16.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/AI-03 | Prohibited pattern | Arbitrary pastel category backgrounds | Ch10 §16.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/AI-04 | Prohibited pattern | Unnecessary glassmorphism | Ch10 §16.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/AI-05 | Prohibited pattern | Decorative glow effects | Ch10 §16.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/AI-06 | Prohibited pattern | Oversized rounded containers | Ch10 §16.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/AI-07 | Prohibited pattern | Unnecessarily large primary buttons | Ch10 §16.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/AI-08 | Prohibited pattern | Full-width treatment for every action | Ch10 §16.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/AI-09 | Prohibited pattern | Excessive icon containers | Ch10 §16.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/AI-10 | Prohibited pattern | Decorative sparkles without purpose | Ch10 §16.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/AI-11 | Prohibited pattern | Generic motivational headlines | Ch10 §16.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/AI-12 | Prohibited pattern | Repetitive welcome messages | Ch10 §16.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/AI-13 | Prohibited pattern | Marketing copy replacing functionality | Ch10 §16.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/AI-14 | Prohibited pattern | Multiple competing primary actions | Ch10 §16.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/AI-15 | Prohibited pattern | Excessive status badges | Ch10 §16.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/AI-16 | Prohibited pattern | Unnecessary consumer dashboard statistics | Ch10 §16.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/AI-17 | Prohibited pattern | Arbitrary section backgrounds | Ch10 §16.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/AI-18 | Prohibited pattern | Excessive shadows | Ch10 §16.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/AI-19 | Prohibited pattern | Unnecessary animation | Ch10 §16.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/AI-20 | Prohibited pattern | Floating decorative elements | Ch10 §16.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/AI-21 | Prohibited pattern | Artificially symmetrical content arrangements | Ch10 §16.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/AI-22 | Prohibited pattern | Excessive empty space without purpose | Ch10 §16.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/AI-23 | Prohibited pattern | Inconsistent visual density | Ch10 §16.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/AI-24 | Prohibited pattern | Independent styling of equivalent components | Ch10 §16.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/AI-25 | Prohibited pattern | Artificial Arabic character spacing | Ch10 §16.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/AI-26 | Prohibited pattern | Generic AI illustrations in ordinary workflows | Ch10 §16.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/AI-27 | Prohibited pattern | Fabricated salon photography presented as genuine | Ch10 §16.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/AI-28 | Prohibited pattern | Placeholder data presented as production information | Ch10 §16.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/AI-29 | Prohibited pattern | Unnecessary promotional interruptions | Ch10 §16.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/AI-30 | Prohibited pattern | Copying another application's visual identity | Ch10 §16.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/AI-31 | Prohibited pattern | Redesigning approved components without justification | Ch10 §16.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/AI-32 | Prohibited pattern | Removing necessary information for aesthetics | Ch10 §16.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/QA-01 | Audit dimension | Functional completeness | Ch10 §21.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/QA-02 | Audit dimension | UX and usability | Ch10 §21.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/QA-03 | Audit dimension | Visual identity | Ch10 §21.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/QA-04 | Audit dimension | Typography and content | Ch10 §21.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/QA-05 | Audit dimension | Layout and spacing | Ch10 §21.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/QA-06 | Audit dimension | Component consistency | Ch10 §21.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/QA-07 | Audit dimension | Navigation and continuity | Ch10 §21.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/QA-08 | Audit dimension | Interaction and system states | Ch10 §21.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/QA-09 | Audit dimension | Arabic and localization | Ch10 §21.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/QA-10 | Audit dimension | Accessibility | Ch10 §21.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/QA-11 | Audit dimension | Commercial and data integrity | Ch10 §21.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/QA-12 | Audit dimension | Product craft | Ch10 §21.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/FC-01 | Acceptance criterion | Applicable functional requirements are implemented. | Ch10 §22.1 | Approved | Functional Blueprint (not available) | — | — | — | Not tested | — |
| Ch10/FC-02 | Acceptance criterion | The screen serves its approved objective. | Ch10 §22.1 | Approved | Functional Blueprint (not available) | — | — | — | Not tested | — |
| Ch10/FC-03 | Acceptance criterion | Required information is available. | Ch10 §22.1 | Approved | Functional Blueprint (not available) | — | — | — | Not tested | — |
| Ch10/FC-04 | Acceptance criterion | Required customer decisions are supported. | Ch10 §22.1 | Approved | Functional Blueprint (not available) | — | — | — | Not tested | — |
| Ch10/FC-05 | Acceptance criterion | Conditional functionality behaves correctly. | Ch10 §22.1 | Approved | Functional Blueprint (not available) | — | — | — | Not tested | — |
| Ch10/FC-06 | Acceptance criterion | Customer eligibility is respected. | Ch10 §22.1 | Approved | Functional Blueprint (not available) | — | — | — | Not tested | — |
| Ch10/FC-07 | Acceptance criterion | Approved business rules remain unchanged. | Ch10 §22.1 | Approved | Functional Blueprint (not available) | — | — | — | Not tested | — |
| Ch10/FC-08 | Acceptance criterion | Unauthorized functionality is absent. | Ch10 §22.1 | Approved | Functional Blueprint (not available) | — | — | — | Not tested | — |
| Ch10/FC-09 | Acceptance criterion | Dependencies are correctly connected. | Ch10 §22.1 | Approved | Functional Blueprint (not available) | — | — | — | Not tested | — |
| Ch10/FC-10 | Acceptance criterion | Applicable exceptional conditions are supported. | Ch10 §22.1 | Approved | Functional Blueprint (not available) | — | — | — | Not tested | — |
| Ch10/UX-01 | Acceptance criterion | The customer objective is understandable. | Ch10 §22.2 | Approved | REG-05 | — | — | — | Not tested | — |
| Ch10/UX-02 | Acceptance criterion | The primary action is identifiable. | Ch10 §22.2 | Approved | REG-05 | — | — | — | Not tested | — |
| Ch10/UX-03 | Acceptance criterion | Unnecessary decisions are removed. | Ch10 §22.2 | Approved | REG-05 | — | — | — | Not tested | — |
| Ch10/UX-04 | Acceptance criterion | Information appears at the appropriate moment. | Ch10 §22.2 | Approved | REG-05 | — | — | — | Not tested | — |
| Ch10/UX-05 | Acceptance criterion | Eligible selections remain editable. | Ch10 §22.2 | Approved | REG-05 | — | — | — | Not tested | — |
| Ch10/UX-06 | Acceptance criterion | Recovery actions are understandable. | Ch10 §22.2 | Approved | REG-05 | — | — | — | Not tested | — |
| Ch10/UX-07 | Acceptance criterion | Appropriate customer control is preserved. | Ch10 §22.2 | Approved | REG-05 | — | — | — | Not tested | — |
| Ch10/UX-08 | Acceptance criterion | Repeated information entry is avoided. | Ch10 §22.2 | Approved | REG-05 | — | — | — | Not tested | — |
| Ch10/UX-09 | Acceptance criterion | Essential conditions remain visible. | Ch10 §22.2 | Approved | REG-05 | — | — | — | Not tested | — |
| Ch10/UX-10 | Acceptance criterion | Manipulative interaction patterns are absent. | Ch10 §22.2 | Approved | REG-05 | — | — | — | Not tested | — |
| Ch10/VI-01 | Acceptance criterion | Approved colour tokens are used. | Ch10 §22.3 | Approved | REG-01; REG-03 | — | — | — | Not tested | — |
| Ch10/VI-02 | Acceptance criterion | White remains the default functional canvas. | Ch10 §22.3 | Approved | REG-01; REG-03 | — | — | — | Not tested | — |
| Ch10/VI-03 | Acceptance criterion | Brand expression follows approved standards. | Ch10 §22.3 | Approved | REG-01; REG-03 | — | — | — | Not tested | — |
| Ch10/VI-04 | Acceptance criterion | Borders and radii follow approved geometry. | Ch10 §22.3 | Approved | REG-01; REG-03 | — | — | — | Not tested | — |
| Ch10/VI-05 | Acceptance criterion | Unnecessary shadows are absent. | Ch10 §22.3 | Approved | REG-01; REG-03 | — | — | — | Not tested | — |
| Ch10/VI-06 | Acceptance criterion | Arbitrary gradients are absent. | Ch10 §22.3 | Approved | REG-01; REG-03 | — | — | — | Not tested | — |
| Ch10/VI-07 | Acceptance criterion | Photography is appropriately presented. | Ch10 §22.3 | Approved | REG-01; REG-03 | — | — | — | Not tested | — |
| Ch10/VI-08 | Acceptance criterion | Semantic colours are correctly applied. | Ch10 §22.3 | Approved | REG-01; REG-03 | — | — | — | Not tested | — |
| Ch10/TY-01 | Acceptance criterion | Approved Arabic typeface is used. | Ch10 §22.4 | Approved | REG-02 | — | — | — | Not tested | — |
| Ch10/TY-02 | Acceptance criterion | Approved English typeface is used. | Ch10 §22.4 | Approved | REG-02 | — | — | — | Not tested | — |
| Ch10/TY-03 | Acceptance criterion | Font sizes and weights follow approved tokens. | Ch10 §22.4 | Approved | REG-02 | — | — | — | Not tested | — |
| Ch10/TY-04 | Acceptance criterion | Text hierarchy is clear. | Ch10 §22.4 | Approved | REG-02 | — | — | — | Not tested | — |
| Ch10/TY-05 | Acceptance criterion | Arabic wording is natural and concise. | Ch10 §22.4 | Approved | REG-02 | — | — | — | Not tested | — |
| Ch10/TY-06 | Acceptance criterion | Approved terminology remains consistent. | Ch10 §22.4 | Approved | REG-02 | — | — | — | Not tested | — |
| Ch10/TY-07 | Acceptance criterion | Generic marketing language is absent. | Ch10 §22.4 | Approved | REG-02 | — | — | — | Not tested | — |
| Ch10/TY-08 | Acceptance criterion | Essential text is not truncated. | Ch10 §22.4 | Approved | REG-02 | — | — | — | Not tested | — |
| Ch10/TY-09 | Acceptance criterion | Arabic characters render correctly. | Ch10 §22.4 | Approved | REG-02 | — | — | — | Not tested | — |
| Ch10/TY-10 | Acceptance criterion | Supporting information remains readable. | Ch10 §22.4 | Approved | REG-02 | — | — | — | Not tested | — |
| Ch10/LS-01 | Acceptance criterion | Approved spacing tokens are used. | Ch10 §22.5 | Approved | REG-03; REG-05 | — | — | — | Not tested | — |
| Ch10/LS-02 | Acceptance criterion | Screen margins remain consistent. | Ch10 §22.5 | Approved | REG-03; REG-05 | — | — | — | Not tested | — |
| Ch10/LS-03 | Acceptance criterion | Related information is grouped appropriately. | Ch10 §22.5 | Approved | REG-03; REG-05 | — | — | — | Not tested | — |
| Ch10/LS-04 | Acceptance criterion | Distinct sections have meaningful separation. | Ch10 §22.5 | Approved | REG-03; REG-05 | — | — | — | Not tested | — |
| Ch10/LS-05 | Acceptance criterion | Layout density matches the customer task. | Ch10 §22.5 | Approved | REG-03; REG-05 | — | — | — | Not tested | — |
| Ch10/LS-06 | Acceptance criterion | Unnecessary empty space is avoided. | Ch10 §22.5 | Approved | REG-03; REG-05 | — | — | — | Not tested | — |
| Ch10/LS-07 | Acceptance criterion | Essential content remains accessible. | Ch10 §22.5 | Approved | REG-03; REG-05 | — | — | — | Not tested | — |
| Ch10/LS-08 | Acceptance criterion | Sticky regions do not obstruct functionality. | Ch10 §22.5 | Approved | REG-03; REG-05 | — | — | — | Not tested | — |
| Ch10/LS-09 | Acceptance criterion | Safe areas and keyboard behaviour are addressed. | Ch10 §22.5 | Approved | REG-03; REG-05 | — | — | — | Not tested | — |
| Ch10/LS-10 | Acceptance criterion | Applicable responsive layouts are evaluated. | Ch10 §22.5 | Approved | REG-03; REG-05 | — | — | — | Not tested | — |
| Ch10/CC-01 | Acceptance criterion | Appropriate shared components are reused. | Ch10 §22.6 | Approved | REG-02 (content) | — | — | — | Not tested | — |
| Ch10/CC-02 | Acceptance criterion | Component dimensions follow approved variants. | Ch10 §22.6 | Approved | REG-02 (content) | — | — | — | Not tested | — |
| Ch10/CC-03 | Acceptance criterion | Component states remain consistent. | Ch10 §22.6 | Approved | REG-02 (content) | — | — | — | Not tested | — |
| Ch10/CC-04 | Acceptance criterion | Approved iconography is applied. | Ch10 §22.6 | Approved | REG-02 (content) | — | — | — | Not tested | — |
| Ch10/CC-05 | Acceptance criterion | Unnecessary duplicate implementations are absent. | Ch10 §22.6 | Approved | REG-02 (content) | — | — | — | Not tested | — |
| Ch10/CC-06 | Acceptance criterion | Unauthorized style overrides are absent. | Ch10 §22.6 | Approved | REG-02 (content) | — | — | — | Not tested | — |
| Ch10/CC-07 | Acceptance criterion | New components have documented justification. | Ch10 §22.6 | Approved | REG-02 (content) | — | — | — | Not tested | — |
| Ch10/CC-08 | Acceptance criterion | Shared changes include regression testing. | Ch10 §22.6 | Approved | REG-02 (content) | — | — | — | Not tested | — |
| Ch10/NV-01 | Acceptance criterion | Approved navigation architecture is preserved. | Ch10 §22.7 | Approved | REG-05; REG-04 navigation | — | — | — | Not tested | — |
| Ch10/NV-02 | Acceptance criterion | Applicable entry points work correctly. | Ch10 §22.7 | Approved | REG-05; REG-04 navigation | — | — | — | Not tested | — |
| Ch10/NV-03 | Acceptance criterion | Forward actions reach intended destinations. | Ch10 §22.7 | Approved | REG-05; REG-04 navigation | — | — | — | Not tested | — |
| Ch10/NV-04 | Acceptance criterion | Back navigation restores eligible context. | Ch10 §22.7 | Approved | REG-05; REG-04 navigation | — | — | — | Not tested | — |
| Ch10/NV-05 | Acceptance criterion | Close actions behave appropriately. | Ch10 §22.7 | Approved | REG-05; REG-04 navigation | — | — | — | Not tested | — |
| Ch10/NV-06 | Acceptance criterion | Authentication preserves eligible progress. | Ch10 §22.7 | Approved | REG-05; REG-04 navigation | — | — | — | Not tested | — |
| Ch10/NV-07 | Acceptance criterion | Search context is restored where applicable. | Ch10 §22.7 | Approved | REG-05; REG-04 navigation | — | — | — | Not tested | — |
| Ch10/NV-08 | Acceptance criterion | Valid booking selections survive recoverable interruptions. | Ch10 §22.7 | Approved | REG-05; REG-04 navigation | — | — | — | Not tested | — |
| Ch10/NV-09 | Acceptance criterion | Deep links follow authorization requirements. | Ch10 §22.7 | Approved | REG-05; REG-04 navigation | — | — | — | Not tested | — |
| Ch10/NV-10 | Acceptance criterion | Repeated navigation does not duplicate transactions. | Ch10 §22.7 | Approved | REG-05; REG-04 navigation | — | — | — | Not tested | — |
| Ch10/ST-01 | Acceptance criterion | Applicable default states are complete. | Ch10 §22.8 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch10/ST-02 | Acceptance criterion | Loading preserves appropriate structure. | Ch10 §22.8 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch10/ST-03 | Acceptance criterion | Empty states reflect verified absence. | Ch10 §22.8 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch10/ST-04 | Acceptance criterion | Retrieval failure remains distinct from empty states. | Ch10 §22.8 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch10/ST-05 | Acceptance criterion | Selection feedback is clear. | Ch10 §22.8 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch10/ST-06 | Acceptance criterion | Disabled controls reflect actual restrictions. | Ch10 §22.8 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch10/ST-07 | Acceptance criterion | Errors explain appropriate recovery. | Ch10 §22.8 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch10/ST-08 | Acceptance criterion | Processing prevents unauthorized duplicate submission. | Ch10 §22.8 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch10/ST-09 | Acceptance criterion | Pending and confirmed outcomes remain distinct. | Ch10 §22.8 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch10/ST-10 | Acceptance criterion | Success requires authoritative verification. | Ch10 §22.8 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch10/ST-11 | Acceptance criterion | Unknown outcomes have safe reconciliation. | Ch10 §22.8 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch10/ST-12 | Acceptance criterion | Motion respects accessibility preferences. | Ch10 §22.8 | Approved | REG-04 states; REG-05 state matrix | — | — | — | Not tested | — |
| Ch10/AR-01 | Acceptance criterion | Arabic remains the primary design experience. | Ch10 §22.9 | Approved | REG-02; REG-05 (Arabic) | — | — | — | Not tested | — |
| Ch10/AR-02 | Acceptance criterion | RTL layout follows logical direction. | Ch10 §22.9 | Approved | REG-02; REG-05 (Arabic) | — | — | — | Not tested | — |
| Ch10/AR-03 | Acceptance criterion | English provides equivalent approved functionality. | Ch10 §22.9 | Approved | REG-02; REG-05 (Arabic) | — | — | — | Not tested | — |
| Ch10/AR-04 | Acceptance criterion | Directional icons mirror appropriately. | Ch10 §22.9 | Approved | REG-02; REG-05 (Arabic) | — | — | — | Not tested | — |
| Ch10/AR-05 | Acceptance criterion | Photographs and logos preserve orientation. | Ch10 §22.9 | Approved | REG-02; REG-05 (Arabic) | — | — | — | Not tested | — |
| Ch10/AR-06 | Acceptance criterion | Mixed-language content renders correctly. | Ch10 §22.9 | Approved | REG-02; REG-05 (Arabic) | — | — | — | Not tested | — |
| Ch10/AR-07 | Acceptance criterion | Phone numbers preserve numerical sequence. | Ch10 §22.9 | Approved | REG-02; REG-05 (Arabic) | — | — | — | Not tested | — |
| Ch10/AR-08 | Acceptance criterion | Booking identifiers preserve exact values. | Ch10 §22.9 | Approved | REG-02; REG-05 (Arabic) | — | — | — | Not tested | — |
| Ch10/AR-09 | Acceptance criterion | Currency follows approved Saudi conventions. | Ch10 §22.9 | Approved | REG-02; REG-05 (Arabic) | — | — | — | Not tested | — |
| Ch10/AR-10 | Acceptance criterion | Dates and times remain unambiguous. | Ch10 §22.9 | Approved | REG-02; REG-05 (Arabic) | — | — | — | Not tested | — |
| Ch10/AC-01 | Acceptance criterion | Applicable contrast requirements are satisfied. | Ch10 §22.10 | Approved | REG-06 accessibility register | — | — | — | Not tested | — |
| Ch10/AC-02 | Acceptance criterion | Essential functional boundaries are identifiable. | Ch10 §22.10 | Approved | REG-06 accessibility register | — | — | — | Not tested | — |
| Ch10/AC-03 | Acceptance criterion | Interactive targets follow approved requirements. | Ch10 §22.10 | Approved | REG-06 accessibility register | — | — | — | Not tested | — |
| Ch10/AC-04 | Acceptance criterion | Meaning does not depend on colour alone. | Ch10 §22.10 | Approved | REG-06 accessibility register | — | — | — | Not tested | — |
| Ch10/AC-05 | Acceptance criterion | Controls have meaningful accessible names. | Ch10 §22.10 | Approved | REG-06 accessibility register | — | — | — | Not tested | — |
| Ch10/AC-06 | Acceptance criterion | Roles and states are correctly communicated. | Ch10 §22.10 | Approved | REG-06 accessibility register | — | — | — | Not tested | — |
| Ch10/AC-07 | Acceptance criterion | Applicable keyboard interaction is supported. | Ch10 §22.10 | Approved | REG-06 accessibility register | — | — | — | Not tested | — |
| Ch10/AC-08 | Acceptance criterion | Screen-reader navigation follows meaningful order. | Ch10 §22.10 | Approved | REG-06 accessibility register | — | — | — | Not tested | — |
| Ch10/AC-09 | Acceptance criterion | Focus remains visible and appropriately managed. | Ch10 §22.10 | Approved | REG-06 accessibility register | — | — | — | Not tested | — |
| Ch10/AC-10 | Acceptance criterion | Enlarged text preserves essential functionality. | Ch10 §22.10 | Approved | REG-06 accessibility register | — | — | — | Not tested | — |
| Ch10/AC-11 | Acceptance criterion | Forms and errors are accessibly associated. | Ch10 §22.10 | Approved | REG-06 accessibility register | — | — | — | Not tested | — |
| Ch10/AC-12 | Acceptance criterion | Applicable gesture alternatives are available. | Ch10 §22.10 | Approved | REG-06 accessibility register | — | — | — | Not tested | — |
| Ch10/CD-01 | Acceptance criterion | Salon identities reflect actual records. | Ch10 §22.11 | Approved | REG-04 | — | — | — | Not tested | — |
| Ch10/CD-02 | Acceptance criterion | Ratings and review counts are accurate. | Ch10 §22.11 | Approved | REG-04 | — | — | — | Not tested | — |
| Ch10/CD-03 | Acceptance criterion | Availability is authoritatively retrieved. | Ch10 §22.11 | Approved | REG-04 | — | — | — | Not tested | — |
| Ch10/CD-04 | Acceptance criterion | Prices preserve actual amounts and qualifiers. | Ch10 §22.11 | Approved | REG-04 | — | — | — | Not tested | — |
| Ch10/CD-05 | Acceptance criterion | Mandatory charges are disclosed. | Ch10 §22.11 | Approved | REG-04 | — | — | — | Not tested | — |
| Ch10/CD-06 | Acceptance criterion | Optional paid services require explicit selection. | Ch10 §22.11 | Approved | REG-04 | — | — | — | Not tested | — |
| Ch10/CD-07 | Acceptance criterion | Commercial changes require appropriate authorization. | Ch10 §22.11 | Approved | REG-04 | — | — | — | Not tested | — |
| Ch10/CD-08 | Acceptance criterion | Applicable price protection is respected. | Ch10 §22.11 | Approved | REG-04 | — | — | — | Not tested | — |
| Ch10/CD-09 | Acceptance criterion | Booking status reflects actual lifecycle state. | Ch10 §22.11 | Approved | REG-04 | — | — | — | Not tested | — |
| Ch10/CD-10 | Acceptance criterion | Payment status remains distinct from booking status. | Ch10 §22.11 | Approved | REG-04 | — | — | — | Not tested | — |
| Ch10/CD-11 | Acceptance criterion | Customer information remains appropriately isolated. | Ch10 §22.11 | Approved | REG-04 | — | — | — | Not tested | — |
| Ch10/CD-12 | Acceptance criterion | Missing information is not fabricated. | Ch10 §22.11 | Approved | REG-04 | — | — | — | Not tested | — |
| Ch10/PC-01 | Acceptance criterion | Every visual element has a meaningful purpose. | Ch10 §22.12 | Approved | REG-06 Product Craft | — | — | — | Not tested | — |
| Ch10/PC-02 | Acceptance criterion | Unnecessary containers are absent. | Ch10 §22.12 | Approved | REG-06 Product Craft | — | — | — | Not tested | — |
| Ch10/PC-03 | Acceptance criterion | Components remain proportionate. | Ch10 §22.12 | Approved | REG-06 Product Craft | — | — | — | Not tested | — |
| Ch10/PC-04 | Acceptance criterion | Decorative colour usage is restrained. | Ch10 §22.12 | Approved | REG-06 Product Craft | — | — | — | Not tested | — |
| Ch10/PC-05 | Acceptance criterion | Actual content determines composition. | Ch10 §22.12 | Approved | REG-06 Product Craft | — | — | — | Not tested | — |
| Ch10/PC-06 | Acceptance criterion | Primary actions remain appropriately prioritized. | Ch10 §22.12 | Approved | REG-06 Product Craft | — | — | — | Not tested | — |
| Ch10/PC-07 | Acceptance criterion | Unnecessary dashboard aesthetics are absent. | Ch10 §22.12 | Approved | REG-06 Product Craft | — | — | — | Not tested | — |
| Ch10/PC-08 | Acceptance criterion | Visual rhythm and alignment are refined. | Ch10 §22.12 | Approved | REG-06 Product Craft | — | — | — | Not tested | — |
| Ch10/PC-09 | Acceptance criterion | Realistic content has been evaluated. | Ch10 §22.12 | Approved | REG-06 Product Craft | — | — | — | Not tested | — |
| Ch10/PC-10 | Acceptance criterion | The Product Craft target is achieved. | Ch10 §22.12 | Approved | REG-06 Product Craft | — | — | — | Not tested | — |
| Ch10/CH-01 | Change classification | Content correction | Ch10 §29.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/CH-02 | Change classification | Visual refinement | Ch10 §29.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/CH-03 | Change classification | Component correction | Ch10 §29.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/CH-04 | Change classification | Functional defect correction | Ch10 §29.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/CH-05 | Change classification | UX enhancement | Ch10 §29.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/CH-06 | Change classification | Component enhancement | Ch10 §29.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/CH-07 | Change classification | Design system modification | Ch10 §29.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/CH-08 | Change classification | Feature addition | Ch10 §29.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/CH-09 | Change classification | Business rule modification | Ch10 §29.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/CH-10 | Change classification | Commercial policy modification | Ch10 §29.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/CH-11 | Change classification | Security or privacy modification | Ch10 §29.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/CH-12 | Change classification | Technical architecture modification | Ch10 §29.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/CH-13 | Change classification | Regulatory or contractual modification | Ch10 §29.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/RR-01 | Release readiness item | Release scope is approved. | Ch10 §35.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/RR-02 | Release readiness item | Applicable functional specifications are current. | Ch10 §35.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/RR-03 | Release readiness item | No unresolved material decisions affect release. | Ch10 §35.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/RR-04 | Release readiness item | Approved tokens and components are used. | Ch10 §35.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/RR-05 | Release readiness item | Screen Quality Index target is achieved. | Ch10 §35.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/RR-06 | Release readiness item | Product Craft review is completed. | Ch10 §35.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/RR-07 | Release readiness item | Critical customer journeys are verified. | Ch10 §35.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/RR-08 | Release readiness item | Applicable system states are tested. | Ch10 §35.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/RR-09 | Release readiness item | Commercial and transactional integrity is verified. | Ch10 §35.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/RR-10 | Release readiness item | Arabic and English are evaluated. | Ch10 §35.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/RR-11 | Release readiness item | Applicable accessibility requirements pass. | Ch10 §35.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/RR-12 | Release readiness item | Representative supported environments are tested. | Ch10 §35.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/RR-13 | Release readiness item | Applicable privacy and security checks pass. | Ch10 §35.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/RR-14 | Release readiness item | Relevant regression tests pass. | Ch10 §35.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/RR-15 | Release readiness item | Migration and recovery requirements are addressed. | Ch10 §35.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/RR-16 | Release readiness item | Release-blocking defects are resolved. | Ch10 §35.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/RR-17 | Release readiness item | Versions and changes are documented. | Ch10 §35.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/RR-18 | Release readiness item | Authorized release approval is recorded. | Ch10 §35.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R001 | Rule | Maintain one authoritative Product Design Constitution. | Ch10 §41.1 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R002 | Rule | Separate functional and design authority. | Ch10 §41.1 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R003 | Rule | Maintain centralized design tokens. | Ch10 §41.1 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R004 | Rule | Maintain stable component identities. | Ch10 §41.1 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R005 | Rule | New screens inherit applicable approved standards. | Ch10 §41.1 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R006 | Rule | Existing decisions must not be silently overridden. | Ch10 §41.1 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R007 | Rule | Material conflicts must be documented. | Ch10 §41.1 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R008 | Rule | Significant decisions must remain traceable. | Ch10 §41.1 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R009 | Rule | Approved and proposed documents remain distinguishable. | Ch10 §41.1 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R010 | Rule | Archived and rejected designs must not govern implementation. | Ch10 §41.1 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R011 | Rule | Exceptions require justification. | Ch10 §41.1 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R012 | Rule | AI tools must receive authoritative context. | Ch10 §41.1 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R013 | Rule | Design drift must be corrected at its source. | Ch10 §41.1 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R014 | Rule | Approval remains distinct from verification. | Ch10 §41.1 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R015 | Rule | Mandatory functional and accessibility standards take precedence. | Ch10 §41.1 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R016 | Rule | Substantial design begins with functional understanding. | Ch10 §41.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R017 | Rule | Applicable references must be identified. | Ch10 §41.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R018 | Rule | Every screen has a defined objective. | Ch10 §41.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R019 | Rule | Relevant customer journeys must be established. | Ch10 §41.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R020 | Rule | Screen specifications precede substantial implementation. | Ch10 §41.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R021 | Rule | Structure takes precedence over decoration. | Ch10 §41.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R022 | Rule | Arabic remains the primary design experience. | Ch10 §41.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R023 | Rule | Applicable system states must be defined. | Ch10 §41.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R024 | Rule | Approved business logic must remain authoritative. | Ch10 §41.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R025 | Rule | Mock data must remain distinguishable from production data. | Ch10 §41.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R026 | Rule | Unrelated functionality must be preserved. | Ch10 §41.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R027 | Rule | Relevant dependencies must be documented. | Ch10 §41.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R028 | Rule | Workflow complexity must remain proportionate. | Ch10 §41.2 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R029 | Rule | Existing components must be inspected before creation. | Ch10 §41.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R030 | Rule | Shared components use approved tokens. | Ch10 §41.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R031 | Rule | Approved variants are preferred over duplication. | Ch10 §41.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R032 | Rule | Component customization remains controlled. | Ch10 §41.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R033 | Rule | Shared states must be implemented consistently. | Ch10 §41.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R034 | Rule | Composite components reuse approved elements. | Ch10 §41.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R035 | Rule | New components require functional justification. | Ch10 §41.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R036 | Rule | Accessibility behaviour must be integrated into components. | Ch10 §41.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R037 | Rule | Arabic and English share appropriate component architecture. | Ch10 §41.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R038 | Rule | Shared changes require impact assessment. | Ch10 §41.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R039 | Rule | Affected consumers require regression testing. | Ch10 §41.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R040 | Rule | Deprecated components require controlled migration. | Ch10 §41.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R041 | Rule | Reuse must not compromise functionality. | Ch10 §41.3 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R042 | Rule | Every visual element must serve a meaningful purpose. | Ch10 §41.4 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R043 | Rule | Functional content takes precedence over decoration. | Ch10 §41.4 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R044 | Rule | White remains the default functional canvas. | Ch10 §41.4 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R045 | Rule | Unnecessary cards and nested surfaces must be avoided. | Ch10 §41.4 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R046 | Rule | Components remain proportionate to their purpose. | Ch10 §41.4 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R047 | Rule | Typography and colour roles remain consistent. | Ch10 §41.4 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R048 | Rule | Visual emphasis follows information hierarchy. | Ch10 §41.4 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R049 | Rule | Spacing reflects meaningful relationships. | Ch10 §41.4 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R050 | Rule | Photography is authentic or accurately identified. | Ch10 §41.4 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R051 | Rule | Decorative colours must not replace useful content. | Ch10 §41.4 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R052 | Rule | Generic marketing copy is avoided on functional screens. | Ch10 §41.4 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R053 | Rule | Consumer screens must avoid unnecessary dashboard aesthetics. | Ch10 §41.4 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R054 | Rule | Primary actions remain clearly prioritized. | Ch10 §41.4 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R055 | Rule | Composition reflects actual content. | Ch10 §41.4 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R056 | Rule | Realistic content must be evaluated. | Ch10 §41.4 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R057 | Rule | Optical balance must be reviewed. | Ch10 §41.4 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R058 | Rule | AI and human-created designs follow equivalent standards. | Ch10 §41.4 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R059 | Rule | Minimalism must not remove essential information. | Ch10 §41.4 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R060 | Rule | Visual quality cannot override accessibility. | Ch10 §41.4 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R061 | Rule | Substantial screens require applicable audits. | Ch10 §41.5 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R062 | Rule | Audits reference approved requirements. | Ch10 §41.5 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R063 | Rule | Visual quality cannot compensate for functional failure. | Ch10 §41.5 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R064 | Rule | Relevant normal and exceptional states must be evaluated. | Ch10 §41.5 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R065 | Rule | Representative environments must be tested. | Ch10 §41.5 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R066 | Rule | Arabic and English require applicable verification. | Ch10 §41.5 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R067 | Rule | Accessibility requires actual implementation testing. | Ch10 §41.5 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R068 | Rule | Defects require traceable identifiers. | Ch10 §41.5 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R069 | Rule | Severity reflects customer impact. | Ch10 §41.5 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R070 | Rule | Root causes must be evaluated. | Ch10 §41.5 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R071 | Rule | Shared defects should be corrected centrally. | Ch10 §41.5 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R072 | Rule | Corrected defects require retesting. | Ch10 §41.5 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R073 | Rule | Relevant regression testing is mandatory. | Ch10 §41.5 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R074 | Rule | Untested requirements remain unverified. | Ch10 §41.5 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R075 | Rule | Quality scores cannot override release blockers. | Ch10 §41.5 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R076 | Rule | Approval requires appropriate supporting evidence. | Ch10 §41.5 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R077 | Rule | Approved product assets remain version-controlled. | Ch10 §41.6 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R078 | Rule | Material changes require traceable records. | Ch10 §41.6 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R079 | Rule | Implementation scope remains controlled. | Ch10 §41.6 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R080 | Rule | Material product changes require appropriate approval. | Ch10 §41.6 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R081 | Rule | Patch reports reflect actual changes. | Ch10 §41.6 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R082 | Rule | Release-blocking defects must be resolved. | Ch10 §41.6 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R083 | Rule | Design approval remains distinct from release approval. | Ch10 §41.6 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R084 | Rule | Production deployment requires authorization. | Ch10 §41.6 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R085 | Rule | Release records identify applicable versions. | Ch10 §41.6 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R086 | Rule | Material releases require recovery planning. | Ch10 §41.6 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R087 | Rule | Rollback protects legitimate customer records. | Ch10 §41.6 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R088 | Rule | Hotfixes require controlled verification. | Ch10 §41.6 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R089 | Rule | Post-release incidents must be evaluated. | Ch10 §41.6 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R090 | Rule | Testing limitations remain documented. | Ch10 §41.6 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R091 | Rule | AI tools must follow approved change governance. | Ch10 §41.6 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GOV-R092 | Rule | Customer protections remain mandatory during pilots. | Ch10 §41.6 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/GS-01 | Scenario | New screen requested | Ch10 §42.1 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-01 | Not tested | — |
| Ch10/GS-02 | Scenario | Conflicting specifications | Ch10 §42.1 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-02 | Not tested | — |
| Ch10/GS-03 | Scenario | Archived design located | Ch10 §42.1 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-03 | Not tested | — |
| Ch10/GS-04 | Scenario | Missing functional decision | Ch10 §42.1 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-04 | Not tested | — |
| Ch10/GS-05 | Scenario | Existing approved decision challenged | Ch10 §42.1 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-05 | Not tested | — |
| Ch10/GS-06 | Scenario | AI proposes new feature | Ch10 §42.1 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-06 | Not tested | — |
| Ch10/GS-07 | Scenario | New customer screen | Ch10 §42.2 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-07 | Not tested | — |
| Ch10/GS-08 | Scenario | Minor wording correction | Ch10 §42.2 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-08 | Not tested | — |
| Ch10/GS-09 | Scenario | New customer journey | Ch10 §42.2 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-09 | Not tested | — |
| Ch10/GS-10 | Scenario | Mockup approved | Ch10 §42.2 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-10 | Not tested | — |
| Ch10/GS-11 | Scenario | Existing implementation unavailable | Ch10 §42.2 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-11 | Not tested | — |
| Ch10/GS-12 | Scenario | Missing exceptional states | Ch10 §42.2 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-12 | Not tested | — |
| Ch10/GS-13 | Scenario | Existing button available | Ch10 §42.3 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-13 | Not tested | — |
| Ch10/GS-14 | Scenario | New visual treatment requested | Ch10 §42.3 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-14 | Not tested | — |
| Ch10/GS-15 | Scenario | Equivalent component duplicated | Ch10 §42.3 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-15 | Not tested | — |
| Ch10/GS-16 | Scenario | Shared component defect | Ch10 §42.3 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-16 | Not tested | — |
| Ch10/GS-17 | Scenario | Global token changed | Ch10 §42.3 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-17 | Not tested | — |
| Ch10/GS-18 | Scenario | Deprecated component encountered | Ch10 §42.3 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-18 | Not tested | — |
| Ch10/GS-19 | Scenario | Reuse compromises semantics | Ch10 §42.3 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-19 | Not tested | — |
| Ch10/GS-20 | Scenario | Arabic label expands | Ch10 §42.3 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-20 | Not tested | — |
| Ch10/GS-21 | Scenario | Excessive rounded cards | Ch10 §42.4 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-21 | Not tested | — |
| Ch10/GS-22 | Scenario | Oversized ordinary controls | Ch10 §42.4 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-22 | Not tested | — |
| Ch10/GS-23 | Scenario | Decorative gradient | Ch10 §42.4 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-23 | Not tested | — |
| Ch10/GS-24 | Scenario | Generic marketing headline | Ch10 §42.4 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-24 | Not tested | — |
| Ch10/GS-25 | Scenario | Competing primary actions | Ch10 §42.4 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-25 | Not tested | — |
| Ch10/GS-26 | Scenario | Long Arabic content | Ch10 §42.4 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-26 | Not tested | — |
| Ch10/GS-27 | Scenario | Missing photography | Ch10 §42.4 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-27 | Not tested | — |
| Ch10/GS-28 | Scenario | Essential information removed for aesthetics | Ch10 §42.4 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-28 | Not tested | — |
| Ch10/GS-29 | Scenario | Screen visually attractive but functionality fails | Ch10 §42.5 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-29 | Not tested | — |
| Ch10/GS-30 | Scenario | Accessibility untested | Ch10 §42.5 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-30 | Not tested | — |
| Ch10/GS-31 | Scenario | High quality score with P0 defect | Ch10 §42.5 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-31 | Not tested | — |
| Ch10/GS-32 | Scenario | Defect corrected | Ch10 §42.5 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-32 | Not tested | — |
| Ch10/GS-33 | Scenario | Shared change | Ch10 §42.5 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-33 | Not tested | — |
| Ch10/GS-34 | Scenario | Missing test environment | Ch10 §42.5 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-34 | Not tested | — |
| Ch10/GS-35 | Scenario | Unknown booking outcome | Ch10 §42.5 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-35 | Not tested | — |
| Ch10/GS-36 | Scenario | Incorrect price qualifier | Ch10 §42.5 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-36 | Not tested | — |
| Ch10/GS-37 | Scenario | Local spacing correction | Ch10 §42.6 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-37 | Not tested | — |
| Ch10/GS-38 | Scenario | Shared component enhancement | Ch10 §42.6 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-38 | Not tested | — |
| Ch10/GS-39 | Scenario | Booking journey modification | Ch10 §42.6 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-39 | Not tested | — |
| Ch10/GS-40 | Scenario | Commercial policy modification | Ch10 §42.6 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-40 | Not tested | — |
| Ch10/GS-41 | Scenario | Unrelated functionality modified | Ch10 §42.6 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-41 | Not tested | — |
| Ch10/GS-42 | Scenario | Essential test not executed | Ch10 §42.6 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-42 | Not tested | — |
| Ch10/GS-43 | Scenario | Pilot with critical defect | Ch10 §42.6 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-43 | Not tested | — |
| Ch10/GS-44 | Scenario | Production regression | Ch10 §42.6 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-44 | Not tested | — |
| Ch10/GS-45 | Scenario | Rollback affects confirmed bookings | Ch10 §42.6 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-45 | Not tested | — |
| Ch10/GS-46 | Scenario | Urgent production incident | Ch10 §42.6 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-46 | Not tested | — |
| Ch10/GS-47 | Scenario | Older document version | Ch10 §42.6 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-47 | Not tested | — |
| Ch10/GS-48 | Scenario | Successful deployment | Ch10 §42.6 | Approved | REG-06 Quality | — | — | TST-Ch10-GS-48 | Not tested | — |
| Ch10/G01 | Release gate | Essential functionality works correctly. | Ch10 §24 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/G02 | Release gate | Commercial information is accurate. | Ch10 §24 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/G03 | Release gate | Customer authorization is preserved. | Ch10 §24 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/G04 | Release gate | Booking outcomes are reliable. | Ch10 §24 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/G05 | Release gate | Applicable privacy and security controls are verified. | Ch10 §24 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/G06 | Release gate | Applicable accessibility requirements are satisfied. | Ch10 §24 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/G07 | Release gate | Arabic and English essential functionality is supported. | Ch10 §24 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/G08 | Release gate | Critical customer journeys remain operational. | Ch10 §24 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/G09 | Release gate | No applicable release-blocking defects remain. | Ch10 §24 | Approved | REG-06 Quality | — | — | — | Not tested | — |
| Ch10/G10 | Release gate | Supporting test evidence and approvals are recorded. | Ch10 §24 | Approved | REG-06 Quality | — | — | — | Not tested | — |

