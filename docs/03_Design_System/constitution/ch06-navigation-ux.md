SALONA | PRODUCT DESIGN CONSTITUTION
Chapter 06: Navigation & UX
Module: 00 — Product Design Constitution Version: 1.0 Status: Approved and consolidated Dependencies: Chapters 01–05 Owner: Salona Product Management Applicability: All customer-facing digital interfaces

01. Purpose and scope
This chapter establishes the universal navigation, screen hierarchy, customer journey and context preservation standards for Salona.
The objective is to ensure that customers can discover salons, evaluate services, make booking decisions and manage appointments with minimum unnecessary effort.
Salona's navigation must reflect customer objectives rather than technical architecture, database relationships or internal operational processes.
All designers, developers and AI systems must follow this chapter when designing or modifying screens, navigation structures and customer journeys.
The approved functional product modules remain the authority for business rules, permissions, transactional requirements and feature availability.

02. Governing experience principles
2.1 Approved navigation and UX systems
Reference	System	Governing principle
NV-01	Direct Navigation with Minimum Friction	Make important destinations predictable and easy to reach.
NV-02	Shallow, Contextual Screen Hierarchy	Reduce unnecessary navigation depth and preserve originating context.
NV-03	Minimum Necessary Interaction System	Every interaction must serve a meaningful purpose.
NV-04	Continuity-First Experience System	Preserve customer effort without preserving invalid information.
2.2 Universal experience objectives
Salona must ensure that customers can:
* Understand their current location within the application.
* Recognize available destinations and actions.
* Complete tasks without unnecessary navigation.
* Return to previous screens without losing valid progress.
* Modify relevant decisions without restarting entire journeys.
* Recover from interruptions and errors.
* Understand actual booking and transaction states.
* Maintain control over their information, selections and commercial commitments.
2.3 Experience priority hierarchy
Priority	Requirement
1	Security, privacy and applicable legal requirements
2	Transactional correctness
3	Informed customer decisions
4	Accessibility and usability
5	Functional task completion
6	Navigation clarity
7	Journey efficiency
8	Context preservation
9	Visual simplicity
10	Decorative presentation
Reducing interaction count must never compromise security, accessibility, truthful information or informed customer authorization.

03. Navigation architecture
3.1 Navigation levels
Salona uses five navigation levels.
ID	Level	Purpose
NL-01	Primary navigation	Main application destinations
NL-02	Secondary navigation	Supporting destinations within primary sections
NL-03	Contextual navigation	Specific salon, specialist, service or booking information
NL-04	Task navigation	Focused activities such as booking and registration
NL-05	Temporary navigation	Filters, menus, bottom sheets and dialogs
These levels describe navigation relationships rather than mandatory screen transitions.
Customers do not need to pass through every level to reach an authorized destination.
3.2 Primary navigation
The approved design direction uses four primary destinations.
ID	English	Arabic	Primary purpose	Icon
PN-01	Home	الرئيسية	Contextual discovery and relevant shortcuts	house
PN-02	Explore	استكشاف	Active search, browsing and comparison	search
PN-03	Bookings	حجوزاتي	Appointment and booking management	calendar-days
PN-04	Account	حسابي	Personal information, preferences and support	user-round
Favourites remain a secondary destination rather than a fifth primary tab by default.
The final navigation inventory must remain aligned with the approved application architecture.
3.3 Home and Explore differentiation
Home and Explore must serve distinct customer objectives.
Home	Explore
Nearby salon discovery	Comprehensive salon search
Relevant recommendations	Search results
Recently viewed salons	Filters and sorting
Upcoming booking preview	Salon comparison
Relevant offers	Category exploration
Returning customer shortcuts	Location-based discovery
Home provides a contextual starting point.
Explore provides a dedicated environment for active discovery and comparison.
The two destinations must not become duplicate versions of the same screen.
3.4 Secondary navigation register
Destination	Primary access point	Alternative access where appropriate
Favourites	Account	Home shortcut
Notifications	Home header	Relevant account access
Personal information	Account	Contextual editing
Notification preferences	Account	Relevant permission context
Language	Account	Approved onboarding context
Privacy policy	Account	Relevant consent context
Terms and conditions	Account	Relevant contractual context
Help and support	Account	Booking and recovery screens
Recently viewed salons	Home	Relevant discovery context
Booking history	Bookings	Returning customer shortcuts
Reviews	Relevant salon or booking	Eligible review invitation
Saved preferences	Account	Relevant settings context
Important functionality must not be hidden exclusively inside a hamburger menu.
Secondary destinations must use consistent naming and canonical screen implementations.
3.5 Bottom navigation specifications
Property	Approved standard
Background	#FFFFFF
Content height	56–64 logical units
Icon library	Lucide
Icon size	24
Label size	12
Default label weight	500
Selected label weight	600
Selected colour	#171717
Unselected colour	#737373
Icon-to-label spacing	4
Item distribution	Equal width
Selected indicator	Distinct visual treatment
Top separator	#E5E5E5, 1 unit where necessary
Elevation	None
Bottom safe area	Dynamically calculated
Position	Integrated into the application layout
Arabic navigation order is right to left:
الرئيسية ← استكشاف ← حجوزاتي ← حسابي
English navigation follows the corresponding left-to-right order.
Floating navigation capsules, decorative backgrounds and exaggerated navigation heights are prohibited as default treatments.
3.6 Navigation state behaviour
State	Required behaviour
Default	Display available destinations
Selected	Clearly distinguish the active destination
Focused	Display appropriate focus indication
Pressed	Provide immediate interaction feedback
Unavailable	Explain or appropriately restrict access
Protected	Apply the approved authentication policy
Selected navigation items must have both visible and programmatically identifiable states.
Tab switching must preserve relevant context according to Section 07.
3.7 Header architecture
Salona supports five reusable header types.
ID	Header type	Application
HD-01	Home header	Location and relevant shortcuts
HD-02	Primary destination header	Main application sections
HD-03	Child screen header	Secondary destinations and settings
HD-04	Contextual header	Salon, specialist and service-related screens
HD-05	Focused task header	Booking, authentication and controlled activities
Header anatomy
Header	Required or applicable elements
Home	Location selector, notifications, approved shortcuts
Primary destination	Page title and necessary contextual actions
Child screen	Back action and screen title
Contextual	Back action, entity title and relevant actions
Focused task	Task title, back or exit controls where appropriate
The simultaneous presence of back and close controls must be justified by distinct behaviours.
3.8 Header specifications
Property	Approved standard
Standard content height	48–56
Background	White
Compact title	18 / 600
Primary page title	24 / 600
Navigation icon	24
Contextual icon	20–24
Horizontal margin	16
Action spacing	8–12
Top safe area	Dynamic
Separator	None or subtle divider
Elevation	None by default
Headers must expand appropriately when accessibility settings require additional space.
Page titles must not be unnecessarily duplicated between the header and screen content.
3.9 Navigation visibility register
Screen or context	Bottom navigation
Home	Visible
Explore	Visible
Search results	Visible where appropriate
Favourites	Context-dependent
My bookings	Visible
Account	Visible
Salon profile	Context-dependent
Service selection	Hidden during focused booking
Specialist selection	Hidden during focused booking
Appointment selection	Hidden
Booking summary	Hidden
Booking outcome	Dedicated completion layout
Authentication	Hidden
Full-screen gallery	Hidden
Temporary bottom sheet	Underlying navigation context preserved
Focused tasks may replace bottom navigation with a dedicated action footer established in Chapter 05.
Bottom navigation and transactional footers must not compete for attention or unnecessarily reduce usable screen space.
3.10 Navigation presentation modes
Mode	Application	Navigation treatment
Browsing	Discovery and primary destinations	Standard navigation
Contextual	Entity information	Context-specific header
Focused task	Booking and authentication	Controlled back and exit behaviour
Outcome	Completed or submitted operation	Relevant next actions
Temporary	Modal, sheet or menu	Preserve underlying context
04. Screen hierarchy and information architecture
4.1 Screen classification
Every screen must have a stable structural classification.
ID	Screen type	Purpose
SH-01	Root screen	Primary application destination
SH-02	Collection screen	Browse related entities
SH-03	Entity screen	Explore a specific entity
SH-04	Task screen	Complete a focused activity
SH-05	Outcome screen	Communicate an operation result
SH-06	Supporting screen	Access additional functionality
Temporary components do not automatically constitute independent destinations.
4.2 Application information architecture
Home
Destination	Purpose
Nearby salons	Location-relevant discovery
Discovery collections	Relevant salon and service exploration
Recently viewed salons	Resume previous discovery
Upcoming appointment preview	Access relevant booking
Favourites shortcut	Access saved salons
Notifications	Access relevant communications
Rebooking shortcuts	Resume eligible previous services
Unfinished booking continuation	Resume eligible draft where approved
Explore
Destination	Purpose
Search	Find salons or services
Category results	Browse relevant categories
Search results	Compare matching entities
Salon profile	Evaluate specific salon
Service details	Evaluate individual service
Specialist profile	Evaluate relevant specialist
Map view	Location-based exploration where supported
Bookings
Destination	Purpose
Upcoming bookings	View future confirmed appointments
Pending requests	View submitted requests
Previous bookings	Access booking history
Booking details	Review individual booking
Rescheduling	Modify eligible appointment
Cancellation	Cancel eligible booking
Rebooking	Prepare a new booking from previous selections
Review submission	Review eligible completed service
Account
Destination	Purpose
Personal information	Manage customer information
Favourites	Access saved salons
Notification preferences	Manage approved preferences
Language	Change supported language
Help and support	Access assistance
Terms and conditions	Review applicable terms
Privacy policy	Review privacy information
Account management	Manage applicable account actions
This information architecture is a navigation reference. It does not independently authorize functionality absent from the approved product modules.
4.3 Canonical screen architecture
A destination must have one canonical implementation regardless of its entry point.
For example, a salon profile accessed from Home must be the same underlying salon profile accessed from Explore, Favourites or booking history.
The screen may adapt its contextual actions according to the entry point without duplicating its core implementation.
Shared destination register
Destination	Supported entry contexts
Salon profile	Home, Explore, Favourites, booking history, authorized direct link
Service details	Salon profile, search, booking selection
Specialist profile	Salon profile, eligible discovery results, booking context
Booking details	Bookings, notification, booking outcome
Authentication	Protected action or destination
Customer support	Account, booking details, applicable recovery screen
4.4 Parent-child relationships
Parent context	Child destination
Home	Discovery collection
Explore	Search results
Search results	Salon profile
Salon profile	Service details
Salon profile	Specialist profile
Salon profile	Image gallery
Bookings	Booking details
Booking details	Rescheduling
Booking details	Cancellation
Account	Personal information
Account	Notification preferences
Account	Legal information
Parent-child relationships establish information structure rather than mandatory access sequences.
An authorized direct entry may open a child destination without requiring customers to visit every parent screen.
4.5 Navigation depth
Depth	Typical application
Level 1	Primary destination
Level 2	Collection or secondary screen
Level 3	Entity details
Level 4	Contextual details or focused task
Level 5+	Exceptional complex activity
Ordinary discovery journeys should aim to reach relevant salon information within one to three meaningful navigation transitions.
This is an internal design target rather than a universal usability requirement.
Essential decision steps must not be removed merely to achieve a lower navigation depth.
4.6 Navigation action semantics
Action	Arabic	Meaning
Back	رجوع	Return to previous meaningful context
Close	إغلاق	Dismiss a temporary interface or exit a focused task
Home	الرئيسية	Navigate to the Home destination
Open details	عرض التفاصيل	Enter a related destination
Expand	عرض المزيد	Reveal content within the current screen
Collapse	عرض أقل	Hide optional expanded content
Back and close must not be used interchangeably.
Directional navigation icons must follow the approved RTL system.
4.7 Back navigation policy
Back navigation should return customers to their originating context.
Current screen	Origin	Expected return
Salon profile	Search results	Original search results
Salon profile	Favourites	Original favourites context
Service details	Salon profile	Relevant salon section
Specialist profile	Specialist selection	Relevant selection context
Booking details	My bookings	Previous booking collection
Settings child screen	Account	Relevant account context
Temporary sheet	Current task	Underlying task
Directly opened entity	External link	Safe previous context or meaningful fallback
Returning to Home is not the default recovery behaviour for every screen.
Detailed state restoration is governed by Section 07.
4.8 Screen identity register
Every destination requires a stable identifier independent of its entry point.
Proposed screen ID	Illustrative route	Arabic title
SCR-HOME	/home	الرئيسية
SCR-EXPLORE	/explore	استكشاف
SCR-SEARCH	/search	نتائج البحث
SCR-SALON	/salons/:id	تفاصيل الصالون
SCR-SERVICE	/services/:id	تفاصيل الخدمة
SCR-SPECIALIST	/specialists/:id	تفاصيل الأخصائية
SCR-BOOKINGS	/bookings	حجوزاتي
SCR-BOOKING	/bookings/:id	تفاصيل الحجز
SCR-ACCOUNT	/account	حسابي
SCR-FAVOURITES	/favourites	المفضلة
SCR-NOTIFICATIONS	/notifications	الإشعارات
SCR-SETTINGS	/settings	الإعدادات
These are proposed implementation conventions.
They must be reconciled with the existing Salona screen inventory, module identifiers and codebase before technical adoption.

05. Customer journeys and interaction efficiency
5.1 Minimum Necessary Interaction System
Every customer interaction must serve a meaningful purpose.
Interaction purpose	Example
Discover information	Find relevant salons
Make a decision	Select a service
Provide necessary information	Verify mobile number
Review a commitment	Review booking price and conditions
Complete an operation	Submit booking
Recover from a problem	Select another available appointment
Interactions that do not serve a meaningful customer, functional, security or legal requirement should be removed or consolidated.
5.2 Customer effort dimensions
Effort dimension	Required design response
Navigation effort	Reduce unnecessary screen transitions
Cognitive effort	Present understandable information
Input effort	Minimize manual entry
Decision effort	Remove irrelevant questions
Waiting effort	Avoid unnecessary blocking operations
Recovery effort	Preserve progress and enable direct correction
Interaction efficiency must be evaluated across all six dimensions.
Reducing taps alone is insufficient if the resulting interface becomes confusing, inaccessible or misleading.
5.3 Adaptive journey architecture
Salona journeys must adapt to actual customer, service and transactional requirements.
The application must not force every customer through an identical sequence of screens.
Conditional decision register
Situation	Required behaviour
One eligible branch	Automatically resolve and display it
Multiple eligible branches	Request selection when necessary
One fixed service configuration	Skip variant selection
Multiple required configurations	Present relevant variants
No optional add-ons	Omit add-on selection
Specialist decision unnecessary	Omit unnecessary selection step
Customer already authenticated	Skip repeated authentication
Valid customer information exists	Reuse it where appropriate
Consultation required	Present actual consultation requirements
Instant booking supported	Use the applicable instant booking flow
Salon approval required	Use the applicable request-based flow
Customer rebooks	Reuse eligible previous selections
Previous selection unavailable	Request correction of affected decision
Price changed	Present applicable updated price
Conditional functionality must come from authoritative product and system data.
5.4 Booking journey structure
The booking journey may include the following logical stages.
Stage	Application
Entry	Salon profile, search, eligible direct action or rebooking
Service selection	Required service decisions
Conditional configurations	Branch, service variant, specialist or add-ons where applicable
Appointment selection	Relevant date and time
Authentication	At the required stage according to policy
Booking review	Complete applicable information and conditions
Submission	Explicit customer commitment
Outcome	Verified confirmation, submitted request or appropriate recovery
These stages do not necessarily represent separate screens.
The approved booking engine determines actual ordering, dependencies and transactional requirements.
5.5 Guest-first discovery
Customers should be able to evaluate Salona before being required to authenticate.
Function	Access direction
Home	Guest access
Search	Guest access
Salon browsing	Guest access
Salon profiles	Guest access
Service information and prices	Guest access
Specialist information	Guest access where publicly available
Appointment exploration	According to availability and guest policy
Favourites	According to guest-state policy
Booking preparation	According to booking policy
Booking submission	Authentication according to approved requirements
Booking management	Authorized access
Personal account information	Authorized access
Review submission	Authentication and eligibility required
The precise authentication gate must follow the approved onboarding and booking modules.
5.6 Authentication continuity
When authentication interrupts an intended action, Salona should preserve the relevant destination and eligible customer progress.
After successful authentication, the customer should return to the appropriate valid stage rather than automatically returning to Home.
Authentication continuation requires:
* Valid identity.
* Appropriate authorization.
* Valid draft ownership.
* Revalidation of time-sensitive selections.
* Compliance with applicable security rules.
Successful authentication must not automatically submit an unfinished booking.
5.7 Permission request timing
Optional device permissions should be requested when their purpose becomes relevant.
Permission	Preferred request context	Alternative where available
Location	Nearby discovery	Manual location selection
Notifications	Relevant reminder or notification feature	Continue without optional notifications
Camera	Customer initiates photo capture	Existing image selection
Photo library	Customer initiates image upload	Camera where supported
Salona must not request all device permissions immediately upon launch.
Refusal of optional permissions must not unnecessarily prevent unrelated functionality.
5.8 Progressive disclosure
Information must be presented at the appropriate decision moment.
Information	Required presentation
Service name	Immediately visible
Price and pricing qualifier	Visible during evaluation
Duration	Visible during relevant selection
Required variants	Presented when relevant
Optional descriptions	Expandable where appropriate
Additional photography	Gallery or relevant preview
Specialist biography	Relevant specialist profile
Applicable cancellation consequences	Visible before commitment
Important service restrictions	Visible before the relevant decision
Additional charges	Explicitly communicated before authorization
Progressive disclosure may reduce visual complexity but must not conceal essential financial, contractual or service information.
5.9 Transparent defaults
Defaults may reduce effort when they are reliable, understandable and consistent with approved functionality.
Situation	Permitted default
Mobile country code	+966 for Saudi-first entry
Previously selected location	Restore eligible preference
Single eligible branch	Resolve automatically
Existing authenticated customer	Reuse valid information
Search sorting	Use approved default
Rebooking	Restore eligible previous service selections
Single valid configuration	Resolve without unnecessary selection
Defaults must remain visible and editable where appropriate.
Prohibited automatic decisions
Decision	Requirement
Paid optional add-ons	Explicit authorization
Optional marketing consent	No preselection
Additional charges	Explicit authorization
Booking submission	Explicit customer commitment
Changed commercial conditions	Appropriate review and approval
Specialist preference	Do not invent a preference
5.10 Minimum manual information entry
Salona must reuse information the customer has already provided when it remains valid and appropriate.
Previously verified mobile numbers, approved profile information and eligible customer preferences should not be unnecessarily requested again.
Customers must retain appropriate opportunities to correct or update existing information.
Form appearance, input specifications and validation remain governed by Chapter 05.
5.11 Consolidating related decisions
Related decisions	Preferred treatment
Date and time	One appointment screen where practical
Service and basic details	Service row with contextual information
Service configuration	Inline selection or relevant bottom sheet
Optional add-ons	Relevant contextual selection
Filters and sorting	Contextual discovery controls
Price and payment arrangement	Booking summary
Booking outcome and next action	One outcome screen
Profile information and saving	One form
Consolidation must not create excessive information density or reduce accessibility.
5.12 Dependency-aware booking modifications
Customers must be able to modify earlier decisions without unnecessarily restarting their booking.
Modified information	Required revalidation
Selected services	Price, duration, dependencies, eligibility and availability
Service variant	Price, duration and relevant availability
Additional services	Total, duration and service dependencies
Branch	Services, specialists and availability
Specialist	Service eligibility and appointment availability
Date or time	Appointment availability
Contact information	Applicable verification requirements
Only information affected by the modification should be invalidated.
Unrelated valid selections must remain intact.
If a changed decision invalidates an appointment, Salona must explain the change and request an appropriate replacement.
5.13 Returning customer shortcuts
Returning customers may receive direct access to relevant existing information and eligible repeated activities.
Shortcut	Purpose
Upcoming appointment	View and manage relevant booking
Recently viewed salon	Resume discovery
Favourite salon	Access saved preference
Rebook	Prepare a new booking using eligible previous choices
Unfinished booking	Resume eligible draft
Shortcuts must not automatically create appointments or authorize charges.
Current pricing, service eligibility, specialist availability and booking conditions must be revalidated before a new commercial commitment.
5.14 Confirmation policy
Confirmation behaviour is governed by Chapter 05.
Ordinary reversible actions must remain direct.
Consequential decisions, applicable additional charges and irreversible operations require appropriate review and explicit authorization.
A customer who has reviewed the booking summary and activated the final booking action must not encounter an additional redundant confirmation dialog unless a genuine new requirement arises.
5.15 Journey-specific experience register
Customer journey	Required experience
Nearby discovery	Direct access to relevant salons
Service search	Search to relevant results
Salon comparison	Consistent comparable information
Salon evaluation	Canonical profile
Favourite management	Direct reversible interaction
Service selection	Compact understandable selection
Appointment selection	Verified availability
Booking submission	One reviewed commercial commitment
Upcoming booking access	Direct access from Bookings
Rescheduling	Preserve existing booking context
Cancellation	Explain applicable consequences
Rebooking	Restore and validate eligible choices
Customer support	Relevant contextual access
Review submission	Direct access from eligible booking
06. Direct entry, deep links and destination recovery
6.1 Direct-entry principle
Valid links should open the intended authorized destination rather than automatically redirecting customers to Home.
6.2 Direct-entry register
Entry source	Intended destination
Shared salon link	Relevant salon profile
Shared service link	Relevant service details
Appointment reminder	Authorized booking details
Booking status notification	Authorized booking details
Review invitation	Eligible review destination
Promotional link	Relevant valid offer or destination
Internal shortcut	Relevant canonical screen
6.3 Destination validation
Every direct entry must validate applicable requirements.
Validation	Requirement
Destination identity	Confirm target exists
Entity status	Confirm target remains available where applicable
Authentication	Apply required authentication
Authorization	Enforce customer access permissions
Offer validity	Verify applicable conditions
Transaction state	Retrieve authoritative booking information
Private booking information must never be exposed solely because someone possesses a link.
Authorization must be enforced by the relevant backend services.
6.4 Direct-entry recovery
Condition	Required response
Valid public destination	Open intended screen
Authentication required	Authenticate and resume where permitted
Expired offer	Explain expiration and provide relevant recovery
Unavailable service	Explain unavailability
Removed salon	Explain that salon is unavailable
Invalid link	Provide understandable recovery path
Unauthorized access	Protect private information
Network unavailable	Provide retry or appropriate recovery
Direct-entry failures must not create dead-end screens.
6.5 Navigation fallback
When a valid previous screen does not exist, Salona must provide a meaningful fallback destination based on the customer's task.
Possible fallback destinations include Explore, Home, My bookings or an appropriate recovery screen.
A fallback must not misrepresent the state of an unavailable entity or unknown transaction.

07. Context preservation and continuity
7.1 Continuity-First Experience System
Salona must preserve customer progress during ordinary navigation and recoverable interruptions.
Restoration must retain valid customer effort while revalidating information that may have changed.
7.2 Context classification
ID	Context type	Examples
CP-01	Navigation context	Current screen, origin, scroll position
CP-02	Discovery context	Query, filters, sorting, location
CP-03	Booking draft	Services, branch, specialist, appointment
CP-04	Customer preferences	Language and approved preferences
CP-05	Form context	Eligible unsaved information
CP-06	Transactional context	Submitted request, confirmed booking
These categories must remain logically separate.
A booking draft is not an authoritative booking transaction.
7.3 Context lifecycle
Stage	Responsibility
Capture	Record relevant customer decisions
Preserve	Retain eligible information
Restore	Return to meaningful context
Revalidate	Verify affected and time-sensitive information
Resolve	Continue normally or request necessary correction
Restoring an interface does not establish that its previous commercial information remains valid.
7.4 Navigation restoration register
Information	Required behaviour
Selected primary tab	Preserve where appropriate
Originating destination	Preserve
Search query	Preserve
Applied filters	Preserve
Sorting	Preserve within relevant context
Scroll position	Restore where practical
Selected category	Preserve
Map position	Preserve within active discovery
Expanded content	Preserve where useful
Temporary dialog	Context-dependent
Keyboard visibility	Do not automatically restore by default
If original content has changed, Salona should restore the closest meaningful valid position rather than display obsolete information.
7.5 Independent primary tab context
Destination	Context to preserve
Home	Relevant position and discovery information
Explore	Query, filters, sorting and applicable screen context
Bookings	Selected category and relevant position
Account	Relevant account screen context
Switching between primary tabs must not automatically reset every destination.
Selecting the already active tab may return customers to its root according to the approved platform behaviour, provided it does not silently discard meaningful unfinished work.
7.6 Booking draft preservation
Draft information	Required treatment
Draft identity	Stable where applicable
Salon	Preserve and validate
Branch	Preserve and validate
Selected services	Preserve and validate
Service variants	Preserve and validate
Optional add-ons	Preserve explicitly authorized selections
Specialist preference	Preserve and validate
Selected date	Preserve and validate
Selected time	Preserve and recheck
Customer notes	Preserve securely where appropriate
Previous price snapshot	Retain for comparison
Authentication context	Restore according to security policy
Last valid booking stage	Preserve
A draft must not independently reserve an appointment, create a confirmed booking or authorize a charge.
Any actual slot-hold functionality must be explicitly established by the booking engine.
7.7 Unfinished booking continuation
An eligible unfinished booking may be presented using a compact continuation component.
Property	Standard
Title	أكملي حجزك
Supporting information	Relevant salon and selected services
Primary action	متابعة الحجز
Secondary action	Discard or dismiss according to policy
Presentation	Compact structured content
Default location	Approved relevant homepage or journey context
Visibility	Only when a meaningful eligible draft exists
The continuation component must clearly communicate that the appointment has not yet been confirmed.
It must not use an intrusive promotional pop-up.
Its final inclusion, placement and dismissal behaviour must follow the approved homepage and booking draft specifications.
7.8 Draft and transaction distinction
State	Meaning	Appropriate action
Unfinished draft	Customer has not submitted booking	Continue or discard
Submission in progress	Operation is processing	Wait for verified outcome
Unknown result	Submission outcome cannot yet be established	Verify existing operation
Submitted booking request	Request exists and awaits applicable processing	View request
Confirmed booking	Appointment has been verified	View or manage booking
Failed submission	Failure has been established	Correct or safely retry
An unfinished draft must not appear as a confirmed appointment.
A submitted booking request must remain distinct from an unsubmitted draft.
7.9 Revalidation register
Information	Validation requirement
Salon	Active and eligible
Branch	Active and eligible
Service	Currently supported
Variant	Currently valid
Specialist	Eligible and available where required
Date and time	Verify current availability
Price	Verify applicable current price and protection rules
Offer	Verify validity
Cancellation policy	Verify applicable conditions
Payment arrangement	Verify applicable arrangement
Existing confirmed bookings must retain applicable contractual commitments and approved price protection.
Restoration must not override existing customer rights.
7.10 Dependency-aware restoration
Restored condition	Required response
All selections remain valid	Resume appropriate stage
Selected time unavailable	Request replacement time
Specialist unavailable	Request affected specialist decision
Service unavailable	Explain and request relevant modification
Price changed	Communicate applicable updated price
Offer expired	Explain changed commercial conditions
Authentication expired	Reauthenticate and resume where permitted
Draft expired	Provide appropriate restart or recovery
Salon unavailable	Explain and offer relevant navigation
Only invalid or affected information should be reset.
Unrelated valid customer progress must remain available.
7.11 Interruption handling
Interruption	Required behaviour
Incoming call	Preserve active journey
Application switching	Preserve eligible progress
Device lock	Preserve eligible progress
Application closure	Restore eligible saved context
Application crash	Recover latest safely saved state where possible
Internet interruption	Preserve valid local selections
Authentication expiration	Resume after authorized authentication
Opening a notification	Preserve unrelated active context where appropriate
Application update	Restore compatible saved context
Logout	Clear or protect account-specific context
Account switching	Enforce account isolation
Restoration depends on information having been successfully captured and saved.
Salona must not claim recovery guarantees that its technical architecture cannot provide.
7.12 Network interruption and cached information
Information or operation	Required treatment
Previously loaded salon information	May remain visible when appropriately cached
Selected services	Preserve eligible draft
Appointment availability	Do not represent stale availability as current
Prices	Distinguish cached and verified information where necessary
Booking submission	Do not claim completion without verification
Existing booking details	Protect appropriately cached information
Profile changes	Communicate whether saving succeeded
Offline functionality must follow approved technical capabilities and security policies.
7.13 Unknown transaction outcomes
If a connection is interrupted after a booking submission, the operation must not automatically be classified as failed.
The required recovery sequence is:
1. Preserve the existing submission identity where available.
2. Verify the authoritative transaction state.
3. Display the existing booking or request if it was created.
4. Maintain an unresolved state if verification remains incomplete.
5. Permit a safe retry only when supported by authoritative transaction recovery.
6. Prevent unintended duplicate bookings.
An unknown operation must not automatically trigger a new independent transaction.
Customer-facing communication
Status title when verification is actively occurring:
جارٍ التحقق من حالة الحجز
Message when the result cannot be verified:
لم نتمكن من التحقق من حالة الحجز. راجعي حجوزاتي قبل إعادة المحاولة.
Relevant action:
عرض حجوزاتي
The system must not claim active verification when no verification operation is occurring.
Backend transaction reconciliation and duplicate-submission protection are mandatory implementation dependencies.
7.14 Form and sensitive information preservation
Information	Persistence direction
Ordinary search input	Active discovery context
Unsaved profile changes	Preserve where appropriate
Booking notes	Eligible secure booking draft
Review text	Eligible unfinished draft
Failed upload form	Preserve relevant form information
Verification code	Do not persist as ordinary draft
Password	Do not persist as ordinary draft
Payment credentials	Do not persist as ordinary draft
Sensitive personal information	Approved security and retention controls
Customers should receive unsaved-changes warnings only when meaningful work may be lost.
Ordinary reversible selections do not require repeated warnings.
7.15 Persistence and expiration
Context	Persistence scope
Selected tab	Session or appropriate restoration
Scroll position	Relevant navigation context
Search query and filters	Active discovery session
Recently viewed salons	Approved privacy and retention policy
Selected location	Eligible customer preference
Booking draft	Limited persistence and revalidation
Notification preferences	Account setting
Language	Device or account preference
Booking transaction	Authoritative backend record
Authentication secrets	Approved secure storage only
Exact expiration periods must be determined by the functional, privacy and security specifications.
The design constitution must not independently establish arbitrary retention periods.
Draft expiration, appointment availability and offer expiration are separate conditions.
7.16 Context restoration priorities
When restoration requirements conflict, the following priority applies.
Priority	Requirement
1	Security and account isolation
2	Authoritative transaction state
3	Customer authorization and consent
4	Current service availability and applicable pricing
5	Valid customer selections
6	Unfinished progress
7	Navigation position
8	Temporary visual preferences
Continuity must never take precedence over security, truthful information or transactional correctness.

08. Technical navigation and state architecture
8.1 Architectural separation
Navigation, discovery, draft, preference and transactional information must be managed through appropriate shared state systems.
Individual screens must not independently duplicate global navigation and customer context logic.
8.2 Proposed application context structure
type SalonaContext = {
  navigation: NavigationContext;
  discovery: DiscoveryContext;
  bookingDraft: BookingDraftContext | null;
  customerPreferences: PreferenceContext;
  formDrafts: FormDraftContext;
};
This is an illustrative logical structure, not a finalized production schema.
Authoritative booking transactions must remain separately managed by the backend.
8.3 Proposed booking draft structure
type BookingDraftContext = {
  draftId: string;
  salonId: string;
  branchId?: string;

  selectedServices: ServiceSelection[];

  specialistId?: string;
  preferredDate?: string;
  preferredTime?: string;

  lastValidStage: string;
  pricingSnapshot?: PricingSnapshot;

  updatedAt: string;
  validationRequired: boolean;
  schemaVersion: number;
};
Actual identifiers, entity relationships, service dependencies and state models must follow the approved technical architecture.
8.4 Technical responsibility register
Layer	Responsibility
Navigation system	Screen identity, stack and originating context
Discovery state	Query, filters, sorting and location context
Draft state	Uncommitted customer selections
Form state	Eligible unsaved information
Preference system	Approved customer preferences
Authentication service	Identity and secure access
Authorization service	Destination and entity permissions
Booking engine	Availability and booking validation
Pricing engine	Applicable pricing
Transaction service	Authoritative booking lifecycle
Recovery mechanism	Interrupted and uncertain operation reconciliation
Persistent storage	Approved restoration and retention
Analytics	Journey efficiency and failure measurement
8.5 Navigation implementation requirements
Technical implementations must support:
* Stable destination identities.
* Canonical screen reuse.
* Origin-aware back navigation.
* Independent primary destination context.
* Conditional journey stages.
* Authorized direct entry.
* Authentication continuation.
* Dependency-aware revalidation.
* Secure account-specific state separation.
* Transaction-safe recovery.
The design constitution does not prescribe a particular frontend framework, router, database or state-management library.
8.6 Navigation component tokens
Navigation components must reuse the shared typography, colour, geometry and spacing systems.
:root {
  --navigation-bottom-height: 60px;
  --navigation-header-height: 52px;

  --navigation-background:
    var(--surface-canvas);

  --navigation-selected-color:
    var(--text-primary);

  --navigation-unselected-color:
    var(--text-muted);

  --navigation-divider:
    var(--border-divider);

  --navigation-icon-size:
    var(--icon-size-lg);

  --navigation-label-size:
    var(--font-size-small-label);

  --navigation-label-weight: 500;
  --navigation-selected-weight: 600;

  --navigation-icon-label-gap:
    var(--space-4);

  --navigation-inline-padding:
    var(--space-16);
}
The 60-unit bottom navigation and 52-unit header values are proposed implementation baselines within the approved dimension ranges.
Actual dimensions must adapt to content, platform requirements, text enlargement and safe areas.

09. Journey measurement and optimization
9.1 Measurement principle
Salona must evaluate whether customers can successfully complete their intended tasks with appropriate effort and understanding.
Conversion rate alone is insufficient.
9.2 Journey performance metrics
ID	Metric	Measurement objective
UX-M01	Task completion rate	Successful completion of intended task
UX-M02	Time to completion	Total task duration
UX-M03	Navigation transitions	Meaningful screen changes
UX-M04	Interaction count	Required taps and selections
UX-M05	Manual input count	Fields requiring manual entry
UX-M06	Backtracking frequency	Unnecessary return or correction
UX-M07	Error recovery rate	Successful recovery after failure
UX-M08	Abandonment rate	Journey discontinuation
UX-M09	Repeated information requests	Avoidable data-entry effort
UX-M10	Customer effort score	Perceived task difficulty
UX-M11	Context restoration success	Successful eligible progress restoration
UX-M12	Duplicate transaction incidents	Transactional integrity
Measurement definitions must distinguish between different journey types and their legitimate requirements.
For example, a consultation-based booking may require more interactions than a fixed-price instant booking.
9.3 Measurement requirements
Actual journey optimization must be based on:
* Representative customer scenarios.
* Usability testing.
* Actual interaction behaviour.
* Relevant analytics events.
* Error and recovery observations.
* Accessibility testing.
* Customer feedback.
Illustrative interaction counts must not be presented as measured Salona performance.
Performance targets must be established after collecting representative evidence.
9.4 Optimization restrictions
Journey optimization must not:
* Hide relevant commercial conditions.
* Remove essential customer decisions.
* Automatically authorize additional charges.
* Misrepresent availability.
* Restrict customer exit options.
* Manipulate consent.
* Introduce artificial urgency.
* Prioritize conversion over informed customer control.

10. Universal accessibility and RTL navigation
10.1 Navigation accessibility
Requirement	Standard
Accessible navigation names	Mandatory
Current destination	Programmatically identifiable
Focus order	Logical and predictable
Focus visibility	Mandatory
Keyboard interaction	Supported where applicable
Interactive target sizes	Follow Chapter 05
Text enlargement	Supported
Navigation reflow	Supported
Safe areas	Dynamically respected
Modal navigation	Follow Chapter 05 focus management
Reduced motion	Respected
Alternative access	Available where an interaction method is unsuitable
10.2 Arabic navigation direction
Element	Arabic treatment
Primary tab order	Right to left
Back arrow	Points right
Forward arrow	Points left
Contextual navigation chevron	Adapt to logical direction
Page content	Logical start and end alignment
Horizontal collections	Appropriate RTL behaviour
Numerical and mixed-language information	Preserve correct bidirectional presentation
Directional behaviour must follow the approved icon and layout systems.
10.3 Accessibility during restoration
Restoring a destination must not:
* Move focus to an irrelevant hidden element.
* Automatically open the keyboard without justification.
* Prevent screen-reader access to updated information.
* Restore inaccessible modal states.
* Conceal critical changes in pricing or availability.
Relevant changed information must be communicated accessibly.

11. Consolidated governing navigation and UX rules
11.1 Navigation architecture
ID	Mandatory rule
UX-R01	Maintain one consistent primary navigation architecture.
UX-R02	Primary destinations must reflect distinct customer objectives.
UX-R03	Equivalent destinations must use consistent labels and icons.
UX-R04	Secondary destinations must remain discoverable.
UX-R05	Navigation components must reuse approved design tokens.
UX-R06	Focused tasks must have appropriate exit mechanisms.
UX-R07	New primary destinations require documented product approval.
11.2 Screen hierarchy
ID	Mandatory rule
UX-R08	Every screen must have a stable identity and classification.
UX-R09	Maintain shallow navigation where functionally appropriate.
UX-R10	Eliminate unnecessary intermediate screens.
UX-R11	Use one canonical implementation per destination.
UX-R12	Support multiple relevant entry points.
UX-R13	Back navigation must preserve originating context.
UX-R14	Back, close and home actions must have distinct meanings.
UX-R15	Every destination must provide appropriate navigation or recovery.
11.3 Customer journey efficiency
ID	Mandatory rule
UX-R16	Every interaction must serve a meaningful requirement.
UX-R17	Journeys must adapt to actual customer and service conditions.
UX-R18	Omit conditional stages when they are not applicable.
UX-R19	Reuse valid previously collected information.
UX-R20	Minimize unnecessary manual data entry.
UX-R21	Present information at the appropriate decision moment.
UX-R22	Progressive disclosure must not conceal essential conditions.
UX-R23	Authentication must not create unnecessary discovery barriers.
UX-R24	Request device permissions in relevant contexts.
UX-R25	Provide alternatives to optional permissions where possible.
UX-R26	Defaults must remain transparent and appropriate.
UX-R27	Paid optional add-ons and optional consent must not be preselected.
UX-R28	Consolidate related decisions where usability improves.
UX-R29	Returning customers should receive relevant approved shortcuts.
UX-R30	Avoid redundant confirmation steps.
UX-R31	Customer control must take precedence over conversion optimization.
11.4 Direct entry and authorization
ID	Mandatory rule
UX-R32	Valid links should open intended authorized destinations.
UX-R33	Authentication should preserve intended destinations where permitted.
UX-R34	Private destinations require authoritative access control.
UX-R35	Invalid, expired or unavailable destinations require recovery paths.
11.5 Context and continuity
ID	Mandatory rule
UX-R36	Preserve meaningful customer progress during ordinary interruptions.
UX-R37	Keep navigation, discovery, draft and transactional contexts distinct.
UX-R38	Preserve relevant search and sorting context.
UX-R39	Restore meaningful positions where practical.
UX-R40	Maintain appropriate context across primary tabs.
UX-R41	Preserve eligible unfinished booking selections.
UX-R42	Booking drafts must remain distinct from submitted transactions.
UX-R43	Revalidate time-sensitive information after restoration.
UX-R44	Preserve unrelated valid choices when affected information changes.
UX-R45	Communicate changed prices and unavailable options.
UX-R46	Provide appropriate options to resume or discard eligible drafts.
UX-R47	Recoverable network failures must not unnecessarily erase valid input.
UX-R48	Unknown transaction outcomes require appropriate reconciliation.
UX-R49	Prevent unintended duplicate transactional submissions.
UX-R50	Never represent stale availability as verified current information.
UX-R51	Maintain strict isolation between customer accounts.
UX-R52	Sensitive information must follow approved security policies.
UX-R53	Persistence and expiration must follow approved retention requirements.
UX-R54	Restoration must not automatically create commercial commitments.
11.6 Accessibility and governance
ID	Mandatory rule
UX-R55	Navigation must support correct Arabic and mixed-direction interaction.
UX-R56	Current navigation and selection states must be accessible.
UX-R57	Navigation must respect accessible touch targets and safe areas.
UX-R58	Navigation must support text enlargement and responsive reflow.
UX-R59	Journey performance must be measured using actual evidence.
UX-R60	Navigation and journey changes must comply with approved functional modules.
UX-R61	New mandatory steps require documented justification.
UX-R62	Accessibility and transactional correctness must take precedence over efficiency targets.
12. Prohibited navigation and UX patterns
Category	Prohibited default treatment
Navigation	Hamburger menu as the main navigation
Navigation	Duplicate primary destinations
Navigation	Unnecessary dynamically changing tab order
Navigation	Floating decorative navigation capsules
Navigation	Multiple competing navigation bars
Navigation	Hidden exit and back controls
Navigation	Advertising replacing functional destinations
Hierarchy	Unnecessary intermediate screens
Hierarchy	Duplicate implementations of the same entity profile
Hierarchy	Dead-end screens
Hierarchy	Returning to Home after every back action
Onboarding	Mandatory questionnaires before ordinary discovery
Onboarding	Unnecessary authentication barriers
Onboarding	Requesting unrelated permissions on launch
Journeys	Mandatory selection when no meaningful choice exists
Journeys	Empty conditional steps
Journeys	Repeated requests for valid existing information
Journeys	Separate screens for every minor decision
Journeys	Unnecessary confirmation dialogs
Journeys	Forced tutorials that prevent ordinary functionality
Commercial	Hidden material pricing conditions
Commercial	Automatically selected paid optional services
Commercial	Artificial urgency or scarcity
Continuity	Restarting booking after minor modifications
Continuity	Resetting search after viewing a salon
Continuity	Losing valid progress during ordinary interruptions
Continuity	Silently accepting changed prices
Continuity	Automatically restoring stale appointment availability
Transactional	Representing a draft as a confirmed appointment
Transactional	Automatically recreating uncertain bookings
Transactional	Accidental resubmission through back navigation
Security	Unauthorized access through direct links
Security	Restoring another customer's private information
Security	Persisting authentication secrets as ordinary drafts
Accessibility	Removing navigation functionality at enlarged text sizes
Accessibility	Relying on colour alone to communicate selection
Exceptions to ordinary visual or structural preferences require documented justification.
Security, accessibility and informed commercial authorization requirements cannot be waived for aesthetic or conversion purposes.

13. Consolidated quality assurance
Every new or modified journey must pass the applicable acceptance criteria before production release.
13.1 Navigation and screen hierarchy
ID	Acceptance criterion
UX-QA01	Primary destinations have distinct purposes.
UX-QA02	Navigation follows approved visual specifications.
UX-QA03	Equivalent screens use consistent headers.
UX-QA04	Active destinations are clearly identifiable.
UX-QA05	Secondary destinations are discoverable.
UX-QA06	Screens have stable identities and classifications.
UX-QA07	Navigation depth suits the task.
UX-QA08	Shared destinations reuse canonical implementations.
UX-QA09	Back, close and home actions behave correctly.
UX-QA10	Focused tasks provide appropriate exits.
13.2 Customer journey efficiency
ID	Acceptance criterion
UX-QA11	Every journey has a clear customer objective.
UX-QA12	Unnecessary interactions have been removed.
UX-QA13	Conditional stages only appear when applicable.
UX-QA14	Valid existing customer information is reused.
UX-QA15	Manual entry is minimized.
UX-QA16	Essential commercial information remains visible.
UX-QA17	Authentication follows approved requirements.
UX-QA18	Permissions are requested in appropriate contexts.
UX-QA19	Defaults do not create unauthorized commitments.
UX-QA20	Paid extras and optional consent are not preselected.
UX-QA21	Related decisions are efficiently presented.
UX-QA22	Returning customer shortcuts remain accurate and relevant.
UX-QA23	Redundant confirmations are eliminated.
13.3 Direct entry and continuity
ID	Acceptance criterion
UX-QA24	Authorized direct links open intended destinations.
UX-QA25	Authentication preserves appropriate originating context.
UX-QA26	Private destination access is protected.
UX-QA27	Invalid destinations provide relevant recovery.
UX-QA28	Search context survives ordinary navigation.
UX-QA29	Tab switching preserves appropriate information.
UX-QA30	Valid booking drafts survive eligible interruptions.
UX-QA31	Drafts and confirmed appointments remain distinguishable.
UX-QA32	Time-sensitive information is revalidated.
UX-QA33	Changed commercial information is communicated.
UX-QA34	Unrelated valid choices remain intact.
UX-QA35	Recoverable network failures preserve valid input.
UX-QA36	Customers can resume or discard eligible drafts.
13.4 Transactional integrity and accessibility
ID	Acceptance criterion
UX-QA37	Unknown booking outcomes receive appropriate reconciliation.
UX-QA38	Duplicate transactions are prevented.
UX-QA39	Cached information is not misrepresented as current availability.
UX-QA40	Private information remains isolated between accounts.
UX-QA41	Persistence follows security and retention requirements.
UX-QA42	Navigation supports RTL and mixed-language content.
UX-QA43	Accessible interaction targets and focus behaviour are supported.
UX-QA44	Enlarged text does not remove required functionality.
UX-QA45	Navigation and recovery preserve informed customer control.
UX-QA46	Functional product requirements are satisfied.
UX-QA47	Journey performance measurements use actual evidence.
UX-QA48	Exceptions and unresolved implementation requirements are documented.
Critical security failures, inaccessible navigation, misleading booking states and unintended commercial commitments must block release.

14. Master navigation scenario testing matrix
ID	Scenario	Expected result
NS-01	Open application as guest	Access permitted discovery functionality
NS-02	Search for service	Reach relevant results efficiently
NS-03	Open salon from Home	Access canonical salon profile
NS-04	Open same salon from Explore	Reuse canonical profile
NS-05	Return from salon to search	Restore search context
NS-06	Compare multiple salons	Preserve relevant query and filters
NS-07	Switch primary tabs	Preserve appropriate tab context
NS-08	Open shared salon link	Open intended valid salon
NS-09	Open protected booking link	Authenticate and authorize appropriately
NS-10	Open expired offer	Explain expiration and recover
NS-11	Book fixed-price service	Omit irrelevant configuration stages
NS-12	Book service requiring variant	Present required variant
NS-13	Book at single eligible branch	Resolve branch without redundant selection
NS-14	Return to earlier booking stage	Preserve valid selections
NS-15	Modify selected service	Revalidate affected dependencies
NS-16	Authenticate during booking	Resume appropriate valid stage
NS-17	Refuse optional location permission	Offer manual location selection
NS-18	Refuse optional notifications	Continue unrelated functionality
NS-19	Receive incoming call	Preserve eligible progress
NS-20	Switch to another application	Preserve eligible progress
NS-21	Close and reopen application	Restore eligible saved context
NS-22	Resume unavailable appointment	Request replacement time
NS-23	Resume changed price	Present applicable updated price
NS-24	Resume unavailable service	Request affected modification
NS-25	Lose connection before submission	Preserve valid draft
NS-26	Lose connection after submission	Reconcile existing transaction
NS-27	Return after confirmed booking	Do not recreate transaction
NS-28	Resume unfinished booking	Clearly identify draft state
NS-29	Discard eligible draft	Remove appropriate draft context
NS-30	Rebook previous service	Revalidate applicable current information
NS-31	Log out	Clear or protect private context
NS-32	Switch customer account	Prevent cross-account data exposure
NS-33	Use enlarged Arabic text	Maintain navigation functionality
NS-34	Use screen reader	Correct navigation names, roles and states
NS-35	Use English interface	Correct LTR navigation behaviour
NS-36	Use Arabic interface	Correct RTL navigation behaviour
The scenario register must be expanded by individual functional modules where additional business conditions exist.

15. AI, designer and developer implementation instructions
15.1 Mandatory journey design workflow
Step	Required activity
1	Identify the approved functional module.
2	Define the customer's intended outcome.
3	Identify valid journey entry points.
4	Identify applicable mandatory requirements.
5	Remove irrelevant conditional stages.
6	Reuse canonical destinations.
7	Apply approved header and navigation components.
8	Establish back, close and exit behaviour.
9	Define authentication and authorization requirements.
10	Establish context capture and restoration.
11	Define dependencies and revalidation requirements.
12	Connect authoritative product and transaction information.
13	Define interruption and recovery behaviour.
14	Apply RTL and accessibility requirements.
15	Test applicable navigation scenarios.
16	Complete the consolidated acceptance audit.
15.2 Screen and journey specification template
Every new screen or journey specification should identify:
Field	Required information
Screen or journey ID	Stable identifier
Functional module	Approved source module
Customer objective	Intended outcome
Screen classification	Root, collection, entity, task, outcome or supporting
Entry points	Authorized origins
Parent context	Relevant information relationship
Header type	Approved header variant
Bottom navigation	Visible, hidden or context-dependent
Primary action	Main customer action
Secondary actions	Relevant alternatives
Conditional requirements	Rules controlling visibility or necessity
Authentication requirement	Applicable access policy
Back behaviour	Expected destination
Close behaviour	Applicable exit semantics
Preserved context	Eligible information retained
Revalidation	Affected or time-sensitive information
Transaction behaviour	Applicable authoritative state
Recovery	Relevant error and interruption handling
RTL behaviour	Direction and logical alignment
Accessibility	Interaction and presentation requirements
Acceptance criteria	Verifiable release conditions
15.3 AI restrictions
AI systems must not independently:
* Add new primary navigation destinations.
* Duplicate existing destination implementations.
* Introduce new mandatory onboarding steps.
* Force unnecessary service or specialist decisions.
* Change approved authentication gates.
* Introduce unsupported guest permissions.
* Create new booking or payment functionality.
* Change approved pricing, cancellation or booking policies.
* Invent appointment availability.
* Automatically authorize paid services.
* Automatically submit unfinished bookings.
* Establish arbitrary data retention periods.
* Expose protected information through links.
* Claim recovery or synchronization capabilities that are not implemented.
* Present fictional interaction metrics as measured performance.
Missing functional requirements must be documented rather than silently replaced with permanent product decisions.
15.4 Change impact review
Any modification to global navigation or shared journey behaviour must be reviewed across affected modules.
Proposed modification	Required impact review
New primary tab	Navigation architecture and all root destinations
New screen	Screen identity, entry points and parent relationships
New mandatory field	Journey effort and functional justification
New booking stage	Conditional logic and dependencies
New direct link	Authorization and recovery
New persistence behaviour	Security, privacy and restoration
New transactional action	Booking lifecycle and authorization
New shortcut	Eligibility, accuracy and destination consistency
16. Decision register
Reference	Approved system	Status
NV-01	Direct Navigation with Minimum Friction	Approved
NV-02	Shallow, Contextual Screen Hierarchy	Approved
NV-03	Minimum Necessary Interaction System	Approved
NV-04	Continuity-First Experience System	Approved
16.1 Consolidated architectural decisions
Decision	Approved direction
Primary navigation	Four primary destinations
Favourites	Secondary destination
Home and Explore	Distinct functional purposes
Bottom navigation	Flat, integrated and white
Headers	Five reusable types
Screen hierarchy	Six structural classifications
Shared destinations	Canonical implementations
Back navigation	Origin-aware
Booking navigation	Focused and conditional
Guest discovery	Available according to approved policy
Authentication	Preserve intended journey
Direct entry	Open intended authorized destination
Customer effort	Minimum necessary interaction
Device permissions	Requested in relevant contexts
Defaults	Transparent and appropriate
Context preservation	Restore eligible valid information
Booking drafts	Separate from actual transactions
Restoration	Dependency-aware revalidation
Network recovery	Preserve valid progress
Unknown transactions	Authoritative reconciliation
Accessibility	Mandatory throughout
16.2 Outstanding implementation validation
Subject	Required action
Primary navigation inventory	Reconcile with existing functional blueprint
Complete screen inventory	Reconcile with approved module screen registers
Technical routes and IDs	Align with existing codebase
Home and Explore distinction	Validate with representative customer journeys
Guest permissions	Confirm against onboarding requirements
Authentication gates	Confirm against authentication specification
Booking stage order	Follow approved booking engine
Unfinished booking continuation	Confirm homepage integration
Draft retention	Define through approved privacy and functional policies
Number of simultaneous drafts	Define through booking specification
Cross-device synchronization	Confirm technical and security capabilities
Appointment hold behaviour	Follow booking engine policy
Offline functionality	Confirm supported caching and recovery
Transaction reconciliation	Implement and verify backend protection
Journey analytics	Reconcile with approved event taxonomy
Journey performance targets	Establish through actual measurement
Accessibility	Complete implementation testing
Navigation state management	Reconcile with technical architecture
These outstanding requirements do not invalidate the approved design direction.
They identify implementation decisions and verification work that must be completed before the corresponding functionality is released.

17. Final governing statement
Salona's navigation must remain direct, predictable and customer-controlled.
Customers must be able to discover information without unnecessary barriers, complete relevant decisions without redundant interactions and return to meaningful contexts without repeating valid work.
The application must adapt to actual service and customer requirements rather than force every customer through a rigid journey.
Every screen must have a purpose. Every interaction must justify its existence. Every interruption must have an appropriate recovery path.
Customer progress should be preserved wherever possible, but security, informed authorization, current information and transactional correctness must always take precedence.
Minimum necessary interaction. Maximum customer control. Continuous and reliable journeys.
End of Chapter 06 — Navigation & UX.