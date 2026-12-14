SALONA | PRODUCT DESIGN CONSTITUTION
Chapter 07: Interaction & System States
Module: 00 — Product Design Constitution Version: 1.0 Status: Approved and consolidated Dependencies: Chapters 01–06 Owner: Salona Product Management Applicability: All customer-facing digital interfaces

01. Purpose and scope
This chapter establishes the universal standards governing how Salona responds to customer interactions, retrieves information, communicates system conditions, handles failures and presents verified outcomes.
The objective is to create an application that feels responsive, stable, natural and reliable throughout every customer journey.
Salona must communicate what is happening without unnecessary animation, visual complexity, interruptions or misleading system messages.
This chapter governs:
* Micro-interactions and interface feedback.
* Animation, motion and transitions.
* Loading and skeleton states.
* Empty and unavailable-content states.
* Error prevention and recovery.
* Success and transactional outcomes.
* Accessibility across system states.
* Shared interaction and state components.
* Technical implementation standards.
* Quality assurance and scenario testing.
The approved functional product modules remain authoritative for booking logic, pricing, availability, authentication, payment arrangements and transactional lifecycle requirements.

02. Governing interaction principles
2.1 Approved interaction systems
Reference	System	Governing principle
IS-01	Quiet Responsiveness System	Every meaningful action deserves appropriate feedback.
IS-02	Functional Motion System	Motion must explain changes rather than attract attention.
IS-03	Progressive Content Loading System	Display available information without unnecessary blocking.
IS-04	Contextual Empty State System	Explain the absence of information and provide relevant direction.
IS-05	Recovery-First Error System	Restrict interruption to the affected operation and preserve valid progress.
IS-06	Verified Outcome System	Every transactional confirmation must reflect an authoritative result.
2.2 Interaction personality
Salona's interaction experience must be:
Attribute	Required behaviour
Responsive	Acknowledge meaningful customer actions promptly.
Restrained	Use the smallest sufficient visual response.
Predictable	Equivalent actions produce equivalent feedback.
Stable	Avoid unnecessary changes to component geometry.
Transparent	Communicate actual system conditions.
Recoverable	Provide appropriate correction and recovery paths.
Continuous	Preserve valid customer effort.
Accessible	Support different abilities and interaction preferences.
Trustworthy	Never misrepresent transactional or financial outcomes.
2.3 Interaction priority hierarchy
When interaction requirements conflict, the following priority applies.
Priority	Requirement
1	Security, privacy and applicable legal requirements
2	Transactional and financial correctness
3	Informed customer authorization
4	Accessibility
5	Functional completion
6	Accurate system communication
7	Customer progress preservation
8	Interface responsiveness
9	Visual consistency
10	Decorative presentation
Animations, loading effects and success treatments must never compromise higher-priority requirements.

03. Universal system state architecture
3.1 Master state classification
Every data-dependent screen, section, component and operation must define its applicable states.
ID	State	Meaning
ST-01	Initial	Component or destination has been initialized.
ST-02	Ready	Available for ordinary interaction.
ST-03	Focused	Receiving keyboard or assistive interaction focus.
ST-04	Pressed	Customer interaction is being acknowledged.
ST-05	Selected	Customer has made a local selection.
ST-06	Disabled	Interaction is temporarily or functionally restricted.
ST-07	Loading	Information is actively being retrieved.
ST-08	Partial	Some independent content has become available.
ST-09	Refreshing	Previously retrieved information is being updated.
ST-10	Populated	Relevant information is available.
ST-11	Empty	Retrieval established that no relevant information exists.
ST-12	Unavailable	A particular option or resource cannot currently be used.
ST-13	Validation error	Customer input requires correction.
ST-14	Operation error	An operation could not be completed.
ST-15	Offline	Connectivity is unavailable where established.
ST-16	Processing	A submitted operation is being processed.
ST-17	Pending	An authoritative request awaits further processing or approval.
ST-18	Verified success	The intended operation has been verified as successful.
ST-19	Verified failure	The operation has been verified as unsuccessful.
ST-20	Unknown outcome	The operation's result cannot yet be established.
ST-21	Authorization required	Access requires appropriate authentication or permission.
ST-22	Expired	Previously valid information or authorization has expired.
Not every component requires all 22 states.
Applicable states must be explicitly identified during screen and component specification.
3.2 State separation
Salona must maintain a clear distinction between:
State domain	Responsibility
Interface state	Focus, selection, expansion and presentation
Data retrieval state	Loading, refreshing, populated, empty or failed retrieval
Draft state	Uncommitted customer selections
Operation state	Submission, processing, verified result or uncertainty
Booking lifecycle	Authoritative appointment and request status
Financial state	Applicable pricing, charges, payment or refund information
Authorization state	Customer identity and access permissions
These domains must not be collapsed into a single generic success or failure state.
For example:
* Selecting an appointment does not confirm a booking.
* Submitting a booking request does not establish salon acceptance.
* Confirming an appointment does not establish payment completion.
* Completing an upload does not establish successful server processing.
* Losing a connection does not establish transaction failure.
3.3 System state presentation matrix
State	Default presentation	Customer interaction
Ready	Normal component	Enabled
Selected	Functional selected treatment	Appropriate editing
Loading	Skeleton or contextual indicator	Available unaffected controls
Refreshing	Existing content with relevant feedback	Context-dependent
Empty	Contextual empty state	Relevant alternatives
Unavailable	Neutral unavailable treatment	Restricted affected option
Validation error	Field-level message	Correction
Operation error	Contextual error	Safe retry or recovery
Processing	Inline processing indicator	Prevent duplicate submission
Pending	Neutral status indicator	View actual request
Verified success	Appropriate confirmation	Continue or view outcome
Verified failure	Error feedback	Safe correction or retry
Unknown outcome	Neutral verification state	Reconcile existing operation
Unauthorized	Appropriate access treatment	Authenticate or recover
A missing frontend value must not automatically be interpreted as an empty, failed or unavailable state.

04. Micro-interactions and feedback
4.1 Quiet Responsiveness System
Every meaningful customer action must receive appropriate acknowledgement.
Ordinary interactions should communicate their outcome directly through the affected component.
The interface should remain responsive without continuously producing notifications, animations or interruptions.
4.2 Unified feedback hierarchy
Level	Presentation	Application
FB-01	Component feedback	Selections, toggles and ordinary state changes
FB-02	Inline feedback	Small contextual messages
FB-03	Temporary feedback	Noncritical confirmations and reversible actions
FB-04	Persistent contextual feedback	Important status, errors and conditions
FB-05	Dedicated outcome	Meaningful verified transactional results
The lowest sufficient feedback level must always be selected.
A higher presentation level requires a functional justification.
4.3 Master interaction feedback register
Customer action	Preferred response
Select navigation tab	Active destination changes
Open child screen	Appropriate navigation transition
Add favourite	Heart becomes selected
Remove favourite	Heart becomes unselected
Add service	Plus changes to check
Remove service	Check changes to plus
Select filter	Filter chip changes state
Apply filters	Relevant results update
Select specialist	Selection indicator changes
Select date	Date tile changes state
Select time	Time slot changes state
Expand information	Content expands
Change preference	Control reflects applicable state
Change language	Interface updates
Copy link	Brief temporary confirmation
Save profile	Verified inline confirmation or toast
Create account	Continue intended journey
Verify mobile number	Continue intended journey
Submit review	Compact verified confirmation
Submit booking	Processing followed by verified outcome
Submit booking request	Request-submitted confirmation
Cancel booking	Verified cancellation outcome
Reschedule booking	Verified updated appointment
Ordinary selections must not trigger full-screen confirmation messages.
4.4 Button press behaviour
Property	Standard
Press acknowledgement	Immediate
Primary default background	#171717
Primary pressed background	#404040
Decorative scaling	None
Rotation	None
Bounce	None
Loading	Preserve button geometry
Duplicate activation	Prevent where necessary
Focus indication	Follow Chapter 05
Button activation must not cause noticeable layout movement.
A button must acknowledge the action even when the underlying operation requires additional processing time.
4.5 Selection behaviour
Selection feedback must preserve component dimensions wherever practical.
Component	Selected response
Favourite	Selected heart
Service control	Check indicator
Checkbox	Visible checkmark
Radio button	Selected inner indicator
Filter chip	Approved selected background and indicator
Date tile	Selected appearance
Time slot	Selected appearance
Specialist row	Selection control changes
Toggle	Thumb and state change
Segmented control	Selected segment changes
Selection must remain distinguishable through more than colour alone.
Legitimate content expansion is permitted when additional information becomes necessary.
4.6 Immediate versus authoritative feedback
Operation	Immediate local feedback	Authoritative confirmation
Expand description	Yes	Not required
Select filter	Yes	Results require retrieval
Select service	Yes	Eligibility and pricing as applicable
Select appointment	Yes	Availability must be verified
Save favourite	Permitted optimistic update	Required for persistence
Change preference	Permitted optimistic update	Required for persistence
Save profile	Processing acknowledgement	Required
Submit booking	Processing acknowledgement	Required
Cancel booking	Processing acknowledgement	Required
Reschedule booking	Processing acknowledgement	Required
Authorize additional charges	Processing acknowledgement	Required
Immediate acknowledgement must not be presented as completed backend processing.
4.7 Optimistic update policy
Optimistic interface updates are permitted only for appropriate low-risk, reversible operations.
Examples may include favourites and ordinary preferences.
The required behaviour is:
1. Acknowledge the customer's interaction immediately.
2. Apply the eligible temporary local state.
3. Submit the corresponding operation.
4. Reconcile with the authoritative response.
5. Retain the state when persistence succeeds.
6. Restore or reconcile the actual state when persistence fails.
7. Communicate relevant failure and recovery information.
Optimistic updates must account for repeated customer interactions and out-of-order responses.
They must never independently communicate completed bookings, successful payments, confirmed cancellations or verified additional-charge authorization.
4.8 Haptic feedback
Interaction	Treatment
Ordinary navigation	None by default
Typing	Follow device settings
Filter selection	None by default
Service selection	None by default
Date selection	Optional subtle native feedback
Time selection	Optional subtle native feedback
Toggle	Optional native feedback
Verified booking confirmation	Optional subtle success feedback
Ordinary validation error	None by default
Critical error	Only when functionally justified
Scrolling	None
Haptic feedback must respect device capabilities and customer preferences.
It must never be the sole indication of an interaction or outcome.
4.9 Sound feedback
Salona remains silent by default.
Custom sounds are not part of ordinary navigation, service selection, booking confirmation, validation, loading or error feedback.
System notifications follow applicable device settings, permissions and approved notification policies.

05. Functional motion system
5.1 Motion principles
Animation must serve a meaningful interface purpose.
Permitted purposes include:
* Communicating navigation hierarchy.
* Explaining component state changes.
* Presenting temporary interfaces.
* Revealing or collapsing related content.
* Communicating active processing.
* Supporting natural gesture-driven interaction.
Decorative motion is not an independent requirement.
5.2 Motion classification
ID	Category	Application
MO-01	State transition	Buttons, selections, toggles
MO-02	Spatial transition	Navigation between screens
MO-03	Overlay transition	Sheets, dialogs and menus
MO-04	Content transition	Expanding and collapsing information
MO-05	System feedback	Loading and verified outcomes
MO-06	Gesture-driven motion	Scrolling, swiping and dragging
5.3 Master duration scale
Token	Duration	Application
motion.instant	0 ms	Immediate state changes
motion.micro	100 ms	Press and selection feedback
motion.fast	150 ms	Icons, menus and toasts
motion.standard	200 ms	Dialogs and content transitions
motion.medium	260 ms	Bottom sheets and navigation
motion.extended	320 ms	Exceptional larger spatial transitions
Ordinary interface transitions should generally remain within 320 milliseconds.
This limit does not apply to continuous progress indicators, gesture duration or backend operations.
5.4 Easing system
Token	CSS reference	Purpose
Linear	linear	Continuous progress
Enter	cubic-bezier(0, 0, 0.2, 1)	Entering interface elements
Exit	cubic-bezier(0.4, 0, 1, 1)	Dismissal
Standard	cubic-bezier(0.4, 0, 0.2, 1)	General transitions
Natural native gesture physics may be used where appropriate.
Exaggerated bouncing, decorative overshoot and artificial spring effects are not permitted by default.
5.5 Master motion register
Interaction	Motion	Duration
Button press	Background change	0–100 ms
Input focus	Border or focus treatment	0–100 ms
Checkbox	Check appearance	100 ms
Radio selection	Indicator appearance	100 ms
Filter selection	State transition	100–120 ms
Date selection	State transition	100–120 ms
Time selection	State transition	100–120 ms
Favourite	Outline-to-filled transition	100–150 ms
Service selection	Plus-to-check transition	100–150 ms
Toggle	Thumb movement	150–200 ms
Inline feedback	Subtle appearance	150 ms
Popover entrance	Fade	150 ms
Popover exit	Fade	100 ms
Toast entrance	Fade or short translation	150 ms
Dialog entrance	Fade or subtle scale	200 ms
Dialog exit	Fade	150 ms
Bottom sheet entrance	Vertical transition	260 ms
Bottom sheet exit	Vertical transition	200 ms
Screen transition	Appropriate native direction	Approximately 260 ms
Expand content	Natural content expansion	150–220 ms
Collapse content	Natural content collapse	150–200 ms
Image appearance	Optional subtle fade	Up to 150 ms
Verified outcome	Static or subtle appearance	0–150 ms
These are Salona-specific design baselines and remain subject to implementation testing.
5.6 Navigation motion
Navigation action	Required treatment
Switch primary tab	Immediate replacement or subtle fade
Open child screen	Appropriate forward transition
Return to previous screen	Reverse transition
Continue booking	Standard forward transition
Return to earlier booking step	Reverse transition
Open direct link	Appropriate destination presentation
Replace invalid route	Direct replacement
Display booking outcome	Restrained transition
Directional navigation must follow platform conventions for Arabic RTL and English LTR interfaces.
Forward and backward transitions must preserve their logical relationship.
5.7 Bottom sheet motion
Property	Standard
Entrance	From bottom
Entrance duration	260 ms
Exit	Toward bottom
Exit duration	200 ms
Scrim	Transition to or from 40% black opacity
Easing	Approved enter and exit curves
Overshoot	None by default
Bounce	None by default
Gesture response	Follow supported customer-controlled dragging
The scrim and sheet must transition consistently.
Dismissal behaviour remains governed by Chapter 05.
5.8 Dialog and popover motion
Property	Dialog	Popover
Entrance	Fade with optional subtle scale	Fade
Entrance duration	200 ms	150 ms
Exit duration	150 ms	100 ms
Optional scale	98% to 100%	None by default
Rotation	None	None
Position	Stable centered layout	Anchored to trigger
Temporary interfaces must not rotate, fly across the viewport or dramatically expand.
5.9 Content and gesture behaviour
Interaction	Standard
Vertical scrolling	Native or equivalent natural behaviour
Horizontal collections	Customer-controlled scrolling
Image gallery	Natural swipe interaction
Content expansion	Preserve surrounding context
Pull to refresh	Where functionally appropriate
Swipe to dismiss	Where safe
Bottom sheet dragging	Follow customer movement
Automatic carousel movement	Disabled by default
Scroll-triggered decoration	Prohibited by default
Parallax	Prohibited by default
Forced scroll snapping	Only when justified
Customers must remain in control of content movement.
5.10 Reduced-motion treatment
Standard treatment	Reduced-motion alternative
Directional navigation	Immediate replacement or restrained fade
Sliding sheet	Immediate or reduced movement
Scaling dialog	Fade or immediate presentation
Animated selection	Immediate state change
Animated skeleton	Static skeleton
Decorative movement	Remove
Animated success icon	Static icon
Continuous spinner	Appropriate nonmoving or reduced-motion processing indication
Reduced motion must preserve functional feedback and access to information.
5.11 Motion performance
Animations must:
* Avoid blocking ordinary customer interactions.
* Avoid unnecessary layout reflow.
* Stop when the affected component is removed.
* Avoid unnecessary offscreen processing.
* Remain responsive on supported devices.
* Support interruption where appropriate.
* Respect accessibility preferences.
Web implementations should generally prefer opacity and transform transitions when they achieve the required result.
Backend processing must not depend on completion of unrelated decorative animation.

06. Loading and skeleton states
6.1 Progressive Content Loading System
Salona must display available information without unnecessarily waiting for all independent content to become available.
Loading behaviour must preserve the expected screen structure and communicate actual retrieval or processing.
6.2 Loading component register
ID	Component	Purpose
LD-01	Inline loading indicator	Contextual retrieval
LD-02	Button loading indicator	Submitted operation
LD-03	Text skeleton	Incoming text content
LD-04	Image skeleton	Incoming visual content
LD-05	List skeleton	Incoming repeated entities
LD-06	Determinate progress indicator	Measurable transfer or processing progress
Composite screen skeletons must reuse these shared primitives.
6.3 Loading pattern selection
Context	Preferred loading treatment
Initial homepage	Structured content skeletons
Initial search	Relevant list skeletons
Updating filters	Existing content and contextual feedback
Salon profile	Structured profile skeleton
Service list	Service row skeleton
Specialist list	Specialist row skeleton
Appointment retrieval	Contextual indicator and slot skeletons
Photograph retrieval	Neutral reserved image area
Profile saving	Button loading
Booking submission	Transactional processing state
Additional search results	Contextual pagination indicator
Image upload	Determinate progress when measurable
Background refresh	Minimal or invisible treatment
Application initialization	Launch treatment where necessary
Full-screen loading must not be the default for ordinary retrieval.
6.4 Skeleton visual specifications
Property	Standard
Background	#FFFFFF
Primary skeleton	#E5E5E5
Secondary skeleton	#EEEEEE
Image skeleton	#F5F5F5
Text radius	3–4
Image radius	Match final component
Container geometry	Match final layout
Border	None by default
Shadow	None
Animation	Static by default
Interaction	Noninteractive
Skeletons must approximate the geometry of incoming content.
They must not create artificial card containers or independently introduce decorative styling.
6.5 Progressive loading priorities
Priority	Content
1	Application structure and navigation
2	Current task controls
3	Essential entity information
4	Pricing and required service information
5	Relevant appointment availability
6	Primary visible photographs
7	Supporting descriptions
8	Secondary photographs and reviews
9	Offscreen supporting content
Actual loading order must adapt to data dependencies and the immediate customer task.
Appointment availability becomes a primary priority during appointment selection.
6.6 Homepage loading
The homepage must preserve its expected structure while independent sections load.
Available navigation, search and location controls should remain usable where appropriate.
Independent sections may display different loading states simultaneously without blocking the entire destination.
Personalized content must not be represented as available before the relevant information has been established.
6.7 Search loading and refresh
Condition	Required behaviour
First search	Display relevant skeletons
New query	Retrieve matching results
Filter modification	Preserve existing context where useful
Sorting modification	Avoid resetting the entire screen
Rapid query changes	Cancel or disregard obsolete requests
New response	Validate against the current query
Retrieval failure	Provide contextual recovery
Confirmed no results	Display appropriate empty state
Previous results must not be misrepresented as matching newly selected criteria.
Obsolete asynchronous responses must not overwrite current results.
6.8 Salon and specialist loading
Essential salon identity and available service information should load independently from secondary content where supported.
Content	Preferred treatment
Cover photograph	Reserved image area
Salon name	Text skeleton until available
Location	Relevant text placeholder
Services	Structured service rows
Specialists	Structured specialist rows
Additional photographs	Independent loading
Reviews	Independent section loading
Customers must not interact with placeholder services or specialists.
6.9 Appointment availability loading
Appointment availability is time-sensitive.
Condition	Required behaviour
Date selected	Retrieve relevant availability
Branch modified	Revalidate affected appointment options
Specialist modified	Revalidate relevant availability
Services modified	Revalidate duration and availability
Availability loading	Prevent selection of unverified slots
Availability retrieved	Display verified available options
No available slots	Display confirmed empty state
Retrieval failed	Display recovery
Obsolete response	Disregard
Cached or fictional appointment times must never be presented as verified current availability.
Selecting a displayed time does not independently establish a reservation or confirmed appointment.
6.10 Button processing
Property	Standard
Button geometry	Preserve existing dimensions
Spinner size	16–20
Spinner colour	Match foreground
Spinner-to-label spacing	8
Label	Describe actual operation where useful
Duplicate submission	Prevent
Completion	Display verified result
Failure	Provide appropriate recovery
Important transactional operations require understandable processing feedback rather than an unexplained spinner.
6.11 Image loading
Property	Standard
Placeholder	#F5F5F5
Aspect ratio	Match final photograph
Radius	Match final component
Loading icon	None by default
Content shift	Avoid
Image entrance	Immediate or subtle fade
Offscreen images	Lazy load where appropriate
First visible images	Prioritize
Missing image	Approved neutral fallback
Failed photographs must not unnecessarily block access to other valid content.
Image loading and fallback behaviour must follow Chapter 02.
6.12 Background refresh
Existing information should remain visible during appropriate updates.
Operation	Presentation
Initial retrieval	Skeleton or contextual loading
Customer refresh	Visible refresh feedback
Background synchronization	Usually noninterruptive
Notification count refresh	Direct update
Search refresh	Preserve appropriate results
Profile refresh	Preserve valid existing information
Appointment verification	Contextual loading
Transaction verification	Explicit processing state
Stale information must be identified when its continued presentation could mislead customers.
6.13 Loading presentation timing
Elapsed time	Preferred response
0–150 ms	Immediate acknowledgement; avoid indicator flashing
150–300 ms	Introduce relevant loading feedback
300 ms–1 second	Display applicable skeleton or processing indicator
1–3 seconds	Maintain contextual loading communication
Beyond 3 seconds	Consider more descriptive processing information
Prolonged waiting	Appropriate recovery or safe exit
These are presentation targets, not request timeouts or operational commitments.
A transaction must not be classified as failed solely because a presentation threshold has elapsed.
6.14 Skeleton motion
Static skeletons are the default.
Subtle opacity movement may be introduced only when functionally justified and tested.
High-contrast shimmer, fast flashing and unnecessary offscreen animation are prohibited by default.
Loading animation must stop when retrieval completes, fails or becomes irrelevant.
6.15 Pagination
When additional collection content is retrieved:
* Preserve existing results.
* Preserve meaningful scroll position.
* Prevent duplicate items.
* Display contextual progress.
* Provide retry when additional retrieval fails.
* Stop when no further results are available.
Failure to load another page must not remove previously retrieved content.
6.16 Measurable progress
Determinate progress indicators may only display percentages derived from actual measurable progress.
The interface must distinguish between:
Condition	Meaning
Upload in progress	File transfer is active
Upload transfer complete	File bytes have been transferred
Processing in progress	Server processing remains active
Operation complete	Intended result has been verified
Artificial progress percentages and invented remaining-time estimates are prohibited.

07. Empty states
7.1 Contextual Empty State System
Empty states must explain the established absence of information and provide a meaningful next action where appropriate.
An empty state is not a system failure.
7.2 Empty state classification
ID	Classification	Example
ES-01	First-use empty	No favourites yet
ES-02	Collection empty	No upcoming bookings
ES-03	Search empty	No matching results
ES-04	Filter empty	No results match applied filters
ES-05	Availability empty	No appointment times
ES-06	Supporting content empty	No reviews
ES-07	Completed-state empty	No unread notifications
The system must not infer customer history or first-use status solely from an empty collection.
7.3 Empty state anatomy
Element	Requirement
Functional icon	Optional
Primary message	Mandatory
Supporting explanation	Only when useful
Recovery or next action	Only when meaningful
A supporting content section may require only a concise text message.
7.4 Presentation levels
Level	Presentation	Application
EP-01	Inline	Missing supporting information
EP-02	Section	Empty collection within active screen
EP-03	Screen	Primary destination has no content
Use the smallest sufficient presentation level.
7.5 Empty state visual specifications
Property	Standard
Background	#FFFFFF
Icon library	Lucide
Standard icon	32
Focused icon	Up to 48
Icon colour	#737373
Decorative icon container	None
Heading	18 / 26 / 600
Description	14 / 22 / 400
Description colour	#525252
Icon-to-heading spacing	12–16
Heading-to-description spacing	8
Description-to-action spacing	16–20
Action height	40–48
Action width	Content-driven by default
Radius	8
Shadow	None
Illustration	None by default
Animation	None by default
7.6 Empty state positioning
Context	Position
Supporting section	Logical start alignment
Search results	Within results area
Appointment availability	Within appointment section
Primary empty destination	Centered in available content area
Long page	Inline without unnecessary vertical space
Existing headers, navigation and relevant customer controls must remain accessible.
7.7 Search and filter recovery
Search empty states must preserve:
* Search query.
* Selected location.
* Applicable filters.
* Sorting preferences where relevant.
* Existing discovery context.
Customers must be able to modify or remove filters directly.
Salona must not silently expand the search region or remove selected filters to produce results.
Alternative results must be distinguished from exact matches.
7.8 Appointment empty states
Condition	Required recovery
No times on selected date	Select another date
No availability with selected specialist	Offer eligible alternatives where permitted
No availability at selected branch	Offer eligible branch alternatives where permitted
No availability for selected service combination	Review affected service dependencies
No appointments within booking window	Explain current unavailability
Retrieval failure	Use error state, not empty state
Existing valid booking selections must be preserved.
Next-available-date shortcuts may only appear when actual reliable availability has been established.
7.9 Empty homepage sections
Section	Treatment when empty
Upcoming appointment preview	Hide
Recently viewed salons	Hide
Rebooking shortcuts	Hide
Unfinished booking	Hide
Relevant offers	Hide
Personalized recommendations	Approved general discovery or omit
Nearby salons	Appropriate location recovery
Main discovery content	Meaningful contextual empty state
Optional sections must not repeatedly display empty cards or messages.
7.10 Empty salon profile sections
Section	Required treatment
Reviews	Concise empty message
Additional photographs	Omit unavailable gallery
Optional amenities	Omit
Offers	Omit if none exist
Specialist biography	Omit missing optional information
Services	Explain applicable booking unavailability
Specialists	Explain only when relevant
Working hours	Do not invent information
Appointment availability	Display actual applicable condition
Missing uploaded information must remain distinct from confirmed absence.
For example, no uploaded specialist profiles does not establish that the salon has no specialists.
7.11 Empty state Arabic register
Context	Heading	Supporting message	Action
Upcoming bookings	لا توجد حجوزات قادمة	تصفحي الصالونات واحجزي موعدك.	استكشاف الصالونات
Booking history	لا توجد حجوزات سابقة	ستظهر حجوزاتك السابقة هنا.	Optional
Favourites	لا توجد صالونات في المفضلة	احفظي الصالونات التي تعجبك للرجوع إليها.	استكشاف الصالونات
Search	لا توجد نتائج مطابقة	جرّبي البحث بكلمات أخرى أو تعديل الفلاتر.	تعديل البحث
Filters	لا توجد نتائج مطابقة للفلاتر	عدّلي الفلاتر لعرض المزيد من الخيارات.	مسح الفلاتر
Appointments	لا توجد مواعيد متاحة	اختاري تاريخًا آخر.	Relevant date control
Nearby discovery	لا توجد صالونات متاحة في المنطقة المحددة	جرّبي اختيار منطقة أخرى.	تغيير الموقع
Notifications	لا توجد إشعارات	Optional	None required
Unread notifications	لا توجد إشعارات غير مقروءة	None required	None required
Reviews	لا توجد تقييمات حتى الآن	None required	None required
Offers	لا توجد عروض متاحة حاليًا	None required	None required
Messages must remain consistent with the approved Chapter 03 terminology.

08. Error states and recovery
8.1 Recovery-First Error System
Errors must communicate the actual problem, protect customer progress and provide relevant recovery.
The affected task should be interrupted only to the extent necessary.
8.2 Error classification
ID	Category	Example
ER-01	Input validation	Incorrect mobile number
ER-02	Authentication	Expired verification code
ER-03	Connectivity	Established connection failure
ER-04	Data retrieval	Failed salon information request
ER-05	Availability	Selected appointment unavailable
ER-06	Eligibility	Incompatible service and specialist
ER-07	Commercial change	Updated price or expired offer
ER-08	Operation failure	Failed profile save
ER-09	Transaction uncertainty	Unknown booking submission result
ER-10	Authorization	Protected destination access
ER-11	Resource unavailable	Removed salon or service
ER-12	System interruption	Maintenance or required update
These categories form a presentation and recovery classification.
Commercial changes, authentication requirements and unavailable resources are not necessarily technical errors.
8.3 Error severity levels
Level	Presentation	Application
EL-01	Field error	Individual input requires correction
EL-02	Contextual error	Independent screen section affected
EL-03	Task-blocking error	Current operation requires correction
EL-04	Destination-blocking error	Intended destination cannot continue
Unknown transaction outcomes use their own neutral verification treatment.
8.4 Error visual specifications
Property	Standard
Background	#FFFFFF
Error indicator	#C53B3B
Warning indicator	#A66A16
Primary text	#171717
Supporting text	#525252
Inline icon	16–20
Focused icon	32
Screen icon	Up to 48
Inline message	14 / 400
Heading	18 / 600
Description	14–16 / 400
Input error border	1 unit, #C53B3B
Contextual surface	#F5F5F5 where necessary
Radius	8
Recovery action height	40–48
Animation	None by default
Shadow	None
Red is a functional error indicator, not a general background treatment.
Ordinary retry buttons must use the approved neutral button variants.
Destructive button styling remains reserved for consequential destructive actions.
8.5 Error message structure
Error communication follows the Problem + Recovery model.
Element	Requirement
Problem	Explain what could not be completed
Reason	Include when accurately established and useful
Consequence	Explain impact when necessary
Recovery	Provide a relevant next action
Preserved progress	Communicate only when actually retained
Generic messages are permitted only when a more specific condition cannot be established.
Raw technical error codes must not replace understandable customer communication.
8.6 Input validation
Condition	Required behaviour
Customer begins typing	Avoid premature errors
Required field omitted	Identify missing field
Invalid format	Explain expected format
Correction completed	Remove resolved error
Multiple invalid fields	Help locate relevant errors
Server rejection	Display appropriate verified explanation
Failed submission	Preserve valid information
Successfully corrected fields should return to their normal appearance.
Unnecessary green success borders are not required.
Input normalization, validation and verification rules remain governed by the approved form and authentication specifications.
8.7 Authentication recovery
Scenario	Required recovery
Incorrect verification code	Allow correction
Expired verification code	Request new code where permitted
Incorrect mobile number	Edit number
Verification service unavailable	Safe retry
Attempt limit reached	Follow security restrictions
Session expired	Reauthenticate and resume where permitted
Restricted account	Approved support or recovery procedure
Verification code length, expiration, resend intervals and attempt limits must follow the authentication specification.
Security restrictions must not be bypassed to reduce customer effort.
8.8 Network and retrieval failures
Situation	Required behaviour
Initial retrieval failed	Contextual recovery
Refresh failed	Preserve relevant previous information
Additional page failed	Preserve existing collection
Image failed	Approved fallback
Optional section failed	Recover independently
Connection restored	Resume appropriate retrieval
Obsolete request failed	Avoid irrelevant error interruption
Salona must not invent a connectivity explanation when only an unspecified request failure is established.
8.9 Partial failure handling
Failed content	Required response
Additional photographs	Image fallback
Reviews	Contextual retry
Optional biography	Preserve other information
Service information	Prevent invalid service selection
Pricing	Prevent commitment to unverified price
Appointment availability	Prevent unverified time selection
Booking status	Retrieve authoritative state
Optional content failure must not unnecessarily disable unrelated functionality.
8.10 Booking conflicts
When a selected appointment or service configuration becomes invalid:
1. Identify the affected selection.
2. Preserve unaffected valid information.
3. Explain the actual problem.
4. Retrieve current eligible alternatives.
5. Request the necessary replacement decision.
6. Revalidate affected dependencies.
7. Resume the appropriate booking stage.
Customers must not be forced to restart the entire booking because one time slot is no longer available.
8.11 Commercial changes
Scenario	Required treatment
Draft price increased	Present applicable updated price
Price decreased	Present accurate updated price
Estimated price changed	Preserve estimated-price terminology
Offer expired	Explain expiration and applicable current price
Additional charge proposed	Obtain explicit customer authorization
Confirmed price protected	Honour applicable booking commitment
Cancellation condition changed	Apply policy governing the transaction
Variant modified	Communicate resulting price and duration changes
Commercial changes should generally use neutral or warning treatment rather than technical error presentation.
Salona must not silently accept changed commercial commitments on behalf of customers.
8.12 Operation failures
Operation	Recovery
Save profile	Preserve valid changes and permit safe retry
Save favourite	Reconcile authoritative state
Save preference	Restore or reconcile actual setting
Upload image	Preserve relevant form context
Submit review	Preserve eligible draft
Submit booking	Establish failure or uncertainty
Cancel booking	Verify actual cancellation outcome
Reschedule booking	Verify the actual remaining appointment
An operation failure must not invalidate an unrelated existing transaction.
8.13 Unknown transaction recovery
A connection interruption after submission does not establish transaction failure.
The required recovery sequence is:
1. Retain the existing operation identity where available.
2. Prevent unintended duplicate submission.
3. Request authoritative reconciliation.
4. Retrieve the existing booking or request if created.
5. Maintain an unresolved state if the outcome remains unknown.
6. Permit retry only through a transaction-safe mechanism.
7. Display the verified result when established.
The application must not create a second independent booking solely because the first response was not received.
Backend idempotency or equivalent duplicate-operation protection is an implementation requirement.
8.14 Retry policy
Operation	Retry direction
Retrieve public content	Controlled automatic retry may be appropriate
Retrieve search results	Retry only current relevant request
Retrieve reviews	Contextual retry
Load photograph	Controlled retry
Retrieve availability	Refresh authoritative information
Send verification code	Follow security and resend limits
Save preference	Retry only when safe and consistent
Submit booking	Transaction-aware recovery only
Cancel booking	Reconcile existing operation first
Reschedule booking	Reconcile existing operation first
Automatic retries must stop when no longer relevant or when technical retry limits are reached.
The design constitution does not independently establish technical retry delays, maximum attempts or request timeouts.
8.15 Destination and authorization recovery
Condition	Required response
Removed public destination	Explain unavailability
Authentication required	Provide approved authentication route
Unauthorized private destination	Protect information
Expired direct link	Relevant recovery
Unavailable service	Explain and provide appropriate alternatives
Invalid destination	Meaningful fallback
Possession of a booking link must never establish authorization to access private booking information.
8.16 Maintenance and system updates
Situation	Presentation
One feature under maintenance	Contextual notice
Temporary service interruption	Relevant recovery treatment
Optional update	Nonblocking update option
Mandatory security or compatibility update	Dedicated screen where justified
Complete service outage	Dedicated unavailable state
Maintenance messages must not contain unsupported restoration times.
8.17 Error prevention
Potential failure	Prevention mechanism
Invalid input	Normalization and validation
Duplicate booking	Client protection and backend idempotency
Unavailable appointment	Availability-aware selection
Incompatible service combination	Dependency validation
Incorrect price	Authoritative pricing
Unauthorized optional charge	Explicit selection and approval
Accidental cancellation	Consequential confirmation
Expired offer	Validity verification
Lost form information	Eligible draft preservation
Obsolete search results	Request identity and response validation
Unauthorized destination	Authoritative access control
Error prevention must not introduce unnecessary interaction barriers.
8.18 Recovery priority
Priority	Required action
1	Identify actual system condition
2	Protect customer and transaction integrity
3	Preserve valid progress
4	Explain affected condition
5	Provide safe recovery
6	Resume nearest valid journey stage
Complete restart is exceptional.

09. Success and transactional outcomes
9.1 Verified Outcome System
Every success message must correspond to an actual completed local action or verified system outcome.
The visual prominence of success feedback must reflect its functional importance.
Ordinary interactions must not become celebratory interruptions.
9.2 Outcome classification
ID	Category	Example
OS-01	Local interaction	Service selected
OS-02	Verified account action	Profile saved
OS-03	Submitted request	Booking request sent
OS-04	Confirmed transaction	Appointment confirmed
OS-05	Modified transaction	Appointment rescheduled
OS-06	Cancelled transaction	Booking cancelled
OS-07	Completed lifecycle	Appointment completed
Unknown and failed outcomes are governed by Section 08.
Outcome presentation must reuse the unified feedback hierarchy in Section 04.
9.3 Booking state presentation
The booking presentation architecture distinguishes:
Stage	Meaning
Draft	Uncommitted customer selections
Submission	Customer explicitly requests operation
Processing	System validates and processes operation
Request submitted	Authoritative request exists
Pending	Request awaits applicable approval
Confirmed	Appointment has been verified
Verified failure	Operation has not succeeded
Unknown outcome	Result remains unresolved
This architecture does not replace the approved booking lifecycle state machine.
9.4 Master booking status register
State	Arabic label	Semantic treatment
Unfinished draft	حجز غير مكتمل	Neutral
Processing	جارٍ معالجة الطلب	Processing indicator
Request submitted	تم إرسال طلب الحجز	Neutral confirmation
Pending confirmation	بانتظار تأكيد الصالون	Neutral clock
Confirmed	مؤكد	Success indicator
Declined	لم يتم قبول طلب الحجز	Neutral or contextual error
Expired request	انتهت صلاحية طلب الحجز	Neutral
Completed	مكتمل	Neutral or restrained success
Cancelled	ملغي	Neutral
No-show	لم يتم الحضور	Neutral or contextual warning
Action required	يتطلب إجراءً	Warning
Verified failure	تعذر إكمال الحجز	Error
Unknown outcome	تعذر التحقق من حالة الحجز	Neutral verification
Expired requests, no-show and other lifecycle states must only be displayed when supported by the approved booking engine.
Rescheduling is an operation that modifies a booking. It does not automatically require a separate permanent lifecycle status.
9.5 Semantic status visual specifications
Property	Standard
Background	Transparent or white
Status text	#262626
Typography	14 / 400–500
Inline icon	16
Icon-to-label spacing	8
Success	#21835A
Neutral and pending	#737373
Warning	#A66A16
Error	#C53B3B
Decorative border	None
Animation	None by default
Routine pending status must remain neutral.
Pending must not be presented as an error or warning merely because a salon has not yet responded.
9.6 Confirmed booking outcome
A verified booking confirmation must communicate relevant appointment information.
Information	Requirement
Confirmation heading	تم تأكيد حجزك
Booking reference	Actual reference when assigned
Salon name	Mandatory
Branch and location	As applicable
Selected services	Mandatory
Appointment date	Mandatory
Appointment time	Mandatory
Specialist	Where assigned
Duration	Applicable verified duration
Price	Applicable amount and qualifier
Payment arrangement	Actual applicable arrangement
Cancellation conditions	Relevant information or direct access
Primary action	عرض الحجز
Secondary action	العودة للرئيسية or relevant continuation
Confirmed booking information must remain available through booking management after the initial confirmation screen is dismissed.
9.7 Booking request outcome
Information	Required presentation
Heading	تم إرسال طلب الحجز
Status	بانتظار تأكيد الصالون
Indicator	Neutral clock
Salon	Relevant salon identity
Services	Requested services
Date and time	Clearly identified as requested
Request reference	Actual reference where assigned
Primary action	عرض طلب الحجز
Response time	Only when reliably established
Request submission must never be presented as appointment confirmation.
Directions and calendar actions must not misrepresent requested appointments as confirmed appointments.
9.8 Confirmed booking versus pending request
Property	Confirmed booking	Pending request
Heading	تم تأكيد حجزك	تم إرسال طلب الحجز
Status	مؤكد	بانتظار تأكيد الصالون
Indicator	Green check	Neutral clock
Date and time	Confirmed appointment	Requested appointment
Primary action	عرض الحجز	عرض طلب الحجز
Calendar	Where supported	Must not imply confirmation
Financial status	Independently verified	Independently verified
9.9 Rescheduling outcome
Information	Requirement
Heading	تم تغيير موعدك
Previous appointment	Display when useful
New appointment	Clearly identify
Booking reference	Authoritative reference
Price change	Actual approved change
Specialist change	Communicate where applicable
Financial consequence	Display where applicable
Resulting status	Actual booking lifecycle state
Primary action	عرض الحجز
The previous appointment must not be presented as replaced until the operation's outcome has been verified.
9.10 Cancellation outcome
Cancellation is a completed operation rather than a celebratory event.
Information	Requirement
Heading	تم إلغاء الحجز
Indicator	Neutral confirmation
Booking reference	Authoritative reference
Cancelled appointment	Relevant previous details
Financial consequences	Actual applicable conditions
Status	ملغي
Primary action	عرض تفاصيل الحجز
Secondary action	Relevant discovery option
Financial consequences
Condition	Required treatment
No fee	Display only when verified and relevant
Fee applies	Display actual fee
Refund pending	Display actual pending status
Refund completed	Display only after verification
No payment collected	Do not introduce refund information
Financial result unknown	Appropriate verification
Payment, cancellation and refund capabilities remain governed by the functional modules.
9.11 Completed appointment
A completed appointment may provide relevant post-service actions.
Action	Eligibility requirement
Rebook	Service remains eligible
Submit review	Customer is eligible under review policy
Edit review	Supported by review policy
View booking details	Authorized access
Contact support	Relevant context
View receipt	Actual receipt exists
Appointment completion must follow the authoritative lifecycle rules.
Elapsed appointment time alone must not establish completion unless the approved functional specification explicitly defines that behaviour.
9.12 Nontransactional success
Operation	Preferred presentation
Favourite added	Selected component
Service selected	Selected control
Filter applied	Updated results
Preference saved	Updated control
Profile saved	Inline confirmation or toast
Link copied	Toast
Account created	Resume intended journey
Mobile verified	Resume intended journey
Review submitted	Compact verified confirmation
Dedicated success screens are unnecessary when the customer's next intended action is already clear.
9.13 Booking and financial state separation
Booking condition	Financial interpretation
Confirmed booking	Appointment confirmed, not necessarily paid
Request submitted	Request exists, not necessarily accepted or paid
Pay at salon	Payment arrangement, not payment confirmation
Estimated price	Expected amount, not necessarily final charge
Consultation-based price	Determined according to applicable policy
Completed appointment	Service lifecycle state, not proof of payment
Cancelled booking	Appointment cancelled, not proof of refund
Terms such as مدفوع and تم الدفع must only be used when payment completion has been established.
The approved pay-at-salon and hybrid pricing models must be preserved.
This chapter does not independently authorize in-app payments, deposits, refunds or financial services.
9.14 Price information after confirmation
Applicable price qualifiers must remain visible throughout the booking lifecycle.
Price type	Required presentation
Fixed	Actual fixed amount
Starting price	تبدأ من with applicable amount
Estimated range	Applicable range and estimation qualifier
Consultation-based	يُحدد السعر بعد الاستشارة where applicable
Additional charge	Explicitly authorized amount
Protected confirmed price	Applicable protected commitment
A confirmed appointment does not necessarily establish a final fixed price for estimated or consultation-based services.
9.15 Booking reference
Property	Standard
Label	رقم الحجز or رقم الطلب
Value	Actual authoritative reference
Typography	14–16 / 500
Direction	Preserve identifier direction
Copy	Compact accessible action where supported
Copy confirmation	Relevant reference-copy message
Truncation	Prohibited
Authorization	Mandatory for private context
References must remain readable and complete.
9.16 Dedicated outcome visual specifications
Property	Standard
Background	#FFFFFF
Success icon	Approved outline icon
Focused icon	32
Dedicated outcome icon	Up to 48
Success colour	#21835A
Neutral outcome colour	#737373
Primary heading	24 / 600
Description	14–16 / 400
Heading colour	#171717
Supporting colour	#525252
Transaction details	Open structured layout
Separators	Subtle dividers
Primary action height	48
Secondary action height	40
Button radius	8
Horizontal margin	16
Shadow	None
Animation	Static or subtle functional appearance
Dedicated outcomes must prioritize relevant transaction information over decorative graphics.
9.17 Outcome action hierarchy
Outcome	Primary action	Secondary action
Booking confirmed	عرض الحجز	العودة للرئيسية
Request submitted	عرض طلب الحجز	العودة للرئيسية
Appointment rescheduled	عرض الحجز	Relevant continuation
Booking cancelled	عرض تفاصيل الحجز	استكشاف الصالونات
Appointment completed	الحجز مرة أخرى, where eligible	تقييم الخدمة
Account created	Resume intended journey	Context-dependent
Review submitted	Return to relevant destination	None required
Unknown booking result	عرض حجوزاتي	Relevant verification or support
Actions must follow actual eligibility and approved functionality.
9.18 Persistent outcome synchronization
Customer-facing destination	Requirement
Initial confirmation	Verified outcome
My bookings	Current authoritative state
Booking details	Current applicable information
Homepage preview	Relevant updated state
Push notification	Accurate event information
SMS	Approved transactional content
Email	Approved transactional content
Calendar	Appropriate confirmed appointment information
Customer support	Relevant authorized transaction reference
Historical notifications may contain earlier valid states.
Opening a notification must retrieve current authoritative information rather than assume the previous state remains unchanged.
9.19 Post-transaction navigation
After an authoritative result:
* Update affected booking information.
* Resolve the associated draft safely.
* Preserve access to transaction details.
* Synchronize relevant application context.
* Prevent back navigation from repeating submission.
* Preserve reconciliation context when the outcome remains uncertain.
A dismissed confirmation screen must not remove the customer's ability to access an important booking result.

10. Master Arabic system communication register
10.1 Loading terminology
ID	Condition	Arabic message
TX-L01	Searching	جارٍ البحث
TX-L02	Updating results	جارٍ تحديث النتائج
TX-L03	Loading appointments	جارٍ تحميل المواعيد
TX-L04	Loading additional content	جارٍ تحميل المزيد
TX-L05	Saving changes	جارٍ حفظ التغييرات
TX-L06	Verifying mobile	جارٍ التحقق من رقم الجوال
TX-L07	Uploading image	جارٍ رفع الصورة
TX-L08	Confirming booking	جارٍ تأكيد الحجز
TX-L09	Submitting booking request	جارٍ إرسال طلب الحجز
TX-L10	Verifying booking result	جارٍ التحقق من حالة الحجز
TX-L11	General retrieval	جارٍ التحميل
Processing messages may only appear when the corresponding operation is active.
10.2 Error terminology
ID	Condition	Arabic message
TX-E01	Required field	هذا الحقل مطلوب
TX-E02	Invalid mobile	أدخلي رقم جوال صحيحًا
TX-E03	Invalid email	أدخلي بريدًا إلكترونيًا صحيحًا
TX-E04	Incorrect verification code	رمز التحقق غير صحيح
TX-E05	Expired verification code	انتهت صلاحية رمز التحقق. اطلبي رمزًا جديدًا.
TX-E06	Connection failure	تعذر الاتصال
TX-E07	Search retrieval failed	تعذر تحميل نتائج البحث
TX-E08	Appointment retrieval failed	تعذر تحميل المواعيد
TX-E09	Slot conflict	الموعد لم يعد متاحًا. اختاري وقتًا آخر.
TX-E10	Service unavailable	هذه الخدمة غير متاحة حاليًا
TX-E11	Specialist unavailable	الأخصائية غير متاحة في الموعد المحدد
TX-E12	Price updated	تم تحديث السعر
TX-E13	Offer expired	انتهت صلاحية العرض
TX-E14	Save failed	تعذر حفظ التغييرات. حاولي مرة أخرى.
TX-E15	Upload failed	تعذر رفع الصورة. حاولي مرة أخرى.
TX-E16	Verified booking failure	تعذر إكمال الحجز
TX-E17	Unknown booking result	لم نتمكن من التحقق من حالة الحجز. راجعي حجوزاتي قبل إعادة المحاولة.
TX-E18	Location retrieval failed	تعذر تحديد موقعك. يمكنك اختيار الحي يدويًا.
TX-E19	Salon unavailable	الصالون غير متاح حاليًا
TX-E20	General failure	تعذر إكمال العملية. حاولي مرة أخرى.
TX-E21	Authentication required	سجّلي الدخول للمتابعة
Retry messages must be selected only when retry is appropriate and safe.
10.3 Success terminology
ID	Condition	Arabic message
TX-S01	Account created	تم إنشاء حسابك
TX-S02	Mobile verified	تم التحقق من رقم الجوال
TX-S03	Profile saved	تم حفظ التغييرات
TX-S04	Favourite added	تمت الإضافة إلى المفضلة
TX-S05	Favourite removed	تمت الإزالة من المفضلة
TX-S06	Link copied	تم نسخ الرابط
TX-S07	Review submitted	تم إرسال تقييمك
TX-S08	Booking confirmed	تم تأكيد حجزك
TX-S09	Booking request submitted	تم إرسال طلب الحجز
TX-S10	Awaiting confirmation	بانتظار تأكيد الصالون
TX-S11	Appointment rescheduled	تم تغيير موعدك
TX-S12	Booking cancelled	تم إلغاء الحجز
TX-S13	Appointment completed	تم إكمال الموعد
TX-S14	Request declined	لم يتم قبول طلب الحجز
TX-S15	Booking reference copied	تم نسخ رقم الحجز
10.4 Recovery action terminology
Action	Arabic
Retry	إعادة المحاولة
Edit search	تعديل البحث
Clear filters	مسح الفلاتر
Change location	تغيير الموقع
Select another appointment	اختيار موعد آخر
Modify services	تعديل الخدمات
Review booking	مراجعة الحجز
Review price	مراجعة السعر
Continue booking	متابعة الحجز
View booking	عرض الحجز
View request	عرض طلب الحجز
View booking details	عرض تفاصيل الحجز
View bookings	عرض حجوزاتي
Rebook	الحجز مرة أخرى
Sign in	تسجيل الدخول
Return home	العودة للرئيسية
Explore salons	استكشاف الصالونات
Contact support	التواصل مع الدعم
10.5 Communication restrictions
System messages must not:
* Use generic marketing language instead of functional information.
* Congratulate customers unnecessarily.
* Invent error causes.
* Invent remaining processing times.
* Invent availability.
* Claim that information has been preserved when it has not.
* Claim verified success before verification.
* Misrepresent financial status.
* Expose technical implementation details unnecessarily.
* Blame customers for technical failures.
All system messages must use centralized localization resources and approved semantic message keys.

11. Universal system-state visual standards
11.1 Semantic colour application
Role	Colour	Application
Canvas	#FFFFFF	Ordinary screens
Functional surface	#F5F5F5	Contextual presentation
Primary text	#171717	Main information
Status text	#262626	Status communication
Supporting text	#525252	Supporting information
Neutral indicator	#737373	Pending and neutral states
Success indicator	#21835A	Verified positive outcomes
Warning indicator	#A66A16	Actual condition requiring attention
Error indicator	#C53B3B	Actual error
Skeleton primary	#E5E5E5	Placeholder structure
Skeleton secondary	#EEEEEE	Secondary placeholder
Toast background	#262626	Temporary noncritical feedback
These values inherit the approved Chapter 02 palette.
Their actual contrast must be validated for the intended backgrounds and component sizes.
11.2 System-state typography
Text role	Size	Weight
Dedicated outcome title	24	600
Focused state heading	18	600
Contextual message heading	14–16	500–600
Standard status	14	400–500
Supporting description	14–16	400
Inline validation	14	400
Processing message	14–15	400–500
Temporary confirmation	14	400–500
Booking reference	14–16	500
Measurable progress value	12–14	500
Line heights, font families and accessibility scaling follow Chapter 03.
11.3 System-state icon scale
Size	Application
16	Inline feedback and statuses
20	Contextual errors and processing
24	Prominent contextual indicators
32	Focused empty, error or outcome states
48	Dedicated system-state presentation
Icons larger than 48 logical units require documented functional justification.
11.4 Component stability
System-state transitions must preserve appropriate:
* Component width.
* Component height.
* Surrounding spacing.
* Text readability.
* Focus position.
* Available navigation.
* Relevant customer context.
Changes required by actual content, text enlargement or accessibility remain permitted.

12. Accessibility and assistive interaction
12.1 General accessibility requirements
Requirement	Standard
Meaningful feedback	Accessible through text or programmatic state
Colour-only communication	Prohibited
Haptic-only communication	Prohibited
Sound-only communication	Prohibited
Icon-only system condition	Prohibited without accessible meaning
Focus visibility	Mandatory
Touch targets	Follow Chapter 05
Text enlargement	Supported
Responsive reflow	Supported
Reduced motion	Supported
Important information	Persistently accessible
12.2 Loading accessibility
Skeleton elements must not create unnecessary screen-reader announcements.
Meaningful loading conditions must be programmatically communicated.
Determinate progress must expose actual measurable values.
Placeholder components must not be presented as active customer controls.
12.3 Error accessibility
Errors must be associated with affected fields or relevant task contexts.
Customers must be able to locate and correct errors using supported assistive technologies.
Important errors must remain available until appropriately resolved.
Field shaking, flashing and colour-only validation are prohibited.
12.4 Outcome accessibility
Meaningful transactional outcomes must receive appropriate focus and announcement treatment.
Customers must be able to access:
* Actual booking status.
* Relevant transaction reference.
* Appointment information.
* Applicable pricing qualifiers.
* Available next actions.
A success icon must never be the only source of outcome information.
12.5 Announcement hierarchy
Event	Announcement direction
Ordinary selection	Expose control state
Repeated minor updates	Avoid redundant announcements
Loading	Communicate meaningful busy state
Search result changes	Appropriate result announcement
Validation error	Associate with affected input
Important error	Appropriate accessible announcement
Verified transaction	Announce actual outcome
Unknown transaction	Communicate uncertainty
Background refresh	Avoid unnecessary interruption
The final assistive technology implementation is governed by Chapter 08.

13. Technical component architecture
13.1 Shared component principle
System-state functionality must use reusable components connected to centralized design tokens and localization resources.
Individual screens must not independently recreate loading, error, empty or outcome patterns.
13.2 Proposed reusable component register
ID	Component	Responsibility
SC-01	SalonaLoadingIndicator	Contextual loading
SC-02	SalonaButtonLoading	Button processing treatment
SC-03	SalonaSkeleton	Shared placeholder primitive
SC-04	SalonaImageSkeleton	Image loading
SC-05	SalonaListSkeleton	Repeated content placeholders
SC-06	SalonaProgressIndicator	Measurable progress
SC-07	SalonaEmptyState	Inline, section and screen empty states
SC-08	SalonaFieldError	Field-level validation
SC-09	SalonaInlineError	Contextual error
SC-10	SalonaSectionError	Section-level failure
SC-11	SalonaScreenError	Destination-blocking failure
SC-12	SalonaRecoveryAction	Contextual recovery
SC-13	SalonaTransactionRecovery	Unknown transactional outcomes
SC-14	SalonaOutcomeState	Shared outcome structure
SC-15	SalonaBookingConfirmation	Verified confirmed booking
SC-16	SalonaRequestConfirmation	Verified submitted request
SC-17	SalonaBookingStatus	Persistent lifecycle status
SC-18	SalonaRescheduleOutcome	Verified appointment modification
SC-19	SalonaCancellationOutcome	Verified cancellation
SC-20	SalonaBookingReference	Reference display
SC-21	SalonaPriceSummary	Pricing and qualifiers
SC-22	SalonaToast	Temporary noncritical feedback
SC-23	SalonaSnackbar	Temporary feedback with relevant action
SC-24	SalonaStatusMessage	Shared inline semantic message
Existing Chapter 05 components must be reused or extended rather than duplicated.
The component names are architectural proposals requiring reconciliation with the actual codebase.
13.3 Proposed data retrieval model
type DataViewState<T> =
  | { status: "initial" }
  | { status: "loading" }
  | { status: "partial"; data: Partial<T> }
  | { status: "ready"; data: T }
  | { status: "refreshing"; data: T }
  | { status: "empty"; reason: string }
  | {
      status: "error";
      error: SystemError;
      previousData?: T;
    };
This is a logical presentation reference.
Actual data validation, caching and partial-content models must follow the production architecture.
13.4 Proposed transaction operation model
type TransactionOperationState =
  | { status: "idle" }
  | {
      status: "processing";
      operationId: string;
    }
  | {
      status: "verified-success";
      operationId: string;
      bookingId?: string;
    }
  | {
      status: "verified-failure";
      operationId: string;
      recoveryAllowed: boolean;
    }
  | {
      status: "unknown";
      operationId: string;
      reconciliationRequired: true;
    };
The operation result must remain distinct from the booking lifecycle.
Successful submission of a request may result in a pending booking state rather than a confirmed appointment.
13.5 Proposed empty state interface
type EmptyStateProps = {
  variant: "inline" | "section" | "screen";

  reason:
    | "first-use"
    | "collection-empty"
    | "no-results"
    | "filters-empty"
    | "unavailable"
    | "supporting-content-empty"
    | "completed";

  titleKey: string;
  descriptionKey?: string;
  icon?: IconName;

  action?: {
    labelKey: string;
    onPress: () => void;
  };
};
13.6 Proposed error presentation interface
type SystemError = {
  category:
    | "validation"
    | "authentication"
    | "connectivity"
    | "retrieval"
    | "availability"
    | "eligibility"
    | "commercial-change"
    | "operation-failure"
    | "transaction-unknown"
    | "authorization"
    | "resource-unavailable"
    | "system";

  messageKey: string;
  descriptionKey?: string;

  affectedFieldId?: string;
  affectedEntityId?: string;

  operationId?: string;

  recoverable: boolean;
  retryAllowed: boolean;
};
Retry authorization must derive from the relevant authoritative technical and functional requirements.
13.7 Proposed outcome presentation interface
type OutcomePresentation = {
  category:
    | "local-action"
    | "account-action"
    | "request-submitted"
    | "transaction-confirmed"
    | "transaction-modified"
    | "transaction-cancelled"
    | "lifecycle-completed";

  presentation:
    | "component"
    | "inline"
    | "toast"
    | "persistent-status"
    | "outcome-screen";

  titleKey: string;
  descriptionKey?: string;

  semanticRole:
    | "neutral"
    | "success"
    | "warning"
    | "error";

  bookingId?: string;
  transactionReference?: string;

  verificationStatus:
    | "local-only"
    | "verified";
};
This interface represents completed outcome presentation.
Processing and unknown operation states must use the appropriate operation and recovery models rather than be represented as success.

14. Consolidated technical token register
14.1 Motion and feedback
:root {
  --motion-instant: 0ms;
  --motion-micro: 100ms;
  --motion-fast: 150ms;
  --motion-standard: 200ms;
  --motion-medium: 260ms;
  --motion-extended: 320ms;

  --ease-linear: linear;
  --ease-enter: cubic-bezier(0, 0, 0.2, 1);
  --ease-exit: cubic-bezier(0.4, 0, 1, 1);
  --ease-standard: cubic-bezier(0.4, 0, 0.2, 1);

  --motion-selection: 120ms;
  --motion-toggle: var(--motion-fast);
  --motion-icon: var(--motion-fast);
  --motion-focus: var(--motion-micro);

  --motion-screen-enter: var(--motion-medium);
  --motion-screen-exit: var(--motion-medium);

  --motion-sheet-enter: var(--motion-medium);
  --motion-sheet-exit: var(--motion-standard);

  --motion-dialog-enter: var(--motion-standard);
  --motion-dialog-exit: var(--motion-fast);

  --motion-popover-enter: var(--motion-fast);
  --motion-popover-exit: var(--motion-micro);

  --motion-expand: var(--motion-standard);
  --motion-collapse: var(--motion-standard);

  --motion-toast-enter: var(--motion-fast);
  --motion-inline-feedback: var(--motion-fast);

  --feedback-button-scale: 1;
  --feedback-icon-scale: 1;
}
14.2 Loading tokens
:root {
  --skeleton-primary: #E5E5E5;
  --skeleton-secondary: #EEEEEE;
  --skeleton-image: var(--surface-functional);

  --skeleton-text-radius: 4px;
  --skeleton-text-height: 12px;
  --skeleton-heading-height: 20px;

  --loading-icon-sm: 16px;
  --loading-icon-md: 20px;
  --loading-icon-lg: 24px;

  --loading-indicator-delay: 150ms;
  --loading-spinner-cycle: 1000ms;

  --progress-height: 4px;
  --progress-track: var(--surface-inactive);
  --progress-fill: var(--text-primary);

  --loading-content-transition: var(--motion-fast);
}
The loading indicator delay does not delay meaningful action acknowledgement or backend processing.
14.3 Shared semantic state tokens
:root {
  --state-background: var(--surface-canvas);
  --state-context-background: var(--surface-functional);

  --state-text-primary: var(--text-primary);
  --state-text-secondary: var(--text-secondary);

  --state-neutral: var(--text-muted);
  --state-success: var(--semantic-success);
  --state-warning: var(--semantic-warning);
  --state-error: var(--semantic-error);

  --state-icon-inline: 16px;
  --state-icon-standard: 20px;
  --state-icon-focused: 32px;
  --state-icon-screen: 48px;

  --state-title-weight: 600;

  --state-context-radius: var(--radius-md);

  --state-icon-gap: var(--space-8);
  --state-text-gap: var(--space-8);
  --state-action-gap: var(--space-16);
  --state-section-gap: var(--space-24);

  --state-error-border-width: 1px;
}
14.4 Empty and outcome tokens
:root {
  --empty-icon-default: var(--state-icon-focused);
  --empty-icon-focused: var(--state-icon-screen);

  --empty-title-size:
    var(--font-size-content-heading);

  --empty-description-size:
    var(--font-size-secondary);

  --empty-section-padding:
    var(--space-24);

  --outcome-title-size:
    var(--font-size-page-title);

  --outcome-description-size:
    var(--font-size-secondary);

  --outcome-icon-gap:
    var(--space-16);

  --outcome-action-gap:
    var(--space-12);

  --outcome-enter-duration:
    var(--motion-fast);
}
14.5 Reduced-motion reference
@media (prefers-reduced-motion: reduce) {
  :root {
    --motion-micro: 0ms;
    --motion-fast: 0ms;
    --motion-standard: 0ms;
    --motion-medium: 0ms;
    --motion-extended: 0ms;
    --motion-selection: 0ms;
  }

  .salona-skeleton,
  .salona-decorative-motion {
    animation: none;
  }
}
Continuous processing indicators require an appropriate accessible reduced-motion alternative.
Native applications must implement equivalent behaviour through their platform-specific APIs.
14.6 Token governance
Chapter 07 defines interaction-specific aliases and behavioural tokens.
It must not establish an independent colour palette, typography system, radius system or spacing system.
Tokens must reference the approved global design system.
The specific CSS names and component APIs remain implementation proposals.

15. Consolidated governing rules
15.1 Feedback and interaction
ID	Mandatory rule
IS-R01	Every meaningful interaction must provide appropriate acknowledgement.
IS-R02	Use the lowest sufficient feedback presentation.
IS-R03	Equivalent interactions must produce consistent responses.
IS-R04	Ordinary selections should communicate through component state.
IS-R05	Avoid unnecessary dialogs and temporary notifications.
IS-R06	Preserve appropriate component geometry during state changes.
IS-R07	Distinguish immediate acknowledgement from authoritative completion.
IS-R08	Optimistic updates are limited to eligible reversible operations.
IS-R09	Failed optimistic updates require authoritative reconciliation.
IS-R10	Haptic feedback must remain restrained and optional.
IS-R11	Custom interaction sounds are disabled by default.
15.2 Motion
ID	Mandatory rule
IS-R12	Every animation must have a functional purpose.
IS-R13	Use centralized duration and easing tokens.
IS-R14	Use the smallest sufficient movement.
IS-R15	Motion must not block meaningful customer actions.
IS-R16	Directional motion must respect language and platform conventions.
IS-R17	Preserve natural customer-controlled scrolling and gestures.
IS-R18	Avoid automatic movement of ordinary content.
IS-R19	Respect reduced-motion preferences.
IS-R20	Functional feedback must remain available without animation.
IS-R21	New motion patterns require documented functional justification.
15.3 Loading
ID	Mandatory rule
IS-R22	Loading feedback must represent actual retrieval or processing.
IS-R23	Display available independent content progressively.
IS-R24	Skeletons must approximate final component geometry.
IS-R25	Placeholder components must remain noninteractive.
IS-R26	Preserve relevant existing information during refresh.
IS-R27	Obsolete responses must not overwrite current results.
IS-R28	Previous information must not be misrepresented as current.
IS-R29	Progress percentages must reflect measurable progress.
IS-R30	Static skeletons are the default.
IS-R31	Independent image failures must not unnecessarily block tasks.
IS-R32	Full-screen loading requires functional justification.
IS-R33	Loading presentation thresholds must not determine transactional failure.
15.4 Empty states
ID	Mandatory rule
IS-R34	Empty states must represent established absence.
IS-R35	Distinguish loading, empty, error and authorization conditions.
IS-R36	Use the smallest sufficient empty state presentation.
IS-R37	Use restrained neutral iconography where useful.
IS-R38	Provide meaningful next actions where available.
IS-R39	Omit unnecessary empty optional homepage sections.
IS-R40	Preserve search and relevant filter context.
IS-R41	Preserve valid booking selections during availability recovery.
IS-R42	Missing information must remain distinct from confirmed absence.
IS-R43	Alternative availability must never be invented.
15.5 Error and recovery
ID	Mandatory rule
IS-R44	Error messages must describe actual established conditions.
IS-R45	Error severity must match the affected task.
IS-R46	Provide relevant and safe recovery.
IS-R47	Preserve valid customer information.
IS-R48	Independent failures must not block unrelated functionality.
IS-R49	Revalidate affected booking dependencies.
IS-R50	Prevent commitments to unverified prices or availability.
IS-R51	Commercial changes must be transparently communicated.
IS-R52	Additional charges require explicit customer authorization.
IS-R53	Retry behaviour must reflect operation safety.
IS-R54	Unknown operations require transaction-aware reconciliation.
IS-R55	Prevent unintended duplicate submissions.
IS-R56	Protect private information during error recovery.
IS-R57	Critical errors must remain appropriately accessible.
15.6 Success and transactional outcomes
ID	Mandatory rule
IS-R58	Transactional success requires authoritative verification.
IS-R59	Submitted booking requests must remain distinct from confirmed appointments.
IS-R60	Routine pending states must remain neutral.
IS-R61	Booking and financial statuses must remain independent.
IS-R62	Applicable price qualifiers must remain visible after confirmation.
IS-R63	Booking references must remain complete and accurate.
IS-R64	Rescheduling must communicate the verified new appointment.
IS-R65	Cancellation must reflect actual applicable consequences.
IS-R66	Appointment completion must follow approved lifecycle logic.
IS-R67	Post-service actions must follow customer eligibility.
IS-R68	Important transaction outcomes must remain persistently accessible.
IS-R69	Back navigation must not recreate completed submissions.
IS-R70	Relevant booking states must synchronize across affected destinations.
IS-R71	Notifications must communicate accurate transactional information.
15.7 Accessibility and governance
ID	Mandatory rule
IS-R72	Feedback must not depend solely on colour, sound or vibration.
IS-R73	System states must support accessible focus and announcements.
IS-R74	Essential messages must remain readable at enlarged text sizes.
IS-R75	All system-state components must reuse shared design tokens.
IS-R76	System terminology must use centralized localization resources.
IS-R77	Implementation must comply with the approved functional blueprint.
IS-R78	Unverified technical capabilities must not be presented as implemented functionality.
IS-R79	Design timing targets require representative implementation testing.
IS-R80	Security, accessibility and transactional integrity take precedence over visual effects.
16. Prohibited interaction and system-state patterns
16.1 Decorative interaction patterns
Prohibited default	Reason
Confetti after ordinary or booking actions	Unnecessary decoration
Bouncing buttons	Visual instability
Exaggerated spring movement	Distracting
Rotating interface elements	No ordinary functional purpose
Animated gradients	Unnecessary movement
Decorative background particles	Unnecessary complexity
Pulsating action buttons	Artificial attention
Typewriter interface text	Delays access to information
Automatic moving banners	Reduces customer control
Staggered ordinary content entrance	Delays usability
Parallax	Unnecessary movement
Repeated vibration	Disruptive
Custom ordinary interaction sounds	Disruptive
16.2 Loading patterns
Prohibited pattern	Reason
Full-screen spinner for every request	Blocks useful functionality
Artificial loading delay	Increases customer effort
Artificial progress percentage	Misleading
Heavy shimmer	Unnecessary motion
Selectable skeletons	Invalid interaction
Unstable placeholder geometry	Layout movement
Clearing all content during refresh	Loss of context
Displaying no results before retrieval completes	Incorrect system communication
Endless loading without recovery	Removes customer control
16.3 Empty and error patterns
Prohibited pattern	Reason
Oversized cartoon illustrations	Decorative complexity
Large pastel status containers	Inconsistent visual identity
Generic emotional paragraphs	Obscures information
Repeated empty optional homepage sections	Wastes available space
Network failure represented as no results	Misleading
Large red ordinary error backgrounds	Disproportionate emphasis
Raw technical messages	Poor customer understanding
Shaking invalid fields	Distracting
Clearing all inputs after one error	Unnecessary rework
Inventing error causes	Misrepresentation
Restarting booking after a minor conflict	Loss of customer effort
Automatically removing customer filters	Removes customer control
Automatically dismissing critical unresolved errors	Loss of essential information
16.4 Transactional patterns
Prohibited pattern	Reason
Confirming booking before verification	False outcome
Green confirmed-appointment treatment for pending request	Misleading status
Claiming payment completion for pay-at-salon arrangement	Incorrect financial state
Claiming refund completion before verification	Incorrect financial state
Silently accepting changed commercial terms	Unauthorized commitment
Automatically resubmitting unknown booking	Duplicate risk
Accidental submission through back navigation	Duplicate risk
Hiding estimated-price qualifiers after confirmation	Misleading price
Inventing response or restoration times	Unsupported promise
Forced post-service review	Unnecessary friction
Automatic rebooking	Unauthorized commitment
Unsupported appointment completion assumptions	Incorrect lifecycle state
17. Consolidated quality assurance
Every new or modified screen must pass the applicable acceptance criteria before production release.
17.1 Feedback and motion
ID	Acceptance criterion
IS-QA01	Meaningful actions receive appropriate feedback.
IS-QA02	Ordinary selections use direct component feedback.
IS-QA03	Feedback prominence matches functional importance.
IS-QA04	Pressed states preserve appropriate layout geometry.
IS-QA05	Local acknowledgement remains distinct from completed operations.
IS-QA06	Optimistic updates reconcile with authoritative results.
IS-QA07	Motion uses approved duration and easing tokens.
IS-QA08	Directional transitions support RTL and LTR.
IS-QA09	Overlay entrance and exit behaviour is predictable.
IS-QA10	Scrolling remains customer-controlled.
IS-QA11	Unnecessary decorative motion is removed.
IS-QA12	Reduced-motion alternatives remain functional.
17.2 Loading
ID	Acceptance criterion
IS-QA13	Loading patterns reflect actual operations.
IS-QA14	Independent content appears progressively.
IS-QA15	Skeleton geometry matches final content.
IS-QA16	Placeholder elements are noninteractive.
IS-QA17	Refresh preserves relevant existing content.
IS-QA18	Obsolete responses are disregarded.
IS-QA19	Appointment availability is authoritatively retrieved.
IS-QA20	Processing controls prevent duplicate submission.
IS-QA21	Progress values represent measurable progress.
IS-QA22	Failed secondary retrieval preserves unrelated functionality.
IS-QA23	Loading failures provide appropriate recovery.
IS-QA24	Loading does not falsely imply operation success.
17.3 Empty states
ID	Acceptance criterion
IS-QA25	Empty states represent established absence.
IS-QA26	Loading, empty and failed retrieval remain distinct.
IS-QA27	Empty state presentation matches the affected context.
IS-QA28	Empty state copy is concise and specific.
IS-QA29	Relevant next actions remain available.
IS-QA30	Unnecessary empty optional sections are omitted.
IS-QA31	Search and filter context is preserved.
IS-QA32	Valid booking selections survive availability recovery.
IS-QA33	Alternative availability is not invented.
17.4 Errors and recovery
ID	Acceptance criterion
IS-QA34	Error severity matches the actual problem.
IS-QA35	Error messages identify established conditions.
IS-QA36	Field errors are appropriately associated.
IS-QA37	Valid customer information remains preserved.
IS-QA38	Partial failures do not block unrelated functionality.
IS-QA39	Booking conflicts invalidate only affected decisions.
IS-QA40	Changed prices receive appropriate review.
IS-QA41	Additional charges require explicit authorization.
IS-QA42	Retry behaviour is appropriate and safe.
IS-QA43	Unknown transactions receive reconciliation.
IS-QA44	Duplicate bookings are prevented.
IS-QA45	Authorization recovery protects private information.
17.5 Success and transaction integrity
ID	Acceptance criterion
IS-QA46	Successful outcomes reflect actual verification.
IS-QA47	Pending requests and confirmed appointments are distinguishable.
IS-QA48	Outcome screens contain relevant transaction details.
IS-QA49	Booking references remain accurate and complete.
IS-QA50	Price qualifiers remain visible.
IS-QA51	Booking and payment states remain independent.
IS-QA52	Rescheduling displays actual updated appointment.
IS-QA53	Cancellation displays applicable verified consequences.
IS-QA54	Completed appointments follow lifecycle requirements.
IS-QA55	Post-service actions respect eligibility.
IS-QA56	Important outcomes remain persistently accessible.
IS-QA57	Back navigation cannot duplicate completed submissions.
IS-QA58	Status information remains consistent across relevant destinations.
17.6 Accessibility and implementation
ID	Acceptance criterion
IS-QA59	State components use shared tokens.
IS-QA60	System messages use approved localization resources.
IS-QA61	Important feedback remains accessible without colour.
IS-QA62	Assistive technologies receive meaningful state information.
IS-QA63	Keyboard and interaction focus remain appropriate.
IS-QA64	Enlarged text remains readable and functional.
IS-QA65	Motion and loading are tested on representative devices.
IS-QA66	Functional product requirements are satisfied.
IS-QA67	Technical limitations and unsupported capabilities are documented.
IS-QA68	Transactional and accessibility requirements are verified before release.
Critical transactional failures, unauthorized financial commitments, misleading booking confirmations, private information exposure and inaccessible essential functionality must block release.

18. Master system-state testing matrix
ID	Test scenario	Expected result
SS-01	Tap ordinary button	Immediate restrained acknowledgement
SS-02	Select service	Stable selected state and relevant total update
SS-03	Remove service	Correct updated selection
SS-04	Save favourite	Eligible immediate feedback and persistence
SS-05	Favourite saving fails	Restore or reconcile actual state
SS-06	Change preference repeatedly	Latest valid state remains authoritative
SS-07	Open child screen in Arabic	Appropriate RTL transition
SS-08	Return to previous screen	Correct reverse transition
SS-09	Open bottom sheet	Approved vertical entrance
SS-10	Dismiss bottom sheet	Appropriate safe dismissal
SS-11	Expand service description	Stable content expansion
SS-12	Enable reduced motion	Functional reduced-motion treatment
SS-13	Initial homepage loading	Progressive skeleton structure
SS-14	One homepage section loads first	Available content becomes visible
SS-15	Search for service	Relevant loading and results
SS-16	Rapidly modify search query	Obsolete responses ignored
SS-17	Apply filter during retrieval	Current criteria determine final results
SS-18	Search refresh fails	Relevant existing information preserved
SS-19	Salon photograph fails	Neutral fallback
SS-20	Reviews fail independently	Other salon content remains usable
SS-21	Load service list	Noninteractive service skeletons
SS-22	Load appointment availability	No unverified time selection
SS-23	Switch date during retrieval	Obsolete availability response ignored
SS-24	Request returns no appointments	Appropriate availability empty state
SS-25	Appointment request fails	Error, not empty state
SS-26	Upload photograph	Actual progress where measurable
SS-27	Upload transfer completes	Do not imply unfinished server processing succeeded
SS-28	Additional search page fails	Preserve previously retrieved results
SS-29	New customer opens favourites	Appropriate empty state
SS-30	No upcoming bookings	Relevant discovery action
SS-31	No unread notifications	Neutral completed-state message
SS-32	No matching search results	Preserve query and offer recovery
SS-33	Filters exclude all results	Editable filters
SS-34	Empty optional homepage section	Omit section
SS-35	Invalid mobile number	Field-level correction
SS-36	Incorrect verification code	Appropriate authentication recovery
SS-37	Verification code expires	Approved resend process
SS-38	Session expires during booking	Authorized continuation
SS-39	Connection fails before booking	Preserve eligible valid draft
SS-40	Selected time becomes unavailable	Request affected replacement only
SS-41	Specialist becomes unavailable	Revalidate relevant choices
SS-42	Service price changes	Present current applicable price
SS-43	Offer expires	Explain actual commercial change
SS-44	Additional charge proposed	Obtain explicit authorization
SS-45	Profile save fails	Preserve valid entered information
SS-46	Review submission fails	Preserve eligible draft
SS-47	Customer submits booking twice	Prevent unintended duplicate operation
SS-48	Booking confirmed	Display verified confirmation
SS-49	Booking request submitted	Display neutral pending outcome
SS-50	Salon declines request	Display actual declined state
SS-51	Connection fails after submission	Reconcile original operation
SS-52	Booking result remains unknown	Maintain appropriate verification state
SS-53	Reconciliation finds confirmed booking	Display existing appointment
SS-54	Reconciliation finds submitted request	Display existing request
SS-55	Booking failure verified	Permit appropriate safe recovery
SS-56	Rescheduling succeeds	Display verified new appointment
SS-57	Rescheduling fails	Preserve actual existing appointment
SS-58	Cancellation succeeds	Display verified neutral cancellation
SS-59	Cancellation outcome unknown	Reconcile before retry
SS-60	Pay-at-salon booking confirmed	Do not display paid status
SS-61	Estimated-price booking confirmed	Preserve estimated-price qualifier
SS-62	Appointment completed	Display authoritative completed state
SS-63	Review eligibility unavailable	Do not present invalid review action
SS-64	Rebooking selected	Prepare eligible new draft without automatic submission
SS-65	Back after confirmation	Do not recreate submission
SS-66	Reopen application after booking	Retrieve actual persisted transaction
SS-67	Open historical notification	Retrieve current booking state
SS-68	Copy booking reference	Copy actual complete reference
SS-69	Unauthorized booking link	Protect private information
SS-70	Screen reader encounters error	Understandable error and recovery
SS-71	Screen reader receives success	Actual outcome communicated
SS-72	Enlarge Arabic text	Maintain essential content and actions
SS-73	Enable reduced motion during loading	Accessible processing treatment remains
SS-74	Feature under maintenance	Appropriate localized interruption
SS-75	Optional application update	Nonblocking treatment
SS-76	Mandatory application update	Dedicated treatment only when justified
19. AI, designer and developer implementation instructions
19.1 Mandatory screen-state design workflow
Step	Required activity
1	Identify approved functional module and screen objective.
2	Identify applicable system and interaction states.
3	Distinguish local, retrieval, draft and transaction states.
4	Define immediate feedback for meaningful interactions.
5	Select approved feedback presentation level.
6	Apply appropriate motion and reduced-motion treatment.
7	Define initial and progressive loading.
8	Define refresh and partial-content behaviour.
9	Define confirmed empty states.
10	Define applicable error categories.
11	Establish safe contextual recovery.
12	Preserve eligible customer context.
13	Define authoritative transactional outcomes.
14	Define processing and unknown-result handling.
15	Connect approved localization messages.
16	Reuse shared system-state components.
17	Apply accessibility and RTL requirements.
18	Test applicable interruption and recovery scenarios.
19	Complete acceptance audit.
20	Document unsupported capabilities and unresolved dependencies.
19.2 Screen-state specification template
Every data-dependent screen or operation must define:
Field	Required information
Screen ID	Approved stable identifier
Functional module	Governing source
Default state	Ordinary ready or populated presentation
Interaction feedback	Relevant component response
Loading state	Initial retrieval treatment
Partial state	Available independent content
Refresh state	Existing content and update treatment
Empty state	Actual conditions and message
Error categories	Applicable established failures
Error presentation	Field, contextual, task or destination level
Recovery actions	Permitted correction and retry
Disabled conditions	Actual functional restriction
Processing state	Submitted operation treatment
Pending state	Applicable authoritative request state
Success condition	Required verification
Verified failure	Authoritative unsuccessful result
Unknown outcome	Reconciliation requirement
Preserved context	Eligible retained information
Motion tokens	Approved transition values
Localization keys	Approved message resources
Accessibility	Focus, names, roles and announcements
Acceptance tests	Verifiable release conditions
19.3 AI implementation restrictions
AI systems must not independently:
* Introduce decorative motion patterns.
* Create new semantic colour systems.
* Invent loading percentages.
* Invent processing or response times.
* Display fictional production availability.
* Create generic success screens for every interaction.
* Interpret missing data as confirmed absence.
* Classify uncertain transactions as failed.
* Invent new booking lifecycle states.
* Automatically resubmit interrupted commercial transactions.
* Change approved payment arrangements.
* Establish unsupported refund functionality.
* Remove applicable price qualifiers.
* Bypass authentication or authorization requirements.
* Invent appointment eligibility.
* Claim accessibility compliance without appropriate verification.
* Claim implementation capabilities that have not been established.
Missing functional or technical information must be documented rather than silently replaced with permanent product decisions.

20. Decision register and implementation validation
20.1 Approved systems
Reference	System	Status
IS-01	Quiet Responsiveness System	Approved
IS-02	Functional Motion System	Approved
IS-03	Progressive Content Loading System	Approved
IS-04	Contextual Empty State System	Approved
IS-05	Recovery-First Error System	Approved
IS-06	Verified Outcome System	Approved
20.2 Consolidated design decisions
Subject	Approved direction
Interaction personality	Quiet and responsive
Feedback hierarchy	Five unified levels
Ordinary selection	Direct component state
Optimistic updates	Eligible reversible actions only
Haptic feedback	Selective and optional
Sound	Silent by default
Motion	Functional and restrained
Duration scale	0–320 ms for ordinary transitions
Scrolling	Natural and customer-controlled
Reduced motion	Mandatory support
Loading	Progressive
Skeletons	Neutral and static by default
Full-screen loading	Exceptional
Progress	Actual measurable values
Empty states	Contextual and minimal
Optional empty sections	Omit
Error philosophy	Recovery first
Error presentation	Neutral with restrained semantic indicators
Booking recovery	Preserve unaffected valid choices
Commercial changes	Transparent review
Unknown transaction	Authoritative reconciliation
Success presentation	Verified and proportionate
Pending booking request	Neutral
Financial states	Independent from booking status
Outcome information	Persistently accessible
System messages	Centralized Arabic-first terminology
Components	Shared reusable implementations
20.3 Outstanding implementation validation
Subject	Required validation
Motion durations	Test on supported mobile and web interfaces
Native navigation transitions	Verify RTL and LTR platform behaviour
Reduced motion	Test actual accessibility settings
Haptic feedback	Validate supported device behaviour
Optimistic updates	Confirm backend consistency and response ordering
Loading thresholds	Validate actual network and device performance
Skeleton layouts	Compare against final production screen geometry
Image loading	Verify caching, fallback and performance
Search requests	Implement cancellation or obsolete-response protection
Appointment availability	Verify authoritative retrieval
Loading accessibility	Test assistive technology communication
Empty state conditions	Connect to actual system responses
Authentication errors	Confirm approved security restrictions
Verification code	Confirm length, expiry and resend policy
Error mappings	Align with authoritative backend responses
Retry policy	Establish technical limits
Transaction reconciliation	Implement and verify authoritative recovery
Duplicate protection	Verify client and backend safeguards
Booking lifecycle statuses	Reconcile with approved booking modules
Commercial change handling	Verify approved pricing protection
Payment terminology	Confirm supported financial states
Refund functionality	Confirm whether applicable
Calendar integration	Confirm approved capability
Notifications	Confirm supported channels and policies
Component APIs	Reconcile with production codebase
Token names	Reconcile with global token system
Semantic contrast	Validate actual colour combinations
Accessibility	Complete representative implementation testing
Approval of this chapter establishes design and presentation direction.
It does not establish that every proposed component, backend capability or recovery mechanism has already been implemented.

21. Final governing statement
Salona must respond to customer interactions promptly, communicate actual system conditions and maintain a stable, understandable experience.
Motion must remain functional.
Loading must preserve structure and customer control.
Empty states must explain meaningful absence.
Errors must support appropriate recovery.
Success must represent verified outcomes.
Customers must never be misled about appointment availability, booking confirmation, service completion, pricing or payment status.
The application must remain restrained during ordinary interactions and sufficiently informative during important decisions.
Every state must have a purpose. Every interruption must have appropriate recovery. Every transactional confirmation must be grounded in authoritative information.
Quiet interactions. Functional motion. Reliable recovery. Verified outcomes.
End of Chapter 07: Interaction & System States.