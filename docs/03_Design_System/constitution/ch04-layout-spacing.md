SALONA | PRODUCT DESIGN CONSTITUTION
Chapter 04: Layout & Spacing
Module: 00 — Product Design Constitution
Version: 1.0
Status: Proposed for approval
Dependencies: Chapters 01, 02 and 03
Owner: Salona Product Management
Applicability: All customer-facing digital interfaces

01. Purpose and scope
This chapter establishes the structural design system governing the organization, positioning, spacing and responsive behaviour of Salona's interfaces.
The layout system must support the approved design philosophy, Functional Minimalism with High Information Efficiency, while preserving readability, accessibility, visual consistency and efficient task completion.
The chapter governs:
* Spacing tokens.
* Screen margins.
* Component padding.
* Layout grids.
* Content alignment.
* Section organization.
* Screen composition.
* Responsive behaviour.
* Safe areas.
* Scrollable and fixed interface regions.
All existing and future Salona interfaces must comply with these standards once approved.

02. Research foundation
Source	Established principle	Salona application
Nielsen Norman Group	Proximity communicates relationships between elements.	Related content must appear closer together.
Nielsen Norman Group	Whitespace can establish meaningful content groups.	Prefer spacing over unnecessary containers.
Apple Human Interface Guidelines	Layouts should adapt to device dimensions and system safe areas.	Avoid rigid device-specific layouts.
WCAG 2.2	Applicable web content must remain accessible when viewport dimensions and text sizes change.	Support responsive reflow and text enlargement.
Google Material Design	Layouts should use reusable structural and adaptive patterns.	Establish centralized spacing and grid tokens.
The exact spacing values, margins, breakpoints and layout dimensions in this chapter are proposed Salona-specific decisions rather than universally optimal measurements.

03. Layout philosophy
3.1 Governing principle
Compact, Structured and Adaptive Layouts
Every area of the interface must contribute to information communication, customer interaction or meaningful visual organization.
Whitespace is a functional design tool. It must not be introduced solely to create an impression of luxury or visual sophistication.
3.2 Required layout characteristics
Attribute	Required direction
Screen organization	Structured and predictable
Information density	Medium to high, according to the task
Horizontal margins	Consistent and controlled
Vertical spacing	Based on information relationships
Alignment	Precise and RTL-aware
Component padding	Compact and functional
Screen width	Responsive
Screen height	Content-driven
Whitespace	Purposeful
Content grouping	Natural before container-based
Navigation	Integrated
Layout behaviour	Adaptive rather than fixed
3.3 Structural priorities
When layout requirements conflict, the following priorities apply:
1. Functional accessibility.
2. Content completeness.
3. Customer task efficiency.
4. Readability.
5. Logical information grouping.
6. Alignment and consistency.
7. Visual balance.
8. Decorative considerations.
A visually balanced layout must never take precedence over accessible interaction or essential information.

04. Master spacing system
4.1 Spacing architecture
Salona adopts a four-unit base spacing system, with eight-unit increments used for most standard layout relationships.
Smaller increments are reserved for compact internal relationships and optical adjustments.
All spacing values must reference approved tokens.
4.2 Master spacing tokens
Token	Value	Intended application
space.0	0	No separation
space.2	2	Exceptional optical adjustment
space.4	4	Closely related information
space.8	8	Standard internal spacing
space.12	12	Compact component padding
space.16	16	Standard component and screen spacing
space.20	20	Comfortable content separation
space.24	24	Standard section separation
space.32	32	Major section separation
space.40	40	Exceptional structural separation
space.48	48	Large focused content separation
space.64	64	Exceptional large-screen layouts
The default functional interface should primarily use spacing values between 4 and 24 units.
Values of 32 units and above must be used selectively.
Arbitrary spacing values such as 17, 23 or 37 must not be introduced independently within individual screens.
4.3 Semantic spacing tokens
Semantic token	Default value
spacing.text-related	4
spacing.icon-label	8
spacing.inline	8
spacing.component-compact	12
spacing.component-standard	16
spacing.list-items	12
spacing.form-fields	16
spacing.section	24
spacing.section-major	32
spacing.screen-horizontal	16
spacing.screen-horizontal-wide	24
Components should reference semantic spacing roles where available instead of repeatedly assigning numerical values.

05. Screen margins
5.1 Standard mobile margins
The standard horizontal content margin for Salona is 16 logical design units on each side.
This provides sufficient separation from device edges while maintaining efficient use of available screen width.
Screen context	Horizontal margin
Standard mobile screen	16
Narrow mobile screen	12–16
Large mobile screen	16–20
Tablet	24–32
Wider web layout	32–48, within a controlled content width
The standard mobile margin must remain consistent across equivalent screens.
5.2 Margin application
The following elements should align to the primary screen content boundary:
* Page titles.
* Section headings.
* Search controls.
* Salon listings.
* Service lists.
* Form fields.
* Pricing information.
* Booking summaries.
* Navigation content.
* Primary action areas.
Individual components must not introduce unrelated horizontal offsets.
5.3 Full-bleed content
Full-bleed content may extend to the screen edges where functionally appropriate.
Approved use cases include:
Component	Full-bleed permission
Salon profile cover	Conditional
Expanded image gallery	Permitted
Maps	Permitted
Bottom navigation background	Permitted
Modal backdrop	Permitted
Bottom sheet background	Permitted
Routine text content	Not permitted
Form fields	Not permitted
Service rows	Content retains standard margins
Primary button	Retains appropriate horizontal margins
A full-bleed surface does not mean its internal text or controls should touch the edges of the screen.

06. Component padding
6.1 Padding philosophy
Padding refers to the internal space between a component's boundary and its content.
Padding must provide comfortable interaction and readability without artificially enlarging components.
6.2 Master component padding register
Component	Horizontal padding	Vertical padding
Small action button	12	6–8
Standard button	16–20	10–12
Primary booking button	20	12
Filter chip	12	6–8
Category selector	12	8
Search field	12–16	10–12
Standard input	12–16	12
Service row	0–12	12
Settings row	0–8	12
Salon listing content	0	8
Structured card, when needed	12–16	12–16
Status message	0–12	4–8
Contextual information group	12–16	12
Modal dialog	24	24
Bottom sheet	16–24	16–24
Sticky booking footer	16	12
These are default composition values. Final component heights must accommodate their typography, content and interactive areas.
6.3 Padding restrictions
Excessive padding must not be used to make an ordinary component appear more important.
Before increasing a component's padding, the designer must establish whether the additional space improves interaction, comprehension or accessibility.
Components must expand naturally when their content requires more space.
Padding must not be reduced below usable dimensions simply to fit a fixed layout.

07. Content spacing and proximity
7.1 Information relationship system
Spacing must communicate the relationship between information.
Closely related elements should be visually grouped. Unrelated sections should receive greater separation.
Relationship	Default spacing
Service name to duration	4
Salon name to location	4
Price to pricing qualifier	4
Heading to supporting description	4–8
Icon to associated text	8
Input label to field	8
Field to helper text	4–8
Photograph to associated listing information	8–12
Between related controls	8–12
Between form fields	16
Between repeated content groups	12–16
Section heading to content	12
Between standard sections	24
Between major sections	32
Spacing values must reflect actual information relationships rather than being applied uniformly across every element.
7.2 Content grouping hierarchy
The preferred methods of organizing information are:
Priority	Method
1	Alignment
2	Proximity
3	Whitespace
4	Subtle divider
5	Neutral supporting surface
6	Enclosing container
An enclosing container must not be introduced when alignment and spacing already establish a clear relationship.
7.3 Section spacing
The default separation between standard sections is 24 units.
Major transitions between unrelated content areas may use 32 units.
Sections with closely related functionality may use 16 units.
Spacing above 32 units requires a specific structural reason, particularly on mobile screens.

08. Layout grid system
8.1 Grid architecture
Salona must use responsive layout grids rather than manually positioning elements using absolute screen coordinates.
The grid establishes consistent alignment and supports adaptation across different device widths.
Layout context	Proposed columns	Gutter
Mobile	4	12
Tablet	8	16
Wide web interface	12	24
These columns represent structural alignment guides, not a mandatory number of visible content items.
A component may occupy multiple grid columns according to its purpose.
8.2 Mobile grid application
The primary mobile layout is a single continuous content column.
Multi-column layouts are permitted for content that benefits from direct comparison and can remain readable at the available width.
Component	Default arrangement
Page title	Full content width
Search field	Full content width
Salon listing	One or two columns, according to available width
Service list	One column
Specialist gallery	Adaptive columns
Category grid	Three or four items where comfortably readable
Time slots	Two or three columns
Form fields	One column
Booking summary	One column
Primary booking action	Full available content width
Account settings	One column
Column counts must adapt to content requirements and accessibility settings.
The layout must not retain a fixed column count when doing so creates unreadable labels or inaccessible controls.
8.3 Grid calculation
Available content width is calculated from the viewport width, applicable safe-area insets and horizontal margins.
For equal-width columns:
Column width = (Available content width − Total gutter width) ÷ Number of columns
For a standard 390-unit mobile viewport with 16-unit margins and no additional horizontal safe-area inset:
* Available content width: 358 units.
* Two-column gutter: 12 units.
* Each column: 173 units.
The system must calculate available width dynamically rather than hard-code the resulting component width.
8.4 Horizontal carousels
Horizontal scrolling may be used for relevant discovery content, image galleries and categories.
Carousels must:
* Have a clear functional purpose.
* Maintain consistent item dimensions.
* Indicate when additional content is available.
* Preserve access to essential information.
* Support RTL scrolling behaviour.
* Avoid hiding primary actions or required information.
Carousels must not become the default structure for every homepage section.

09. Alignment system
9.1 Primary alignment
Salona is an Arabic-first product.
The primary interface alignment follows the logical start of the reading direction.
For Arabic, this normally means right alignment. For English, it normally means left alignment.
Developers must use logical start and end positioning rather than hard-coding left and right for every component.
9.2 Alignment register
Element	Default alignment
Arabic headings	Right
Arabic body content	Right
English headings	Left
English body content	Left
Button labels	Centre
Input labels	Reading-direction start
Input values	Appropriate to content type
Prices in comparison lists	Consistent numerical column
Booking summary labels	Reading-direction start
Booking summary values	Opposite alignment where useful
Service durations	Aligned with associated service
Navigation labels	Centre within destination
Calendar dates	Centre
Time slot labels	Centre
Status messages	Reading-direction start
Empty state content	Centre when appropriate
Confirmation content	Context-dependent
Phone numbers	Correct left-to-right numerical rendering
9.3 Optical alignment
Optical adjustments may be introduced when mathematically aligned elements appear visually misaligned because of their shape, typography or icon geometry.
The two-unit spacing token may be used for controlled optical corrections.
Optical adjustments must not become an excuse for inconsistent component positioning.
9.4 Alignment restrictions
The following are prohibited:
* Random indentation between equivalent components.
* Unrelated alignment boundaries within one screen.
* Centred paragraphs on ordinary functional screens.
* Justified Arabic paragraphs in narrow mobile layouts.
* Manual positioning that breaks when text length changes.
* Misalignment between headings, photographs, controls and associated content.

10. Screen composition architecture
10.1 Standard screen structure
Every screen must be composed from appropriate functional regions.
Region	Purpose
System safe area	Protect content from device-level obstructions
Navigation header	Identify the current destination and navigation options
Context area	Present relevant search, location or booking context
Main content	Support the customer's primary task
Supporting content	Provide related information
Action area	Present relevant primary or secondary actions
Bottom navigation	Provide access to primary destinations where applicable
Bottom safe area	Protect controls from system gestures
Not every screen requires every region.
Regions that do not serve the current task must be omitted.
10.2 Screen templates
Salona should maintain reusable structural templates.
Template	Primary structure
Discovery	Header, search, categories, relevant results
Search results	Search controls, filters, matching results
Salon profile	Identity, imagery, services, supporting information
Functional list	Header, organized rows and relevant actions
Form	Title, fields, validation and submission action
Booking selection	Current context, available choices and next action
Booking summary	Structured details, price, conditions and confirmation
Confirmation	Verified status, essential details and next action
Settings	Header and organized functional rows
Empty state	Situation, useful explanation and recovery action
Error state	Problem, relevant details and recovery action
Modal	Focused task, content and appropriate actions
Template structures must comply with the approved functional product modules.
10.3 Screen height
Salona must not design screens as fixed-height canvases.
Content should determine the actual height required.
The application must remain usable on devices with different aspect ratios, display dimensions and accessibility text settings.
Screens must not depend on a specific viewport height to maintain functionality.
10.4 Initial viewport
The initial visible area must prioritize content related to the primary customer task.
Screen	Initial viewport priority
Homepage	Search, location and relevant discovery content
Search	Query, active filters and initial matching results
Salon profile	Salon identity, relevant attributes and service access
Service list	Service categories and available services
Specialist selection	Available specialists
Appointment selection	Available dates or times
Booking summary	Booking details and confirmation path
My bookings	Nearest upcoming appointment
Account	Primary account management options
Decorative content must not occupy the majority of the initial viewport at the expense of functional information.

11. Component dimension foundations
11.1 Dimension philosophy
Components must be sized according to their content, interaction requirements and approved typography.
Salona will primarily use compact and medium-sized components.
Large variants may be introduced for accessibility or specific functional requirements but must not become the default treatment.
11.2 Preliminary component dimensions
The following values establish the layout baseline for Chapter 05.
Component	Default visual dimension
Small button	32–36
Standard button	40–44
Primary booking button	48
Large button	52, exceptional
Search field	44–48
Standard input	48–52
Filter chip	32–36
Standard functional row	48–56
Settings row	48–56
Service row	64–80
Compact specialist portrait	40–48
Standard specialist portrait	56–64
Standard icon	20
Navigation icon	24
Small functional icon	16
Top navigation bar	48–56, excluding system insets
Bottom navigation content	56–64, excluding system insets
Standard divider	1
Standard bottom sheet handle	32 × 4
These are logical design units. Final component specifications will be established in Chapter 05.
The component must expand when necessary to accommodate its content.
11.3 Minimum interactive areas
Visual dimensions must be distinguished from interactive dimensions.
Platform	Salona interaction target
iOS	At least 44 × 44 pt
Android	At least 48 × 48 dp
Mobile web	Aim for 48 × 48 CSS px for routine touch controls
Applicable accessibility requirements must also be met.
Compact visual elements may retain larger interactive areas where appropriate.
Adjacent interactive areas must not overlap.

12. Navigation and action positioning
12.1 Top navigation
Top navigation must maintain consistent structural alignment across equivalent screens.
The header should contain only relevant navigation controls, titles and actions.
Headers must not become large promotional areas.
The navigation structure and destination hierarchy will be defined in Chapter 06.
12.2 Bottom navigation
Bottom navigation must remain integrated with the white page canvas.
Property	Proposed direction
Background	White
Content height	56–64
Horizontal alignment	Equal destination distribution
Separation	Subtle divider where required
Bottom inset	Dynamic system safe area
Shadows	None by default
Floating treatment	Not used by default
Bottom navigation must not conceal scrollable content.
12.3 Sticky booking actions
A sticky primary action may be used where persistent access materially improves booking completion.
The sticky action region must:
* Use the approved white surface.
* Maintain consistent horizontal margins.
* Display essential pricing information where required.
* Respect the bottom safe area.
* Remain accessible when content scrolls.
* Avoid covering cancellation conditions or other critical information.
The booking action may remain visible while customers review services, select appointments or review their booking.
It must not create unnecessary duplicate primary actions.
12.4 Navigation and sticky-action conflicts
When a dedicated booking flow requires a persistent booking action, the interface must follow its approved navigation pattern.
Bottom navigation and sticky actions must not compete for screen space unnecessarily.
Removing or replacing bottom navigation during a focused flow requires compliance with the navigation architecture in Chapter 06.

13. Responsive layout system
13.1 Responsive philosophy
Salona must adapt to available space instead of simply scaling the entire interface.
A larger device should provide additional useful information or a more appropriate layout.
It must not automatically result in oversized fonts, buttons, photographs or empty spaces.
13.2 Proposed layout breakpoints
Layout class	Available width	Structural direction
Narrow mobile	Below 360	Compact single-column layout
Standard mobile	360–599	Standard mobile layout
Medium	600–839	Adaptive tablet or wide-mobile layout
Expanded	840–1199	Multi-column layouts where useful
Wide	1200 and above	Controlled desktop web layout
These are proposed Salona layout classes.
The system should use actual available window width rather than device model names to determine the applicable layout.
13.3 Responsive component behaviour
Component	Narrow layout	Standard mobile	Expanded layout
Salon results	One column	One or two columns	Adaptive grid
Service list	One column	One column	One or multiple panels
Search	Full content width	Full content width	Controlled width
Categories	Fewer visible items	Adaptive grid	More visible items
Time slots	Two columns where needed	Three columns where suitable	Adaptive grid
Forms	Single column	Single column	Controlled maximum width
Booking summary	Stacked	Stacked	Main content with summary panel where appropriate
Navigation	Mobile pattern	Mobile pattern	Adaptive pattern
Responsive layouts must preserve the same functional requirements and approved terminology.
13.4 Maximum content widths
The following proposed widths prevent content from becoming unnecessarily stretched on wider screens.
Content type	Maximum width
Authentication form	480
Standard functional form	560
Booking summary content	640
Long-form policy content	720
General desktop content	1200
Mobile layouts use the available content width within their approved margins.
On wider devices, forms and text-heavy content should remain within readable width limits rather than occupying the entire screen.
13.5 Reflow requirements
Applicable web content must support reflow at an equivalent width of 320 CSS pixels without losing essential information or functionality.
Ordinary text content must not require horizontal scrolling.
Content that genuinely requires two-dimensional presentation may receive an appropriate exception consistent with accessibility requirements.
Responsive reflow must preserve logical reading order and customer control.

14. Safe areas and system insets
14.1 Safe-area philosophy
A safe area is the region of the screen that is not obstructed by device-level interface elements, such as:
* Display cutouts.
* Camera notches.
* Status bars.
* System gesture indicators.
* Navigation bars.
* Rounded display corners.
* On-screen keyboards.
Salona must respect dynamically calculated safe areas rather than assigning universal fixed values.
14.2 Safe-area register
Region	Required behaviour
Top safe area	Prevent titles and controls from appearing beneath system elements.
Bottom safe area	Keep interactive controls clear of system gesture regions.
Horizontal safe area	Protect content on supported orientations and devices.
Keyboard inset	Keep active fields and relevant actions accessible.
Full-screen imagery	May extend beneath safe areas while controls remain protected.
Bottom sheets	Respect safe areas within their interactive content.
Sticky action areas	Position controls above applicable system insets.
14.3 Safe-area implementation
Safe-area values must come from native platform APIs or supported browser environment variables.
Developers must avoid:
* Fixed notch compensation values.
* Fixed device-specific status bar heights.
* Hard-coded home-indicator spacing.
* Duplicate inset padding.
* Controls positioned beneath system gestures.
* Adding safe-area offsets independently when the parent layout already applies them.
System insets must be handled consistently through shared layout components.

15. Scrolling and fixed regions
15.1 Scrolling philosophy
Scrolling is acceptable when it exposes useful information.
Unnecessary scrolling caused by oversized components, repetitive content or excessive spacing must be minimized.
15.2 Scroll behaviour
Requirement	Standard
Ordinary screen content	Vertical scrolling
Galleries and discovery carousels	Horizontal scrolling where appropriate
Essential functional lists	Prefer vertical scrolling
Nested vertical scrolling	Avoid by default
Scroll restoration	Preserve position where appropriate
Returning from a profile	Restore relevant search or listing context
Sticky controls	Must not obstruct content
Loading content	Preserve layout stability
Pagination	Appropriate to content volume and performance
15.3 Fixed and sticky elements
Fixed elements must have a clear functional purpose.
Examples include:
* Primary bottom navigation.
* Relevant search or filtering controls.
* Booking confirmation actions.
* Contextual headers where necessary.
Excessive simultaneous sticky regions are prohibited because they reduce the available content area.
The scrollable region must include appropriate space for any persistent footer or overlay.

16. Keyboard and form layout behaviour
The appearance of the keyboard must not prevent customers from completing forms or booking tasks.
Requirement	Standard
Active input	Remains visible
Focused field	Scroll into view when required
Validation message	Remains associated with the relevant field
Submit action	Remains accessible through appropriate scrolling or positioning
Keyboard dismissal	Available through expected platform behaviour
Form height	Adaptive
Bottom navigation	Adjust according to the approved keyboard interaction pattern
The layout must respond to the actual keyboard inset rather than assuming a fixed keyboard height.
Opening or closing the keyboard must not erase customer input or unnecessarily reset the current screen.

17. Arabic-first layout requirements
Arabic layout must be designed as the original experience rather than retrofitted through visual mirroring.
Requirement	Standard
Primary alignment	RTL logical start
Content order	Meaningful Arabic reading sequence
Navigation direction	Mirrored where appropriate
Directional icons	Mirrored when their meaning depends on direction
Non-directional icons	Preserve original orientation
Numbers	Preserve correct numerical direction
Phone numbers	Preserve correct LTR formatting
Mixed-language content	Apply appropriate bidirectional handling
Horizontal galleries	Support RTL interaction
Component expansion	Accommodate longer Arabic content
Manual reversal of text strings or arbitrary reversal of visual elements is prohibited.
The detailed Arabic and bilingual implementation standard will be established in Chapter 08.

18. Consolidated governing layout rules
18.1 Spacing and margins
ID	Mandatory rule	Basis
LS-S01	All routine spacing must use approved tokens.	D
LS-S02	Use a four-unit base spacing system.	D
LS-S03	Maintain consistent horizontal screen margins.	D
LS-S04	Use 16 units as the standard mobile horizontal margin.	D
LS-S05	Related content must receive smaller separation than unrelated content.	E
LS-S06	Use 24 units as the standard section separation.	D
LS-S07	Avoid spacing introduced solely for decorative purposes.	D
LS-S08	Preserve sufficient space for readable and accessible interactions.	S + D
LS-S09	Do not introduce unnecessary component padding.	D
LS-S10	Use whitespace before adding unnecessary containers.	E + D
18.2 Grid and alignment
ID	Mandatory rule	Basis
LS-G01	Use approved responsive grid structures.	D
LS-G02	Align equivalent components to consistent content boundaries.	E + D
LS-G03	Use logical start and end alignment.	S + D
LS-G04	Preserve meaningful information relationships through alignment.	E
LS-G05	Align comparable numerical information consistently.	E
LS-G06	Use multi-column layouts only when content remains usable.	D
LS-G07	Allow grid columns to adapt to available width.	D
LS-G08	Avoid arbitrary absolute positioning for ordinary content.	D
LS-G09	Document optical adjustments where required.	D
18.3 Screen composition
ID	Mandatory rule	Basis
LS-C01	Every screen must have a defined functional composition.	D
LS-C02	Use reusable structural screen templates.	D
LS-C03	Omit interface regions without a functional purpose.	D
LS-C04	Prioritize useful information in the initial viewport.	E + D
LS-C05	Use content-driven heights rather than fixed screen heights.	D
LS-C06	Select compact component variants where appropriate.	D
LS-C07	Keep primary actions accessible at relevant decision points.	E
LS-C08	Do not allow persistent controls to conceal essential content.	S + D
LS-C09	Avoid unnecessary simultaneous sticky regions.	D
LS-C10	Maintain structural consistency across equivalent screens.	E + D
18.4 Responsive behaviour
ID	Mandatory rule	Basis
LS-R01	Layouts must respond to actual available window dimensions.	D + E
LS-R02	Preserve essential information across responsive layouts.	S
LS-R03	Do not automatically enlarge all components on wider screens.	D
LS-R04	Use controlled maximum widths for forms and long-form text.	D
LS-R05	Allow content to reflow when text sizes increase.	S
LS-R06	Avoid unnecessary horizontal scrolling.	S + D
LS-R07	Reduce columns before compromising text readability.	D
LS-R08	Preserve meaningful visual and accessible reading order.	S
LS-R09	Test layouts at narrow and expanded widths.	D
LS-R10	Responsive changes must not remove approved functionality.	D
18.5 Interaction areas and system insets
ID	Mandatory rule	Basis
LS-A01	Distinguish visual dimensions from interactive dimensions.	S + D
LS-A02	Meet applicable touch target requirements and internal platform targets.	S + D
LS-A03	Interactive areas must not overlap.	D
LS-A04	Respect dynamically calculated system safe areas.	D + E
LS-A05	Do not hard-code device-specific inset dimensions.	D
LS-A06	Avoid duplicate safe-area padding.	D
LS-A07	Focused form fields must remain accessible when the keyboard appears.	E + D
LS-A08	Sticky and fixed controls must respect system insets.	D
LS-A09	Preserve accessible interaction and navigation across device dimensions.	S + D
18.6 Scrolling and RTL
ID	Mandatory rule	Basis
LS-B01	Scrolling must reveal meaningful information.	D
LS-B02	Avoid unnecessary nested scrolling.	D
LS-B03	Preserve relevant scroll positions when returning to previous screens.	E
LS-B04	Horizontal scrolling must have a documented functional purpose.	D
LS-B05	Reserve space for persistent interface elements.	D
LS-B06	Preserve RTL content organization and navigation.	D
LS-B07	Mirror directional elements only where semantically appropriate.	D + E
LS-B08	Preserve numerical and mixed-language direction.	S + D
Evidence classifications follow Chapter 01.
S = Recognized standard
E = Evidence-supported principle
D = Salona design decision
H = Hypothesis requiring customer validation

19. Prohibited layout patterns
Category	Prohibited default treatment
Margins	Random screen-specific horizontal spacing
Padding	Oversized internal component padding
Alignment	Inconsistent content boundaries
Sections	Excessive empty space between related information
Components	Large controls used solely for visual emphasis
Containers	Repeated nested cards
Screen dimensions	Fixed-height mobile screens
Responsiveness	Scaling the entire interface proportionally
Grids	Fixed column counts that compromise usability
Typography	Reducing font size to compensate for poor layout
Overflow	Clipped essential information
Scrolling	Unnecessary horizontal or nested scrolling
Navigation	Multiple competing fixed navigation regions
Safe areas	Fixed notch and system bar dimensions
Keyboard	Active fields hidden behind the keyboard
RTL	Hard-coded left-to-right component positioning
Images	Oversized decorative imagery displacing useful content
Density	Artificial whitespace intended to create a luxury appearance
Accessibility	Small or overlapping interaction areas
Composition	Large welcome sections before ordinary functionality
Exceptions must follow the governance process established in Chapter 01.

20. Master technical layout token register
The following implementation establishes the proposed web layout reference.
:root {
  /* Primitive spacing */

  --space-0: 0;
  --space-2: 2px;
  --space-4: 4px;
  --space-8: 8px;
  --space-12: 12px;
  --space-16: 16px;
  --space-20: 20px;
  --space-24: 24px;
  --space-32: 32px;
  --space-40: 40px;
  --space-48: 48px;
  --space-64: 64px;

  /* Semantic spacing */

  --spacing-text-related: var(--space-4);
  --spacing-icon-label: var(--space-8);
  --spacing-inline: var(--space-8);

  --spacing-component-compact: var(--space-12);
  --spacing-component-standard: var(--space-16);

  --spacing-form-fields: var(--space-16);
  --spacing-list-items: var(--space-12);

  --spacing-section: var(--space-24);
  --spacing-section-major: var(--space-32);

  /* Page layout */

  --screen-margin: var(--space-16);
  --screen-margin-wide: var(--space-24);

  --grid-gutter: var(--space-12);
  --grid-gutter-expanded: var(--space-16);

  /* Component dimension foundations */

  --button-height-small: 36px;
  --button-height-standard: 44px;
  --button-height-primary: 48px;

  --input-min-height: 48px;
  --search-min-height: 44px;

  --row-min-height: 48px;
  --service-row-min-height: 64px;

  --touch-target-min: 48px;

  /* Content widths */

  --content-max-auth: 480px;
  --content-max-form: 560px;
  --content-max-booking: 640px;
  --content-max-reading: 720px;
  --content-max-wide: 1200px;
}
20.1 Page composition
.page-content {
  box-sizing: border-box;
  width: 100%;

  max-width: var(--content-max-wide);
  margin-inline: auto;

  padding-inline: var(--screen-margin);
  min-width: 0;
}
20.2 Section composition
.content-section {
  display: flex;
  flex-direction: column;
  gap: var(--space-12);
  min-width: 0;
}

.content-section + .content-section {
  margin-block-start: var(--spacing-section);
}
20.3 Responsive grid
.discovery-grid {
  display: grid;

  grid-template-columns:
    repeat(
      auto-fit,
      minmax(min(100%, 160px), 1fr)
    );

  gap: var(--grid-gutter);
}
The 160-pixel minimum is a provisional implementation threshold. Actual listing cards must be tested with IBM Plex Sans Arabic and real salon information.
20.4 Responsive screen margins
@media (max-width: 359px) {
  :root {
    --screen-margin: 12px;
  }
}

@media (min-width: 600px) {
  :root {
    --screen-margin: 24px;
    --grid-gutter: 16px;
  }
}

@media (min-width: 1200px) {
  :root {
    --screen-margin: 32px;
    --grid-gutter: 24px;
  }
}
20.5 Safe-area-aware action region
.booking-footer {
  background: var(--surface-canvas);

  padding-inline: var(--screen-margin);
  padding-block-start: var(--space-12);

  padding-block-end:
    calc(
      var(--space-12) +
      env(safe-area-inset-bottom, 0px)
    );

  border-block-start:
    1px solid var(--border-divider);
}
The parent layout must not apply the same bottom safe-area inset again.
These examples establish implementation patterns rather than complete production stylesheets. Native applications must use equivalent platform-supported layout and safe-area mechanisms.

21. Consolidated quality assurance
Every new or modified Salona screen must pass the following layout acceptance criteria.
ID	Acceptance criterion
LS-QA01	All routine spacing follows approved tokens.
LS-QA02	Horizontal screen margins are consistent.
LS-QA03	Related information is visually grouped.
LS-QA04	Section spacing reflects meaningful information relationships.
LS-QA05	No unnecessary padding or decorative whitespace exists.
LS-QA06	Equivalent components align consistently.
LS-QA07	Grid layouts adapt to available screen width.
LS-QA08	The initial viewport prioritizes useful content.
LS-QA09	Screen composition follows the relevant functional template.
LS-QA10	Component dimensions reflect their content and purpose.
LS-QA11	Essential information remains complete.
LS-QA12	Text remains readable across supported device widths.
LS-QA13	Interactive areas meet applicable requirements.
LS-QA14	Adjacent touch targets do not overlap.
LS-QA15	Responsive layouts preserve functionality.
LS-QA16	Enlarged accessibility text can reflow naturally.
LS-QA17	No essential text is clipped by fixed-height containers.
LS-QA18	System safe areas are correctly respected.
LS-QA19	Safe-area padding is not applied twice.
LS-QA20	Active input fields remain accessible when the keyboard appears.
LS-QA21	Fixed controls do not obscure essential information.
LS-QA22	Scroll behaviour supports efficient task completion.
LS-QA23	Relevant scroll positions are preserved where appropriate.
LS-QA24	Arabic and mixed-direction layouts render correctly.
LS-QA25	No unauthorized layout tokens or component dimensions are used.
LS-QA26	No prohibited layout patterns appear without approved justification.
LS-QA27	The layout remains usable across supported orientations and window sizes.
LS-QA28	All applicable accessibility requirements pass verification.
All applicable criteria must pass before release.
Any exception must be documented and explicitly approved.
Critical accessibility, content visibility and booking functionality failures must block release.
21.1 Minimum layout testing matrix
Test context	Proposed verification width
Accessibility reflow	320
Narrow mobile	360
Standard mobile	390
Large mobile	430
Medium layout	600
Tablet	768
Expanded layout	1024
Wide web	1440
Each applicable layout should be tested using:
* Realistic short and long Arabic content.
* Mixed Arabic and English text.
* Large prices and booking references.
* Default and enlarged text settings.
* Empty and populated data states.
* Keyboard-open states.
* Devices with different safe-area configurations.
These widths are proposed testing checkpoints, not an exhaustive list of supported devices.

22. Implementation instructions
22.1 Mandatory design workflow
Step	Required activity
1	Identify the approved functional product module.
2	Apply the design foundations and visual identity standards.
3	Use the approved IBM Plex typography system.
4	Identify the customer's primary task.
5	Assign the appropriate information density.
6	Select the relevant structural screen template.
7	Establish the content grid and alignment boundaries.
8	Apply approved margin and spacing tokens.
9	Select appropriate component dimensions.
10	Establish scrollable, sticky and fixed regions.
11	Validate safe areas and keyboard behaviour.
12	Test responsive and accessibility layouts.
13	Conduct the consolidated layout audit.
14	Document and obtain approval for any deviations.
22.2 AI implementation restrictions
AI systems must not independently:
* Change approved screen margins.
* Generate arbitrary spacing values.
* Introduce unrelated grid systems.
* Enlarge components to fill empty space.
* Add decorative whitespace.
* Introduce unnecessary content containers.
* Use fixed screen heights for ordinary layouts.
* Reduce font sizes to compensate for poor composition.
* Create device-specific layout hacks without justification.
* Hide essential information to preserve an aesthetic layout.
* Claim responsive or accessibility compliance without testing.
Unresolved component dimensions must be referred to the relevant design system specification.

23. Research reference register
Reference	Source
LS-R01	Apple Human Interface Guidelines — Layout: https://developer.apple.com/design/human-interface-guidelines/layout
LS-R02	Apple — Positioning Content Relative to the Safe Area: https://developer.apple.com/documentation/UIKit/positioning-content-relative-to-the-safe-area
LS-R03	Nielsen Norman Group — Proximity Principle in Visual Design: https://www.nngroup.com/articles/gestalt-proximity/
LS-R04	Nielsen Norman Group — Common Region and Content Grouping: https://www.nngroup.com/articles/common-region/
LS-R05	Google Material Design — https://m3.material.io/
LS-R06	W3C — WCAG 2.2: https://www.w3.org/TR/WCAG22/
LS-R07	W3C — Understanding Reflow: https://www.w3.org/WAI/WCAG22/Understanding/reflow.html
These sources support the principles of proximity, structural organization, adaptive layout and accessible content presentation.
The specific Salona token values, component dimensions, grid structures and breakpoint choices require implementation and usability validation.

24. Decision register
Reference	Proposed standard	Status
LS-01-A	Four-unit base spacing system	Proposed
LS-01-B	Centralized spacing tokens	Proposed
LS-01-C	Standard 16-unit mobile margin	Proposed
LS-01-D	Standard 24-unit section spacing	Proposed
LS-01-E	Compact component padding	Proposed
LS-02-A	Responsive 4, 8 and 12-column grids	Proposed
LS-02-B	Logical RTL-first alignment	Proposed
LS-02-C	Proximity-first information grouping	Proposed
LS-03-A	Reusable screen composition templates	Proposed
LS-03-B	Content-driven screen heights	Proposed
LS-03-C	Compact and medium component dimension foundations	Proposed
LS-03-D	Controlled sticky and fixed regions	Proposed
LS-04-A	Responsive window-width classifications	Proposed
LS-04-B	Controlled maximum content widths	Proposed
LS-04-C	Dynamic safe-area handling	Proposed
LS-04-D	Adaptive keyboard behaviour	Proposed
LS-04-E	Accessible responsive reflow	Proposed
LS-04-F	Mandatory layout acceptance audit	Proposed
24.1 Specifications deferred
Specification	Responsible chapter
Final button dimensions and variants	Chapter 05
Final input and form component design	Chapter 05
Final card and list component specifications	Chapter 05
Detailed navigation structure	Chapter 06
Animation and transition behaviour	Chapter 07
Complete system state layouts	Chapter 07
Detailed accessibility and RTL implementation	Chapter 08
Marketplace and booking optimization	Chapter 09
Design system governance	Chapter 10
25. Final governing statement
Salona's layout system must make information easy to discover, understand, compare and act upon.
Spacing must communicate relationships. Alignment must establish order. Component dimensions must reflect functionality. Responsive behaviour must preserve accessibility and customer control.
The application must remain compact without becoming crowded, structured without becoming rigid, and adaptive without becoming inconsistent.
All layout decisions must support the approved product design philosophy:
Maximum functionality. Minimum complexity. Every element earns its place.
End of Chapter 04 — Layout & Spacing.
