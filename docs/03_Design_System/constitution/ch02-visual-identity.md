SALONA | PRODUCT DESIGN CONSTITUTION
Chapter 02: Visual Identity
Module: 00 — Product Design Constitution
Version: 1.0
Status: Approved and consolidated
Dependency: Chapter 01 — Design Foundations
Owner: Salona Product Management
Applicability: All customer-facing digital interfaces

01. Purpose and scope
This chapter establishes Salona's visual identity and the technical standards governing the appearance of its digital interfaces.
It translates the approved design philosophy, Functional Minimalism with High Information Efficiency, into a consistent visual system covering colours, backgrounds, surfaces, geometry, borders, elevation, photography and illustrations.
The visual identity must support customer understanding, functional clarity, accessibility and efficient interaction.
All existing and future screens must comply with this chapter. Designers, developers and AI systems must use the approved visual tokens rather than independently determining visual properties for individual screens.
Typography, spacing, component dimensions and detailed interaction behaviour will be governed by subsequent chapters.

02. Visual identity architecture
2.1 Governing visual systems
Salona's visual identity consists of six complementary systems.
Reference	System	Governing principle
VS-01	Neutral-First Colour System	Neutral colours dominate functional interfaces.
VS-02	Semantic Minimalism	Colour communicates meaning rather than decoration.
VS-03	Flat White Canvas System	Content exists primarily on a continuous white surface.
VS-04	Controlled Geometry System	Components use precise, moderate and consistent shapes.
VS-05	Zero-Elevation Default	Ordinary content remains flat.
VS-06	Authentic Content-First Imagery	Photography supports customer decisions and represents actual content.
2.2 Visual characteristics
Attribute	Required direction
Primary background	Pure white
Supporting colours	Neutral greys
Primary text	Near-black
Brand presence	Restrained and purposeful
Functional colour	Contextual and semantic
Surface composition	Flat and continuous
Corner geometry	Moderately rounded
Borders	Functional and minimal
Shadows	None by default
Photography	Authentic and representative
Illustrations	Restrained and functional
Visual complexity	Controlled
Overall appearance	Contemporary, structured and information-efficient
Salona must not resemble a traditional administrative dashboard, a decorative beauty website or a generic AI-generated application.

03. Colour system
3.1 Colour philosophy
Salona adopts a Neutral-First Colour System.
The interface must remain predominantly neutral, allowing useful content, photography and meaningful interactions to receive appropriate attention.
Brand colours must complement the product rather than dominate every screen.
Colour distribution is determined by functional requirements. No mandatory percentage of brand colour, neutral colour or background colour is imposed.
3.2 Colour architecture
All colours must belong to one of the following functional families.
Family	Purpose
Neutral	Backgrounds, surfaces and structural elements
Text	Information hierarchy and readability
Brand	Approved brand identity and selected interactions
Semantic	Functional status communication
Interaction	Selection, focus, pressed and disabled states
Overlay	Temporary interface layers
All colour families must be managed through a centralized design token system.
3.3 Master neutral palette
The following palette establishes the foundation for Salona's light-mode interface.
Token	HEX	Intended role
neutral.000	#FFFFFF	Pure white
neutral.050	#FAFAFA	Subtle supporting surface
neutral.100	#F5F5F5	Functional surface
neutral.150	#EEEEEE	Inactive surface
neutral.200	#E5E5E5	Dividers
neutral.300	#D4D4D4	Subtle structural borders
neutral.400	#A3A3A3	Inactive elements
neutral.500	#737373	Muted information and interactive boundaries
neutral.600	#525252	Secondary text
neutral.700	#404040	Body text
neutral.800	#262626	Strong neutral contrast
neutral.900	#171717	Primary text and actions
neutral.950	#0A0A0A	Exceptional maximum contrast
These values represent primitive colour tokens. Components must use functional aliases rather than independently referencing arbitrary HEX values.
3.4 Text colour tokens
Token	HEX	Application
text.primary	#171717	Titles, names and important values
text.body	#404040	Standard content
text.secondary	#525252	Supporting information
text.muted	#737373	Supplementary information on suitable backgrounds
text.disabled	#A3A3A3	Inactive controls only
text.inverse	#FFFFFF	Text on approved dark surfaces
Primary text must remain near-black rather than unnecessarily using the strongest black value throughout the interface.
Muted text must not be used where the reduced contrast compromises readability.
Disabled text colours must never be applied to active controls, essential information, pricing, instructions or important booking conditions.
3.5 Brand colour management
Salona's existing brand identity must be preserved.
Brand colours must be assigned functional roles rather than automatically applied to every heading, button, background or icon.
Token	Purpose
brand.primary	Original approved Salona brand colour
brand.strong	Higher-contrast brand treatment
brand.soft	Subtle brand-tinted surface
brand.subtle	Very light brand treatment
brand.on-primary	Accessible foreground on the brand colour
The exact HEX values of the brand tokens remain unresolved until the existing Salona brand palette is confirmed.
No designer, developer or AI system may independently replace or reinterpret the approved brand identity.
Brand colours may be used for:
* Brand identifiers.
* Selected interactions where appropriate.
* Approved promotional content.
* Specific brand moments.
* Functional accents that maintain sufficient contrast.
Brand colours must not dominate routine functional screens.

04. Semantic colour and interaction states
4.1 Semantic Minimalism
Salona must communicate system states through restrained visual treatments.
Semantic colours should primarily appear in small functional indicators, relevant icons and limited areas of emphasis.
Routine status messages should use neutral text on white backgrounds.
The original approach of displaying every status inside a coloured notification container has been replaced by Semantic Minimalism.
4.2 Approved semantic palette
Semantic role	Token	HEX
Success	semantic.success	#21835A
Warning	semantic.warning	#A66A16
Error	semantic.error	#C53B3B
Information	semantic.info	#737373
Ordinary informational messages use neutral grey rather than a dedicated bright blue treatment.
The semantic palette is approved as the design direction. Actual foreground and background combinations must still undergo contrast verification before release.
4.3 Semantic emphasis levels
Status presentation must reflect the importance of the information.
Level	Treatment	Appropriate use
Level 01	Inline text with a small semantic indicator	Routine booking status and ordinary system feedback
Level 02	Contextual message on a neutral supporting surface	Information requiring additional explanation
Level 03	Distinct alert, dialog or recovery interface	Critical errors, important warnings and interrupted transactions
Level 01 is the default.
A stronger visual treatment must only be introduced when justified by urgency, customer impact or recovery requirements.
4.4 Booking status treatment
Booking status	Preferred semantic treatment
Confirmed	Success indicator
Pending confirmation	Warning indicator
Cancelled	Neutral by default
Booking failed	Error indicator
Completed	Neutral or success
Rescheduled	Neutral informational treatment
Available	Neutral functional treatment
Selected	Approved selection treatment
Unavailable	Inactive neutral treatment
Red should not automatically represent every cancelled booking. It is primarily reserved for errors, risks and destructive actions.
Booking statuses must use explicit text and appropriate accessible state information rather than relying exclusively on colour.
4.5 Primary interaction colours
Token	Value	Application
action.primary	#171717	Default primary action
action.primary.pressed	#404040	Pressed primary action
action.primary.foreground	#FFFFFF	Primary action label
action.disabled.background	#EEEEEE	Inactive control background
action.disabled.foreground	#A3A3A3	Inactive control label
action.selected.background	#171717	Default strong selection
action.selected.foreground	#FFFFFF	Foreground on strong selection
The near-black primary action is the default functional treatment. Brand-coloured primary actions may be introduced only through an approved component variant.
4.6 Interaction state requirements
State	Required visual behaviour
Default	Approved component appearance
Pressed	Recognizable interaction feedback
Hover	Subtle feedback where supported
Focused	Clearly visible focus indicator
Selected	Distinct appearance and accessible selection indication
Disabled	Recognizable inactive treatment
Loading	Preserve component identity and communicate progress
Error	Relevant semantic indicator and actionable explanation
The detailed behaviour of these states will be defined in Chapters 05 and 07.

05. Backgrounds and surfaces
5.1 Flat White Canvas System
White is the default background for all customer-facing functional screens in light mode.
Content should sit directly on the main canvas whenever possible.
Visual organization must primarily be achieved through alignment, typography, spacing and subtle separators.
The interface must not be constructed as a collection of independently coloured containers.
5.2 Master surface tokens
Token	HEX	Application
surface.canvas	#FFFFFF	Main page background
surface.subtle	#FAFAFA	Occasional secondary content area
surface.functional	#F5F5F5	Search fields, controls and placeholders
surface.inactive	#EEEEEE	Disabled or unavailable elements
surface.inverse	#171717	Selected dark elements and exceptional treatments
Brand-tinted and semantic surfaces may be introduced where a specific functional or approved brand requirement exists.
They must not become the default background for routine content.
5.3 Structural surface hierarchy
Layer	Name	Purpose
01	Page canvas	Main interface content
02	Functional surface	Recognition of controls and necessary content groups
03	Floating surface	Temporary menus, popovers, dialogs and sheets
04	Overlay	De-emphasize underlying content during modal interaction
Most ordinary screens should primarily use Layer 01.
Additional layers must represent an actual functional relationship.
5.4 Content separation hierarchy
When separating information, designers must consider the following treatments in order.
Priority	Treatment	Application
1	Whitespace and alignment	Default content organization
2	Subtle divider	Repeated rows or clearer separation
3	Neutral supporting surface	Functional grouping or control recognition
4	Enclosing container	Strong grouping when simpler treatments are insufficient
5	Floating surface	Content appearing above the current interface
A stronger visual treatment must not be used when a simpler treatment achieves the same functional result.
5.5 Screen background register
Screen group	Background
Authentication, registration and OTP	White
Homepage, discovery and search	White
Salon and specialist profiles	White
Services and service details	White
Calendar and appointment selection	White
Booking summary and confirmation	White
Booking management and history	White
Favourites and notifications	White
Account and settings	White
Help, empty states and error recovery	White
Modals, bottom sheets and popovers	White
Splash screen	White or approved brand treatment
Individual functional screens must not introduce alternative page background colours solely to create visual variety.
5.6 Navigation surfaces
Component	Surface treatment
Top navigation	White
Bottom navigation	White
Search toolbar	White
Filter toolbar	White
Sticky booking footer	White
Scrollable content	White
Navigation separator	Subtle divider where needed
Navigation should remain visually integrated with the main interface.
Floating pill-shaped navigation and decorative glass effects are not default Salona treatments.
Native platform materials may be used where necessary for functionality, accessibility or expected platform behaviour.
5.7 Temporary surfaces and overlays
Property	Approved direction
Modal background	#FFFFFF
Bottom sheet background	#FFFFFF
Popover background	#FFFFFF
Overlay scrim	Black at 40% opacity
Decorative blur	None by default
Nested surfaces	Avoid unnecessary layering
Content placement	Direct placement on the sheet canvas
The overlay opacity is an approved initial design value. It must be checked against actual screens and native platform behaviour.

06. Geometry and corner radius
6.1 Controlled Geometry System
Salona uses moderate, consistent corner radii.
Components must not appear excessively rigid or excessively rounded.
The standard corner radius for ordinary functional controls is eight logical design units.
Different radius values may be used for distinct component families where required by function, proportion or identity.
6.2 Master radius tokens
Token	Value	Application
radius.none	0	Flat surfaces and dividers
radius.xs	4	Small indicators and checkboxes
radius.sm	6	Compact controls and filters
radius.md	8	Standard functional controls
radius.image	10	Salon photographs and search fields
radius.lg	12	Structured containers
radius.xl	16	Dialogs and larger temporary containers
radius.sheet	24	Upper corners of bottom sheets
radius.full	Circular or capsule	Explicitly approved circular or pill-shaped elements
Dimensions are logical design units, implemented using CSS pixels, iOS points or Android density-independent pixels as appropriate.
Circular elements use a circular geometry token. Capsule geometry must be implemented through a sufficiently large radius rather than treating circular and capsule shapes as identical.
6.3 Component geometry register
Component	Corner radius
Primary booking button	8
Secondary button	8
Small action button	6
Text button	0
Search field	10
Standard input field	8
OTP input	8
Filter chip	6
Category selector	8
Date selector	8
Time slot selector	8
Salon photograph	10
Service photograph	8
Gallery photograph	10
Category photograph	8
Salon logo container	8
Salon card, where required	12
Booking card, where required	12
Checkbox	4
Radio button	Circular
Specialist avatar	Circular
Customer avatar	Circular
Popover	12
Dialog	16
Bottom sheet	24, top corners only
Bottom navigation	0
Sticky booking footer	0
Icon-only controls may use a circular treatment where justified by their function.
Capsule-shaped primary buttons are not part of the default geometry system.
Component geometry must accommodate content expansion and must not clip accessible focus indicators.

07. Borders and structural separation
7.1 Border philosophy
Borders must fulfil at least one of the following functions:
* Identify an interactive control.
* Separate related or unrelated information.
* Communicate focus or selection.
* Establish a necessary content group.
Ordinary content should remain borderless by default.
7.2 Master border tokens
Token	Colour	Width
border.none	Transparent	0
border.divider	#E5E5E5	1
border.subtle	#D4D4D4	1
border.interactive	#737373	1
border.selected	#171717	2
border.focus	#171717	2
border.error	#C53B3B	1
The standard border thickness is one logical design unit.
Selection and focus treatments may use two units where additional emphasis is needed.
Decorative dividers and structural borders must not be treated as accessible interaction indicators unless the relevant contrast requirement is satisfied.
7.3 Border application register
Component	Default treatment
Ordinary page content	None
Salon listing	None
Photography	None
Service list	Subtle dividers where required
Settings list	Subtle dividers
Profile information	None
Search field	Neutral fill with accessible identification
Standard input	Interactive boundary or accessible equivalent
Secondary button	Interactive border
Primary button	None
Unselected time slot	Interactive boundary or approved fill treatment
Selected time slot	Distinct selection treatment
Routine status message	None
Inline error message	None around the message by default
Navigation	Optional divider
Sticky booking footer	Optional divider
Bottom sheet	None
Dialog	Boundary or elevation when necessary
7.4 Focus and selection requirements
Focus and selection states must remain recognizable without exclusive reliance on colour.
Acceptable indicators include:
* Checkmarks.
* Standard selection controls.
* Distinct outlines.
* Explicit labels.
* Appropriate accessible state information.
Changing border width must not create unintended layout shifts.
Focus indicators must remain visible against the surrounding surface.

08. Shadows and elevation
8.1 Zero-Elevation Default
Ordinary interface content must remain flat.
Shadows are reserved for components that require meaningful separation from an underlying functional surface.
They must not be introduced as decorative effects.
8.2 Master elevation tokens
Token	CSS value	Application
elevation.none	none	Ordinary content
elevation.low	0 1px 3px rgba(0,0,0,0.06)	Subtle functional separation
elevation.medium	0 4px 12px rgba(0,0,0,0.08)	Menus and popovers
elevation.high	0 8px 24px rgba(0,0,0,0.12)	Floating dialogs when required
These values establish the web implementation reference.
Native platforms should use their appropriate elevation mechanisms while preserving equivalent visual relationships.
8.3 Elevation application register
Component	Default elevation
Primary and secondary buttons	None
Salon and service cards	None
Photographs	None
Inputs and search fields	None
Category and filter controls	None
Date and time selectors	None
Routine status messages	None
Bottom navigation	None
Sticky booking footer	None, or low when needed
Dropdown menu	Medium
Popover	Medium
Modal dialog	High when needed
Bottom sheet	None when the scrim provides separation
Floating toast	Medium when necessary
A component must not simultaneously use unnecessary shadows, borders and tinted surfaces to communicate the same visual relationship.
Coloured shadows, heavy shadows and glowing effects are prohibited as default interface treatments.

09. Photography, imagery and illustration
9.1 Authentic Content-First Imagery
Photography provides natural visual richness while the surrounding interface remains neutral and functional.
Images must support customer discovery, evaluation, identification or decision-making.
Photography must accurately represent the salon, specialist or service it is associated with.
Salona must not use stock or AI-generated photographs in a way that implies they represent actual partner salons, employees or customer outcomes.
9.2 Image categories
Category	Purpose
Salon environment	Represent actual interiors, facilities and service areas
Service results	Demonstrate actual beauty treatment outcomes
Service process	Explain how a service is performed
Specialist portraits	Support specialist identification and selection
Category imagery	Communicate service categories
Brand assets	Identify salon businesses
Photography must reflect actual business characteristics. Salons should not be artificially restyled to fit a uniform luxury aesthetic.
9.3 Photography quality standard
Images should be:
* Sharp and sufficiently detailed.
* Appropriately lit.
* Naturally coloured.
* Representative of the actual subject.
* Composed to preserve relevant information.
* Free from unnecessary visual clutter.
* Consistent with their intended display context.
Excessive filters, misleading retouching and modifications that materially alter actual service results are prohibited.
9.4 Master imagery specifications
Asset	Display ratio	Radius	Recommended source resolution
Salon listing photograph	4:3	10	1200 × 900 px
Salon profile cover	16:9	10	1600 × 900 px
Salon gallery preview	4:3	10	1600 px or more on longest edge
Service thumbnail	1:1	8	800 × 800 px
Service result preview	4:3 or original	10	Suitable high-resolution source
Category photograph	1:1	8	600 × 600 px
Specialist photograph	1:1	Circular	600 × 600 px
Customer photograph	1:1	Circular	Suitable square source
Salon logo	1:1 container	8	512 × 512 px or vector
Promotional banner	16:9	10	1600 × 900 px
Source resolutions are initial asset quality targets, not mandatory download dimensions.
Displayed images must adapt to the device and component requirements.
Original image proportions should be available in expanded galleries where preview cropping conceals meaningful details.
9.5 Image composition and cropping
Photography must use appropriate cropping without distortion.
Property	Requirement
Aspect ratio	Follow the component specification
Cropping	Preserve the relevant subject
Focal point	Support controlled positioning
Stretching	Prohibited
Distortion	Prohibited
Shadows	None
Decorative borders	None
Text overlays	Avoid by default
Expanded view	Available where visual inspection is useful
Essential information should be placed outside photographs.
Where image overlays are necessary, text and controls must maintain sufficient contrast across the relevant image area.
9.6 Category imagery
The main discovery experience should use consistent photographic category imagery where it improves recognition.
Compact navigation, filters and selection controls should use restrained functional icons or text.
Category imagery must maintain consistent proportions, composition and visual treatment.
Different pastel backgrounds, unrelated illustration styles, three-dimensional decorative icons and randomly assigned category colours are not approved default treatments.
9.7 Salon photography onboarding
Salona should provide partner salons with a standardized photography guide.
Asset	Priority
Representative salon interior	Primary
Main service area	Recommended
Reception	Recommended
Hair styling stations	Where applicable
Nail service area	Where applicable
Treatment rooms	Where applicable
Actual service results	Recommended
Exterior or entrance	Helpful for arrival
Specialist portraits	Optional, with permission
Salon logo	When available
The onboarding experience should support image upload, preview and cropping.
Professional photography should be encouraged without creating unnecessary onboarding barriers for smaller salons.
9.8 Missing image treatment
Missing images must use consistent neutral fallbacks.
Missing asset	Fallback
Salon photograph	Neutral surface with salon identifier or functional icon
Service photograph	Omit the image where possible; otherwise use a neutral fallback
Specialist portrait	Initials or neutral profile icon
Customer portrait	Initials or neutral profile icon
Salon logo	Salon name or approved identifier
Failed image load	Neutral placeholder preserving the component dimensions
Fallbacks should not suggest that unavailable imagery exists.
Repeated service lists should not display unnecessary identical placeholders when the images can be omitted without affecting comprehension.
9.9 Illustration system
Illustrations must serve a meaningful communication or approved brand purpose.
The default system should use restrained functional icons rather than large decorative illustrations.
Context	Preferred treatment
Empty bookings	Calendar icon and useful guidance
Empty favourites	Heart icon and relevant action
No search results	Search icon and recovery guidance
Booking success	Compact success indicator
Connection error	Functional connection indicator
Authentication	No illustration by default
Onboarding	Illustration only when explanatory
Promotional campaigns	Approved campaign-specific artwork
Oversized cartoon characters, three-dimensional illustrations, abstract decorative shapes and unrelated colourful artwork must not be introduced as default interface elements.
9.10 Imagery across the customer journey
Screen or flow	Imagery priority
Homepage	Medium–high
Discovery	High
Search results	Medium–high
Salon profile	High
Service details	Medium, where relevant
Service selection	Low–medium
Specialist selection	Small identification portraits
Date and time selection	None by default
Checkout	Minimal or none
Booking confirmation	Minimal
Booking management	Small identification thumbnails
Account settings	Profile identity only
Empty states and error recovery	Small functional indicators
Image prominence should generally decrease as customers move from discovery toward transaction completion.
This is a functional design guideline rather than a mandatory image-to-screen ratio.
9.11 Image performance
Requirement	Implementation
Photography format	WebP, AVIF or suitable JPEG fallback
Brand assets	SVG or suitable transparent PNG
Responsive delivery	Appropriately sized image variants
Compression	Optimize without materially reducing useful image quality
Initial viewport	Prioritize essential visible images
Offscreen galleries	Lazy-load where appropriate
Layout stability	Reserve image dimensions before loading
Failed loading	Preserve layout with a neutral fallback
Final file-size budgets must be determined through performance testing.
9.12 Permissions and accessibility
Salona must obtain appropriate authorization for the publication and use of identifiable customer and specialist photographs.
Images must not be used beyond their approved purpose and permissions.
Informative images must have meaningful accessible descriptions where appropriate. Decorative images must not introduce redundant accessibility announcements.
AI-generated or stock imagery may only be used for clearly identified representative or promotional purposes where it does not mislead customers.

10. Accessibility and visual integrity
10.1 Contrast requirements
Salona will adopt applicable WCAG 2.2 Level AA requirements for web interfaces and use these as design targets for native interfaces alongside platform-specific guidance.
Element	Minimum contrast target
Normal text	4.5:1
Qualifying large text	3:1
Essential graphical objects	3:1
Essential interactive control indicators	3:1 against relevant adjacent colours
Inactive controls	Exempt from relevant WCAG contrast criteria
All relevant colour combinations must be checked in their actual usage context.
An approved HEX value does not automatically establish that every combination involving that colour is accessible.
10.2 Mandatory visual integrity requirements
The visual identity must not compromise:
* Text readability.
* Essential information visibility.
* Interaction recognition.
* Focus visibility.
* Accessible reading order.
* Accurate status communication.
* Image authenticity.
* Customer control.
Text opacity must not be reduced without validating the resulting contrast.
Photographic overlays must be tested against the actual image.
Light decorative borders must not substitute for necessary interactive boundaries.
Colour must not be the sole means of communicating status, availability, focus or selection.

11. Consolidated governing design rules
The following register consolidates the approved requirements from Parts 2.1–2.4.
11.1 Colour and semantic rules
ID	Mandatory rule	Basis
VI-C01	Use centralized colour tokens across all interfaces.	D
VI-C02	Neutral colours must dominate functional interfaces.	D
VI-C03	Preserve the approved Salona brand identity.	D
VI-C04	Use brand colours only for defined functional or brand purposes.	D
VI-C05	Maintain consistent colour meanings across equivalent components and states.	E + D
VI-C06	Apply semantic colours primarily through restrained functional indicators.	D
VI-C07	Use neutral text and white backgrounds for routine status messages.	D
VI-C08	Match semantic emphasis to the importance and urgency of the message.	E + D
VI-C09	Never use colour alone to communicate essential meaning.	S
VI-C10	Distinguish active, inactive, selected, focused and error states appropriately.	S + E
VI-C11	Maintain accessible contrast for all applicable colour combinations.	S
VI-C12	Do not use inactive colours for active controls or essential information.	D + E
VI-C13	Do not introduce arbitrary colours or unauthorized colour tokens.	D
11.2 Surface rules
ID	Mandatory rule	Basis
VI-S01	White is the default light-mode canvas.	D
VI-S02	Every additional surface must have a defined functional purpose.	D
VI-S03	Prefer continuous content composition over unnecessary isolated containers.	E + D
VI-S04	Use the simplest effective content separation treatment.	E + D
VI-S05	Use neutral supporting surfaces only where they improve organization or recognition.	D
VI-S06	Keep navigation integrated with the main interface.	D
VI-S07	Reserve floating surfaces for temporary interaction layers.	D
VI-S08	Use approved overlay treatments for modal interactions.	D
VI-S09	Maintain neutral surroundings for photographic content.	D
VI-S10	Do not automatically invert the light-mode palette to create dark mode.	D
11.3 Geometry and border rules
ID	Mandatory rule	Basis
VI-G01	Use approved radius tokens and component mappings.	D
VI-G02	Maintain consistent geometry across equivalent components.	E + D
VI-G03	Use moderate radii for ordinary functional controls.	D
VI-G04	Reserve circular and capsule geometry for justified component variants.	D
VI-G05	Borders must communicate grouping, separation, interaction or state.	E + D
VI-G06	Ordinary content remains borderless by default.	D
VI-G07	Prefer subtle separators for repeated information.	D
VI-G08	Essential interactive boundaries must satisfy applicable contrast requirements.	S
VI-G09	Focus and selection indicators must remain visible and accessible.	S
VI-G10	Geometry and border changes must not clip content or cause unintended layout shifts.	S + D
VI-G11	Native platform exceptions must be documented where necessary.	D
11.4 Elevation rules
ID	Mandatory rule	Basis
VI-E01	Ordinary components use zero elevation by default.	D
VI-E02	Shadows must communicate a meaningful functional layer.	D
VI-E03	Use only approved elevation tokens.	D
VI-E04	Avoid unnecessary combinations of shadows, borders and tinted surfaces.	D
VI-E05	Do not use decorative glow, heavy shadows or coloured shadows as standard treatments.	D
11.5 Imagery rules
ID	Mandatory rule	Basis
VI-I01	Every image must serve a functional or approved brand purpose.	D
VI-I02	Actual salon and service imagery must be authentic and representative.	D
VI-I03	Use approved image proportions and geometry.	D
VI-I04	Maintain consistent treatment across equivalent image components.	D
VI-I05	Preserve relevant subjects during cropping and prohibit distortion.	D
VI-I06	Do not apply decorative shadows or unnecessary borders to photographs.	D
VI-I07	Avoid essential text overlays unless readability can be maintained.	E + S
VI-I08	Never misrepresent stock or AI-generated imagery as actual salon content.	D
VI-I09	Optimize image delivery and reserve appropriate layout dimensions.	E + D
VI-I10	Use approved missing-image treatments.	D
VI-I11	Obtain appropriate permissions for identifiable photographs.	D
VI-I12	Provide appropriate accessible image alternatives.	S
VI-I13	Reduce imagery during transactional tasks unless functionally useful.	D
VI-I14	Use consistent, restrained category imagery and illustrations.	D
VI-I15	Provide expanded image viewing when required for meaningful inspection.	D
Evidence classifications follow Chapter 01:
S = Standard
E = Evidence-supported principle
D = Salona design decision
H = Hypothesis requiring validation

12. Prohibited visual patterns
Category	Prohibited default treatment
Colour	Random screen-specific or category-specific colours
Brand	Brand colour applied indiscriminately across the interface
Semantic status	Large coloured banners for routine messages
Contrast	Excessively faint essential text
Background	Decorative gradients and coloured functional page backgrounds
Surfaces	Grey page backgrounds containing repeated white cards
Containers	Unnecessary nested cards and coloured sections
Geometry	Excessively rounded ordinary controls
Buttons	Capsule-shaped primary actions without approval
Borders	Heavy or repetitive enclosing borders
Shadows	Coloured shadows, glow and artificial elevation
Navigation	Decorative floating navigation
Materials	Unnecessary glass, blur and transparency effects
Photography	Misleading salon images or altered service outcomes
Categories	Inconsistent pastel backgrounds and unrelated visual styles
Illustrations	Oversized decorative cartoons and 3D artwork
Layout	Imagery that displaces essential functionality
Accessibility	Colour-only indicators and inaccessible foreground combinations
Exceptions require documented functional justification and explicit approval.
Accessibility, transparency and data integrity requirements cannot be waived through an aesthetic exception.

13. Master technical design token register
The following is the consolidated light-mode web token reference.
:root {
  /* ==================================
     01. PRIMITIVE NEUTRAL COLOURS
     ================================== */

  --neutral-000: #FFFFFF;
  --neutral-050: #FAFAFA;
  --neutral-100: #F5F5F5;
  --neutral-150: #EEEEEE;
  --neutral-200: #E5E5E5;
  --neutral-300: #D4D4D4;
  --neutral-400: #A3A3A3;
  --neutral-500: #737373;
  --neutral-600: #525252;
  --neutral-700: #404040;
  --neutral-800: #262626;
  --neutral-900: #171717;
  --neutral-950: #0A0A0A;

  /* ==================================
     02. TEXT
     ================================== */

  --text-primary: var(--neutral-900);
  --text-body: var(--neutral-700);
  --text-secondary: var(--neutral-600);
  --text-muted: var(--neutral-500);
  --text-disabled: var(--neutral-400);
  --text-inverse: var(--neutral-000);

  /* ==================================
     03. SEMANTIC COLOURS
     ================================== */

  --semantic-success: #21835A;
  --semantic-warning: #A66A16;
  --semantic-error: #C53B3B;
  --semantic-info: var(--neutral-500);

  /* ==================================
     04. SURFACES
     ================================== */

  --surface-canvas: var(--neutral-000);
  --surface-subtle: var(--neutral-050);
  --surface-functional: var(--neutral-100);
  --surface-inactive: var(--neutral-150);
  --surface-inverse: var(--neutral-900);

  --surface-navigation: var(--surface-canvas);
  --surface-toolbar: var(--surface-canvas);
  --surface-sticky-action: var(--surface-canvas);

  --surface-modal: var(--surface-canvas);
  --surface-sheet: var(--surface-canvas);
  --surface-popover: var(--surface-canvas);

  --surface-scrim: rgba(0, 0, 0, 0.40);

  /* ==================================
     05. INTERACTION COLOURS
     ================================== */

  --action-primary: var(--neutral-900);
  --action-primary-pressed: var(--neutral-700);
  --action-primary-foreground: var(--neutral-000);

  --action-disabled-background: var(--neutral-150);
  --action-disabled-foreground: var(--neutral-400);

  --action-selected-background: var(--neutral-900);
  --action-selected-foreground: var(--neutral-000);

  /* ==================================
     06. CORNER RADIUS
     ================================== */

  --radius-none: 0;
  --radius-xs: 4px;
  --radius-sm: 6px;
  --radius-md: 8px;
  --radius-image: 10px;
  --radius-lg: 12px;
  --radius-xl: 16px;
  --radius-sheet: 24px;

  --radius-circle: 50%;
  --radius-pill: 9999px;

  /* ==================================
     07. BORDER COLOURS
     ================================== */

  --border-none: transparent;
  --border-divider: var(--neutral-200);
  --border-subtle: var(--neutral-300);
  --border-interactive: var(--neutral-500);
  --border-selected: var(--neutral-900);
  --border-focus: var(--neutral-900);
  --border-error: var(--semantic-error);

  /* ==================================
     08. BORDER WIDTHS
     ================================== */

  --border-width-none: 0;
  --border-width-default: 1px;
  --border-width-selected: 2px;
  --border-width-focus: 2px;

  /* ==================================
     09. ELEVATION
     ================================== */

  --elevation-none: none;

  --elevation-low:
    0 1px 3px rgba(0, 0, 0, 0.06);

  --elevation-medium:
    0 4px 12px rgba(0, 0, 0, 0.08);

  --elevation-high:
    0 8px 24px rgba(0, 0, 0, 0.12);
}
13.1 Token implementation requirements
Primitive tokens establish the underlying values. Semantic and component aliases establish their functional application.
Developers must reference the appropriate functional token rather than repeating literal colour values within individual components.
Brand-specific tokens must be populated from the existing approved brand palette once verified.
This register represents the approved visual foundation. It is not a complete production component stylesheet.
Responsive behaviour, typography, spacing, touch targets, focus offsets and complete component state definitions will be established in subsequent chapters.

14. Consolidated quality assurance
Every new or modified screen must pass the following visual identity acceptance criteria.
ID	Acceptance criterion
VI-QA01	All colours reference approved design tokens.
VI-QA02	Neutral colours dominate the functional interface.
VI-QA03	The approved brand identity is preserved.
VI-QA04	Colour meanings remain consistent.
VI-QA05	Routine statuses use restrained semantic treatments.
VI-QA06	Applicable foreground and background contrast requirements are met.
VI-QA07	Essential information does not rely on colour alone.
VI-QA08	The screen uses the approved default canvas.
VI-QA09	Every supporting surface has a functional purpose.
VI-QA10	Content uses the simplest effective grouping treatment.
VI-QA11	Navigation is visually integrated.
VI-QA12	Modal and temporary layers are clearly distinguishable.
VI-QA13	All corner radii follow approved component mappings.
VI-QA14	Equivalent components maintain consistent geometry.
VI-QA15	Borders serve a functional purpose.
VI-QA16	Essential interactive boundaries remain recognizable and accessible.
VI-QA17	Focus and selection states are clearly identifiable.
VI-QA18	Ordinary content uses zero elevation.
VI-QA19	Floating components use appropriate approved elevation.
VI-QA20	Every image has a defined purpose.
VI-QA21	Actual salon and service photographs are authentic.
VI-QA22	Image proportions, cropping and geometry follow approved standards.
VI-QA23	Images preserve relevant subject information without distortion.
VI-QA24	Missing imagery uses approved fallbacks.
VI-QA25	Image delivery is appropriately optimized.
VI-QA26	Appropriate image permissions are established.
VI-QA27	Informative images have suitable accessible alternatives.
VI-QA28	Illustrations remain restrained and relevant.
VI-QA29	No prohibited visual patterns appear without documented approval.
VI-QA30	All visual exceptions are recorded and approved.
All applicable criteria must pass before release.
A criterion may only be marked not applicable when a documented rationale is provided.
Critical accessibility failures, misleading imagery and unauthorized brand changes must block release.

15. Implementation instructions
15.1 Mandatory design workflow
All designers, developers and AI systems must follow this process.
Step	Required activity
1	Identify the approved functional product module.
2	Apply the design foundations from Chapter 01.
3	Select the approved canvas and surface treatments.
4	Identify the required colour and semantic tokens.
5	Select the approved geometry and border treatments.
6	Determine whether elevation is functionally necessary.
7	Select imagery according to the customer's task.
8	Verify image authenticity, quality and permissions.
9	Validate accessibility and actual colour contrast.
10	Conduct the consolidated visual identity audit.
11	Document unresolved specifications and exceptions.
12	Obtain approval before implementing deviations.
15.2 AI implementation restrictions
AI systems must not independently:
* Replace Salona's existing brand colours.
* Introduce new colour palettes.
* Generate arbitrary component radii.
* Add decorative backgrounds or shadows.
* Use excessive containers to create visual variety.
* Change established surface or geometry mappings.
* Create misleading salon or specialist photographs.
* Introduce unrelated illustration styles.
* Apply strong semantic colours to routine messages.
* Claim accessibility or performance compliance without validation.
Where an approved specification is unavailable, the AI system must identify the unresolved requirement rather than silently establish a permanent standard.
15.3 Conflict and exception management
All visual design exceptions must follow the governance process established in Chapter 01.
A component-specific exception does not automatically authorize changes to the entire visual identity system.

16. Research reference register
Reference	Source
VI-R01	Apple Human Interface Guidelines — https://developer.apple.com/design/human-interface-guidelines/
VI-R02	Google Material Design 3 — https://m3.material.io/
VI-R03	Nielsen Norman Group — Visual Design Principles — https://www.nngroup.com/articles/principles-visual-design/
VI-R04	Nielsen Norman Group — UX Research and Guidelines — https://www.nngroup.com/articles/
VI-R05	Baymard Institute — Marketplace and E-commerce UX Research — https://baymard.com/research
VI-R06	W3C — WCAG 2.2 — https://www.w3.org/TR/WCAG22/
VI-R07	W3C — Understanding Non-text Contrast — https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html
VI-R08	W3C — Images Tutorial — https://www.w3.org/WAI/tutorials/images/
VI-R09	Google Web Performance — Responsive Images — https://web.dev/learn/images/
These references establish the principles of visual consistency, accessibility, information grouping, image usefulness and performance.
The exact colour palette, component radii, elevation values, image proportions and surface treatments are Salona-specific design decisions. They must not be represented as universally optimal design specifications.

17. Decision register
Reference	Approved standard	Status
VI-01	Neutral-First Colour System	Approved
VI-01-S	Semantic Minimalism	Approved
VI-02	Flat White Canvas System	Approved
VI-03-G	Controlled Geometry System	Approved
VI-03-E	Zero-Elevation Default	Approved
VI-04	Authentic Content-First Imagery System	Approved
17.1 Remaining specifications and validation
Item	Status
Original Salona brand HEX values	Requires confirmation
Brand foreground and background pairings	Requires contrast validation
Semantic colour combinations	Requires implementation-level contrast validation
Strong semantic alert surface tokens	Define when required
Complete interaction state specifications	Deferred to Chapters 05 and 07
Final component sizes	Deferred to Chapter 05
Typography and line heights	Deferred to Chapter 03
Final spacing and layout specifications	Deferred to Chapter 04
Image file-size and performance budgets	Requires technical testing
Dark-mode support and palette	Not established
Native platform visual equivalence	Requires implementation testing
These unresolved implementation specifications do not change the approved visual direction.

18. Final governing statement
Salona's visual identity is built through disciplined simplicity rather than decoration.
White surfaces, neutral colours, controlled geometry, restrained semantic indicators and authentic photography must work together to create a coherent digital product.
The interface must direct attention toward customer tasks, relevant information and meaningful decisions.
No colour, background, border, shadow, image or visual treatment should be introduced without a defined purpose.
Visual consistency must be maintained through centralized design tokens and approved component mappings.
All future Salona interfaces must comply with Chapter 02 unless an explicitly documented exception has been approved.
End of Chapter 02 — Visual Identity.
