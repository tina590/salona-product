# SALONA | PRODUCT DESIGN CONSTITUTION
# Chapter 01: Design Foundations

Module: 00 — Product Design Constitution · Version: 1.0 · Status: Approved and consolidated · Owner: Salona Product Management · Applicability: All customer-facing digital interfaces

Source: pasted by Tina in the Design Center thread, 2026-12-14. Stored verbatim (tables converted to Markdown).

## 01. Purpose and scope
This chapter establishes the governing design principles for Salona. It defines how the product must communicate information, organize functionality, support customer decisions and facilitate interactions.

These standards apply to all existing and future customer-facing screens, components, user journeys, system states and responsive layouts, regardless of whether they are designed by a human designer, an AI system or a developer.

All subsequent chapters of the Product Design Constitution must comply with these foundations.

This chapter does not establish the final colour palette, typography scale or component dimensions. These specifications will be defined in subsequent chapters.

## 02. Product design philosophy
### 2.1 Governing philosophy
**Functional Minimalism with High Information Efficiency**
Maximum functionality. Minimum complexity. Every element earns its place.

Salona must deliver a product experience that enables customers to complete their intended tasks with minimal visual, cognitive and interaction effort, without sacrificing functionality, information, accessibility or customer control.

The quality of the product must be demonstrated through real-world usability rather than the visual impression of individual screens.

### 2.2 Product design characteristics
| Attribute | Required direction |
|---|---|
| Visual identity | Clean, structured and restrained |
| Design approach | Utility-first |
| Perceived complexity | Low |
| Information density | Adaptive, generally medium to high |
| Brand expression | Controlled and purposeful |
| Navigation | Familiar and predictable |
| Typography | Precise and readable |
| Components | Compact and accessible |
| Communication | Direct and natural |
| Interaction | Efficient and responsive |
| Visual longevity | Independent of temporary design trends |
| Customer experience | Reliable, transparent and coherent |

### 2.3 Design principles
Salona must be:
- Simple without being empty.
- Compact without being crowded.
- Beautiful without being decorative.
- Sophisticated without being complicated.
- Distinctive without being unfamiliar.
- Consistent without being repetitive.
- Functional without feeling mechanical.

Salona must not pursue luxury, futuristic aesthetics, excessive minimalism or visual novelty as independent product objectives.

### 2.4 Design decision hierarchy
When design requirements conflict, decisions must follow this order of priority:

| Priority | Criterion |
|---|---|
| 1 | Functional correctness |
| 2 | Accessibility |
| 3 | Usability |
| 4 | Information clarity |
| 5 | Interaction efficiency |
| 6 | System consistency |
| 7 | Visual quality |
| 8 | Brand expression |
| 9 | Decoration |

Lower-priority considerations must not compromise higher-priority requirements.
Functional correctness and accessibility are both mandatory release requirements.

## 03. Evidence and decision methodology
### 3.1 Evidence classification
Every design standard must have a documented rationale.

| Classification | Definition |
|---|---|
| S — Standard | Recognized technical, platform or accessibility requirement |
| E — Evidence | Supported by established usability or design research |
| D — Design decision | Explicitly approved Salona product or visual decision |
| H — Hypothesis | Assumption requiring customer validation |

A design decision may have more than one classification.

Approved aesthetic preferences must not be represented as universal scientific findings. Similarly, proposed performance targets must not be represented as established industry benchmarks.

### 3.2 Reference foundations
| Reference | Application |
|---|---|
| Nielsen Norman Group | Usability, cognitive effort, visual hierarchy and interaction design |
| Apple Human Interface Guidelines | Mobile interface conventions, accessibility and consistency |
| Google Material Design | Component organization, interaction patterns and design systems |
| Baymard Institute | Marketplace usability, comparison, discovery and conversion |
| WCAG 2.2 | Applicable accessibility requirements |
| W3C Arabic Layout Requirements | Arabic typography, bidirectional text and RTL interfaces |

### 3.3 Design element justification
Every interface element must fulfil at least one of the following purposes:
- Communicate useful information.
- Support a customer task.
- Facilitate an interaction.
- Improve comprehension or navigation.
- Prevent an error.
- Provide necessary feedback.
- Improve accessibility.
- Support an approved product or brand objective.

Elements that fulfil none of these purposes must be removed.

## 04. Governing design rules
### 4.1 Functional design
| ID | Mandatory rule | Basis |
|---|---|---|
| DF-F01 | Prioritize functionality over decoration. | D |
| DF-F02 | Preserve all approved functional requirements regardless of visual complexity. | D |
| DF-F03 | Use familiar interaction patterns unless an alternative provides a demonstrated benefit. | E |
| DF-F04 | Maintain customer control throughout all journeys. | E |
| DF-F05 | Prioritize useful information over promotional content. | D |
| DF-F06 | Reuse established design patterns and components across equivalent tasks. | E + D |
| DF-F07 | Do not introduce features solely to create visual novelty or artificial engagement. | D |
| DF-F08 | Treat accessibility as a foundational requirement, not a later enhancement. | S + D |

### 4.2 Simplicity and visual restraint
| ID | Mandatory rule | Basis |
|---|---|---|
| DF-S01 | Remove visual elements that do not support the current task or an approved objective. | E + D |
| DF-S02 | Use white as the default background in light mode. | D |
| DF-S03 | Introduce supporting neutral surfaces only when they improve functional separation or comprehension. | D |
| DF-S04 | Reserve brand colours for purposeful brand expression, interactions and approved visual treatments. | D |
| DF-S05 | Avoid decorative gradients in functional interface components. | D |
| DF-S06 | Use shadows only when elevation communicates a meaningful relationship. | D |
| DF-S07 | Use borders only when separation, structure or interaction affordance requires them. | D |
| DF-S08 | Prefer natural content organization over unnecessary cards and nested containers. | E + D |
| DF-S09 | Use controlled, component-specific corner radii. | D |
| DF-S10 | Use icons only when they communicate meaning, improve recognition or support navigation. | E + D |
| DF-S11 | Reserve badges for meaningful distinctions and system statuses. | D |
| DF-S12 | Use imagery and illustrations only when they improve communication or serve an approved brand purpose. | D |
| DF-S13 | Use animations primarily for feedback, transitions and spatial understanding. | D |
| DF-S14 | Avoid unnecessary variation in typography, colour, component size and visual styling. | E + D |
| DF-S15 | Use whitespace to establish relationships and separation rather than artificially filling screens. | E + D |

### 4.3 Interaction simplicity
| ID | Mandatory rule | Basis |
|---|---|---|
| DF-I01 | Keep primary and frequently used actions discoverable. | E |
| DF-I02 | Do not require additional interaction to discover essential information. | E |
| DF-I03 | Do not request information already available to the system unless confirmation is necessary. | E |
| DF-I04 | Do not introduce intermediate screens without a functional reason. | D + E |
| DF-I05 | Avoid unnecessary selections, confirmations and interruptions. | E |
| DF-I06 | Preserve relevant customer selections when navigating backwards. | E |
| DF-I07 | Use sensible defaults without restricting customer control. | E |
| DF-I08 | Reveal secondary information progressively when appropriate. | E |
| DF-I09 | Do not hide material prices, conditions, restrictions or commitments. | D + E |
| DF-I10 | Use concise, actionable language to communicate decisions and next steps. | E |
| DF-I11 | Never use misleading emphasis or interaction patterns to pressure customers into unwanted decisions. | D + E |

### 4.4 Visual hierarchy
| ID | Mandatory rule | Basis |
|---|---|---|
| DF-V01 | Establish content priority before creating the visual layout. | E |
| DF-V02 | Make the purpose of every screen immediately identifiable. | E |
| DF-V03 | Distinguish essential information from supporting information. | E |
| DF-V04 | Apply equivalent visual treatment to elements of equivalent importance. | E |
| DF-V05 | Avoid competing elements with equal visual dominance within the same decision area. | E |
| DF-V06 | Use typography as the primary mechanism for establishing information hierarchy. | D |
| DF-V07 | Use size, weight, alignment and positioning before introducing additional colours or decoration. | D + E |
| DF-V08 | Use proximity to establish relationships between information. | E |
| DF-V09 | Maintain greater separation between unrelated content groups. | E |
| DF-V10 | Align comparable information to facilitate scanning and comparison. | E |
| DF-V11 | Position supporting labels close to their corresponding information. | E |
| DF-V12 | Use colour selectively to reinforce importance and system state. | E + D |
| DF-V13 | Never communicate essential meaning through colour alone. | S |
| DF-V14 | Maintain appropriate contrast and readability at every hierarchy level. | S |
| DF-V15 | Preserve a meaningful visual, Arabic and accessible reading order. | S + D |
| DF-V16 | Maintain one visually dominant action per decision area. | D + E |
| DF-V17 | Apply restrained visual treatment to supporting actions. | D |
| DF-V18 | Distinguish destructive actions from constructive actions. | D + E |

### 4.5 Typography and content discipline
| ID | Mandatory rule | Basis |
|---|---|---|
| DF-T01 | Use only approved typography styles and design tokens. | D |
| DF-T02 | Reserve the largest typography styles for genuinely important information. | D |
| DF-T03 | Use regular font weight for standard and supporting content by default. | D |
| DF-T04 | Avoid bold paragraphs, exaggerated headings and unnecessary changes in font weight. | D |
| DF-T05 | Never reduce text below approved readable sizes to fit a container. | S + D |
| DF-T06 | Avoid introductory paragraphs on routine functional screens. | D |
| DF-T07 | Do not repeat screen titles or identical information without a justified purpose. | D |
| DF-T08 | Use concise, specific action labels and descriptions. | E |
| DF-T09 | Avoid unnecessary labels when the associated information is sufficiently clear. | D |
| DF-T10 | Never truncate critical prices, booking details, service attributes or conditions. | D + E |
| DF-T11 | Allow Arabic content to wrap and expand naturally. | S + D |
| DF-T12 | Use progressive disclosure for lengthy secondary content. | E |

### 4.6 Information density and space efficiency
| ID | Mandatory rule | Basis |
|---|---|---|
| DF-D01 | Assign an appropriate information density level to every screen. | D |
| DF-D02 | Maximize useful information rather than total visible content. | D |
| DF-D03 | Avoid unnecessary scrolling caused by oversized elements or inefficient layouts. | E + D |
| DF-D04 | Maintain sufficient separation between unrelated information. | E |
| DF-D05 | Remove redundant padding and decoration before reducing text size. | D |
| DF-D06 | Remove unnecessary containers before removing useful information. | D |
| DF-D07 | Maintain consistent density across equivalent components. | D |
| DF-D08 | Use compact layouts for repeated functional information and comparison tasks. | D |
| DF-D09 | Avoid large or full-width buttons for minor repeated actions. | D |
| DF-D10 | Avoid fixed-height containers that create unnecessary whitespace or content clipping. | D |
| DF-D11 | Keep service prices, durations and related attributes within their corresponding information groups. | D |
| DF-D12 | Do not allow decorative imagery to displace essential functionality. | D |
| DF-D13 | Prioritize useful content within the initial visible screen area. | D + E |
| DF-D14 | Adapt density to device dimensions, content complexity and accessibility settings. | S + D |
| DF-D15 | Use additional screen space to display useful content or improve layout, not automatically enlarge components. | D |
| DF-D16 | Never increase density at the expense of readability, touch accessibility or customer comprehension. | S + D |

### 4.7 Component and system consistency
| ID | Mandatory rule | Basis |
|---|---|---|
| DF-C01 | Use approved shared components rather than independently styling individual screens. | D |
| DF-C02 | Component dimensions must follow the approved design token system. | D |
| DF-C03 | Select the smallest appropriate approved component variant for the task. | D |
| DF-C04 | Distinguish visual component dimensions from interactive touch target dimensions. | S + D |
| DF-C05 | Ensure touch targets satisfy applicable platform requirements and do not overlap. | S |
| DF-C06 | Allow components to expand with longer content and accessibility text settings. | S + D |
| DF-C07 | Do not introduce unapproved typography, colours, shadows, radii or component variants. | D |
| DF-C08 | Preserve functional completeness and consistent behaviour across screen sizes. | D + E |

## 05. Information architecture and visual priority
### 5.1 Semantic information hierarchy
Every screen must organize its information into the following priority levels where applicable.

| Level | Classification | Purpose | Examples |
|---|---|---|---|
| 1 | Primary | Communicate the central purpose or critical information | Screen title, booking status, total price |
| 2 | Secondary | Identify major content sections and decisions | Services, available appointments |
| 3 | Content | Present functional information and available options | Salon names, service names, specialist names |
| 4 | Supporting | Provide contextual information | Location, duration, supporting attributes |
| 5 | Supplementary | Provide additional details | Optional notes, extended descriptions |

These are semantic levels, not five mandatory font sizes.

Information importance must change according to the task. A service price may be supporting information during general discovery but become primary information during booking confirmation.

Critical information must never be assigned insufficient visual prominence.

### 5.2 Action hierarchy
| Action type | Purpose | Visual direction |
|---|---|---|
| Primary | Advances the main customer task | Strongest appropriate emphasis |
| Secondary | Provides a relevant alternative | Controlled visual emphasis |
| Tertiary | Provides supporting functionality | Restrained treatment |
| Destructive | Cancels, removes or reverses an important action | Distinct and deliberate treatment |

Action prominence must reflect the customer's intended task, not the commercial interests of the platform.

### 5.3 Progressive disclosure
Information must be organized into three disclosure levels.

| Level | Treatment | Examples |
|---|---|---|
| Immediate | Visible without additional interaction | Essential information, prices, availability |
| On interest | Available when evaluating an option | Service descriptions, reviews, specialist information |
| On demand | Accessible when specifically requested | Extended biographies, additional amenities |

Material terms, charges and restrictions must be disclosed before the customer commits to a booking, regardless of their usual disclosure level.

## 06. Information density framework
### 6.1 Density classifications
| Density | Purpose | Characteristics |
|---|---|---|
| Low | Focused tasks and critical decisions | Limited content, clear focus and minimal competing actions |
| Medium | Discovery and general product use | Balanced information, imagery and functional controls |
| High | Comparison, selection and management | Compact rows, structured information and efficient scanning |

Medium density is Salona's general default.
Medium-to-high density is preferred for tasks that require customers to compare, select or manage multiple options.
Low density is appropriate when attention should be concentrated on a specific task or system state.

### 6.2 Screen application register
| Screen or flow | Default density | Primary priority | Secondary priority |
|---|---|---|---|
| Splash | Low | Product identity | System readiness |
| Authentication | Low | Authentication task | Instructions |
| OTP verification | Low | Verification | Recovery options |
| Homepage | Medium | Discovery and search | Relevant recommendations |
| Search results | Medium–high | Matching results | Comparison attributes |
| Salon listings | Medium–high | Salon identity | Price, rating and availability |
| Salon profile | Medium | Salon identity and services | Reviews and specialists |
| Specialist profile | Medium | Identity and expertise | Availability and relevant reviews |
| Service list | High | Services, prices and duration | Variants and descriptions |
| Service details | Medium | Selected service | Options and conditions |
| Specialist selection | Medium–high | Available specialists | Expertise and availability |
| Date selection | High | Available dates | Calendar context |
| Time selection | High | Available time slots | Appointment context |
| Booking summary | Medium–high | Selected services and total | Booking and payment conditions |
| Booking confirmation | Low | Booking status and appointment | Management actions |
| Upcoming appointments | Medium–high | Upcoming booking details | Management actions |
| Booking history | High | Historical appointments | Relevant actions |
| Favourites | Medium–high | Saved options | Availability and attributes |
| Notifications | High | Recent updates | Related actions |
| Account settings | High | Functional settings | Supporting information |
| Error recovery | Low | Problem and recovery action | Relevant explanation |

The final composition of each screen must also comply with its approved functional product module.

### 6.3 Initial viewport requirements
The initial visible area of a screen must prioritize the customer's current task.

Discovery screens must prioritize search and relevant results. Listing screens must expose sufficient comparison information. Booking screens must communicate the current selection and next required decision. Management screens must prioritize the most relevant upcoming appointments or actions.

Large promotional banners, decorative introductions and unnecessary welcome messages must not displace essential functionality.

Scrolling is permitted and expected when it exposes additional meaningful information.

### 6.4 Responsive density
Layouts must respond to device dimensions and customer accessibility preferences.

| Context | Required behaviour |
|---|---|
| Small mobile screens | Preserve essential information and allow natural content wrapping. |
| Standard mobile screens | Use the approved default density. |
| Large mobile screens | Display additional useful information or improve composition. |
| Tablets | Adapt column structure and available content area. |
| Enlarged text | Allow components to expand and content to reflow. |
| Landscape | Preserve functional access where orientation is supported. |

## 07. Component composition principles
### 7.1 Preferred content treatments
The choice of container must be determined by the information relationship and customer task.

| Content type | Preferred composition |
|---|---|
| Appointment details | Aligned information rows |
| Service list | Compact list with meaningful separators |
| Salon discovery | Image-led listings or cards |
| Account settings | Standard functional rows |
| Pricing breakdown | Aligned labels and values |
| Booking confirmation | Structured information sections |
| Important warning | Distinct functional treatment |
| Specialist profiles | Consistent image-led components |
| Promotional offer | Controlled promotional container |
| Form fields | Direct placement within the page layout |

Cards, borders and containers are permitted when they create genuine organizational or interaction value.
Nested containers without a clear functional purpose are prohibited.

### 7.2 Preliminary component dimensions
The following dimensions establish the intended compact-to-medium visual direction. They remain preliminary until the relevant typography, layout and component chapters are finalized.

| Component | Preliminary dimension |
|---|---|
| Standard list row | 48–56 |
| Service selection row | 64–80 |
| Settings row | 48–56 |
| Search field | 44–48 |
| Small button visual height | 32–36 |
| Standard button visual height | 40–44 |
| Primary booking button | 48 |
| Input field | 48–52 |
| Filter chip visual height | 32–36 |
| Standard icon | 20–24 |
| Screen horizontal margin | 16–20 |
| Related element spacing | 4–8 |
| Section spacing | 24–32 |

Dimensions are logical design units and must be implemented using the appropriate platform units.
Visual dimensions must not be confused with interactive dimensions. A visually compact control may have a larger interactive touch area.
The intended minimum touch target is 44 × 44 points on iOS and 48 × 48 dp on Android, consistent with the respective platform recommendations.
Adjacent interactive areas must not overlap.

### 7.3 Marketplace information efficiency
Salon listings must provide enough information for customers to evaluate whether an option is relevant before opening its full profile.

| Attribute | Requirement |
|---|---|
| Salon name | Essential |
| Representative photograph | Essential when available |
| Location | Essential |
| Rating and review count | Display when available |
| Distance | Conditional on location access |
| Relevant pricing | Display when available |
| Appointment availability | Display when reliably known |
| Promotional description | Optional |
| Extended amenities | Secondary |
| Full biography | Profile-level information |

Service listings must prioritize service names, relevant pricing, duration and selection availability.
All displayed information must comply with the approved pricing, discovery and booking modules.
Missing ratings, prices or availability must never be fabricated.

## 08. Prohibited design patterns
The following patterns are prohibited unless a documented functional exception has been approved.

| Category | Prohibited pattern |
|---|---|
| Typography | Exaggerated headings, excessive bold text and inconsistent font styles |
| Colours | Random page-specific colours and unnecessary gradients |
| Backgrounds | Decorative shapes, glowing effects and unrelated background treatments |
| Containers | Unnecessary cards and repeated nested containers |
| Components | Oversized buttons, uncontrolled dimensions and excessive pill shapes |
| Icons | Decorative icons beside every label |
| Spacing | Excessive padding or whitespace without functional value |
| Imagery | Oversized decorative imagery that displaces useful content |
| Promotion | Promotional banners that obstruct primary customer tasks |
| Content | Repetitive descriptions and generic AI-generated marketing copy |
| Interaction | Unnecessary questionnaires, confirmations and intermediate screens |
| Navigation | Hidden primary actions and inconsistent interaction patterns |
| Hierarchy | Multiple competing primary actions and indistinguishable content priorities |
| Accessibility | Tiny text, overlapping touch targets and inaccessible contrast |
| Layout | Fixed-height content areas that clip essential information |
| Transparency | Hidden prices, conditions or service restrictions |
| System behaviour | Artificial loading delays and unnecessary animations |
| Data integrity | Fabricated availability, ratings, prices or customer information |
| Consistency | Unapproved screen-specific styling and component variants |
| Customer control | Manipulative interactions and misleading visual emphasis |

### 8.1 Prohibited design instructions
The following phrases must not be used as standalone design requirements:
- Make it premium.
- Make it luxurious.
- Make it futuristic.
- Make it trendy.
- Make it look expensive.
- Make it visually impressive.
- Make it more AI-powered.

Any aesthetic objective must be translated into specific design requirements, component specifications or measurable usability criteria.

## 09. Quality assurance and acceptance
### 9.1 Consolidated design acceptance checklist
Every new or modified screen must be reviewed against the following requirements.

| ID | Acceptance criterion |
|---|---|
| QA-01 | The screen has a clearly defined customer task and functional purpose. |
| QA-02 | All approved functional requirements remain intact. |
| QA-03 | Every interface element has a meaningful purpose. |
| QA-04 | The screen follows the approved visual and component system. |
| QA-05 | Essential information is immediately discoverable at the appropriate decision point. |
| QA-06 | The content hierarchy is clear and documented. |
| QA-07 | The primary action is distinguishable from supporting actions. |
| QA-08 | Secondary information is progressively disclosed where appropriate. |
| QA-09 | Related information is visually grouped and consistently aligned. |
| QA-10 | Unnecessary containers, padding and decoration have been removed. |
| QA-11 | The screen uses an appropriate information density level. |
| QA-12 | The initial visible area contains useful information or functional controls. |
| QA-13 | Repeated components use efficient and consistent layouts. |
| QA-14 | No unnecessary interaction steps or repeated information requests exist. |
| QA-15 | Customer selections and control are preserved throughout the journey. |
| QA-16 | Essential prices, conditions and booking information remain transparent. |
| QA-17 | Text meets applicable readability and contrast requirements. |
| QA-18 | Arabic content and bidirectional text render correctly. |
| QA-19 | Visual and accessible reading orders are meaningful. |
| QA-20 | Touch targets meet applicable platform requirements and do not overlap. |
| QA-21 | Colour is not the sole means of communicating essential information. |
| QA-22 | Critical information is not clipped or truncated. |
| QA-23 | Layouts adapt appropriately to screen dimensions and enlarged text. |
| QA-24 | No unapproved design tokens or component variants are present. |
| QA-25 | Applicable accessibility and functional requirements pass verification. |
| QA-26 | Any design exception is documented and explicitly approved. |
| QA-27 | Customers can understand the screen, locate essential information and complete the intended task. |

All applicable criteria must pass before release.
A requirement may be marked not applicable only when a documented rationale is provided.
Critical accessibility, functional correctness, pricing transparency and booking integrity failures must block release.

### 9.2 Product usability targets
The following are Salona's proposed internal testing targets. They must be validated using representative customers and realistic product tasks.

| Measurement | Target |
|---|---|
| Correct identification of screen purpose | ≥ 95% |
| Correct identification of the next action | ≥ 95% |
| Successful location of essential information | ≥ 95% |
| Successful task completion without assistance | ≥ 90% |
| Successful first-time booking without assistance | ≥ 90% |
| Successful service comparison without unnecessary navigation | ≥ 90% |
| Time to book a known salon and service | ≤ 60 seconds |
| Single Ease Question score | ≥ 6/7 |
| Required information completeness | 100% |
| Approved design token compliance | 100% |
| Applicable accessibility requirements passed | 100% |
| Observed critical booking errors | 0 |
| Observed critical information omissions | 0 |
| Critical text clipping | 0 |
| Overlapping touch targets | 0 |
| Critical Arabic or RTL defects | 0 |
| Unapproved design deviations | 0 |

Unnecessary scrolling and interaction steps must also be measured against the previous design baseline.
These targets are internal quality objectives, not scientifically established industry benchmarks or claims of current product performance.

### 9.3 Validation methodology
Design validation must include:
- Design system and component inspection.
- Functional journey testing.
- Arabic and RTL testing.
- Accessibility testing.
- Responsive layout testing.
- Representative customer usability testing.
- Comparison against previous design baselines where available.

Visual inspection alone is insufficient to establish usability.

## 10. Implementation instructions
### 10.1 Mandatory workflow
All designers, developers and AI systems working on Salona must follow this sequence when creating or modifying a screen.

| Step | Required activity |
|---|---|
| 1 | Identify the approved functional module and customer task. |
| 2 | Identify all essential information and functional requirements. |
| 3 | Establish the information priority and appropriate density level. |
| 4 | Determine the primary, secondary and supporting actions. |
| 5 | Select approved design tokens and reusable components. |
| 6 | Establish the minimum necessary interface structure. |
| 7 | Remove redundant content, decoration and interactions. |
| 8 | Validate Arabic content, responsive behaviour and accessibility. |
| 9 | Verify functional completeness and customer control. |
| 10 | Conduct the consolidated design acceptance audit. |
| 11 | Document unresolved issues and proposed exceptions. |
| 12 | Obtain approval for any deviation before implementation. |

### 10.2 AI implementation restrictions
AI systems must not:
- Independently redefine Salona's design philosophy.
- Override approved business or functional decisions.
- Invent new colours, typography styles or component dimensions.
- Introduce unnecessary features, screens or interaction steps.
- Replace approved components with unrelated design patterns.
- Remove essential information to achieve aesthetic simplicity.
- Generate fictional customer data, availability, ratings or prices.
- Declare usability validation complete without actual supporting evidence.

Where a required design specification has not yet been approved, the AI system must identify it as an unresolved design decision rather than silently establish a permanent standard.

### 10.3 Conflict resolution
When a proposed design conflicts with this constitution, the designer or developer must identify:

| Field | Required information |
|---|---|
| Reference | Affected design rule |
| Conflict | Description of the issue |
| Reason | Why the existing standard cannot be followed |
| Alternative | Proposed implementation |
| Impact | Usability, accessibility, functionality and consistency implications |
| Approval | Explicit decision from the product owner |

An exception approved for one screen does not automatically become a universal design rule.

## 11. Research reference register
| Reference | Source |
|---|---|
| R-01 | Nielsen Norman Group — Usability Heuristics: https://www.nngroup.com/articles/ten-usability-heuristics/ |
| R-02 | Nielsen Norman Group — Visual Design Principles: https://www.nngroup.com/articles/principles-visual-design/ |
| R-03 | Nielsen Norman Group — Progressive Disclosure: https://www.nngroup.com/articles/progressive-disclosure/ |
| R-04 | Nielsen Norman Group — Usability Introduction: https://www.nngroup.com/articles/usability-101-introduction-to-usability/ |
| R-05 | Apple Human Interface Guidelines: https://developer.apple.com/design/human-interface-guidelines/ |
| R-06 | Google Material Design: https://m3.material.io/ |
| R-07 | Baymard Institute — UX Research: https://baymard.com/research |
| R-08 | W3C — WCAG 2.2: https://www.w3.org/TR/WCAG22/ |
| R-09 | W3C — Arabic Layout Requirements: https://www.w3.org/International/alreq/ |

These references support the governing usability, accessibility, localization and design principles. Salona-specific visual choices and numerical targets remain explicitly classified as product decisions or validation hypotheses.

## 12. Decision register
| Decision reference | Approved standard | Status |
|---|---|---|
| DF-01 | Functional Minimalism with High Information Efficiency | Approved |
| DF-02 | Simplicity and visual restraint | Approved |
| DF-03 | Controlled visual and information hierarchy | Approved |
| DF-04 | Adaptive information density and efficient component composition | Approved |

### 12.1 Specifications deferred to subsequent chapters
| Specification | Responsible chapter |
|---|---|
| Final brand colour palette and semantic colours | Chapter 02 |
| Background and surface colour tokens | Chapter 02 |
| Borders, shadows and corner radii | Chapter 02 |
| Photography and imagery standards | Chapter 02 |
| Arabic and English font families | Chapter 03 |
| Final typography scale and line heights | Chapter 03 |
| Content length and UX writing standards | Chapter 03 |
| Final spacing, grid and layout tokens | Chapter 04 |
| Final component dimensions and variants | Chapter 05 |
| Navigation and detailed interaction patterns | Chapter 06 |
| Animation and system states | Chapter 07 |
| Detailed accessibility and localization requirements | Chapter 08 |
| Marketplace, booking and retention experience | Chapter 09 |
| Design system governance and release approval | Chapter 10 |

## 13. Final governing statement
Salona's design system exists to make a functionally complete product feel natural, clear, efficient and predictable.

Every design decision must contribute to customer understanding, task completion, accessibility, consistency or trust.

The product must never sacrifice functionality for simplicity, readability for density, clarity for creativity or usability for visual appearance.

All future Salona design work must comply with this chapter unless an explicit exception has been approved.

End of Chapter 01 — Design Foundations.
