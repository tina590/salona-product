SALONA | PRODUCT DESIGN CONSTITUTION
Chapter 05: Component Design
Module: 00 — Product Design Constitution Version: 1.0 Status: Approved and consolidated Dependencies: Chapters 01–04 Owner: Salona Product Management Applicability: All customer-facing digital interfaces

01. Purpose and scope
This chapter establishes the universal component design system for Salona.
It translates the approved design foundations, visual identity, typography and layout standards into reusable interface components.
The objective is to ensure that every Salona screen is constructed from a consistent component library rather than independently designed interface elements.
All designers, developers and AI systems must use the approved components, variants and design tokens defined in this chapter.
Component appearance must remain consistent across modules. Functional behaviour must comply with the relevant approved product specifications.

02. Component design architecture
2.1 Governing systems
Reference	Component system	Governing principle
CD-01	Compact Action System	Buttons must remain proportionate to their functional importance.
CD-02	Minimum-Friction Input System	Collect necessary information with minimum customer effort.
CD-03	Content-First Container System	Prefer open content and flat lists over unnecessary cards.
CD-04	Functional Outline Icon System	Icons must communicate recognizable information or actions.
CD-05	Controlled Selection System	Selection controls must simplify customer decisions.
CD-06	Minimum Interruption System	Temporary interfaces must minimize disruption.
2.2 Universal component characteristics
Attribute	Approved direction
Visual complexity	Minimal
Component dimensions	Compact to medium
Typography	IBM Plex Sans Arabic and IBM Plex Sans
Font weight	Regular and medium for ordinary content
Primary background	White
Functional colours	Neutral
Semantic colours	Restrained
Geometry	Controlled, moderately rounded
Borders	Functional
Elevation	None by default
Interaction	Clear and predictable
Accessibility	Mandatory
Responsive behaviour	Content-driven
Arabic support	RTL-first
Implementation	Reusable, token-based components
2.3 Component anatomy
Every reusable component must define its applicable properties.
Property	Requirement
Component identifier	Unique and stable
Functional purpose	Explicitly defined
Variants	Approved and controlled
Dimensions	Defined baseline and responsive behaviour
Typography	Approved semantic tokens
Geometry	Approved radius tokens
Colours	Approved functional tokens
Spacing	Approved layout tokens
Interaction states	Defined according to functionality
Accessibility	Labels, roles, states and interaction support
RTL behaviour	Defined and tested
Data dependencies	Actual product and system information
Error handling	Appropriate recovery behaviour
Components must not introduce independent visual systems that contradict Chapters 01–04.

03. Buttons and calls to action
3.1 Compact Action System
Buttons must communicate recognizable actions without unnecessarily dominating the interface.
Small and medium visual dimensions are preferred for ordinary actions. Larger controls must be justified by functional importance, accessibility or task requirements.
3.2 Approved button variants
ID	Variant	Background	Foreground	Border
BT-01	Primary	#171717	#FFFFFF	None
BT-02	Secondary	#FFFFFF	#171717	#737373
BT-03	Tertiary	#F5F5F5	#171717	None
BT-04	Text	Transparent	#171717	None
BT-05	Destructive	#C53B3B	#FFFFFF	None
BT-06	Destructive text	Transparent	#C53B3B	None
BT-07	Icon	Transparent or neutral	#171717	Optional
All foreground and background combinations must pass applicable contrast verification.
Brand-specific button variants may only be introduced through approved brand tokens.
3.3 Button size register
Property	Small	Medium	Primary	Large
Visual height	32	40	48	52
Horizontal padding	12	16	20	24
Vertical padding baseline	6	8	12	12
Font size	13	15	15	16
Line height	20	22	22	24
Font weight	500	500	500	500
Radius	6	8	8	8
Icon size	16	20	20	20
All dimensions are logical design units.
Heights represent baseline visual dimensions. Components must expand when required by content, borders or accessibility settings.
The large variant is exceptional and must not become the standard functional button.
3.4 Button width behaviour
Width behaviour	Application
Content width	Inline actions, service selection and contextual controls
Equal width	Related actions presented together
Proportionate width	Actions with different content requirements
Full available width	Primary actions in focused customer tasks
Icon width	Compact recognizable icon-only actions
Full-width buttons must remain within the approved screen margins.
3.5 Button application register
Action	Preferred variant	Size
Confirm booking	Primary	48
Submit registration	Primary	48
Continue booking	Primary	48
Save profile changes	Primary	40–48
Change appointment	Secondary	40
Apply filters	Primary	40–48
Clear filters	Secondary or text	40
View booking	Primary or secondary, according to context	40
Add service	Compact button or icon	32
Remove service	Compact selection control	32
View all	Text	Content-driven
Resend verification code	Text	Content-driven
Favourite	Icon	32 visual baseline
Share	Icon	32–36 visual baseline
Cancel booking	Destructive text or confirmation action	Context-dependent
Delete account	Destructive confirmation action	48
The actual availability of an action must follow the approved functional module and current system state.
3.6 Action hierarchy
Every focused task region should normally have one visually dominant primary action.
Secondary, tertiary and text actions must remain visually subordinate.
Repeated list items must use compact contextual actions rather than repeated full-width primary buttons.
A component's importance must not be communicated solely through exaggerated size.
3.7 Button interaction states
State	Required behaviour
Default	Communicate available action
Hover	Subtle feedback where supported
Pressed	Immediate interaction feedback
Focused	Clearly visible focus indicator
Loading	Communicate processing and prevent duplicate submission
Disabled	Indicate unavailable action
Success	Reflect verified completion
Failure	Restore appropriate interaction and provide recovery
State colour reference
State	Background	Foreground
Primary default	#171717	#FFFFFF
Primary pressed	#404040	#FFFFFF
Disabled	#EEEEEE	#A3A3A3
Loading	Preserve applicable variant	Preserve applicable variant
Disabled controls must have a functional justification. Where customers may not understand why an action is disabled, provide relevant explanatory information.
3.8 Button labels and icons
Button labels must follow the approved Chapter 03 terminology.
The default button treatment is text only.
Icons may be included when they improve action recognition. Decorative icons must not be added to ordinary buttons.
Property	Specification
Small icon	16
Standard icon	20
Icon-to-label gap	8
Icon alignment	Logical start or end
Icon-only accessible name	Mandatory
3.9 Sticky booking action
A persistent booking footer may be used when it improves customer task completion.
Property	Standard
Surface	White
Horizontal margin	16
Top padding	12
Bottom padding	12 plus applicable safe area
Primary button height	48
Button radius	8
Total price typography	20 / 600
Supporting information	13–14
Top separator	Subtle divider
Elevation	None by default
The footer must display the actual selected services and pricing information where required.
Estimated totals must be explicitly identified.
The footer must not cover essential content, cancellation conditions or required booking information.

04. Input fields and forms
4.1 Minimum-Friction Input System
Salona must collect only the information necessary for approved product functionality.
Information should be requested progressively, at the moment it becomes relevant.
Previously collected information should be reused where appropriate.
4.2 Approved input components
ID	Component	Application
IN-01	Standard text input	Names and personal information
IN-02	Search input	Salon and service discovery
IN-03	Phone number input	Authentication and contact
IN-04	OTP input	Verification
IN-05	Email input	Communication and account details
IN-06	Numeric input	Numerical information
IN-07	Multiline text input	Notes, reviews and descriptions
IN-08	Selection field	Controlled option selection
IN-09	Date input	Date selection
IN-10	Time input	Time selection
IN-11	Checkbox and radio input	Structured choices and consent
IN-12	File and image input	Approved uploads
Password fields may only be introduced where required by the approved authentication architecture.
Checkbox and radio specifications are governed by Section 07 of this chapter.
4.3 Standard input anatomy
Property	Approved specification
Default height	48
Background	#FFFFFF
Radius	8
Border	#737373
Border thickness	1
Focus border	#171717
Focus thickness	2
Input typography	16 / 400
Label typography	14 / 500
Label-to-input spacing	8
Horizontal padding	12–16
Helper typography	13 / 400
Error typography	14 / 400
Shadow	None
4.4 Input size variants
Variant	Baseline height	Application
Compact	40	Contextual controls
Standard	48	Ordinary forms
Comfortable	52	Additional content or accessibility needs
Inputs must expand naturally when larger text or content requires additional space.
4.5 Labels and placeholders
Persistent external labels are the standard treatment for ordinary form fields.
Placeholders may provide examples or optional formatting guidance. They must not contain essential instructions or replace the field's accessible name.
Floating labels are not the default Salona input pattern.
Search fields may omit visible external labels where their purpose is evident and an appropriate accessible name is provided.
4.6 Search input
Property	Specification
Height	44
Background	#F5F5F5
Radius	10
Typography	16 / 400
Search icon	20
Clear icon	16–20
Horizontal padding	12
Icon-to-text gap	8
Focus indicator	Mandatory
Shadow	None
Search fields must remain identifiable through their functional cues, accessible names and focus treatment.
A filter control may appear alongside the search field where appropriate.
4.7 Mobile number input
The default mobile number entry experience is Saudi-first.
Property	Standard
Default country	Saudi Arabia
Default country code	+966
Number direction	LTR
Keyboard	Telephone-appropriate
Paste support	Required
Autofill	Where supported
Normalization	Recognize supported national and international formats
Validation	Applicable numbering rules
Storage	Canonical international format where appropriate
The system should normalize supported number formats rather than requiring unnecessary manual corrections.
International number support must follow the approved authentication policy.
4.8 OTP verification component
Property	Standard
Visual input height	48
Radius	8
Digit typography	24 / 500
Digit spacing	8, responsive
Direction	LTR
Keyboard	Numeric
Complete-code pasting	Supported
OTP autofill	Where supported
Phone number editing	Available
Error recovery	Preserve useful context
The OTP component should behave as one logical verification input, even when digits are displayed in separate visual boxes.
The number of digits, expiration period, resend interval, attempt limits and security rules must come from the approved authentication specification.
The design system must not independently establish authentication security policies.
4.9 Selection fields
Selection requirement	Preferred presentation
Small set of choices	Visible radio or segmented controls
City	Searchable list where necessary
Neighbourhood	Searchable bottom sheet
Large option collection	Searchable selection list
Appointment date	Availability-aware calendar
Appointment time	Time slot grid
Multiple options	Checkbox or selection chip
Dropdowns must not be used when visible options provide a more efficient and accessible interaction.
4.10 Multiline inputs
Property	Standard
Minimum height	96
Typography	16 / 400
Line height	24
Radius	8
Padding	12
Vertical expansion	Supported
Character count	Only where an actual limit applies
Optional notes must not become mandatory questionnaires.
Maximum lengths must follow the relevant functional requirements.
4.11 Input state register
State	Visual and functional treatment
Default	White surface and approved border
Focused	Strong visible focus indicator
Filled	Display complete entered value
Error	Error boundary and associated text explanation
Read-only	Readable information without editing
Disabled	Neutral inactive treatment
Loading	Appropriate processing indicator
Validated	Return to ordinary appearance unless additional confirmation is useful
Successfully completed fields do not require green borders or success indicators by default.
4.12 Contextual Inline Validation
Validation must be associated directly with the relevant field.
Interaction moment	Required behaviour
Before input	Avoid premature validation errors
During input	Avoid unnecessary errors for incomplete entry
After leaving field	Validate where appropriate
On submission	Validate applicable requirements
After correction	Remove resolved errors
Server rejection	Communicate the actual problem
Multiple errors	Help the customer locate and correct affected fields
Errors must identify the problem in text and provide correction guidance where available.
Colour alone is insufficient.
Validation terminology
Condition	Approved message
Required field	هذا الحقل مطلوب
Invalid mobile number	أدخلي رقم جوال صحيحًا
Invalid email	أدخلي بريدًا إلكترونيًا صحيحًا
Incorrect verification code	رمز التحقق غير صحيح
Expired verification code	انتهت صلاحية رمز التحقق
Invalid selection	اختاري أحد الخيارات المتاحة
Upload failure	تعذر رفع الصورة. حاولي مرة أخرى.
Save failure	تعذر حفظ التغييرات
4.13 Form layout
Property	Standard
Horizontal screen margin	16
Label-to-field spacing	8
Field-to-field spacing	16
Helper-text spacing	4–8
Error-message spacing	4–8
Related field group spacing	16
Separate section spacing	24
Form-to-primary-action spacing	24
Single-column forms are the default mobile structure.
Multi-column arrangements may be used where additional screen space supports accessible interaction.
4.14 Keyboard and autofill
Input	Appropriate input mode
Full name	Standard text
Phone number	Telephone
Verification code	Numeric
Email	Email-appropriate
Quantity	Numeric
Decimal amount	Decimal
Search	Search action
Notes	Multiline text
Active fields must remain accessible when the keyboard appears.
Customers must not lose entered information when the keyboard is dismissed or a recoverable error occurs.
Appropriate autofill, pasting and programmatically identified input purposes must be supported.
4.15 Information collection
Forms must comply with the following principles:
* Collect only information required by approved functionality.
* Reuse existing verified information where appropriate.
* Distinguish required and optional fields.
* Support correction of entered information.
* Preserve valid information after recoverable failures.
* Explain unexpected or sensitive information requests.
* Avoid unnecessary steps before customers receive product value.

05. Cards, lists and containers
5.1 Content-First Container System
Ordinary content must remain on the main white canvas.
Cards are permitted when stronger grouping materially improves entity recognition, comparison or interaction.
Presentation hierarchy
Priority	Presentation
1	Open content
2	Alignment and proximity
3	Flat list
4	Subtle divider
5	Neutral contextual surface
6	Functional enclosing container
A stronger presentation treatment must not be used when a simpler one achieves the same purpose.
5.2 Approved presentation components
ID	Component	Default structure
CL-01	Salon discovery card	Borderless photographic listing
CL-02	Salon search result	Compact horizontal row
CL-03	Service row	Flat list
CL-04	Service category	Open section
CL-05	Specialist row	Compact horizontal row
CL-06	Specialist gallery item	Portrait with open information
CL-07	Upcoming booking card	Structured container
CL-08	Previous booking row	Compact list
CL-09	Review row	Open content
CL-10	Notification row	Flat list
CL-11	Settings row	Flat functional list
CL-12	Pricing summary	Open structured content
CL-13	Promotional card	Approved imagery or brand treatment
CL-14	Contextual information container	Neutral supporting surface
CL-15	Selection card	Functional boundary
5.3 Salon discovery cards
Property	Standard
External background	White canvas
External border	None
Shadow	None
Photograph ratio	4:3
Photograph radius	10
Photograph-to-content spacing	8
Related information spacing	4
Salon name	16 / 500
Rating	14 / 500
Review count	13 / 400
Location	14 / 400
Distance	13 / 400
Starting price	14 / 500
Grid gutter	12
Provisional minimum item width	160
The salon listing should include information that supports comparison. Optional information must not produce unnecessary empty areas.
Prices, ratings, availability and distance must be based on actual relevant data.
5.4 Salon search results
Property	Standard
Layout	Horizontal, RTL-aware
Thumbnail size	96–112
Thumbnail ratio	1:1
Thumbnail radius	10
Image-to-content spacing	12
Typical row height	120–144
Height behaviour	Content-driven
Row separation	Subtle divider
Background	White
External card border	None
Shadow	None
The square search thumbnail is an approved component-specific extension of the Chapter 02 imagery system.
5.5 Service rows
Property	Standard
Baseline row height	64–80
Service name	16 / 500
Description	14 / 400
Duration	13 / 400
Price	16 / 500
Related text spacing	4
Vertical padding	12
Add control visual size	32 × 32
Add control radius	6
Divider	1
External card border	None
Image	Optional
Service rows must accommodate fixed prices, starting prices, estimated ranges, service variants and consultation-based pricing without misrepresentation.
Complex service information may increase the row height.
5.6 Service imagery variants
Variant	Application
Text-only service row	Default for ordinary services
Image-supported service row	When service appearance influences customer selection
Image-supported service rows may use a square thumbnail of approximately 72–80 units with an 8-unit radius.
Photography should be especially useful for hair colouring, nail art, makeup and other visually evaluated results.
Images must not be added uniformly to every service.
5.7 Specialist components
Property	Standard
Row height	64–80
Portrait size	48–56
Portrait geometry	Circular
Name	16 / 500
Specialization	14 / 400
Rating	14 / 500
Availability	13–14
Selection indicator	Radio or check indicator
Row border	None
Selected surface	White by default
Specialist cards and rows must accurately represent relevant qualifications, services, availability and other approved attributes.
5.8 Booking components
Property	Upcoming booking	Previous booking
Structure	Independent card	Compact row
External border	Subtle	None
Radius	12	0
Padding	16	12 vertical
Photograph	Optional	Optional small thumbnail
Status	Visible	Where relevant
Action	Context-dependent	Details or rebook
Height	Content-driven	64–80 baseline
Elevation	None	None
Upcoming booking cards may contain:
* Salon identity.
* Selected service or services.
* Appointment date and time.
* Relevant specialist information.
* Booking status.
* Applicable price and payment arrangement.
* Booking reference where useful.
* Relevant next action.
The actual displayed information and available actions must follow the booking management specification.
5.9 Reviews and ratings
Reviews should use open content with optional subtle separators.
Property	Standard
Reviewer identity	Approved display name
Reviewer photograph	Optional
Rating	Clear numerical value or approved rating representation
Review date	Locale-aware formatting
Review text	Readable content
Preview	Expandable where required
Verified indicator	Only when verification exists
External card border	None
Shadow	None
5.10 Settings and notifications
Property	Standard
Baseline row height	48–56
Main label	16 / 400–500
Primary icon	20
Navigation chevron	16
Icon-to-label spacing	12
Divider	Subtle where appropriate
Surface	White
External border	None
Notification rows must communicate relevant status, title, supporting information and timestamp where appropriate.
Unread states must remain distinguishable without relying solely on colour.
5.11 Selection containers
Property	Standard
Radius	8
Padding	12
Default surface	White
Default border	#737373
Selected border	#171717
Selected border width	2
Selection indicator	Radio, check or equivalent
Shadow	None
Selection containers must communicate an actual selectable entity or choice.
They must not be used as decoration.
5.12 Contextual information containers
Information level	Treatment
Ordinary information	Open content
Contextual explanation	Neutral surface when useful
Critical information	Clear text, semantic indicator and relevant action
The standard contextual surface is #F5F5F5 with an 8-unit radius and 12–16 units of padding.
Large tinted notification boxes are not the default treatment.
5.13 Presentation component dimensions
Component	Radius	Padding	Border
Salon discovery	Image 10	0	None
Salon search result	Image 10	12 vertical	Divider
Service row	0	12 vertical	Divider
Specialist row	Circular portrait	12 vertical	Optional divider
Upcoming booking	12	16	Subtle
Previous booking	0	12 vertical	Divider
Review row	0	12 vertical	Optional divider
Notification row	0	12 vertical	Divider
Settings row	0	12 vertical	Divider
Selection card	8	12	Interactive
Contextual container	8	12–16	None by default
Promotional card	10–12	Context-dependent	None by default
All ordinary presentation components use zero elevation.

06. Icons and iconography
6.1 Functional Outline Icon System
Lucide Icons is Salona's approved primary functional icon library.
Reference: https://lucide.dev/icons/
Functional icons must remain recognizable, consistent and visually restrained.
6.2 Icon geometry
Property	Standard
Default style	Outline
Reference viewbox	24 × 24
Reference stroke width	1.75
Stroke caps	Rounded
Stroke joins	Rounded
Default fill	None
Selected fill	Conditional
Shadow	None
Decorative effects	None
Small icon strokes must be validated for visibility at their actual rendered size.
6.3 Icon size tokens
Token	Size	Application
icon.xs	12	Exceptional inline indicators
icon.sm	16	Supporting information
icon.md	20	Standard functional action
icon.lg	24	Navigation and prominent controls
icon.xl	32	Focused status
icon.display	48	Selected empty states
Most functional icons should use 16–24 units.
6.4 Icon colour tokens
Role	Colour
Primary	#171717
Secondary	#525252
Muted	#737373
Disabled	#A3A3A3
Success	#21835A
Warning	#A66A16
Error	#C53B3B
Inverse	#FFFFFF
Semantic colours must retain their approved meaning.
6.5 Master icon vocabulary
Product concept	Lucide icon
Home	house
Search	search
Bookings	calendar-days
Account	user-round
Favourites	heart
Notifications	bell
Location	map-pin
Filters	sliders-horizontal
Sort	arrow-down-up
Add	plus
Decrease	minus
Selected	check
Close	x
Edit	pencil
Delete	trash-2
Share	share-2
Copy	copy
Retry	refresh-cw
Expand	chevron-down
Collapse	chevron-up
Salon	store
Hair services	scissors
Specialists	users-round
Duration	clock
Rating	star
Appointment	calendar-check
Payment	wallet
Offer	tag
Directions	navigation
Call	phone
Photos	camera
Reschedule	calendar-clock
Settings	settings
Support	message-circle
Success	circle-check
Warning	triangle-alert
Error	circle-alert
Information	info
Offline	wifi-off
Loading	loader-circle
More actions	ellipsis
One product concept must retain a consistent icon mapping.
Custom category illustrations or photographs are governed by Chapter 02 and must not replace functional iconography.
6.6 Navigation icons
Property	Standard
Icon size	24
Label size	12
Icon-to-label spacing	4
Unselected colour	#737373
Selected colour	#171717
Selected treatment	Distinct visible indicator
Background	White
Decorative icon container	None
The final navigation destinations and hierarchy are governed by Chapter 06.
6.7 Icon containers
Standalone icons are the default.
Variant	Application
Standalone	Ordinary functional icon
Neutral container	When additional recognition is useful
Outlined container	When an interactive boundary is necessary
Selected container	Approved selection state
Filled icons may be used to communicate meaningful selection, such as a saved favourite.
6.8 RTL icon behaviour
Icon family	RTL treatment
Back and forward arrows	Mirror
Directional navigation chevrons	Mirror
Directional progress indicators	Mirror where appropriate
Search	Preserve
Heart	Preserve
Calendar	Preserve
Camera	Preserve
Clock	Preserve
Map pin	Preserve
Logo	Preserve
Checkmark	Preserve
For Arabic interfaces, back navigation points right and forward navigation points left where appropriate to the navigation pattern.

07. Chips, badges and selection controls
7.1 Controlled Selection System
Selection controls must communicate their purpose and current state clearly.
Interactive controls and informational badges must remain distinguishable.
7.2 Approved selection components
ID	Component	Purpose
SL-01	Filter chip	Refine displayed results
SL-02	Selected chip	Communicate active selection
SL-03	Removable chip	Remove an active filter or selection
SL-04	Status indicator	Communicate an actual system state
SL-05	Numerical badge	Communicate relevant counts
SL-06	Checkbox	Independent multiple choices
SL-07	Radio button	Mutually exclusive choices
SL-08	Toggle	Ongoing binary preference
SL-09	Segmented control	Switch between closely related views
SL-10	Selection tile	Select a date, time or structured option
7.3 Chip specifications
Property	Standard
Visual height	32–36
Radius	6
Horizontal padding	12
Typography	13 / 500
Icon size	16
Icon-to-label spacing	8
Chip spacing	8
Default background	#F5F5F5
Selected background	#171717
Selected foreground	#FFFFFF
Shadow	None
Selected states must use a recognizable indicator or equivalent visual and programmatic state treatment.
Removable chips must provide a clear accessible removal action.
7.4 Status indicators
Routine statuses use neutral text with a restrained functional indicator.
Status	Preferred treatment
Confirmed	Success icon
Pending confirmation	Neutral clock
Completed	Neutral or success
Cancelled	Neutral
Requires action	Warning indicator
Failed	Error indicator
Unavailable	Inactive neutral
Available today	Neutral or restrained success
Routine pending confirmation is not a warning unless intervention is required.
The actual system status must determine the indicator.
7.5 Promotional labels
Promotional labels may use compact neutral styling.
They must represent verified offers, discounts, relevant commercial conditions or factually supported distinctions.
Unsupported claims such as artificial popularity, false urgency or inaccurate scarcity are prohibited.
7.6 Numerical badges
Property	Standard
Height	16–20
Minimum width	16–20
Typography	12 / 500
Background	#171717
Foreground	#FFFFFF
Zero count	Hide
Overflow display	99+ when count exceeds 99
Accessible count	Complete count where available
Counts must represent actual system information.
7.7 Checkbox
Property	Standard
Visual dimensions	20 × 20
Radius	4
Default surface	White
Default border	#737373
Selected background	#171717
Checkmark	White
Checkmark size	14–16
Label spacing	8–12
Checkboxes are used for independent choices and explicit consent where required.
Paid optional add-ons and optional consent must not be preselected.
7.8 Radio button
Property	Standard
Outer diameter	20
Inner indicator	10
Shape	Circular
Default border	#737373
Selected border	#171717
Label spacing	8–12
Radio groups must support one selected option at a time.
They may be used for mutually exclusive service variants, specialist options and other approved choices.
7.9 Toggle switch
Property	Standard
Width	44
Height	26
Thumb	20
On background	#171717
Off background	#D4D4D4
Thumb colour	White
Shape	Capsule
Persistent label	Required
Toggle switches are approved geometry exceptions.
They are reserved for binary preferences or ongoing settings.
Toggles must not be used to confirm bookings, authorize additional charges or accept legal agreements.
7.10 Segmented controls
Property	Standard
Number of segments	Usually 2–4
Baseline height	40–44
Container background	#F5F5F5
Container radius	8
Selected segment	White
Selected segment radius	6
Typography	14
Selected weight	500–600
Elevation	None
When labels become too long, change the navigation pattern rather than reducing typography.
7.11 Date tiles
Property	Standard
Width	Adaptive
Visual height	56–64
Radius	8
Day label	12 / 500
Date number	16 / 500
Selected background	#171717
Selected foreground	White
Unavailable treatment	Inactive neutral
Availability indicator	Small functional indicator
Actual date validity, booking restrictions and availability must come from the booking engine.
The number of visible dates must adapt to available width and accessible interaction requirements.
7.12 Appointment time slots
Property	Standard
Standard arrangement	Three columns where appropriate
Narrow arrangement	Two columns where required
Minimum visual height	40
Radius	8
Typography	14 / 500
Horizontal gap	8
Vertical gap	8
Available background	White
Available border	#737373
Selected background	#171717
Selected foreground	White
Selected indicator	Checkmark or equivalent
Unavailable background	#EEEEEE
Unavailable appointment slots must not be selectable.
Selecting a slot must not imply confirmed booking or reservation unless the actual booking engine establishes that state.
Availability must be revalidated at the appropriate transactional stage.
7.13 Service selection indicators
Property	Standard
Visual dimensions	32 × 32
Radius	6
Unselected indicator	Plus
Selected indicator	Check
Unselected background	White
Unselected border	#737373
Selected background	#171717
Selected foreground	White
Selecting or removing a service must update the relevant booking information.
The actual price and duration calculations must follow the booking engine, including service dependencies, specialist requirements, variants and pricing qualifiers.
The design system must not independently calculate transactional totals using unsupported assumptions.
7.14 Selection component decision register
Customer requirement	Component
Refine search	Filter chip
Remove active filter	Removable chip
View booking status	Status indicator
View unread count	Numerical badge
Select multiple services	Service selection control
Select optional add-ons	Checkbox
Select one variant	Radio
Select one specialist	Radio or selection row
Enable a preference	Toggle
Switch related views	Segmented control
Select date	Date tile
Select appointment time	Time slot
Accept required terms	Explicit consent control where applicable
Confirm transaction	Primary button
7.15 Selection states
State	Required treatment
Default	Recognizable available option
Selected	Distinct visual and programmatic indication
Focused	Visible focus indicator
Pressed	Immediate feedback
Disabled	Inactive treatment
Unavailable	Clearly distinguishable unavailable option
08. Modals, bottom sheets and overlays
8.1 Minimum Interruption System
Temporary interfaces must preserve customer context and minimize unnecessary navigation or interruption.
Inline interaction is preferred when it can support the same task effectively.
8.2 Approved temporary interfaces
ID	Component	Application
OV-01	Inline expansion	Additional content
OV-02	Bottom sheet	Contextual selection
OV-03	Modal dialog	Consequential decision
OV-04	Popover	Small contextual menu
OV-05	Toast	Noncritical feedback
OV-06	Snackbar	Temporary feedback with optional action
OV-07	Full-screen modal	Immersive temporary task
8.3 Overlay selection register
Requirement	Preferred treatment
Read optional information	Inline expansion
Select service variant	Bottom sheet
Apply search filters	Bottom sheet
Select neighbourhood	Searchable bottom sheet
Sort results	Compact sheet or menu
Cancel consequential booking	Confirmation dialog
Delete account	Confirmation dialog
Save favourite	Inline feedback or toast
Undo reversible action	Snackbar
View image gallery	Full-screen overlay
Complete multistep booking	Dedicated screen
8.4 Bottom sheet specifications
Property	Standard
Background	White
Top corner radius	24
Bottom corner radius	0
Horizontal padding	16
Header padding	16
Section spacing	24
Title typography	20 / 600
Supporting text	14–16 / 400
Close icon	20
Drag handle	32 × 4
Handle colour	#D4D4D4
Primary action height	48
Scrim	Black at 40% opacity
Elevation	None when scrim is sufficient
Bottom padding	12 plus safe area
A drag handle must only appear when the sheet supports dragging or resizing.
8.5 Bottom sheet height variants
Variant	Indicative viewport coverage	Application
Compact	25–40%	Short choices
Medium	40–70%	Filters and service options
Expanded	70–90%	Longer searchable content
Full height	Available viewport	Exceptional requirements
These percentages are indicative design targets.
Actual sheet dimensions must adapt to content, accessibility settings, keyboard visibility and device insets.
8.6 Bottom sheet state preservation
Temporary selections must be distinguished from committed selections.
Closing a sheet without applying changes must retain the previously committed state unless the component explicitly uses an immediate-application model.
Commercial commitments must never occur solely because a sheet was dismissed.
8.7 Modal dialogs
Property	Standard
Preferred maximum width	360
Minimum screen-side clearance	24
Background	White
Radius	16
Internal padding	24
Title	20 / 600
Description	16 / 400
Content spacing	12–16
Action spacing	8–12
Scrim	Black at 40% opacity
Elevation	High only when necessary
Dialogs must expand or reflow when accessibility settings require additional space.
8.8 Confirmation policy
Action	Confirmation requirement
Add favourite	No
Remove favourite	No
Change filters	No
Select service	No
Select specialist	No
Change unconfirmed time slot	No
Save ordinary profile changes	No
Submit reviewed booking	No redundant confirmation dialog
Cancel confirmed booking	Consequential confirmation where applicable
Reschedule with changed financial or policy conditions	Confirmation
Approve additional charges	Explicit approval
Delete account	Confirmation
Discard significant unsaved information	Conditional
Change ordinary preference	No
Confirmation interfaces must communicate actual consequences, including applicable charges or restrictions.
8.9 Popovers
Property	Standard
Typical width	180–260
Background	White
Radius	12
Internal padding	8–12
Menu interactive row	44–48, platform-dependent
Label typography	14–15 / 500
Icon size	16–20
Elevation	Medium when required
Scrim	None by default
Popovers should remain associated with their triggering element.
They may adapt into bottom sheets when available space or accessibility requirements make anchored presentation unsuitable.
8.10 Toasts
Property	Standard
Background	#262626
Foreground	White
Radius	8
Typography	14 / 400–500
Icon	Optional, 16
Horizontal padding	16
Vertical padding	10–12
Indicative duration	3 seconds for noncritical feedback
Position	Above relevant controls and safe areas
Toasts must only communicate verified, noncritical feedback.
They must not be the sole presentation of essential booking, financial or recovery information.
8.11 Snackbars
Snackbars may provide temporary feedback and an optional action.
Undo actions must be offered only when the underlying operation is genuinely reversible.
Action availability and timing must accommodate relevant accessibility requirements.
The visual presentation should remain neutral and compact.
8.12 Full-screen overlays
Approved applications include:
* Expanded image galleries.
* Image previews.
* Camera capture.
* Map exploration.
* Image cropping.
Full-screen overlays must provide a clear dismissal action and restore useful customer context.
Ordinary selections and short messages must not use full-screen presentations.
8.13 Dismissal register
Component	Dismissal behaviour
Bottom sheet	Close, supported swipe or safe outside tap
Filter sheet	Cancel, close or apply
Consequential dialog	Explicit decision or safe cancellation
Popover	Selection, outside tap or keyboard dismissal
Toast	Automatic dismissal
Snackbar	Action, dismissal or appropriate timeout
Full-screen overlay	Close or back
Dismissing an interface must not imply transaction approval.
Unconfirmed drafts and committed product states must remain distinguishable.
8.14 Overlay layering
Only one primary modal or sheet should normally be active at a time.
Essential alerts may exceptionally interrupt an existing sheet where functionally necessary.
Repeated sheet stacking, simultaneous alerts and unnecessary overlay nesting are prohibited.
8.15 Overlay motion foundations
Transition	Indicative duration
Popover appearance	120–180 ms
Modal appearance	150–220 ms
Bottom sheet appearance	220–300 ms
Toast appearance	120–180 ms
Inline expansion	150–220 ms
Scrim fade	150–200 ms
These values establish initial component motion baselines.
The complete motion and transition system will be defined in Chapter 07.
Reduced-motion preferences must be respected.

09. Universal component interaction architecture
9.1 Shared interaction states
All applicable components must implement the relevant states from the following register.
State	Meaning
Default	Component is available
Hover	Pointer is positioned over component
Focused	Component has active interaction focus
Pressed	Activation is occurring
Selected	An option is selected
Expanded	Additional content is visible
Loading	Operation is processing
Disabled	Interaction is unavailable
Read-only	Information is available without editing
Unavailable	Underlying entity or option cannot be selected
Error	A detected problem requires communication
Success	Completion has been verified
Components must implement only states relevant to their functional purpose.
9.2 Transactional integrity
Component feedback must accurately represent the underlying system state.
Salona must distinguish between:
* Customer selection.
* Temporary draft.
* Submitted request.
* Processing operation.
* Pending confirmation.
* Verified completion.
* Failed operation.
* Unknown transaction result.
A loading state must not be represented as success.
An unknown booking result must not automatically encourage another submission that could create a duplicate booking.
9.3 Data preservation
Valid entered information and selected options must survive recoverable failures where appropriate.
Temporary UI changes must not overwrite committed product data without the required customer action.
The detailed state lifecycle and recovery framework will be governed by Chapter 07 and the relevant functional modules.

10. Universal component accessibility
10.1 Interactive target dimensions
Visual dimensions must be distinguished from interactive dimensions.
Platform	Internal interaction target
iOS	At least 44 × 44 pt
Android	At least 48 × 48 dp
Mobile web	Aim for 48 × 48 CSS px for routine touch controls
Applicable accessibility requirements must also be satisfied.
Compact controls may use larger nonvisible interaction regions.
Adjacent interactive regions must not overlap.
10.2 Component accessibility register
Requirement	Standard
Interactive names	Accessible and meaningful
Component roles	Programmatically identifiable
Selection states	Programmatically communicated
Disabled states	Programmatically communicated
Focus visibility	Mandatory
Keyboard interaction	Supported where applicable
Text scaling	Supported
Text clipping	Prohibited for essential information
Essential non-text contrast	At least 3:1 where applicable
Normal text contrast	At least 4.5:1 where applicable
Colour-only communication	Prohibited
Decorative elements	Excluded from redundant announcements
Reduced motion	Supported
10.3 Modal accessibility
Modal components require:
* Appropriate initial focus.
* Keyboard focus containment while active.
* Accessible title and purpose.
* Inactive underlying content.
* Appropriate dismissal mechanisms.
* Focus restoration on dismissal.
* Accessible scrolling and text enlargement.
* Keyboard and system inset handling.
10.4 RTL requirements
All components must support logical start and end alignment.
Directional controls must adapt to Arabic navigation patterns.
Phone numbers, identifiers, numerical values and mixed-language content must preserve their correct bidirectional presentation.
The detailed accessibility and localization implementation standard will be established in Chapter 08.

11. Master component registry
The following registry is the canonical component inventory for Chapter 05.
Family	Identifier range	Components
Buttons	BT-01–BT-07	7
Inputs	IN-01–IN-12	12
Cards and lists	CL-01–CL-15	15
Selection controls	SL-01–SL-10	10
Temporary interfaces	OV-01–OV-07	7
Total		51
Iconography is maintained as a shared visual asset system rather than counted as a separate set of interactive component types.
Some components share underlying primitives. For example, a selection row may reuse a radio control, and a search result may reuse an icon button.
Shared primitives must not be independently duplicated.
11.1 Proposed reusable implementation names
Component	Implementation name
Button	SalonaButton
Icon button	SalonaIconButton
Text input	SalonaTextField
Search input	SalonaSearchField
Phone input	SalonaPhoneField
OTP input	SalonaOTPInput
Multiline input	SalonaTextArea
Selection field	SalonaSelectField
Salon card	SalonaDiscoveryCard
Salon search result	SalonaSearchResult
Service row	SalonaServiceRow
Specialist row	SalonaSpecialistRow
Booking card	SalonaBookingCard
Booking history row	SalonaBookingRow
Settings row	SalonaSettingsRow
Review row	SalonaReviewRow
Notification row	SalonaNotificationRow
Price summary	SalonaPriceSummary
Contextual information	SalonaInfoBlock
Icon	SalonaIcon
Chip	SalonaChip
Status indicator	SalonaStatus
Count badge	SalonaBadge
Checkbox	SalonaCheckbox
Radio	SalonaRadio
Toggle	SalonaSwitch
Segmented control	SalonaSegmentedControl
Date tile	SalonaDateTile
Time slot	SalonaTimeSlot
Bottom sheet	SalonaBottomSheet
Dialog	SalonaDialog
Popover	SalonaPopover
Toast	SalonaToast
Snackbar	SalonaSnackbar
Booking footer	SalonaBookingFooter
These implementation names are proposed naming conventions. They must be reconciled with the existing Salona codebase before adoption.

12. Consolidated technical token register
This register extends the approved global tokens from Chapters 02–04.
:root {

  /* ==================================
     01. BUTTONS
     ================================== */

  --button-height-sm: 32px;
  --button-height-md: 40px;
  --button-height-primary: 48px;
  --button-height-lg: 52px;

  --button-padding-sm: var(--space-12);
  --button-padding-md: var(--space-16);
  --button-padding-primary: var(--space-20);
  --button-padding-lg: var(--space-24);

  --button-radius-sm: var(--radius-sm);
  --button-radius-default: var(--radius-md);

  --button-font-sm: var(--font-size-caption);
  --button-font-md: var(--font-size-label);
  --button-font-lg: var(--font-size-body);

  --button-font-weight: 500;

  --button-primary-bg: var(--action-primary);
  --button-primary-text: var(--text-inverse);

  --button-secondary-bg: var(--surface-canvas);
  --button-secondary-text: var(--text-primary);
  --button-secondary-border: var(--border-interactive);

  --button-tertiary-bg: var(--surface-functional);
  --button-tertiary-text: var(--text-primary);

  --button-destructive-bg: var(--semantic-error);
  --button-destructive-text: var(--text-inverse);

  --button-disabled-bg: var(--surface-inactive);
  --button-disabled-text: var(--text-disabled);


  /* ==================================
     02. INPUTS AND FORMS
     ================================== */

  --input-height-sm: 40px;
  --input-height-default: 48px;
  --input-height-lg: 52px;

  --search-height: 44px;
  --textarea-min-height: 96px;

  --input-radius: var(--radius-md);
  --search-radius: var(--radius-image);

  --input-padding-inline: var(--space-12);
  --input-label-gap: var(--space-8);
  --input-helper-gap: var(--space-4);
  --form-field-gap: var(--space-16);

  --input-font-size: var(--font-size-body);
  --input-font-weight: 400;

  --input-label-size: var(--font-size-secondary);
  --input-label-weight: 500;

  --input-background: var(--surface-canvas);
  --search-background: var(--surface-functional);

  --input-disabled-background:
    var(--surface-inactive);

  --input-border: var(--border-interactive);
  --input-border-focus: var(--border-focus);
  --input-border-error: var(--semantic-error);

  --input-border-width: 1px;
  --input-focus-width: 2px;


  /* ==================================
     03. CARDS AND LISTS
     ================================== */

  --card-radius: var(--radius-lg);
  --card-padding: var(--space-16);
  --card-border: var(--border-subtle);
  --card-shadow: var(--elevation-none);

  --list-row-min-height: 48px;
  --list-row-padding-block: var(--space-12);
  --list-row-divider: var(--border-divider);

  --service-row-min-height: 64px;
  --service-row-gap: var(--space-8);
  --service-action-visual-size: 32px;

  --salon-image-radius: var(--radius-image);
  --salon-image-gap: var(--space-8);
  --salon-grid-gap: var(--space-12);
  --salon-search-image-size: 100px;

  --specialist-row-min-height: 64px;
  --specialist-avatar-size: 48px;

  --booking-card-radius: var(--radius-lg);
  --booking-card-padding: var(--space-16);

  --selection-card-radius: var(--radius-md);
  --selection-card-padding: var(--space-12);

  --context-background: var(--surface-functional);
  --context-radius: var(--radius-md);
  --context-padding: var(--space-12);


  /* ==================================
     04. ICONS
     ================================== */

  --icon-size-xs: 12px;
  --icon-size-sm: 16px;
  --icon-size-md: 20px;
  --icon-size-lg: 24px;
  --icon-size-xl: 32px;
  --icon-size-display: 48px;

  --icon-stroke-default: 1.75;

  --icon-primary: var(--text-primary);
  --icon-secondary: var(--text-secondary);
  --icon-muted: var(--text-muted);
  --icon-disabled: var(--text-disabled);

  --icon-success: var(--semantic-success);
  --icon-warning: var(--semantic-warning);
  --icon-error: var(--semantic-error);

  --icon-label-gap: var(--space-8);


  /* ==================================
     05. SELECTION CONTROLS
     ================================== */

  --chip-height: 32px;
  --chip-height-comfortable: 36px;
  --chip-radius: var(--radius-sm);
  --chip-padding-inline: var(--space-12);
  --chip-gap: var(--space-8);
  --chip-font-size: var(--font-size-caption);

  --selection-background:
    var(--surface-canvas);

  --selection-border:
    var(--border-interactive);

  --selection-active-background:
    var(--action-selected-background);

  --selection-active-foreground:
    var(--action-selected-foreground);

  --selection-disabled-background:
    var(--surface-inactive);

  --checkbox-size: 20px;
  --checkbox-radius: var(--radius-xs);

  --radio-size: 20px;
  --radio-indicator-size: 10px;

  --toggle-width: 44px;
  --toggle-height: 26px;
  --toggle-thumb-size: 20px;

  --segment-height: 40px;
  --segment-radius: var(--radius-md);

  --date-tile-min-height: 56px;
  --time-slot-min-height: 40px;
  --time-slot-radius: var(--radius-md);
  --time-slot-gap: var(--space-8);

  --badge-min-size: 16px;
  --badge-font-size: var(--font-size-small-label);


  /* ==================================
     06. TEMPORARY INTERFACES
     ================================== */

  --overlay-scrim: var(--surface-scrim);

  --sheet-radius: var(--radius-sheet);
  --sheet-padding: var(--space-16);
  --sheet-section-gap: var(--space-24);

  --sheet-handle-width: 32px;
  --sheet-handle-height: 4px;
  --sheet-handle-color: var(--neutral-300);

  --modal-radius: var(--radius-xl);
  --modal-padding: var(--space-24);
  --modal-max-width: 360px;
  --modal-screen-gap: var(--space-24);

  --popover-radius: var(--radius-lg);
  --popover-padding: var(--space-8);
  --popover-elevation: var(--elevation-medium);

  --toast-background: var(--neutral-800);
  --toast-foreground: var(--text-inverse);
  --toast-radius: var(--radius-md);
  --toast-duration: 3000ms;


  /* ==================================
     07. SHARED INTERACTION
     ================================== */

  --component-touch-target:
    var(--touch-target-min);

  --motion-overlay-fast: 150ms;
  --motion-modal: 200ms;
  --motion-sheet: 260ms;

}
12.1 Implementation requirements
Component tokens must reference approved primitive and semantic tokens wherever possible.
The technical register must be maintained centrally.
Individual screens must not create local copies of these values.
The approved Chapter 05 button size baseline supersedes earlier preliminary button dimension proposals from Chapter 04 where the values differ.
These CSS tokens represent a web implementation reference. Native implementations must map equivalent values to their platform-specific units and accessibility mechanisms.
The token register is not a complete production component library.

13. Consolidated governing component rules
13.1 Component architecture
ID	Mandatory rule
CD-R01	Every interface component must use an approved reusable component or documented variant.
CD-R02	Components must reference the centralized design token system.
CD-R03	Equivalent functions must use consistent presentation and behaviour.
CD-R04	Components must remain compact without compromising usability.
CD-R05	Component dimensions must adapt to content and accessibility requirements.
CD-R06	Ordinary components must remain flat and neutral.
CD-R07	Visual emphasis must correspond to functional importance.
CD-R08	New variants require documented approval.
13.2 Buttons and actions
ID	Mandatory rule
CD-R09	Use approved action hierarchy and button variants.
CD-R10	Reserve large and full-width buttons for justified tasks.
CD-R11	Repeated items must use compact contextual actions.
CD-R12	Labels must describe the actual action.
CD-R13	Disabled actions must have a functional justification.
CD-R14	Persistent actions must not conceal essential content.
CD-R15	Consequential actions must communicate their actual effects.
CD-R16	Loading actions must prevent unintended duplicate submissions.
13.3 Inputs and forms
ID	Mandatory rule
CD-R17	Collect only information required by approved functionality.
CD-R18	Standard inputs must use persistent labels.
CD-R19	Placeholders must not replace essential instructions.
CD-R20	Use appropriate input modes, autofill and paste support.
CD-R21	Distinguish required, optional, read-only and disabled information.
CD-R22	Validate information at appropriate interaction moments.
CD-R23	Communicate validation errors through associated text.
CD-R24	Preserve valid information after recoverable failures.
CD-R25	Do not request previously collected information unnecessarily.
CD-R26	OTP components must support efficient and accessible complete-code entry.
13.4 Cards and containers
ID	Mandatory rule
CD-R27	Prefer open content and flat lists before enclosing cards.
CD-R28	Every card must represent a meaningful entity or functional group.
CD-R29	Avoid unnecessary nested containers.
CD-R30	Preserve complete essential prices and booking information.
CD-R31	Use authentic imagery where it improves customer evaluation.
CD-R32	Missing optional content must not create unnecessary empty areas.
CD-R33	Presentation components must reflect actual product data.
13.5 Icons
ID	Mandatory rule
CD-R34	Use Lucide as the primary functional icon library.
CD-R35	Maintain the approved outline style, dimensions and stroke geometry.
CD-R36	Use one consistent icon mapping per product concept.
CD-R37	Icons must serve a recognizable functional purpose.
CD-R38	Decorative icon containers must not be introduced by default.
CD-R39	Filled icons must communicate meaningful states.
CD-R40	Directional icons must adapt appropriately to RTL.
13.6 Selection controls
ID	Mandatory rule
CD-R41	Use the appropriate control for each selection requirement.
CD-R42	Distinguish interactive controls from informational badges.
CD-R43	Selection states must remain recognizable without colour alone.
CD-R44	Do not automatically select paid optional add-ons or optional consent.
CD-R45	Promotional labels and numerical badges must reflect verified information.
CD-R46	Unavailable appointment options must not be selectable.
CD-R47	Selection must not imply confirmed booking without verification.
CD-R48	Selection-based calculations must follow approved pricing and booking logic.
13.7 Temporary interfaces
ID	Mandatory rule
CD-R49	Use the simplest suitable presentation component.
CD-R50	Overlays must preserve useful customer context.
CD-R51	Sheet and modal dimensions must adapt to actual content.
CD-R52	Confirmation dialogs must be reserved for justified decisions.
CD-R53	Provide predictable and accessible dismissal mechanisms.
CD-R54	Dismissal must not imply transactional approval.
CD-R55	Avoid unnecessary stacked overlays.
CD-R56	Critical information must remain persistently accessible.
CD-R57	Undo actions must correspond to genuinely reversible operations.
13.8 Accessibility and system integrity
ID	Mandatory rule
CD-R58	Distinguish visual component dimensions from interactive dimensions.
CD-R59	Interactive targets must satisfy applicable accessibility requirements.
CD-R60	Adjacent interactive areas must not overlap.
CD-R61	Interactive components must provide accessible names, roles and states.
CD-R62	Focus indicators must remain visible.
CD-R63	Support enlarged accessibility text and responsive reflow.
CD-R64	Maintain correct Arabic and mixed-direction behaviour.
CD-R65	Respect system safe areas and keyboard insets.
CD-R66	Respect reduced-motion preferences.
CD-R67	Component feedback must reflect actual system conditions.
CD-R68	Never display unverified transaction success.
CD-R69	Unknown transaction results must receive appropriate verification and recovery.
CD-R70	Visual consistency must never override accessibility or functional correctness.
14. Prohibited component patterns
Category	Prohibited default treatment
Buttons	Oversized ordinary buttons
Buttons	Excessive capsule geometry
Actions	Multiple competing primary actions
Actions	Decorative gradients and glow
Inputs	Oversized routine form fields
Inputs	Placeholder-only labels
Forms	Unnecessary mandatory questions
Forms	Repeated information collection
Validation	Premature errors
Validation	Colour-only error communication
Validation	Success decoration on every completed field
Lists	Independent rounded cards for every ordinary row
Containers	Cards nested unnecessarily inside other cards
Containers	Repeated tinted supporting surfaces
Cards	Decorative heavy elevation
Images	Misleading or unrepresentative business imagery
Icons	Mixed unrelated icon families
Icons	Emoji replacing functional icons
Icons	Decorative coloured backgrounds
Chips	Random category-specific colours
Badges	Large semantic pills for ordinary status
Promotions	Unsupported urgency, scarcity or popularity
Selection	Automatically selected paid extras
Consent	Preselected optional consent
Calendar	Selectable unavailable appointments
Pricing	Hidden starting-price or estimated-price qualifiers
Overlays	Unnecessary welcome or promotional pop-ups
Overlays	Multiple stacked sheets
Dialogs	Redundant confirmation steps
Feedback	Critical information that disappears automatically
Feedback	Unverified success messages
Accessibility	Clipped essential information
Accessibility	Overlapping or inadequate interaction targets
Implementation	Screen-specific component duplication
Any permitted aesthetic exception must follow the governance process in Chapter 01.
Accessibility, transactional integrity and truthful information requirements cannot be waived through an aesthetic exception.

15. Consolidated quality assurance
Every new or modified component must pass the applicable acceptance criteria before release.
15.1 General component quality
ID	Acceptance criterion
CD-QA01	Component belongs to the approved library.
CD-QA02	Visual properties reference approved tokens.
CD-QA03	Equivalent components remain consistent.
CD-QA04	Component dimensions suit their functional purpose.
CD-QA05	Geometry, colours and typography follow approved standards.
CD-QA06	Decorative elements have not introduced unnecessary complexity.
15.2 Buttons and actions
ID	Acceptance criterion
CD-QA07	Primary and secondary action hierarchy is clear.
CD-QA08	Button dimensions and widths suit their context.
CD-QA09	Labels communicate the actual action.
CD-QA10	Disabled and loading states behave correctly.
CD-QA11	Consequential actions communicate their effects.
CD-QA12	Persistent actions do not conceal essential content.
15.3 Inputs and forms
ID	Acceptance criterion
CD-QA13	Only necessary information is requested.
CD-QA14	Labels remain visible and accessible.
CD-QA15	Input modes, keyboard behaviour and autofill are appropriate.
CD-QA16	Required and optional fields are distinguishable.
CD-QA17	Validation occurs at appropriate moments.
CD-QA18	Errors include accurate and useful explanations.
CD-QA19	Entered information survives recoverable failures.
CD-QA20	OTP entry and paste behaviour function correctly.
15.4 Cards, lists and icons
ID	Acceptance criterion
CD-QA21	Containers have meaningful purposes.
CD-QA22	Ordinary lists remain flat.
CD-QA23	No unnecessary nested cards exist.
CD-QA24	Essential information is complete and readable.
CD-QA25	Photographs and displayed attributes are authentic.
CD-QA26	Icon mappings follow the approved library.
CD-QA27	Icon sizes and stroke treatments remain consistent.
15.5 Selection and temporary interfaces
ID	Acceptance criterion
CD-QA28	Selection controls behave according to their intended purpose.
CD-QA29	Selected states remain distinguishable.
CD-QA30	Paid extras and optional consent are not preselected.
CD-QA31	Appointment availability reflects actual system information.
CD-QA32	Pricing calculations and qualifiers remain accurate.
CD-QA33	Status indicators and badges reflect actual data.
CD-QA34	Overlays use appropriate presentation patterns.
CD-QA35	Temporary interfaces adapt to their content.
CD-QA36	Dismissal preserves appropriate committed information.
CD-QA37	No unnecessary overlay stacking exists.
CD-QA38	Critical feedback remains available.
15.6 Accessibility and integrity
ID	Acceptance criterion
CD-QA39	Applicable interactive target requirements are met.
CD-QA40	Adjacent interaction areas do not overlap.
CD-QA41	Interactive elements have accessible names, roles and states.
CD-QA42	Focus indicators and modal focus management work correctly.
CD-QA43	Applicable contrast requirements are satisfied.
CD-QA44	Enlarged text does not cause clipping or loss of functionality.
CD-QA45	Arabic and mixed-direction layouts render correctly.
CD-QA46	Safe areas and keyboard insets are correctly handled.
CD-QA47	Reduced-motion preferences are supported.
CD-QA48	Transactional feedback matches verified system states.
CD-QA49	Recovery states prevent unintended duplicate transactions.
CD-QA50	All exceptions and unresolved implementation requirements are documented.
All applicable criteria must pass before production release.
Critical accessibility failures, misleading pricing, incorrect booking states and unintended commercial actions must block release.

16. Component testing matrix
Test scenario	Required verification
Default appearance	Approved visual specifications
Long Arabic content	Wrapping and component expansion
Mixed Arabic and English	Bidirectional rendering
Narrow mobile screen	Responsive behaviour
Expanded screen	Appropriate component adaptation
Enlarged accessibility text	Complete content and usable controls
Screen-reader navigation	Correct labels, roles and states
Keyboard interaction	Focus and activation
Loading operation	Processing feedback and duplicate prevention
Network failure	Recovery and data preservation
Missing optional data	Appropriate omission or fallback
Unavailable appointment	Disabled selection behaviour
Price update	Accurate totals and qualifiers
Interrupted booking	Correct state preservation
Modal dismissal	Context and focus restoration
Reduced motion	Appropriate transition behaviour
System safe areas	Unobstructed interaction
Component testing must use realistic Salona content rather than exclusively short demonstration values.

17. AI and developer implementation instructions
17.1 Mandatory implementation workflow
Step	Required activity
1	Identify the approved functional module and screen purpose.
2	Identify the relevant customer task.
3	Select the approved component family.
4	Reuse an existing component before creating a new one.
5	Apply the approved component variant.
6	Reference centralized design tokens.
7	Apply approved Arabic terminology.
8	Implement applicable interaction states.
9	Connect actual product and system information.
10	Implement accessible interaction and RTL behaviour.
11	Test responsive and recovery states.
12	Conduct the consolidated component acceptance audit.
13	Document unresolved requirements and approved exceptions.
17.2 AI restrictions
AI systems must not independently:
* Create a new design language for individual screens.
* Replace existing approved components with unrelated alternatives.
* Introduce arbitrary colours, sizes, radii or spacing.
* Convert ordinary content into unnecessary cards.
* Add redundant input fields or registration requirements.
* Introduce additional booking or payment functionality.
* Change approved pricing or cancellation policies.
* Create unsupported booking statuses.
* Display fictional system data as actual information.
* Automatically authorize additional charges.
* Introduce unnecessary confirmation dialogs.
* Change authentication security requirements.
* Claim accessibility compliance without verification.
Where an approved specification is unavailable, the AI system must identify the missing requirement rather than silently establishing a permanent product rule.
17.3 Component ownership
Shared components must be maintained centrally.
Changes to a reusable component must be reviewed for their impact across all affected Salona modules.
A modification requested for one screen must not automatically change the global component system.
17.4 Conflict resolution
The following hierarchy governs implementation:
1. Applicable legal, security and accessibility requirements.
2. Approved functional product specifications.
3. Chapter 01 design foundations.
4. Chapter 02 visual identity.
5. Chapter 03 typography and content.
6. Chapter 04 layout and spacing.
7. Chapter 05 component specifications.
8. Screen-specific presentation decisions.
Where Chapter 05 explicitly finalizes an earlier preliminary component dimension, the finalized Chapter 05 value applies.
Unresolved conflicts must be documented and referred for product approval.

18. Research reference register
Reference	Source
CD-REF01	Apple Human Interface Guidelines: https://developer.apple.com/design/human-interface-guidelines/
CD-REF02	Google Material Design: https://m3.material.io/
CD-REF03	Android Accessibility Guidance: https://developer.android.com/guide/topics/ui/accessibility
CD-REF04	W3C WCAG 2.2: https://www.w3.org/TR/WCAG22/
CD-REF05	W3C Accessible Modal Dialog Pattern: https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/
CD-REF06	W3C Forms Tutorial: https://www.w3.org/WAI/tutorials/forms/
CD-REF07	Nielsen Norman Group UX Research: https://www.nngroup.com/articles/
CD-REF08	Lucide Icons: https://lucide.dev/icons/
CD-REF09	Baymard Institute UX Research: https://baymard.com/research
These references support the principles of usable components, accessible interaction, form usability, information presentation and predictable interface behaviour.
Salona's exact component dimensions, geometry, icon stroke, presentation preferences and motion values are product-specific design decisions rather than universal research benchmarks.

19. Decision register
Reference	Approved component system	Status
CD-01	Compact Action System	Approved
CD-02	Minimum-Friction Input System	Approved
CD-03	Content-First Container System	Approved
CD-04	Functional Outline Icon System	Approved
CD-05	Controlled Selection System	Approved
CD-06	Minimum Interruption System	Approved
19.1 Remaining implementation validation
Specification	Required action
Actual IBM Plex rendering	Validate on supported platforms
Component colour combinations	Perform contrast testing
Touch target implementation	Verify actual interactive areas
Icon stroke rendering	Test visibility at supported sizes
Salon listing minimum width	Validate using real Arabic content
Authentication requirements	Reconcile with approved onboarding module
OTP security settings	Follow authentication specification
Booking and payment actions	Reconcile with functional modules
Calendar availability	Validate against booking engine
Pricing and duration calculations	Validate against transactional logic
Animation durations	Finalize in Chapter 07
Detailed navigation patterns	Finalize in Chapter 06
Accessibility compliance	Complete implementation audit
Component naming	Reconcile with existing codebase
Component API and properties	Define during technical implementation
Brand-specific variants	Confirm approved brand tokens
These outstanding implementation requirements do not change the approved component design direction.

20. Final governing statement
Salona must be constructed from a disciplined, reusable component system.
Buttons must remain proportionate. Inputs must minimize effort. Lists must prioritize information. Icons must communicate meaning. Selection controls must simplify decisions. Temporary interfaces must minimize interruption.
Every component must contribute to customer understanding, control or task completion.
No component should be introduced merely to create visual variety, occupy empty space or imitate a design trend.
The approved component system must remain consistent across the entire application.
Maximum functionality. Minimum complexity. Every element earns its place.
End of Chapter 05 — Component Design.
