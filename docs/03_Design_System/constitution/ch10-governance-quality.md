# SALONA | PRODUCT DESIGN CONSTITUTION

# Chapter 10: Design Governance & Quality

**Module:** 00 — Product Design Constitution  
**Version:** 1.0.0  
**Status:** Approved and consolidated  
**Dependencies:** Chapters 01–09  
**Owner:** Salona Product Management  
**Applicability:** All Salona design, development, implementation, testing and release activities

---

# 01. Purpose and scope

This chapter establishes the permanent governance architecture for designing, implementing, reviewing, maintaining and evolving Salona.

Every screen must belong to the same product architecture, regardless of whether it is created by a human designer, developer, Claude or another AI implementation tool.

The chapter protects previously approved product decisions while allowing controlled improvements.

It governs:

- Design system ownership.
- Authoritative product documentation.
- Design tokens.
- Shared components.
- Screen production.
- Functional implementation.
- Design consistency.
- Product craft.
- Anti-generic and anti-AI design standards.
- Quality assurance.
- Acceptance criteria.
- Defect management.
- Version control.
- Change management.
- Regression testing.
- Release approval.
- Production monitoring.
- Continuous improvement.

The objective is not to prevent Salona from evolving. The objective is to ensure that every improvement strengthens the product without creating unnecessary complexity, inconsistency or functional regression.

---

# 02. Approved governance systems

## 2.1 Governing systems

| Reference | System | Governing principle |
|---|---|---|
| DG-01 | Single Source of Truth System | One authoritative product design architecture. |
| DG-02 | Specification-Driven Design System | Understand requirements before designing or implementing. |
| DG-03 | Component-First Architecture | Reuse existing components before creating new ones. |
| DG-04 | Human-Centred Product Craft Standard | Produce intentional, refined consumer interfaces. |
| DG-05 | Evidence-Based Quality Assurance System | Verify quality through actual evidence. |
| DG-06 | Controlled Product Evolution System | Improve the product through governed changes. |

## 2.2 Fundamental governance principles

Salona must maintain:

1. One coherent product identity.
2. Centralized design standards.
3. Shared component architecture.
4. Traceable approved decisions.
5. Clear separation between design and business logic.
6. Controlled implementation scope.
7. Evidence-based quality assessment.
8. Explicit approval of material changes.
9. Reliable release processes.
10. Continuous improvement without design drift.

---

# 03. Single source of truth

## 3.1 Master product documentation architecture

| Documentation | Governing responsibility |
|---|---|
| Module 00: Product Design Constitution | Universal visual, UX, interaction and accessibility standards |
| Functional Blueprint | Features, business logic and operational requirements |
| Design Token Registry | Approved reusable visual values |
| Component Registry | Shared interface components |
| Screen Registry | Inventory of product screens |
| Screen Specifications | Individual screen requirements |
| Journey Registry | Customer journeys and dependencies |
| Decision Register | Approved product and design decisions |
| Localization Registry | Approved Arabic and English terminology |
| Scenario Register | Required behaviour under applicable conditions |
| QA Register | Acceptance criteria and test evidence |
| Defect Register | Identified implementation problems |
| Change Register | Approved modifications |
| Exception Register | Justified deviations |
| Release Register | Approved product releases |

Every screen specification must reference its applicable governing documents rather than unnecessarily duplicate them.

## 3.2 Design Constitution register

| Chapter | Governing responsibility |
|---|---|
| 01 | Design Foundations |
| 02 | Visual Identity |
| 03 | Typography & Content |
| 04 | Layout & Spacing |
| 05 | Component Design |
| 06 | Navigation & UX |
| 07 | Interaction & System States |
| 08 | Arabic & Accessibility |
| 09 | Product Experience |
| 10 | Design Governance & Quality |

All relevant chapters apply to new screens and modifications.

## 3.3 Functional and design authority

The Product Design Constitution governs how Salona looks, feels and communicates.

The Functional Blueprint governs what Salona does.

| Decision | Authoritative reference |
|---|---|
| Booking eligibility | Functional Blueprint |
| Booking transaction states | Functional Blueprint and Chapter 07 |
| Primary button appearance | Chapters 02 and 05 |
| Service pricing | Approved pricing specification |
| Price presentation | Chapters 03, 08 and 09 |
| Cancellation eligibility | Approved cancellation policy |
| Cancellation presentation | Chapters 05, 07 and 09 |
| Navigation structure | Chapter 06 and approved functional journeys |
| Arabic formatting | Chapter 08 |
| Screen completion | Chapter 10 and QA Register |

Neither document may independently overwrite responsibilities belonging to the other.

## 3.4 Conflict resolution

Conflicting requirements must be resolved according to their subject, authority and customer impact.

The governing priorities are:

1. Applicable legal, privacy and security requirements.
2. Functional correctness and transactional integrity.
3. Informed customer authorization.
4. Accessibility.
5. Approved Product Design Constitution.
6. Approved design tokens and shared components.
7. Approved screen-specific requirements.
8. Individual design preferences.

If an actual conflict remains unresolved, document it and refer it to the responsible decision owner.

AI implementation tools must not silently resolve material conflicts.

---

# 04. Design token governance

## 4.1 Centralized token architecture

Salona must maintain a centralized registry of approved design values.

| Token family | Governing chapter |
|---|---|
| Colours | Chapter 02 |
| Typography | Chapter 03 |
| Spacing | Chapter 04 |
| Grid and layout | Chapter 04 |
| Border | Chapters 02 and 05 |
| Radius | Chapters 02 and 05 |
| Elevation | Chapter 02 |
| Component dimensions | Chapter 05 |
| Iconography | Chapter 05 |
| Motion | Chapter 07 |
| Accessibility | Chapter 08 |
| Localization | Chapter 08 |

## 4.2 Three-level token system

| Level | Purpose | Example |
|---|---|---|
| Primitive | Underlying approved value | neutral-900: #171717 |
| Semantic | Functional meaning | action-primary |
| Component | Specific reusable application | button-primary-background |

Component tokens should reference semantic tokens, which should reference approved primitive values where appropriate.

## 4.3 Representative approved values

| Property | Approved reference |
|---|---|
| Default canvas | #FFFFFF |
| Neutral surface | #F5F5F5 |
| Decorative divider | #E5E5E5 |
| Primary text | #171717 |
| Body text | #404040 |
| Secondary text | #525252 |
| Primary action | #171717 |
| Standard button radius | 8 logical units |
| Standard primary button height | 48 logical units |
| Arabic typeface | IBM Plex Sans Arabic |
| English typeface | IBM Plex Sans |

This table is a representative reference, not a replacement for the complete approved token registry.

## 4.4 Token implementation policy

Individual screens must not independently introduce:

- Arbitrary colours.
- Random font sizes.
- Unapproved fonts.
- Independent button dimensions.
- Arbitrary corner radii.
- Screen-specific shadows.
- Unapproved spacing values.
- Independent motion durations.
- Competing icon systems.

Raw values may be used within the central token definitions or justified content-specific calculations.

## 4.5 Token change policy

A change to a shared token requires:

1. Identification of the current approved value.
2. Justification for the proposed modification.
3. Identification of affected components.
4. Identification of affected screens.
5. Accessibility impact assessment.
6. Relevant visual and functional regression testing.
7. Appropriate approval.
8. Version update.

A local styling problem must not automatically justify changing a global token.

---

# 05. Documentation and project organization

## 5.1 Recommended master project structure

| Directory | Responsibility |
|---|---|
| 00_Product_Design_Constitution | Ten governing design chapters |
| 01_Functional_Blueprint | Approved functional modules and decisions |
| 02_Design_System | Tokens, components, icons and localization |
| 03_Screen_Specifications | Screen register and individual specifications |
| 04_Journeys_and_Flows | Navigation and customer journey architecture |
| 05_Design_Assets | Approved brand assets, photography and fonts |
| 06_Quality_Assurance | Audits, scenarios, defects and test evidence |
| 07_Governance | Changes, decisions, exceptions and releases |
| 08_Archive | Superseded specifications and rejected concepts |

Existing approved identifiers and files must be preserved during migration.

This structure represents the logical organization of product documentation. It does not require unnecessary physical folders or duplicate documents.

## 5.2 Document classification

| Status | Meaning |
|---|---|
| Draft | Work in progress |
| Proposed | Ready for review |
| Approved | Authoritative current direction |
| Implemented | Applied to a relevant product build |
| Verified | Tested with supporting evidence |
| Superseded | Replaced by an approved newer version |
| Rejected | Not approved for implementation |
| Archived | Retained for historical reference |

An approved document is not automatically an implemented or verified document.

## 5.3 Decision classification

| Code | Classification |
|---|---|
| S | External standard |
| E | Supporting evidence |
| D | Approved design or product decision |
| H | Hypothesis requiring validation |

Hypotheses must not be presented as verified customer behaviour or automatically converted into permanent requirements.

## 5.4 Decision register

Each material decision must include:

| Field | Required information |
|---|---|
| Decision ID | Stable identifier |
| Subject | Decision being governed |
| Governing reference | Authoritative document |
| Decision | Approved or proposed direction |
| Classification | S, E, D or H |
| Rationale | Reason for the decision |
| Status | Current approval status |
| Owner | Responsible decision authority |
| Dependencies | Related components and functionality |
| Validation | Required supporting evidence |
| Version | Applicable specification version |
| Superseded decision | Previous decision where applicable |

Existing decision identifiers must be retained.

---

# 06. Governance ownership

## 6.1 Responsibilities

| Role | Responsibility |
|---|---|
| Product owner | Approve material product and design decisions |
| Design system owner | Maintain design standards, tokens and components |
| UX designer | Apply approved journey and interaction architecture |
| UI designer | Apply approved visual standards |
| Developer | Implement approved functionality |
| QA evaluator | Verify implementation and document defects |
| Localization reviewer | Verify Arabic and English content |
| Accessibility evaluator | Verify applicable accessibility requirements |
| Security and privacy owner | Review applicable data and authorization controls |
| Release owner | Coordinate authorized release |
| AI implementation tool | Follow approved requirements and disclose unresolved dependencies |

During Salona's founding stage, one person may perform several responsibilities.

However, responsibility and approval authority must remain clear.

AI-generated suggestions do not become approved product decisions merely because they have been generated or implemented.

## 6.2 Locked and flexible standards

| Category | Governance treatment |
|---|---|
| Design philosophy | Governing standard |
| Core colour roles | Controlled approval |
| Typography | Controlled approval |
| Component architecture | Shared governance |
| Accessibility | Mandatory applicable requirements |
| Functional business logic | Approved functional specification |
| Screen composition | Flexible within approved standards |
| Content hierarchy | Context-dependent |
| Photography | Flexible within approved image policy |
| Seasonal content | Controlled flexibility |
| Experimental design | Isolated and evaluated |
| New features | Product approval |

## 6.3 Exceptions

A justified exception must document:

- Applicable governing requirement.
- Reason an exception is necessary.
- Affected screen or component.
- Customer benefit.
- Accessibility and functional impact.
- Scope and duration.
- Required approval.
- Required verification.
- Whether the exception is temporary or permanent.

An exception for one screen must not automatically become a global design standard.

---

# 07. Screen production workflow

## 7.1 Approved methodology

Salona uses a Specification-Driven Design System.

| Stage | Required activity |
|---:|---|
| 01 | Load authoritative context |
| 02 | Analyze functional requirements |
| 03 | Establish customer journeys |
| 04 | Prepare screen specifications |
| 05 | Establish low-fidelity structure |
| 06 | Apply high-fidelity visual standards |
| 07 | Prototype relevant interactions |
| 08 | Implement approved functionality |
| 09 | Conduct applicable quality assurance |
| 10 | Record approval and verification |

Workflow complexity must remain proportionate to the requested task.

## 7.2 Task-specific workflow

| Task | Required process |
|---|---|
| Spelling correction | Content correction and verification |
| Spacing correction | Token and layout review |
| Shared component correction | Component review and regression testing |
| New screen | Complete applicable screen production workflow |
| Existing screen redesign | Existing implementation audit and design review |
| New customer journey | Functional and navigation architecture |
| New feature | Product approval before implementation |
| Global design system change | Formal change governance |

## 7.3 Context loading

Before substantial design or implementation, identify:

- Relevant functional module.
- Applicable approved decisions.
- Relevant Design Constitution chapters.
- Existing screen identities.
- Existing journey architecture.
- Approved tokens.
- Existing components.
- Applicable localization resources.
- Current implementation where available.
- Acceptance criteria.
- Outstanding decisions.
- Potential conflicts.

AI tools must not rely solely on screenshots to infer Salona's design system.

## 7.4 Functional analysis

Every screen must establish:

| Question | Required answer |
|---|---|
| Who uses the screen? | Authorized role |
| Why are they here? | Customer objective |
| What can they do? | Approved functionality |
| What information is required? | Relevant content and data |
| What decisions are necessary? | Required customer choices |
| What is the main action? | Intended functional outcome |
| What happens next? | Applicable navigation or system response |
| What can go wrong? | Relevant exceptional conditions |
| What must be preserved? | Eligible customer context |

## 7.5 Journey architecture

Every applicable screen must identify:

- Approved entry points.
- Previous destinations.
- Forward actions.
- Back behaviour.
- Close behaviour.
- Authentication requirements.
- Conditional steps.
- Relevant interruptions.
- Recovery destinations.
- Actual transactional outcomes.

Screens must not be designed as isolated visual compositions when their functionality depends on other destinations.

## 7.6 Screen classification

| Type | Examples |
|---|---|
| Root | Homepage, Explore, Bookings, Account |
| Collection | Search results, categories, favourites |
| Entity | Salon profile, specialist profile |
| Focused task | Service and appointment selection |
| Form | Registration, authentication, account editing |
| Review | Booking summary and commercial review |
| Outcome | Confirmed booking and request submission |
| Supporting | Policies, help and settings |
| Temporary interface | Dialogs, filters and contextual sheets |

The screen type determines its appropriate layout, navigation, density and interaction structure.

---

# 08. Master screen specification

Every substantial Salona screen must have an applicable standardized specification.

## 8.1 Screen identity

| Field | Requirement |
|---|---|
| Screen ID | Existing approved identifier |
| Screen name | English name |
| Arabic name | Approved Arabic name |
| Functional module | Governing specification |
| User role | Authorized user |
| Classification | Approved screen type |
| Version | Current specification version |
| Status | Current approval status |

## 8.2 Customer objective

Document:

- Primary customer objective.
- Problem addressed.
- Intended customer outcome.
- Required customer decisions.
- Relevant functional requirements.

## 8.3 Navigation specification

Document:

- Entry points.
- Previous destinations.
- Primary next destination.
- Secondary destinations.
- Back behaviour.
- Close behaviour.
- Authentication.
- Relevant recovery paths.

## 8.4 Functional requirements

Document:

- Applicable requirement IDs.
- Business rules.
- Eligibility.
- Dependencies.
- Required actions.
- Conditional behaviour.
- Outstanding decisions.

## 8.5 Information architecture

Document:

- Page title.
- Primary information.
- Supporting information.
- Conditional content.
- Relevant commercial conditions.
- Arabic content.
- English content.

## 8.6 Layout architecture

Document:

- Header.
- Main content.
- Content grouping.
- Scroll behaviour.
- Fixed regions.
- Primary action region.
- Secondary actions.
- Responsive behaviour.
- Applicable safe areas and keyboard requirements.

## 8.7 Component inventory

For every applicable component, identify:

- Component ID.
- Existing component reference.
- Approved variant.
- Approved size.
- Actual content.
- Required data.
- Applicable states.
- Interaction.
- Accessibility requirements.

## 8.8 Data specification

Document:

- Required fields.
- Authoritative sources.
- Optional information.
- Missing information behaviour.
- Data freshness.
- Authorization.
- Relevant privacy requirements.

## 8.9 System states

Identify applicable:

- Default.
- Loading.
- Empty.
- Partial data.
- Selected.
- Disabled.
- Validation error.
- Retrieval failure.
- Processing.
- Pending.
- Verified success.
- Verified failure.
- Unknown outcome.
- Recovery.

Do not invent irrelevant states merely to complete a template.

## 8.10 Localization and accessibility

Document:

- Arabic RTL behaviour.
- English LTR behaviour.
- Mixed-language content.
- Accessible names.
- Roles and states.
- Interaction target dimensions.
- Focus management.
- Screen-reader order.
- Enlarged text behaviour.
- Applicable gesture alternatives.

## 8.11 Analytics

Document:

- Applicable approved event IDs.
- Relevant event properties.
- Customer outcome measurements.
- Privacy requirements.

## 8.12 Testing and verification

Document:

- Functional acceptance criteria.
- Design rules.
- Accessibility criteria.
- Required scenarios.
- Relevant test environments.
- Regression scope.
- Actual testing results.
- Outstanding limitations.

## 8.13 Dependencies and approval

Document:

- Approved exceptions.
- Unresolved decisions.
- Technical dependencies.
- Implementation limitations.
- Responsible owner.
- Approval status.
- Verification status.

---

# 09. Screen design standards

## 9.1 Structure before styling

Substantial new screen design must establish information hierarchy before decorative or high-fidelity treatment.

Wireframes should determine:

- Customer objective.
- Main content.
- Required information.
- Customer decisions.
- Navigation.
- Primary action.
- Supporting actions.
- Relevant state behaviour.
- Content grouping.

A visually attractive interface must not compensate for weak information architecture.

## 9.2 High-fidelity design

High-fidelity design must apply:

| Layer | Governing reference |
|---|---|
| Visual identity | Chapter 02 |
| Typography | Chapter 03 |
| Spacing and layout | Chapter 04 |
| Component geometry | Chapter 05 |
| Navigation | Chapter 06 |
| Interaction and states | Chapter 07 |
| Localization and accessibility | Chapter 08 |
| Customer experience | Chapter 09 |

High-fidelity design is the application of approved standards, not permission to reinvent the product identity.

## 9.3 Screen anatomy

Applicable screen regions include:

| Region | Responsibility |
|---|---|
| Header | Navigation and screen identity |
| Primary content | Main customer information |
| Supporting content | Relevant additional information |
| Flexible content region | Adaptive scrolling and content layout |
| Action region | Primary commitment or next action |

Not every screen requires all five regions.

## 9.4 Prototyping

Interactive prototypes should demonstrate applicable:

- Navigation.
- Selection.
- Editing.
- Validation.
- Conditional content.
- Modal behaviour.
- Back navigation.
- Context preservation.
- Commercial changes.
- Recovery.
- Accessible interaction.

Prototype approval does not establish production functionality.

---

# 10. Component-first architecture

## 10.1 Shared component hierarchy

| Level | Classification |
|---|---|
| C01 | Design foundations |
| C02 | Basic components |
| C03 | Selection components |
| C04 | Content components |
| C05 | Navigation components |
| C06 | Transaction components |
| C07 | Temporary interfaces |
| C08 | System-state components |
| C09 | Screen templates |

This organizational hierarchy does not replace existing component identifiers.

## 10.2 Component reuse sequence

Whenever a screen requires an interface element:

1. Inspect existing approved components.
2. Reuse an appropriate component if available.
3. Use an approved variant where necessary.
4. Compose existing components when suitable.
5. Propose an extension if an actual requirement remains unsupported.
6. Create a new component only when justified.

New components must solve genuine functional requirements.

## 10.3 Component families

| Family | Examples |
|---|---|
| Actions | Primary, secondary, tertiary, destructive and text actions |
| Inputs | Text, search, phone, OTP and selection fields |
| Selection | Chips, checkbox, radio and toggle |
| Discovery | Salon listing, category and search result |
| Services | Service row and configuration |
| Specialists | Specialist row and selection |
| Navigation | Headers and bottom navigation |
| Scheduling | Date selectors and appointment slots |
| Commercial | Price presentation and booking summaries |
| Booking | Upcoming booking and history components |
| Reviews | Rating and review presentation |
| Temporary UI | Bottom sheet, dialog and popover |
| System feedback | Loading, empty, error and outcome states |

The complete approved component registry in Chapter 05 remains authoritative.

## 10.4 Component variation policy

| Variation | Approved mechanism |
|---|---|
| Different content | Content property |
| Different priority | Visual variant |
| Different dimensions | Approved size |
| Different icon | Approved icon property |
| Different selected behaviour | Applicable state |
| Different width | Approved layout configuration |
| Different action | Functional event handler |
| Fundamentally different semantics | Review need for distinct component |

Equivalent visual elements should not be independently implemented merely because their labels differ.

## 10.5 Controlled component customization

Components may allow flexible:

- Content.
- Labels.
- Supporting information.
- Data.
- Icons from approved library.
- Functional actions.
- Approved variants.
- Approved sizes.
- Applicable width and alignment.

Components must not allow uncontrolled changes to:

- Colour roles.
- Typography.
- Corner radius.
- Elevation.
- Motion.
- Interaction semantics.
- Accessibility requirements.

## 10.6 Component state governance

Applicable component states must be implemented consistently:

- Default.
- Pressed.
- Focused.
- Selected.
- Disabled.
- Loading.
- Error.
- Expanded.
- Other approved functional states.

Screens must not independently recreate shared state behaviour.

## 10.7 Composite components

Composite components should reuse approved basic components.

For example, a booking card may combine:

- Status indicator.
- Heading.
- Supporting information.
- Price presentation.
- Divider.
- Relevant actions.

Composite components inherit applicable standards from their underlying components.

## 10.8 Shared screen templates

| Template | Applicable destinations |
|---|---|
| Collection | Search, favourites and booking history |
| Entity | Salon and specialist profiles |
| Form | Registration and account editing |
| Focused selection | Service, specialist and appointment selection |
| Transaction review | Booking and commercial review |
| Outcome | Confirmed booking and request submission |
| Settings | Account preferences |
| Supporting content | Policies and help |
| Temporary interface | Filters and confirmations |

Templates govern reusable structure without forcing unrelated content into identical compositions.

---

# 11. Component documentation and lifecycle

## 11.1 Component specification

Every substantial shared component should document:

| Field | Required information |
|---|---|
| Component ID | Stable identifier |
| Name | Approved name |
| Family | Applicable classification |
| Purpose | Functional responsibility |
| Anatomy | Required and optional elements |
| Tokens | Approved visual values |
| Variants | Supported treatments |
| Sizes | Approved dimensions |
| States | Applicable interaction and system states |
| Properties | Supported configuration |
| Behaviour | Functional interaction |
| Localization | RTL and LTR |
| Accessibility | Applicable semantics and targets |
| Dependencies | Related components |
| Consumers | Affected screens |
| Implementation | Actual shared code reference |
| Verification | Applicable test evidence |
| Version | Current component version |

## 11.2 Component lifecycle

| Status | Meaning |
|---|---|
| Proposed | New or modified component under consideration |
| Approved | Authoritative specification established |
| Implemented | Available in the shared library |
| Verified | Tested against applicable requirements |
| Deprecated | Not intended for ordinary new implementation |
| Superseded | Replaced by approved alternative |
| Archived | Historical reference |

Deprecated components require controlled migration.

## 11.3 Shared component changes

A shared modification requires:

1. Identification of the actual problem.
2. Review of the governing component specification.
3. Identification of dependent components.
4. Identification of consumer screens.
5. Relevant accessibility review.
6. Approved correction.
7. Component-level testing.
8. Relevant regression testing.
9. Documentation update.

The correction must be made at the appropriate shared source rather than duplicated across individual screens.

## 11.4 Component reuse measurements

| Metric | Purpose |
|---|---|
| Shared component adoption | Evaluate reuse |
| Duplicate component count | Identify fragmentation |
| Unauthorized style overrides | Identify design drift |
| Token coverage | Evaluate centralized styling |
| Component defects | Identify shared weaknesses |
| Regression incidents | Evaluate change impact |
| Deprecated usage | Monitor migration |
| Accessibility coverage | Verify reusable access behaviour |

Targets must be established after inspecting the actual implementation.

Reuse must not be forced when it compromises semantics, usability or functionality.

---

# 12. Human-Centred Product Craft Standard

## 12.1 Objective

Salona must feel like an intentionally designed, functioning consumer application.

It must not resemble:

- A generic AI-generated application template.
- A decorative landing page.
- A collection of unrelated cards.
- An administrative dashboard.
- A presentation about a proposed product.
- A visual concept disconnected from actual functionality.

The objective is design quality, not concealing the use of AI.

Human-designed and AI-generated interfaces are subject to the same standards.

## 12.2 Governing craft principles

| Principle | Requirement |
|---|---|
| Intentionality | Every element has a meaningful purpose |
| Restraint | Avoid unnecessary decoration |
| Functional elegance | Make complex tasks understandable |
| Optical refinement | Evaluate actual rendered composition |
| Natural density | Appropriate information efficiency |
| Content-first design | Let actual information determine structure |
| Visual rhythm | Use meaningful grouping and spacing |
| Authenticity | Use credible information and imagery |
| Consistency | Maintain shared product identity |

## 12.3 Visual identity

Salona must maintain:

- White default functional canvas.
- Approved neutral colour palette.
- Restrained brand expression.
- Approved typography.
- Controlled corner radii.
- Minimal elevation.
- Functional iconography.
- Authentic photography.
- Compact visible components.
- Accessible interaction dimensions.

Arbitrary decoration must not be introduced to make a screen appear more modern.

---

# 13. Anti-generic layout standards

## 13.1 Separation hierarchy

| Priority | Separation method |
|---:|---|
| 1 | Whitespace |
| 2 | Typography hierarchy |
| 3 | Thin functional divider |
| 4 | Subtle neutral surface |
| 5 | Justified bordered container |
| 6 | Functional elevation |

Always begin with the simplest appropriate separation method.

## 13.2 Flat-interface architecture

Salona must avoid placing every piece of information inside a separate card.

| Content | Preferred treatment |
|---|---|
| Service list | Structured flat rows |
| Account settings | Functional list rows |
| Service pricing | Open information hierarchy |
| Ordinary section | White canvas and spacing |
| Customer review | Readable open content |
| Independent booking | Justified booking container |
| Contextual notice | Appropriate neutral grouping |
| Dialog | Approved modal surface |
| Gallery | Image-led composition |

Cards remain appropriate when they provide meaningful grouping, independent interaction or structural separation.

## 13.3 Natural content composition

| Content type | Appropriate treatment |
|---|---|
| Salon discovery | Photography and concise information |
| Service list | Compact structured rows |
| Specialist selection | Portrait and selection control |
| Appointment selection | Date and time components |
| Booking summary | Commercial information hierarchy |
| Reviews | Readable customer content |
| Settings | Functional list |
| Error | Contextual recovery |
| Confirmation | Verified outcome |

Different content types must not automatically inherit identical card structures.

## 13.4 Spacing and visual rhythm

| Relationship | Approved direction |
|---|---:|
| Closely related text | 4–8 |
| Icon and label | 8 |
| Compact component content | 8–12 |
| Ordinary content groups | 12–16 |
| Separate sections | 24 |
| Major sections | 32 |

These are representative logical spacing values from Chapter 04.

Accessibility, actual content and responsive requirements may require adaptation.

Related content should remain close. Distinct purposes should receive more separation.

---

# 14. Compact component quality

## 14.1 Representative visual dimensions

| Component | Approved direction |
|---|---|
| Small action | 32 |
| Standard action | 40–44 |
| Primary action | 48 |
| Exceptional large action | 52 |
| Filter chip | 32–36 |
| Search field | 44–48 |
| Ordinary input | 48–52 |
| Standard icon | 20 |
| Navigation icon | 24 |
| Compact selection control | Approved Chapter 05 dimensions |

Values are logical design dimensions. Chapter 05 governs exact variants.

## 14.2 Visual versus interactive dimensions

Compact visual controls must preserve accessible interaction areas.

| Platform | Interaction target direction |
|---|---|
| iOS | Applicable 44-point standard |
| Android | Applicable 48-dp standard |
| Web | Approved preferred 48 CSS-pixel target and applicable WCAG requirements |

The complete Chapter 08 accessibility policy remains authoritative.

Visual compactness must not reduce independent usability.

## 14.3 Action hierarchy

Every functional action region should have one identifiable primary action.

Supporting actions should use appropriate:

- Secondary buttons.
- Tertiary buttons.
- Text actions.
- Icon actions.
- Contextual list rows.

Multiple full-width primary buttons should not compete unnecessarily.

## 14.4 Geometry and elevation

Salona must:

- Use approved component radii.
- Maintain restrained corner geometry.
- Avoid unnecessary pill-shaped controls.
- Avoid decorative shadows.
- Avoid nested visual surfaces.
- Preserve functional borders.
- Use elevation only where justified.

---

# 15. Typography, colour and content craft

## 15.1 Typography

| Property | Standard |
|---|---|
| Arabic font | IBM Plex Sans Arabic |
| English font | IBM Plex Sans |
| Page headings | Approved functional hierarchy |
| Section headings | Concise |
| Body text | Natural and readable |
| Supporting information | Useful and clear |
| Emphasis | Selective |
| Arabic shaping | Natural |
| Artificial character spacing | Prohibited |

Typography must support understanding rather than create unnecessary visual drama.

## 15.2 Colour discipline

Colour must communicate a defined visual or functional purpose.

Avoid:

- Arbitrary category colours.
- Decorative gradients.
- Unnecessary coloured section backgrounds.
- Excessive semantic colours.
- Coloured icons without purpose.
- Decorative glow effects.
- Unapproved brand reinterpretations.

Authentic service and salon photography should provide visual richness where appropriate.

## 15.3 Iconography

Use the approved Lucide icon family and applicable variants.

Icons must:

- Communicate recognizable meaning.
- Use approved dimensions.
- Maintain consistent visual weight.
- Support Arabic RTL behaviour where directional.
- Remain accessible when interactive.
- Avoid unnecessary decoration.

## 15.4 Content quality

Functional interface content must be:

- Natural.
- Concise.
- Accurate.
- Contextual.
- Understandable.
- Consistent with approved Arabic terminology.

Generic motivational headlines, exaggerated beauty slogans and promotional paragraphs must not replace useful information.

## 15.5 Photography

Photography must:

- Accurately represent its purpose.
- Follow the approved image system.
- Use appropriate cropping.
- Preserve meaningful visual details.
- Respect authorization and privacy.
- Distinguish reference imagery from actual salon work.
- Provide appropriate fallback behaviour.

Fabricated salon photography must not be presented as verified business imagery.

---

# 16. Consumer product authenticity

## 16.1 Consumer versus administrative interface

Ordinary customer-facing Salona screens must not inherit unnecessary administrative dashboard patterns.

Avoid displaying:

- Decorative statistics.
- Unnecessary booking counters.
- Spending dashboards without customer value.
- Complex analytics.
- Repeated metric cards.
- Unapproved loyalty mechanics.
- Decorative AI assistance.

Salon management and administrative interfaces may use dashboards when justified by their actual functional responsibilities.

## 16.2 Visual noise elimination test

For every visual element, evaluate:

| Question | Required response |
|---|---|
| Does it communicate information? | Retain if useful |
| Does it support an action? | Retain if necessary |
| Does it establish hierarchy? | Retain if meaningful |
| Does it support accessibility? | Retain |
| Does it improve orientation? | Retain if useful |
| Does it communicate authentic content? | Retain where justified |
| Does it duplicate existing information? | Consolidate |
| Does it serve only a decorative purpose? | Reconsider |
| Does removal improve clarity without losing functionality? | Remove |

Minimalism must not remove essential information.

## 16.3 Optical refinement

Inspect actual rendered interfaces for:

- Text alignment.
- Icon alignment.
- Baseline consistency.
- Natural Arabic line height.
- Image cropping.
- Content balance.
- Appropriate visual weight.
- Edge alignment.
- Section transitions.
- Intentional whitespace.
- Component proportions.
- Relevant responsive adaptations.

Numerical alignment alone does not establish good visual design.

---

# 17. Master prohibited design register

| ID | Prohibited default pattern |
|---|---|
| AI-01 | Decorative gradients on functional screens |
| AI-02 | Excessive nested cards |
| AI-03 | Arbitrary pastel category backgrounds |
| AI-04 | Unnecessary glassmorphism |
| AI-05 | Decorative glow effects |
| AI-06 | Oversized rounded containers |
| AI-07 | Unnecessarily large primary buttons |
| AI-08 | Full-width treatment for every action |
| AI-09 | Excessive icon containers |
| AI-10 | Decorative sparkles without purpose |
| AI-11 | Generic motivational headlines |
| AI-12 | Repetitive welcome messages |
| AI-13 | Marketing copy replacing functionality |
| AI-14 | Multiple competing primary actions |
| AI-15 | Excessive status badges |
| AI-16 | Unnecessary consumer dashboard statistics |
| AI-17 | Arbitrary section backgrounds |
| AI-18 | Excessive shadows |
| AI-19 | Unnecessary animation |
| AI-20 | Floating decorative elements |
| AI-21 | Artificially symmetrical content arrangements |
| AI-22 | Excessive empty space without purpose |
| AI-23 | Inconsistent visual density |
| AI-24 | Independent styling of equivalent components |
| AI-25 | Artificial Arabic character spacing |
| AI-26 | Generic AI illustrations in ordinary workflows |
| AI-27 | Fabricated salon photography presented as genuine |
| AI-28 | Placeholder data presented as production information |
| AI-29 | Unnecessary promotional interruptions |
| AI-30 | Copying another application's visual identity |
| AI-31 | Redesigning approved components without justification |
| AI-32 | Removing necessary information for aesthetics |

Justified functional exceptions remain subject to applicable governance and accessibility requirements.

---

# 18. Product Craft Score

## 18.1 Scoring dimensions

| Dimension | Weight |
|---|---:|
| Visual restraint | 15% |
| Information hierarchy | 15% |
| Component consistency | 15% |
| Typography quality | 10% |
| Spacing and alignment | 10% |
| Information density | 10% |
| Authentic content | 10% |
| Arabic visual quality | 10% |
| Functional visual details | 5% |
| Total | 100% |

## 18.2 Rating scale

| Rating | Meaning |
|---:|---|
| 1 | Poor |
| 2 | Weak |
| 3 | Acceptable |
| 4 | Strong |
| 5 | Excellent |

Weighted contribution = Dimension rating ÷ 5 × Dimension weight.

## 18.3 Review thresholds

| Score | Review outcome |
|---:|---|
| 90–100 | Visual quality target achieved |
| 80–89 | Strong but requires further refinement |
| 70–79 | Targeted improvements required |
| Below 70 | Substantial refinement required |

**Approved internal Product Craft target: 90/100.**

The scoring system is an internal governance tool, not a scientifically validated usability benchmark.

No visual score may compensate for failed functional, accessibility, privacy, security or transactional requirements.

---

# 19. Implementation governance

## 19.1 Implementation sequence

| Step | Required activity |
|---:|---|
| 1 | Inspect existing implementation |
| 2 | Identify relevant routes and components |
| 3 | Identify authoritative data sources |
| 4 | Compose approved interface components |
| 5 | Implement approved interactions |
| 6 | Connect actual business logic |
| 7 | Apply localization |
| 8 | Implement accessibility |
| 9 | Verify relevant scenarios |
| 10 | Document actual changes |

## 19.2 Implementation scope

AI tools and developers must not:

- Modify unrelated screens without justification.
- Delete working functionality without authorization.
- Replace existing shared components unnecessarily.
- Recreate established functional services.
- Introduce new product features through visual design.
- Change commercial rules independently.
- Introduce unnecessary dependencies.
- Fabricate production information.
- Modify security or authorization boundaries without review.

## 19.3 Design-to-code consistency

| Design requirement | Implementation responsibility |
|---|---|
| Colour role | Approved semantic token |
| Typography | Approved font and size token |
| Component | Shared implementation |
| Spacing | Approved spacing token |
| RTL | Logical layout behaviour |
| System state | Actual state management |
| Commercial data | Authoritative calculation |
| Accessibility | Native or web semantics |
| Navigation | Approved routes and authorization |
| Customer context | Appropriate persistence and restoration |

Screenshots do not authorize independent changes to business logic.

## 19.4 Screen completion statuses

| Status | Meaning |
|---|---|
| Specified | Requirements documented |
| Wireframed | Structure established |
| Designed | High-fidelity design produced |
| Design approved | Authorized design review completed |
| Implemented | Actual code developed |
| Tested | Applicable tests executed |
| Verified | Requirements passed with evidence |
| Released | Authorized deployment completed |

These statuses must remain distinct.

---

# 20. Module production packages

## 20.1 Standard module organization

Each substantial functional module should maintain applicable:

| Section | Deliverable |
|---|---|
| 01 | Approved functional specification |
| 02 | Customer and operational journeys |
| 03 | Screen register |
| 04 | Individual screen specifications |
| 05 | Wireframes |
| 06 | High-fidelity UI |
| 07 | Shared component references |
| 08 | System-state specifications |
| 09 | Arabic and English localization |
| 10 | Applicable prototype |
| 11 | Implementation references |
| 12 | QA and approval records |

Shared documentation should be referenced rather than unnecessarily duplicated.

## 20.2 Required screen deliverables

| Deliverable | Requirement |
|---|---|
| Screen ID | Mandatory |
| Screen objective | Mandatory |
| Functional references | Mandatory |
| Navigation specification | Mandatory |
| Information hierarchy | Mandatory |
| Arabic experience | Mandatory |
| English equivalent | Mandatory |
| Component references | Mandatory |
| Applicable system states | Mandatory |
| Interaction requirements | Mandatory |
| Accessibility requirements | Mandatory |
| Responsive adaptation | Applicable |
| Prototype | When justified |
| Actual implementation | Required for functional release |
| QA evidence | Required for verification |

---

# 21. Evidence-based quality assurance

## 21.1 Audit levels

| Level | Scope |
|---|---|
| Component audit | Reusable component behaviour |
| Screen audit | Complete functional destination |
| Journey audit | End-to-end customer experience |

A screen passing its individual review does not establish that the complete customer journey works.

## 21.2 Master audit dimensions

| ID | Dimension |
|---|---|
| QA-01 | Functional completeness |
| QA-02 | UX and usability |
| QA-03 | Visual identity |
| QA-04 | Typography and content |
| QA-05 | Layout and spacing |
| QA-06 | Component consistency |
| QA-07 | Navigation and continuity |
| QA-08 | Interaction and system states |
| QA-09 | Arabic and localization |
| QA-10 | Accessibility |
| QA-11 | Commercial and data integrity |
| QA-12 | Product craft |

Security, privacy, performance and operational readiness also require applicable technical verification.

---

# 22. Master acceptance criteria

## 22.1 Functional completeness

| ID | Acceptance criterion |
|---|---|
| FC-01 | Applicable functional requirements are implemented. |
| FC-02 | The screen serves its approved objective. |
| FC-03 | Required information is available. |
| FC-04 | Required customer decisions are supported. |
| FC-05 | Conditional functionality behaves correctly. |
| FC-06 | Customer eligibility is respected. |
| FC-07 | Approved business rules remain unchanged. |
| FC-08 | Unauthorized functionality is absent. |
| FC-09 | Dependencies are correctly connected. |
| FC-10 | Applicable exceptional conditions are supported. |

## 22.2 UX and usability

| ID | Acceptance criterion |
|---|---|
| UX-01 | The customer objective is understandable. |
| UX-02 | The primary action is identifiable. |
| UX-03 | Unnecessary decisions are removed. |
| UX-04 | Information appears at the appropriate moment. |
| UX-05 | Eligible selections remain editable. |
| UX-06 | Recovery actions are understandable. |
| UX-07 | Appropriate customer control is preserved. |
| UX-08 | Repeated information entry is avoided. |
| UX-09 | Essential conditions remain visible. |
| UX-10 | Manipulative interaction patterns are absent. |

## 22.3 Visual identity

| ID | Acceptance criterion |
|---|---|
| VI-01 | Approved colour tokens are used. |
| VI-02 | White remains the default functional canvas. |
| VI-03 | Brand expression follows approved standards. |
| VI-04 | Borders and radii follow approved geometry. |
| VI-05 | Unnecessary shadows are absent. |
| VI-06 | Arbitrary gradients are absent. |
| VI-07 | Photography is appropriately presented. |
| VI-08 | Semantic colours are correctly applied. |

## 22.4 Typography and content

| ID | Acceptance criterion |
|---|---|
| TY-01 | Approved Arabic typeface is used. |
| TY-02 | Approved English typeface is used. |
| TY-03 | Font sizes and weights follow approved tokens. |
| TY-04 | Text hierarchy is clear. |
| TY-05 | Arabic wording is natural and concise. |
| TY-06 | Approved terminology remains consistent. |
| TY-07 | Generic marketing language is absent. |
| TY-08 | Essential text is not truncated. |
| TY-09 | Arabic characters render correctly. |
| TY-10 | Supporting information remains readable. |

## 22.5 Layout and spacing

| ID | Acceptance criterion |
|---|---|
| LS-01 | Approved spacing tokens are used. |
| LS-02 | Screen margins remain consistent. |
| LS-03 | Related information is grouped appropriately. |
| LS-04 | Distinct sections have meaningful separation. |
| LS-05 | Layout density matches the customer task. |
| LS-06 | Unnecessary empty space is avoided. |
| LS-07 | Essential content remains accessible. |
| LS-08 | Sticky regions do not obstruct functionality. |
| LS-09 | Safe areas and keyboard behaviour are addressed. |
| LS-10 | Applicable responsive layouts are evaluated. |

## 22.6 Component consistency

| ID | Acceptance criterion |
|---|---|
| CC-01 | Appropriate shared components are reused. |
| CC-02 | Component dimensions follow approved variants. |
| CC-03 | Component states remain consistent. |
| CC-04 | Approved iconography is applied. |
| CC-05 | Unnecessary duplicate implementations are absent. |
| CC-06 | Unauthorized style overrides are absent. |
| CC-07 | New components have documented justification. |
| CC-08 | Shared changes include regression testing. |

## 22.7 Navigation and continuity

| ID | Acceptance criterion |
|---|---|
| NV-01 | Approved navigation architecture is preserved. |
| NV-02 | Applicable entry points work correctly. |
| NV-03 | Forward actions reach intended destinations. |
| NV-04 | Back navigation restores eligible context. |
| NV-05 | Close actions behave appropriately. |
| NV-06 | Authentication preserves eligible progress. |
| NV-07 | Search context is restored where applicable. |
| NV-08 | Valid booking selections survive recoverable interruptions. |
| NV-09 | Deep links follow authorization requirements. |
| NV-10 | Repeated navigation does not duplicate transactions. |

## 22.8 Interaction and system states

| ID | Acceptance criterion |
|---|---|
| ST-01 | Applicable default states are complete. |
| ST-02 | Loading preserves appropriate structure. |
| ST-03 | Empty states reflect verified absence. |
| ST-04 | Retrieval failure remains distinct from empty states. |
| ST-05 | Selection feedback is clear. |
| ST-06 | Disabled controls reflect actual restrictions. |
| ST-07 | Errors explain appropriate recovery. |
| ST-08 | Processing prevents unauthorized duplicate submission. |
| ST-09 | Pending and confirmed outcomes remain distinct. |
| ST-10 | Success requires authoritative verification. |
| ST-11 | Unknown outcomes have safe reconciliation. |
| ST-12 | Motion respects accessibility preferences. |

## 22.9 Arabic and localization

| ID | Acceptance criterion |
|---|---|
| AR-01 | Arabic remains the primary design experience. |
| AR-02 | RTL layout follows logical direction. |
| AR-03 | English provides equivalent approved functionality. |
| AR-04 | Directional icons mirror appropriately. |
| AR-05 | Photographs and logos preserve orientation. |
| AR-06 | Mixed-language content renders correctly. |
| AR-07 | Phone numbers preserve numerical sequence. |
| AR-08 | Booking identifiers preserve exact values. |
| AR-09 | Currency follows approved Saudi conventions. |
| AR-10 | Dates and times remain unambiguous. |

## 22.10 Accessibility

| ID | Acceptance criterion |
|---|---|
| AC-01 | Applicable contrast requirements are satisfied. |
| AC-02 | Essential functional boundaries are identifiable. |
| AC-03 | Interactive targets follow approved requirements. |
| AC-04 | Meaning does not depend on colour alone. |
| AC-05 | Controls have meaningful accessible names. |
| AC-06 | Roles and states are correctly communicated. |
| AC-07 | Applicable keyboard interaction is supported. |
| AC-08 | Screen-reader navigation follows meaningful order. |
| AC-09 | Focus remains visible and appropriately managed. |
| AC-10 | Enlarged text preserves essential functionality. |
| AC-11 | Forms and errors are accessibly associated. |
| AC-12 | Applicable gesture alternatives are available. |

The complete Chapter 08 accessibility requirements remain mandatory.

## 22.11 Commercial and data integrity

| ID | Acceptance criterion |
|---|---|
| CD-01 | Salon identities reflect actual records. |
| CD-02 | Ratings and review counts are accurate. |
| CD-03 | Availability is authoritatively retrieved. |
| CD-04 | Prices preserve actual amounts and qualifiers. |
| CD-05 | Mandatory charges are disclosed. |
| CD-06 | Optional paid services require explicit selection. |
| CD-07 | Commercial changes require appropriate authorization. |
| CD-08 | Applicable price protection is respected. |
| CD-09 | Booking status reflects actual lifecycle state. |
| CD-10 | Payment status remains distinct from booking status. |
| CD-11 | Customer information remains appropriately isolated. |
| CD-12 | Missing information is not fabricated. |

## 22.12 Product craft

| ID | Acceptance criterion |
|---|---|
| PC-01 | Every visual element has a meaningful purpose. |
| PC-02 | Unnecessary containers are absent. |
| PC-03 | Components remain proportionate. |
| PC-04 | Decorative colour usage is restrained. |
| PC-05 | Actual content determines composition. |
| PC-06 | Primary actions remain appropriately prioritized. |
| PC-07 | Unnecessary dashboard aesthetics are absent. |
| PC-08 | Visual rhythm and alignment are refined. |
| PC-09 | Realistic content has been evaluated. |
| PC-10 | The Product Craft target is achieved. |

---

# 23. Screen Quality Index

## 23.1 Weighted assessment

| Dimension | Weight |
|---|---:|
| Functional completeness | 15% |
| UX and usability | 10% |
| Visual identity | 8% |
| Typography and content | 7% |
| Layout and spacing | 7% |
| Component consistency | 8% |
| Navigation and continuity | 8% |
| Interaction and system states | 8% |
| Arabic and localization | 7% |
| Accessibility | 10% |
| Commercial and data integrity | 7% |
| Product craft | 5% |
| Total | 100% |

## 23.2 Rating scale

| Rating | Meaning |
|---:|---|
| 1 | Major deficiencies |
| 2 | Below required quality |
| 3 | Acceptable baseline |
| 4 | Strong implementation |
| 5 | Excellent implementation supported by evidence |

Weighted contribution = Dimension rating ÷ 5 × Dimension weight.

Non-applicable dimensions may be excluded only with documented justification. Remaining weights must be proportionally redistributed.

## 23.3 Quality thresholds

| Score | Review direction |
|---:|---|
| 95–100 | Excellent quality |
| 90–94 | Quality target achieved |
| 80–89 | Refinement required |
| 70–79 | Significant corrections required |
| Below 70 | Substantial revision required |

**Approved internal Screen Quality Index target: 90/100.**

## 23.4 Relationship between quality scores

| Score | Purpose |
|---|---|
| Product Craft Score | Evaluates visual and interface refinement |
| Screen Quality Index | Evaluates overall screen quality |

Both scores must be supported by actual review evidence.

Neither score replaces mandatory acceptance criteria.

## 23.5 Assessment status

| Status | Meaning |
|---|---|
| Pass | Requirement verified with appropriate evidence |
| Fail | Requirement evaluated and not satisfied |
| Not tested | Verification has not been performed |
| Blocked | Verification cannot proceed due to dependency |
| Not applicable | Exclusion justified and recorded |

Untested requirements must not be scored as verified.

---

# 24. Mandatory release gates

The following requirements cannot be compensated for through higher quality scores.

| Gate | Requirement |
|---|---|
| G01 | Essential functionality works correctly. |
| G02 | Commercial information is accurate. |
| G03 | Customer authorization is preserved. |
| G04 | Booking outcomes are reliable. |
| G05 | Applicable privacy and security controls are verified. |
| G06 | Applicable accessibility requirements are satisfied. |
| G07 | Arabic and English essential functionality is supported. |
| G08 | Critical customer journeys remain operational. |
| G09 | No applicable release-blocking defects remain. |
| G10 | Supporting test evidence and approvals are recorded. |

A screen scoring 99/100 must still be blocked if it incorrectly confirms an appointment, exposes customer information or authorizes an additional charge without consent.

The mandatory gates always take precedence over weighted quality scores.

---

# 25. Defect management

## 25.1 Severity classification

| Severity | Definition | Treatment |
|---|---|---|
| P0 | Critical failure affecting security, privacy, commercial authorization or essential transactional correctness | Block release |
| P1 | Major functional or accessibility barrier | Block affected release |
| P2 | Moderate issue with an effective alternative or limited impact | Prioritized correction |
| P3 | Minor issue without material functional impact | Scheduled correction |

Severity must reflect actual customer impact.

A mandatory requirement remains a release gate regardless of an internally assigned severity.

## 25.2 Defect classification

| Code | Classification |
|---|---|
| FUNC | Functional requirement |
| UX | Usability |
| UI | Visual design |
| TOK | Design token |
| COMP | Shared component |
| NAV | Navigation |
| STATE | System state |
| LOC | Localization |
| A11Y | Accessibility |
| COMM | Commercial information |
| DATA | Data integrity |
| SEC | Security |
| PRIV | Privacy |
| PERF | Performance |
| DOC | Documentation |

A defect may have multiple classifications.

## 25.3 Defect register

Every identified issue must document:

- Defect ID.
- Affected screen.
- Affected component.
- Functional module.
- Governing requirement.
- Severity.
- Classification.
- Description.
- Reproduction steps.
- Expected behaviour.
- Actual behaviour.
- Customer impact.
- Supporting evidence.
- Root cause.
- Recommended correction.
- Affected dependencies.
- Responsible owner.
- Current status.
- Required retest.
- Actual retest result.

## 25.4 Defect lifecycle

| Status | Meaning |
|---|---|
| Identified | Problem recorded |
| Triaged | Severity and impact evaluated |
| Assigned | Responsible owner identified |
| In progress | Correction underway |
| Corrected | Implementation changed |
| Ready for retest | Verification required |
| Verified | Correction passed appropriate retest |
| Closed | Applicable completion established |
| Reopened | Problem persists or recurs |
| Deferred | Authorized nonblocking postponement |

A defect must not be closed merely because a code correction has been generated.

## 25.5 Root-cause correction

| Issue source | Correction approach |
|---|---|
| Screen-specific | Correct affected screen |
| Shared component | Correct component centrally |
| Design token | Review token and dependent components |
| Functional logic | Correct authoritative functional service |
| Localization | Correct centralized language resources |
| Navigation | Correct shared navigation architecture |
| System-wide governance | Review governing standard |

Affected screens and journeys must be retested.

---

# 26. Testing architecture

## 26.1 Testing dimensions

Applicable tests must evaluate:

- Component behaviour.
- Screen functionality.
- Navigation.
- Complete customer journeys.
- Commercial logic.
- System states.
- Localization.
- Accessibility.
- Privacy and authorization.
- Integration behaviour.
- Performance.
- Regression.

## 26.2 Representative environment coverage

| Environment | Required evaluation |
|---|---|
| Narrow mobile | Compact content and controls |
| Standard mobile | Ordinary customer experience |
| Large mobile | Adaptive layout |
| Tablet | Where supported |
| Desktop | Where supported |
| Arabic | RTL and native content |
| English | Equivalent LTR functionality |
| Enlarged text | Accessible layout |
| Screen reader | Essential journeys |
| Keyboard | Applicable interactions |
| Reduced motion | Accessible motion |
| Slow network | Loading and recovery |
| Interrupted network | Context and transactional recovery |

Representative widths include 320, 360, 390, 430, 600, 768, 1024 and 1440 where applicable.

These are representative test widths, not independent production breakpoints.

## 26.3 Realistic content testing

| Scenario | Evaluation |
|---|---|
| Long Arabic salon name | Wrapping and hierarchy |
| Long English brand name | Mixed direction |
| Multiple service selections | Commercial summary |
| Estimated price | Qualifier readability |
| Large total | Currency formatting |
| No salon photograph | Appropriate fallback |
| No reviews | Verified absence |
| Numerous reviews | Numerical presentation |
| Multiple appointments | Booking organization |
| Unavailable specialist | Recovery |
| No appointments | Empty availability |
| Long policy | Informed commitment |
| Expired authentication | Context restoration |
| Unknown booking result | Safe reconciliation |
| Enlarged text | Accessibility |
| Account switch | Information isolation |

Mock data must include challenging conditions rather than only ideal examples.

## 26.4 Evidence requirements

Appropriate evidence may include:

- Executed test results.
- Screenshots of actual rendered screens.
- Screen recordings.
- Component inspection results.
- Accessibility tool results.
- Screen-reader testing.
- Actual transaction records from safe test environments.
- Relevant logs.
- Customer usability observations.
- Authorized review records.

Evidence must correspond to the version and environment being assessed.

---

# 27. Standard audit report

Every substantial audit should include the following sections.

## 27.1 Audit identity

- Audit ID.
- Screen or module.
- Application version.
- Tested build.
- Platform.
- Language.
- Review date.
- Reviewer.

## 27.2 Governing references

- Functional requirements.
- Design Constitution chapters.
- Component specifications.
- Approved decisions.
- Acceptance criteria.
- Required scenarios.

## 27.3 Scope

- Screens reviewed.
- Components reviewed.
- Journeys reviewed.
- States evaluated.
- Environments tested.
- Excluded coverage.
- Unavailable evidence.

## 27.4 Assessment

For each quality dimension, document:

- Rating.
- Supporting evidence.
- Passed criteria.
- Failed criteria.
- Untested criteria.
- Identified defects.

## 27.5 Defect summary

Document:

- P0 defects.
- P1 defects.
- P2 defects.
- P3 defects.
- Root causes.
- Recommended corrections.
- Affected dependencies.
- Required regression scope.

## 27.6 Final assessment

Document:

- Product Craft Score.
- Screen Quality Index.
- Mandatory requirements.
- Release gates.
- Blocking defects.
- Outstanding dependencies.
- Testing limitations.
- Required approvals.

## 27.7 Recommended decision

| Decision | Meaning |
|---|---|
| Approved for reviewed design scope | Design approval only |
| Ready for formal release review | Applicable verification completed |
| Corrections required | Identified issues require action |
| Re-audit required | Changes require further review |
| Release blocked | Mandatory gate or blocking defect remains |
| Insufficient evidence | Verification cannot be established |

---

# 28. Version control

## 28.1 Controlled product assets

Version control applies to:

- Product Design Constitution.
- Functional Blueprint.
- Decision Register.
- Screen specifications.
- Design tokens.
- Component library.
- Localization resources.
- Navigation architecture.
- Booking state model.
- Pricing specifications.
- Application code.
- Database migrations.
- Integration configuration.
- Test specifications.
- Release records.
- Approved design assets.

Sensitive credentials and live customer information must not be stored in ordinary version-control repositories.

## 28.2 Version numbering

Salona adopts a three-part versioning convention for approved design documentation and system specifications.

| Segment | Meaning |
|---|---|
| Major | Material incompatible or structural change |
| Minor | Approved compatible enhancement |
| Patch | Compatible correction or refinement |

Examples:

| Change | Previous version | New version |
|---|---|---|
| Correct documentation | 1.0.0 | 1.0.1 |
| Add compatible component variant | 1.0.1 | 1.1.0 |
| Compatible approved enhancement | 1.1.0 | 1.2.0 |
| Incompatible structural change | 1.2.0 | 2.0.0 |

Actual application build numbering must follow the approved technical architecture.

Existing patch identifiers must remain traceable.

## 28.3 Independent asset versions

The following may maintain independent versions:

- Module 00.
- Individual functional modules.
- Design token registry.
- Component library.
- Localization registry.
- Application release.
- Application build.
- Database schema.
- Integration configuration.

A release manifest must establish which versions are included in a particular release.

---

# 29. Change management

## 29.1 Change lifecycle

1. Identify approved baseline.
2. Document requested modification.
3. Classify change.
4. Evaluate impact.
5. Identify required approvals.
6. Implement controlled scope.
7. Verify actual changes.
8. Perform applicable regression testing.
9. Record release approval.
10. Update governing versions and records.

## 29.2 Change classification

| Code | Change type |
|---|---|
| CH-01 | Content correction |
| CH-02 | Visual refinement |
| CH-03 | Component correction |
| CH-04 | Functional defect correction |
| CH-05 | UX enhancement |
| CH-06 | Component enhancement |
| CH-07 | Design system modification |
| CH-08 | Feature addition |
| CH-09 | Business rule modification |
| CH-10 | Commercial policy modification |
| CH-11 | Security or privacy modification |
| CH-12 | Technical architecture modification |
| CH-13 | Regulatory or contractual modification |

## 29.3 Impact levels

| Level | Scope | Approval direction |
|---|---|---|
| L1 | Local correction | Authorized correction within existing requirements |
| L2 | Shared component change | Component review and regression testing |
| L3 | Journey modification | Product and journey approval where material |
| L4 | System or material product change | Explicit product owner approval |

Small code changes may have high impact when they affect financial calculations, security, authorization or transactions.

## 29.4 Change authority

| Modification | Required treatment |
|---|---|
| Correct approved text | Permitted correction |
| Improve token-compliant spacing | Permitted refinement |
| Correct accessibility defect | Required applicable correction |
| Reuse existing component | Permitted |
| Change global button dimensions | Design system approval |
| Change approved typography | Design system approval |
| Change main navigation | Product approval |
| Add mandatory questionnaire | Product approval |
| Introduce in-app payment | Functional and commercial approval |
| Modify cancellation fees | Commercial and operational approval |
| Modify customer data access | Privacy and security approval |
| Introduce automatic bookings | Explicit product and authorization review |

Implementation convenience does not authorize material changes.

---

# 30. Change request specification

Every material change request must include:

## 30.1 Identification

- Change ID.
- Date.
- Requested by.
- Functional module.
- Affected screen or component.
- Change type.
- Impact level.
- Priority.

## 30.2 Existing baseline

- Existing requirement.
- Existing decision.
- Approved specification version.
- Current implementation reference.

## 30.3 Proposed modification

- Description.
- Reason.
- Customer problem.
- Expected improvement.
- Supporting evidence.

## 30.4 Impact assessment

- Functional impact.
- Design system impact.
- Component impact.
- Screen impact.
- Journey impact.
- Commercial impact.
- Localization impact.
- Accessibility impact.
- Privacy and security impact.
- Data impact.
- Integration impact.
- Analytics impact.
- Regression requirements.

## 30.5 Implementation scope

- Included scope.
- Excluded scope.
- Dependencies.
- Migration requirements.
- Recovery approach.
- Rollback approach.

## 30.6 Approval and verification

- Responsible owner.
- Required approval.
- Approval decision.
- Applicable tests.
- Actual implementation status.
- Actual verification status.
- Outstanding limitations.

## 30.7 Version references

- Previous version.
- New version.
- Related decisions.
- Related patches.
- Changelog reference.

---

# 31. Patch management

## 31.1 Patch records

Every material Salona patch must identify:

| Field | Requirement |
|---|---|
| Patch ID | Stable identifier |
| Patch name | Clear description |
| Functional module | Governing specification |
| Previous baseline | Version being modified |
| Scope | Intended modification |
| Affected screens | Actual destinations |
| Affected components | Shared dependencies |
| Decision references | Applicable approved decisions |
| Added functionality | Actual additions |
| Removed functionality | Authorized removals |
| Corrected defects | Actual corrections |
| Dependencies | Relevant technical changes |
| Testing | Actual executed tests |
| Outstanding issues | Known limitations |
| Approval | Applicable authorized decision |

A patch must not be marked complete merely because its code has been generated.

## 31.2 Scope restrictions

| Requested modification | Unrelated changes to avoid |
|---|---|
| Registration | Homepage redesign |
| Homepage | Booking rules |
| Search | Navigation replacement |
| Salon profile | Pricing logic |
| Booking engine | Global typography |
| Checkout | Unapproved payment functionality |
| Booking management | Cancellation policy changes |
| In-salon experience | Unauthorized paid services |

Where broader changes are genuinely necessary, document their dependencies and obtain applicable approval.

## 31.3 Actual change report

AI implementation tools must report:

- Files created.
- Files modified.
- Files removed.
- Components reused.
- Components changed.
- Tokens changed.
- Functional behaviour changed.
- Routes changed.
- Data changes.
- Dependencies added.
- Migrations.
- Tests executed.
- Actual results.
- Outstanding defects.
- Unverified requirements.
- Required approvals.

The report must reflect actual implementation differences rather than intended changes.

---

# 32. Repository and implementation workflow

## 32.1 Recommended repository architecture

| Practice | Direction |
|---|---|
| Main branch | Protected integration baseline |
| Feature branch | Scoped new functionality |
| Fix branch | Scoped defect correction |
| Review request | Document actual proposed modifications |
| Automated checks | Applicable verification |
| Merge approval | Appropriate authorization |
| Release tag | Traceable released version |
| Production deployment | Controlled release process |

Exact repository organization must be reconciled with Salona's actual development environment.

## 32.2 Implementation safeguards

AI tools and developers must:

- Inspect current code before editing.
- Preserve unrelated working functionality.
- Reuse existing architecture.
- Avoid unnecessary refactoring.
- Avoid unauthorized destructive changes.
- Protect legitimate customer records.
- Identify actual dependencies.
- Document testing limitations.

---

# 33. Regression testing

Regression testing protects previously working functionality from new modifications.

| Change | Relevant regression scope |
|---|---|
| Typography | Affected text and screens |
| Colour | Affected surfaces, states and contrast |
| Button | Applicable variants and consumer journeys |
| Service row | Service selection and booking |
| Authentication | Login, registration, recovery and protected routes |
| Search | Queries, filters, results and restoration |
| Booking engine | Scheduling and transaction scenarios |
| Pricing | Applicable fixed, estimated and consultation pricing |
| Notifications | Delivery eligibility and current-state navigation |
| Customer history | Account isolation and rebooking |
| Privacy | Relevant authorization boundaries |
| Navigation | Affected routes and context preservation |
| Localization | Affected Arabic and English content |

Actual regression coverage must be determined by impact assessment.

Changes to shared components require testing beyond the screen where the original issue was identified.

---

# 34. Release environment architecture

## 34.1 Recommended environments

| Environment | Purpose |
|---|---|
| Development | Scoped implementation |
| Testing or preview | Component and screen evaluation |
| Staging | Controlled release-candidate verification |
| Production | Authorized customer-facing deployment |

Environments may be consolidated during the founding stage where appropriate isolation and verification are preserved.

Development activity must not directly alter live customer transactions without approved controls.

## 34.2 Release types

| Type | Purpose |
|---|---|
| Prototype | Demonstrate intended behaviour |
| Internal preview | Review early implementation |
| Alpha | Controlled early functionality |
| Pilot | Limited authorized usage |
| Beta | Broader controlled evaluation |
| General availability | Authorized production release |
| Maintenance | Compatible corrections and improvements |
| Hotfix | Urgent controlled correction |

A pilot or beta release does not remove applicable customer protection requirements.

---

# 35. Release approval

## 35.1 Approval stages

| Stage | Responsibility |
|---|---|
| Specification approval | Product requirements |
| Design approval | Visual and experience standards |
| Implementation review | Actual code changes |
| Functional verification | Approved business requirements |
| Localization verification | Arabic and English |
| Accessibility verification | Applicable access requirements |
| Security and privacy review | Applicable controls |
| Regression verification | Existing functionality |
| Operational approval | Applicable operational readiness |
| Release approval | Authorized production decision |
| Deployment verification | Actual deployed result |

Approval of a design file, prototype or AI preview is not production release approval.

## 35.2 Master release readiness checklist

| ID | Requirement |
|---|---|
| RR-01 | Release scope is approved. |
| RR-02 | Applicable functional specifications are current. |
| RR-03 | No unresolved material decisions affect release. |
| RR-04 | Approved tokens and components are used. |
| RR-05 | Screen Quality Index target is achieved. |
| RR-06 | Product Craft review is completed. |
| RR-07 | Critical customer journeys are verified. |
| RR-08 | Applicable system states are tested. |
| RR-09 | Commercial and transactional integrity is verified. |
| RR-10 | Arabic and English are evaluated. |
| RR-11 | Applicable accessibility requirements pass. |
| RR-12 | Representative supported environments are tested. |
| RR-13 | Applicable privacy and security checks pass. |
| RR-14 | Relevant regression tests pass. |
| RR-15 | Migration and recovery requirements are addressed. |
| RR-16 | Release-blocking defects are resolved. |
| RR-17 | Versions and changes are documented. |
| RR-18 | Authorized release approval is recorded. |

All applicable requirements must have supporting evidence.

## 35.3 Release decision matrix

| Condition | Decision |
|---|---|
| Applicable mandatory gates passed | Eligible for formal approval |
| P0 defect remains | Blocked |
| P1 defect remains in affected functionality | Blocked |
| Mandatory requirement fails | Blocked |
| Essential testing not executed | Not verified |
| Commercial outcome cannot be established | Blocked |
| Applicable accessibility requirement fails | Correction required |
| Minor documented nonblocking defect | May be considered with owner acceptance |
| Missing implementation evidence | Not verified |
| Material product approval missing | Approval required |

A high score does not override a failed mandatory gate.

---

# 36. Pilot release governance

## 36.1 Initial salon pilot

Salona's proposed first five-salon pilot must have a clearly defined scope.

The pilot should prioritize actual core functionality and customer-salon operational readiness rather than attempt to introduce every future feature.

## 36.2 Pilot readiness criteria

| Area | Required readiness |
|---|---|
| Participating salons | Actual approved businesses |
| Onboarding | Applicable process completed |
| Branch information | Verified |
| Service catalogue | Accurate |
| Service pricing | Approved and current |
| Specialists | Eligible and correctly configured |
| Availability | Reliable |
| Customer booking | Tested |
| Salon booking recognition | Verified |
| In-salon operations | Staff understand applicable workflow |
| Customer support | Defined assistance process |
| Privacy | Applicable controls and notices |
| Analytics | Defined pilot events |
| Feedback | Accessible collection mechanism |
| Recovery | Appropriate operational fallback |
| Release scope | Clearly defined functionality |

Pilot limitations must be communicated accurately.

Limited release is not permission to expose customers to unauthorized charges, inaccurate bookings or unsafe data handling.

---

# 37. Release manifest

Every material release should have a permanent manifest.

## 37.1 Release identity

- Release ID.
- Release version.
- Build number.
- Release type.
- Release date.
- Deployment environment.
- Repository commit or tag.
- Responsible release owner.

## 37.2 Approved baseline

- Product Design Constitution version.
- Functional Blueprint versions.
- Design token version.
- Component library version.
- Localization registry version.
- Applicable decision register version.

## 37.3 Release scope

- Included functional modules.
- Included screens.
- Included components.
- Added functionality.
- Enhanced functionality.
- Corrected defects.
- Approved removals.
- Excluded or disabled functionality.

## 37.4 Change references

- Change request IDs.
- Patch IDs.
- Decision IDs.
- Migration references.
- Technical dependencies.

## 37.5 Verification records

- Functional testing.
- Screen audits.
- Product Craft assessments.
- Accessibility testing.
- Arabic and English testing.
- Regression testing.
- Security and privacy checks.
- Commercial verification.
- Performance verification.
- Outstanding limitations.

## 37.6 Defect summary

- P0 defects.
- P1 defects.
- P2 defects.
- P3 defects.
- Accepted nonblocking defects.
- Outstanding dependencies.
- Release-blocking issues.

## 37.7 Operational readiness

- Customer support readiness.
- Salon readiness.
- Monitoring.
- Migration readiness.
- Recovery plan.
- Rollback strategy.

## 37.8 Approval

- Product owner.
- Design approval.
- Functional verification.
- Technical approval.
- Accessibility verification.
- Operational approval.
- Final release decision.
- Approval date.

## 37.9 Deployment verification

- Actual deployment result.
- Post-deployment checks.
- Identified incidents.
- Recovery actions.
- Final production status.

---

# 38. Rollback and operational recovery

## 38.1 Recovery requirements

| Situation | Required response |
|---|---|
| Visual regression | Restore compatible approved behaviour |
| Broken navigation | Restore working routes |
| Authentication failure | Restore secure authorized access |
| Booking engine failure | Prevent unsafe submissions and recover operations |
| Pricing defect | Prevent incorrect commercial commitments |
| Data exposure | Contain incident and apply approved response process |
| Integration failure | Apply appropriate safe recovery |
| Migration failure | Use tested compatible recovery approach |
| Production instability | Restore safe operational condition |

## 38.2 Transactional protection

Rollback must not:

- Delete legitimate confirmed bookings.
- Duplicate transactions.
- Overwrite authorized customer changes.
- Fabricate successful outcomes.
- Reintroduce unauthorized access.
- Silently alter protected commercial commitments.

Reverting code does not necessarily reverse previously executed business operations.

Transactional recovery must account for the authoritative state of affected operations.

## 38.3 Hotfix governance

Urgent corrections require:

1. Documented incident.
2. Customer impact assessment.
3. Smallest safe correction.
4. Appropriate expedited approval.
5. Controlled implementation.
6. Relevant critical testing.
7. Verified deployment.
8. Monitoring.
9. Retrospective documentation.

Urgency does not authorize bypassing essential customer protection requirements.

---

# 39. Post-release monitoring

| Monitoring area | Evaluation |
|---|---|
| Application stability | Crashes and functional failures |
| Booking reliability | Failed and unknown transactions |
| Availability | Appointment conflicts |
| Pricing | Commercial discrepancies |
| Authentication | Access and verification failures |
| Customer experience | Abandonment and reported friction |
| Accessibility | Reported barriers |
| Customer support | Incidents and resolution patterns |
| Salon operations | Booking recognition and scheduling |
| Privacy | Unexpected information access |
| Performance | Loading and response behaviour |
| Design consistency | Identified implementation drift |

Actual monitoring thresholds must be established using reliable operational evidence.

Monitoring must respect approved privacy and data collection requirements.

---

# 40. Changelog and continuous improvement

## 40.1 Changelog categories

| Category | Meaning |
|---|---|
| Added | Newly approved functionality |
| Changed | Modified existing functionality |
| Fixed | Defect correction |
| Improved | Compatible design or usability enhancement |
| Deprecated | Functionality being phased out |
| Removed | Authorized removal |
| Security | Relevant security correction |
| Accessibility | Accessibility improvement |

Material unchanged areas should be identified where this prevents misunderstanding about scope.

## 40.2 Continuous improvement

Future improvements should originate from:

- Actual customer problems.
- Salon operational feedback.
- Usability testing.
- Accessibility findings.
- Defect reports.
- Operational evidence.
- Commercial performance evidence.
- Approved strategic decisions.

Visual novelty alone is not a sufficient reason to redesign an existing screen.

---

# 41. Master universal governance rules

## 41.1 Source of truth

| ID | Mandatory rule |
|---|---|
| GOV-R001 | Maintain one authoritative Product Design Constitution. |
| GOV-R002 | Separate functional and design authority. |
| GOV-R003 | Maintain centralized design tokens. |
| GOV-R004 | Maintain stable component identities. |
| GOV-R005 | New screens inherit applicable approved standards. |
| GOV-R006 | Existing decisions must not be silently overridden. |
| GOV-R007 | Material conflicts must be documented. |
| GOV-R008 | Significant decisions must remain traceable. |
| GOV-R009 | Approved and proposed documents remain distinguishable. |
| GOV-R010 | Archived and rejected designs must not govern implementation. |
| GOV-R011 | Exceptions require justification. |
| GOV-R012 | AI tools must receive authoritative context. |
| GOV-R013 | Design drift must be corrected at its source. |
| GOV-R014 | Approval remains distinct from verification. |
| GOV-R015 | Mandatory functional and accessibility standards take precedence. |

## 41.2 Screen production

| ID | Mandatory rule |
|---|---|
| GOV-R016 | Substantial design begins with functional understanding. |
| GOV-R017 | Applicable references must be identified. |
| GOV-R018 | Every screen has a defined objective. |
| GOV-R019 | Relevant customer journeys must be established. |
| GOV-R020 | Screen specifications precede substantial implementation. |
| GOV-R021 | Structure takes precedence over decoration. |
| GOV-R022 | Arabic remains the primary design experience. |
| GOV-R023 | Applicable system states must be defined. |
| GOV-R024 | Approved business logic must remain authoritative. |
| GOV-R025 | Mock data must remain distinguishable from production data. |
| GOV-R026 | Unrelated functionality must be preserved. |
| GOV-R027 | Relevant dependencies must be documented. |
| GOV-R028 | Workflow complexity must remain proportionate. |

## 41.3 Component architecture

| ID | Mandatory rule |
|---|---|
| GOV-R029 | Existing components must be inspected before creation. |
| GOV-R030 | Shared components use approved tokens. |
| GOV-R031 | Approved variants are preferred over duplication. |
| GOV-R032 | Component customization remains controlled. |
| GOV-R033 | Shared states must be implemented consistently. |
| GOV-R034 | Composite components reuse approved elements. |
| GOV-R035 | New components require functional justification. |
| GOV-R036 | Accessibility behaviour must be integrated into components. |
| GOV-R037 | Arabic and English share appropriate component architecture. |
| GOV-R038 | Shared changes require impact assessment. |
| GOV-R039 | Affected consumers require regression testing. |
| GOV-R040 | Deprecated components require controlled migration. |
| GOV-R041 | Reuse must not compromise functionality. |

## 41.4 Product craft

| ID | Mandatory rule |
|---|---|
| GOV-R042 | Every visual element must serve a meaningful purpose. |
| GOV-R043 | Functional content takes precedence over decoration. |
| GOV-R044 | White remains the default functional canvas. |
| GOV-R045 | Unnecessary cards and nested surfaces must be avoided. |
| GOV-R046 | Components remain proportionate to their purpose. |
| GOV-R047 | Typography and colour roles remain consistent. |
| GOV-R048 | Visual emphasis follows information hierarchy. |
| GOV-R049 | Spacing reflects meaningful relationships. |
| GOV-R050 | Photography is authentic or accurately identified. |
| GOV-R051 | Decorative colours must not replace useful content. |
| GOV-R052 | Generic marketing copy is avoided on functional screens. |
| GOV-R053 | Consumer screens must avoid unnecessary dashboard aesthetics. |
| GOV-R054 | Primary actions remain clearly prioritized. |
| GOV-R055 | Composition reflects actual content. |
| GOV-R056 | Realistic content must be evaluated. |
| GOV-R057 | Optical balance must be reviewed. |
| GOV-R058 | AI and human-created designs follow equivalent standards. |
| GOV-R059 | Minimalism must not remove essential information. |
| GOV-R060 | Visual quality cannot override accessibility. |

## 41.5 Quality assurance

| ID | Mandatory rule |
|---|---|
| GOV-R061 | Substantial screens require applicable audits. |
| GOV-R062 | Audits reference approved requirements. |
| GOV-R063 | Visual quality cannot compensate for functional failure. |
| GOV-R064 | Relevant normal and exceptional states must be evaluated. |
| GOV-R065 | Representative environments must be tested. |
| GOV-R066 | Arabic and English require applicable verification. |
| GOV-R067 | Accessibility requires actual implementation testing. |
| GOV-R068 | Defects require traceable identifiers. |
| GOV-R069 | Severity reflects customer impact. |
| GOV-R070 | Root causes must be evaluated. |
| GOV-R071 | Shared defects should be corrected centrally. |
| GOV-R072 | Corrected defects require retesting. |
| GOV-R073 | Relevant regression testing is mandatory. |
| GOV-R074 | Untested requirements remain unverified. |
| GOV-R075 | Quality scores cannot override release blockers. |
| GOV-R076 | Approval requires appropriate supporting evidence. |

## 41.6 Version control and release

| ID | Mandatory rule |
|---|---|
| GOV-R077 | Approved product assets remain version-controlled. |
| GOV-R078 | Material changes require traceable records. |
| GOV-R079 | Implementation scope remains controlled. |
| GOV-R080 | Material product changes require appropriate approval. |
| GOV-R081 | Patch reports reflect actual changes. |
| GOV-R082 | Release-blocking defects must be resolved. |
| GOV-R083 | Design approval remains distinct from release approval. |
| GOV-R084 | Production deployment requires authorization. |
| GOV-R085 | Release records identify applicable versions. |
| GOV-R086 | Material releases require recovery planning. |
| GOV-R087 | Rollback protects legitimate customer records. |
| GOV-R088 | Hotfixes require controlled verification. |
| GOV-R089 | Post-release incidents must be evaluated. |
| GOV-R090 | Testing limitations remain documented. |
| GOV-R091 | AI tools must follow approved change governance. |
| GOV-R092 | Customer protections remain mandatory during pilots. |

The original approved rule identifiers from Parts 10.1–10.6 remain valid for historical traceability. This consolidated register provides the unified governance reference.

---

# 42. Master governance scenario register

## 42.1 Source-of-truth scenarios

| ID | Scenario | Expected outcome |
|---|---|---|
| GS-01 | New screen requested | Relevant governing references loaded |
| GS-02 | Conflicting specifications | Conflict documented and resolved appropriately |
| GS-03 | Archived design located | Not treated as current requirement |
| GS-04 | Missing functional decision | Dependency flagged |
| GS-05 | Existing approved decision challenged | Formal review required |
| GS-06 | AI proposes new feature | Product approval required |

## 42.2 Screen production scenarios

| ID | Scenario | Expected outcome |
|---|---|---|
| GS-07 | New customer screen | Applicable standardized specification |
| GS-08 | Minor wording correction | Proportionate workflow |
| GS-09 | New customer journey | Navigation and functional dependencies established |
| GS-10 | Mockup approved | No automatic production approval |
| GS-11 | Existing implementation unavailable | Limitation documented |
| GS-12 | Missing exceptional states | Specification incomplete |

## 42.3 Component scenarios

| ID | Scenario | Expected outcome |
|---|---|---|
| GS-13 | Existing button available | Reuse |
| GS-14 | New visual treatment requested | Evaluate approved variant |
| GS-15 | Equivalent component duplicated | Correct shared architecture |
| GS-16 | Shared component defect | Central correction |
| GS-17 | Global token changed | Impact assessment and regression |
| GS-18 | Deprecated component encountered | Controlled migration |
| GS-19 | Reuse compromises semantics | Appropriate alternative |
| GS-20 | Arabic label expands | Adaptive component behaviour |

## 42.4 Product craft scenarios

| ID | Scenario | Expected outcome |
|---|---|---|
| GS-21 | Excessive rounded cards | Simplify grouping |
| GS-22 | Oversized ordinary controls | Restore approved dimensions |
| GS-23 | Decorative gradient | Remove unless justified |
| GS-24 | Generic marketing headline | Replace with functional content |
| GS-25 | Competing primary actions | Restore action hierarchy |
| GS-26 | Long Arabic content | Evaluate realistic wrapping |
| GS-27 | Missing photography | Appropriate fallback |
| GS-28 | Essential information removed for aesthetics | Restore information |

## 42.5 Audit scenarios

| ID | Scenario | Expected outcome |
|---|---|---|
| GS-29 | Screen visually attractive but functionality fails | Audit fails |
| GS-30 | Accessibility untested | Not verified |
| GS-31 | High quality score with P0 defect | Release blocked |
| GS-32 | Defect corrected | Relevant retest required |
| GS-33 | Shared change | Regression across affected consumers |
| GS-34 | Missing test environment | Coverage limitation documented |
| GS-35 | Unknown booking outcome | Safe reconciliation verified |
| GS-36 | Incorrect price qualifier | Commercial defect recorded |

## 42.6 Change and release scenarios

| ID | Scenario | Expected outcome |
|---|---|---|
| GS-37 | Local spacing correction | L1 controlled change |
| GS-38 | Shared component enhancement | Appropriate L2 review |
| GS-39 | Booking journey modification | Appropriate L3 approval |
| GS-40 | Commercial policy modification | L4 material approval |
| GS-41 | Unrelated functionality modified | Scope reviewed and corrected |
| GS-42 | Essential test not executed | Release not verified |
| GS-43 | Pilot with critical defect | Release blocked |
| GS-44 | Production regression | Controlled recovery |
| GS-45 | Rollback affects confirmed bookings | Protect authoritative records |
| GS-46 | Urgent production incident | Controlled hotfix |
| GS-47 | Older document version | Use current approved baseline |
| GS-48 | Successful deployment | Post-deployment verification recorded |

---

# 43. Permanent AI implementation governance

All AI tools working on Salona must follow the following instructions.

## 43.1 Establish the baseline

Before substantial work:

1. Identify the latest approved governing documents.
2. Inspect applicable functional requirements.
3. Identify existing screens and components.
4. Identify relevant customer journeys.
5. Identify applicable design tokens.
6. Identify unresolved decisions.
7. Inspect actual implementation where available.

Do not treat Salona as a new product concept.

## 43.2 Design within the approved system

- Design Arabic first.
- Preserve equivalent English functionality.
- Use approved IBM Plex typography.
- Maintain white functional backgrounds.
- Use approved neutral colours.
- Keep visible components compact.
- Preserve accessible interaction targets.
- Use shared components.
- Avoid unnecessary cards.
- Use natural information grouping.
- Maintain clear action hierarchy.
- Preserve applicable photography standards.
- Avoid generic AI aesthetics.

## 43.3 Preserve business architecture

Do not independently change:

- Authentication requirements.
- Customer roles.
- Authorization.
- Navigation architecture.
- Service configuration.
- Booking eligibility.
- Specialist assignment.
- Pricing rules.
- Payment arrangements.
- Cancellation conditions.
- Commercial approvals.
- Transactional states.
- Customer information access.
- Privacy controls.

## 43.4 Define applicable system states

Include relevant:

- Loading.
- Empty.
- Error.
- Selected.
- Disabled.
- Processing.
- Pending.
- Confirmed.
- Unknown.
- Recovery.

Do not display success without authoritative verification.

## 43.5 Maintain scope control

- Modify only approved relevant scope.
- Preserve unrelated working functionality.
- Reuse existing components and services.
- Avoid unnecessary new dependencies.
- Avoid uncontrolled global styling changes.
- Identify material modifications requiring approval.

## 43.6 Verify actual results

Evaluate:

- Functional completeness.
- UX quality.
- Design system compliance.
- Component consistency.
- Navigation.
- Localization.
- Accessibility.
- Commercial accuracy.
- Transactional integrity.
- System-state behaviour.
- Relevant regression coverage.
- Product craft.

Do not claim tests passed without execution.

## 43.7 Report actual implementation

Every substantial AI implementation must provide:

1. Work scope.
2. Governing references.
3. Screens and components affected.
4. Existing components reused.
5. Files created, modified or removed.
6. Functional changes.
7. Design changes.
8. System states.
9. Tests executed.
10. Actual test results.
11. Identified defects.
12. Unverified requirements.
13. Outstanding dependencies.
14. Required approvals.
15. Recommended next action.
16. Applicable release or changelog reference.

---

# 44. Permanent independent audit instruction

When auditing Salona, the evaluator must not assume that the existing implementation is correct.

The evaluator must:

1. Identify the actual approved baseline.
2. Inspect the rendered implementation where available.
3. Review all applicable functional requirements.
4. Evaluate design system consistency.
5. Review realistic content.
6. Evaluate Arabic RTL and English LTR.
7. Verify applicable system states.
8. Evaluate accessibility.
9. Review commercial and transactional accuracy.
10. Identify unnecessary AI-style decoration.
11. Classify and prioritize defects.
12. Determine root causes.
13. Recommend appropriately scoped corrections.
14. Identify regression testing requirements.
15. Calculate supported quality scores.
16. Document unavailable evidence.
17. Provide a justified approval recommendation.

The audit must remain distinct from implementation.

Major redesigns must not be performed silently as part of an assessment.

---

# 45. Approved governance decisions

| Subject | Approved direction |
|---|---|
| Design authority | Single Product Design Constitution |
| Functional authority | Approved Functional Blueprint |
| Tokens | Centralized |
| Components | Shared and reusable |
| New components | Functionally justified |
| Screen production | Specification-driven |
| Design process | Structure before styling |
| Localization | Arabic first |
| Typography | Approved IBM Plex families |
| Visual canvas | White by default |
| Component density | Compact and accessible |
| Decorative elements | Restrained |
| AI aesthetics | Generic patterns prohibited |
| Product Craft Score | 90/100 target |
| Screen Quality Index | 90/100 target |
| Mandatory acceptance criteria | Independent verification |
| Defect classification | P0–P3 |
| Release blockers | Cannot be overridden by scores |
| Testing | Evidence-based |
| Regression | Impact-driven |
| Versioning | Controlled three-part convention |
| Change management | Classified and traceable |
| Material decisions | Explicit approval |
| AI changes | Controlled scope |
| Repository | Controlled integration |
| Pilot | Defined and verified scope |
| Production release | Authorized |
| Rollback | Protect legitimate records |
| Continuous improvement | Evidence-based |

---

# 46. Outstanding implementation validation

Chapter approval establishes design and governance direction.

The following items still require reconciliation with Salona's actual implementation.

| Subject | Required validation |
|---|---|
| Project structure | Existing files and repositories |
| Functional module versions | Actual approved document baseline |
| Token registry | Actual names and implementation |
| Component registry | Actual shared component inventory |
| Component APIs | Existing technical framework |
| Screen identifiers | Master screen register |
| Localization resources | Actual implementation |
| Design assets | Approved source files |
| Existing codebase | Actual architecture and conventions |
| Repository workflow | Actual branching and review system |
| Development environments | Actual infrastructure |
| Staging environment | Actual verification capability |
| Deployment process | Approved technical process |
| Test automation | Existing coverage and tools |
| Device support | Actual supported platforms |
| Accessibility coverage | Executed implementation tests |
| Product Craft scoring | Calibration through actual reviews |
| Screen Quality Index | Calibration through actual assessments |
| Security and privacy | Applicable verified technical controls |
| Database migrations | Tested recovery procedures |
| Pilot scope | Participating salons and supported functionality |
| Operational support | Actual support arrangements |
| Release ownership | Assigned responsible roles |
| Monitoring thresholds | Actual operational evidence |
| Regression coverage | Affected components and customer journeys |

Approval does not establish completed development, production readiness, legal compliance or verified customer performance.

---

# 47. Final governing statement

Salona is an established product architecture with approved design foundations, visual standards, interaction principles, customer experience requirements and functional responsibilities.

Every new screen must inherit these standards.

Every shared component must remain governed.

Every material decision must remain traceable.

Every design must support actual functionality.

Every commercial commitment must remain transparent.

Every customer interaction must preserve applicable accessibility and customer protections.

Every quality claim must be supported by evidence.

Every material modification must be controlled.

Every production release must be authorized and verified.

Salona must improve continuously without losing its identity, consistency or functional integrity.

**One product. One design system. One approved architecture.**

**Design intentionally. Reuse consistently. Verify rigorously. Evolve responsibly.**

**End of Chapter 10: Design Governance & Quality.**

**End of Module 00: Salona Product Design Constitution.**