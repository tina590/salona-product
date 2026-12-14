SALONA | PRODUCT DESIGN CONSTITUTION
Chapter 08: Arabic & Accessibility
Module: 00 — Product Design Constitution Version: 1.0 Status: Approved and consolidated Dependencies: Chapters 01–07 Owner: Salona Product Management Applicability: All customer-facing digital interfaces

01. Purpose and scope
This chapter establishes the universal standards governing Salona's Arabic-first experience, bilingual architecture, Saudi localization and accessibility.
Salona must be designed as a native Arabic product, with English supported through an equivalent experience and a shared design system.
Accessibility must be integrated into ordinary product functionality rather than introduced as a separate visual mode or a post-development enhancement.
This chapter governs:
* Arabic-first interface architecture.
* Bilingual component behaviour.
* RTL and bidirectional presentation.
* Saudi regional localization.
* Currency, numeral, date and time formatting.
* Visual accessibility.
* Interactive and assistive accessibility.
* Inclusive product design.
* Accessibility testing and release governance.
The approved functional modules remain authoritative for business logic, booking operations, pricing, authentication, financial arrangements and customer eligibility.

02. Governing design systems
2.1 Approved systems
Reference	System	Governing principle
AA-01	Native Arabic Experience System	Arabic is the original design experience.
AA-02	Direction-Aware Interface System	Mirror direction-dependent interfaces while preserving content meaning.
AA-03	Saudi-Native Localization System	Apply familiar and accurate Saudi conventions.
AA-04	Accessible Visual Minimalism System	Preserve visual simplicity without sacrificing readability.
AA-05	Accessible Interaction System	Essential functionality must support different interaction methods.
AA-06	Inclusive Design and Verification System	Accessibility must be evaluated and verified throughout development.
2.2 Governing priorities
Priority	Requirement
1	Security, privacy and applicable legal obligations
2	Transactional correctness and informed authorization
3	Accessibility
4	Accurate language and information
5	Functional equivalence
6	Natural Arabic experience
7	Interaction efficiency
8	Cultural familiarity
9	Visual consistency
10	Decorative presentation
Visual density, fixed dimensions and decorative preferences must not prevent essential accessibility or functionality.

03. Arabic-first experience architecture
3.1 Master language configuration
Property	Approved standard
Primary design language	Arabic
Secondary language	English
Arabic locale	ar-SA
English locale	en-SA
First-launch default	Arabic
Arabic direction	RTL
English direction	LTR
Arabic typeface	IBM Plex Sans Arabic
English typeface	IBM Plex Sans
Component architecture	Shared
Localization architecture	Centralized
Business functionality	Equivalent across languages
Arabic must be the starting point for interface design and evaluation.
English must provide the same approved functionality, customer rights and commercial information.
3.2 Arabic-first design workflow
Every new customer-facing screen must follow this sequence:
1. Identify the approved customer objective.
2. Establish the applicable functional requirements.
3. Write concise, natural Arabic content.
4. Design the Arabic information hierarchy.
5. Establish RTL layout and interaction behaviour.
6. Apply the approved typography and component system.
7. Adapt the shared components to English.
8. Validate equivalent functionality.
9. Test both languages independently.
10. Complete applicable accessibility verification.
Arabic must not be treated as translated text inserted into a permanently English-oriented layout.
3.3 Shared bilingual architecture
Shared properties	Language-dependent properties
Business logic	Interface content
Component identity	Reading direction
Colour tokens	Text alignment
Spacing tokens	Directional positioning
Component functionality	Directional navigation icons
Booking engine	Localized dates and numbers
Customer records	Linguistic formatting
Accessibility requirements	Typeface
System-state logic	Localized messages
Separate Arabic and English component implementations require documented technical or linguistic justification.
Separate business logic based solely on language is prohibited.
3.4 Typography integration
The typography system established in Chapter 03 remains authoritative.
Property	Standard
Arabic font	IBM Plex Sans Arabic
English font	IBM Plex Sans
Arabic fallback	Noto Sans Arabic, followed by appropriate sans-serif
English fallback	Appropriate system sans-serif
Body weight	400
Functional emphasis	500
Major hierarchy	600
Arabic character spacing	Natural font shaping
Artificial Arabic compression	Prohibited
Diacritic clipping	Prohibited
Synthetic font styling	Avoid
Arabic text must not be stretched, compressed or artificially tracked to fit fixed English-oriented components.
3.5 Linguistic equivalence
Arabic and English wording must communicate equivalent meaning without requiring literal translation.
English	Arabic
Home	الرئيسية
Explore	استكشاف
My bookings	حجوزاتي
Account	حسابي
Book now	احجزي الآن
Select services	اختيار الخدمات
Select appointment	اختيار الموعد
Continue booking	متابعة الحجز
Book again	الحجز مرة أخرى
Estimated total	الإجمالي التقديري
Pay at the salon	الدفع في الصالون
Awaiting salon confirmation	بانتظار تأكيد الصالون
The terminology register in Chapter 03 is authoritative.
New terminology must be added to the centralized localization register rather than independently invented by individual screens.

04. Language preference and content management
4.1 Language preference hierarchy
Priority	Source
1	Current explicit customer selection
2	Previously saved customer language preference
3	Previously saved local Salona preference
4	Arabic first-launch default
An existing customer language preference must not be silently overridden by a device language change.
4.2 Language selection
Language selection should be available through the approved Account or Settings destination.
Available language	Display label
Arabic	العربية
English	English
Language selection must not require unnecessary onboarding, registration or account recreation.
4.3 Language switching behaviour
Context	Required behaviour
Current destination	Preserve
Selected navigation tab	Preserve
Booking draft	Preserve eligible valid selections
Selected appointment	Preserve actual date and time
Search query	Preserve
Applied filters	Preserve applicable selections
Authenticated session	Maintain where authorized
Booking reference	Preserve exact identifier
Confirmed booking	Preserve authoritative information
Application reopening	Restore saved language preference
Changing language must not alter the underlying transaction.
4.4 Content translation policy
Content type	Treatment
Interface labels	Approved localization
System messages	Approved localization
Legal documents	Approved language version
Commercial conditions	Accurate equivalent presentation
Salon brand names	Preserve actual approved identity
Specialist names	Preserve actual name
Customer names	Preserve customer-provided spelling
Reviews	Preserve original content
Booking notes	Preserve original content
Service descriptions	Approved available localization
Booking identifiers	Preserve exact identifier
Addresses	Localize where reliable information exists
Customer-generated content must not be automatically rewritten or translated unless the relevant functionality is explicitly supported.
4.5 Localization fallback
Condition	Required treatment
Approved translation exists	Display approved translation
Mandatory interface translation missing	Localization defect
Optional translated description missing	Display appropriate existing content or omit
English-only brand identity	Preserve original identity
Essential commercial information untranslated	Provide understandable approved information before commitment
Customer content in another language	Preserve original content
Localization resource unavailable	Controlled fallback
Raw localization keys must never appear in customer-facing production interfaces.
4.6 Flexible content layouts
Components must accommodate:
* Different Arabic and English text lengths.
* Long salon names.
* Long service names.
* Multilingual customer content.
* Complete pricing qualifiers.
* Essential booking statuses.
* Enlarged accessibility text.
* Error messages and supporting explanations.
Essential information must not be truncated merely to preserve a fixed component height.

05. RTL and bidirectional architecture
5.1 Direction classification
Direction type	Governing behaviour
Interface direction	Follow active application language
Content direction	Follow the content's linguistic structure
Numerical direction	Preserve actual sequence and value
Physical direction	Preserve real-world orientation
These direction types must remain independent.
5.2 Master mirroring register
Element	English LTR	Arabic RTL
Leading position	Left	Right
Trailing position	Right	Left
Back navigation	Left	Right
Forward navigation	Right	Left
Ordinary title alignment	Left	Right
Leading icon	Left	Right
Trailing action	Right	Left
Child-screen chevron	Right	Left
Primary tab progression	Left to right	Right to left
Horizontal collection progression	Left to right	Right to left
Booking step progression	Left to right	Right to left
Service information	Leading side	Leading side
Service selection	Trailing side	Trailing side
Direction-aware elements must respond to the active language without changing their underlying meaning.
5.3 Non-mirrored element register
The following elements must preserve their original meaning and orientation:
Element	Direction policy
Photographs	Original orientation
Salon logos	Original orientation
Specialist portraits	Original orientation
Brand wordmarks	Original orientation
Phone numbers	Preserve numerical sequence
Verification codes	Preserve numerical sequence
Email addresses	Preserve original structure
URLs	Preserve original structure
Booking references	Preserve exact identifier
Numerical amounts	Preserve actual value
Mathematical expressions	Preserve appropriate mathematical direction
Maps	Preserve geographical orientation
Compass	Preserve physical direction
Real-world navigation instructions	Preserve physical meaning
Nondirectional icons	Preserve appearance
Mirroring the entire application through a global visual transformation is prohibited.
5.4 Directional icon register
Function	LTR	RTL
Back	arrow-left	arrow-right
Forward	arrow-right	arrow-left
Disclosure	chevron-right	chevron-left
Expand	chevron-down	chevron-down
Collapse	chevron-up	chevron-up
Close	x	x
Confirm	check	check
Add	plus	plus
Remove	minus	minus
Search	search	search
Sort	arrow-down-up	arrow-down-up
Favourite	heart	heart
Notifications	bell	bell
Location	map-pin	map-pin
Icon direction must derive from functional meaning.
Physical navigation arrows must not be automatically treated as interface navigation arrows.
5.5 Logical positioning
Physical implementation to avoid for directional layout	Preferred logical implementation
margin-left	margin-inline-start
margin-right	margin-inline-end
padding-left	padding-inline-start
padding-right	padding-inline-end
left for leading position	inset-inline-start
right for trailing position	inset-inline-end
Fixed left text alignment	text-align: start
Fixed right text alignment	text-align: end
border-left	border-inline-start
border-right	border-inline-end
Physical positioning is permitted when the element represents a genuinely fixed physical location.
5.6 Navigation direction
The approved primary navigation remains:
Logical order	Arabic	English
1	الرئيسية	Home
2	استكشاف	Explore
3	حجوزاتي	Bookings
4	حسابي	Account
Home occupies the rightmost starting position in Arabic and the leftmost starting position in English.
Changing language must preserve destination identity rather than merely preserve the previously selected physical tab position.
5.7 Form direction register
Field	Direction
Arabic name	RTL
English name	LTR
Multilingual name	Automatic
Search query	Automatic
Phone number	LTR
Verification code	LTR
Email address	LTR
Website address	LTR
Booking identifier	LTR
Customer notes	Automatic
Review content	Automatic
Numerical input	Preserve numerical order
The surrounding Arabic form remains RTL while direction-specific field values retain their appropriate structure.
5.8 Verification code presentation
Property	Standard
Numerical sequence	LTR
First digit	Leftmost
Last digit	Rightmost
Paste	Preserve original sequence
Autofill	Preserve original sequence
Visual segmentation	One logical accessible input
Code length	Approved authentication policy
Supported numeral input	Normalize appropriately
The design constitution does not establish verification-code length, security limits or expiry duration.
5.9 Mixed-language content
Mixed Arabic-English content must use semantic bidirectional isolation.
Required support includes:
* English salon names inside Arabic sentences.
* Arabic customer names inside English interfaces.
* Product brands and service names.
* International phone numbers.
* Prices and estimated ranges.
* Booking references.
* Reviews and customer notes.
* Embedded URLs and email addresses.
The application must not manually reverse character strings to achieve visual alignment.
5.10 Calendar direction
Property	Required behaviour
Weekday sequence	Follow approved Saudi week structure
Calendar orientation	Follow interface direction
Date progression	Preserve chronology
Previous month	Appropriate directional control
Next month	Appropriate directional control
Selected date	Preserve identity
Unavailable date	Actual applicable availability
Date number	Preserve numerical meaning
Language switching must not change the actual selected date.
5.11 Appointment time ordering
Appointment times must be sorted using their underlying time values.
Interface	Presentation
Arabic	Earliest option begins at the right of the logical reading sequence
English	Earliest option begins at the left of the logical reading sequence
The underlying appointment sequence remains chronological.
Sorting displayed time strings alphabetically is prohibited.
5.12 Horizontal content collections
Requirement	Standard
Initial position	Logical start
First item	Highest-priority applicable item
Progression	Active reading direction
Navigation controls	Direction-aware
Scroll restoration	Preserve relevant item identity
Ranking	Unchanged by language
Photography	Preserve orientation
Changing language must not reverse business relevance or search ranking.
5.13 Maps and physical location
Maps must preserve actual geography.
Map controls, labels and surrounding interface elements may adopt RTL presentation, but road orientation, coordinates, compass direction and physical navigation instructions must remain accurate.
A physical left turn remains a left turn regardless of interface language.

06. Saudi regional localization
6.1 Master regional configuration
Property	Approved standard
Country	Saudi Arabia
Country code	SA
Arabic locale	ar-SA
English locale	en-SA
Currency code	SAR
Numbering system	latn
Default display numerals	0–9
Primary calendar	Gregorian
Supporting calendar	Hijri where relevant
First day of week	Sunday
Conventional weekend	Friday and Saturday
Default time presentation	12-hour
Time zone	Asia/Riyadh
Current Saudi UTC offset	UTC+3
Default calling code	+966
Measurement system	Metric
Regional configuration must remain centralized rather than independently specified by individual screens.
6.2 Numeral system
Salona uses Western numerals, 0–9, as the default display system in both Arabic and English.
Context	Example
Price	150
Rating	4.8
Duration	45 دقيقة
Date	15 ديسمبر
Time	4:30 مساءً
Discount	20%
Collection count	3 حجوزات
Verification code	382104
Booking reference	SLN-10284
Supported Arabic-Indic numeral input must be accepted and normalized appropriately.
Input normalization must not change the intended numerical value.
6.3 Saudi riyal currency policy
Salona adopts the official Saudi riyal symbol, subject to verified rendering and accessibility.
Context	Presentation
Arabic interface	Official symbol where supported
English interface	Official symbol where supported
Arabic fallback	ر.س
English fallback	SAR
Backend currency	SAR
Financial records	Actual monetary amount and currency
Assistive technology	Meaningful Saudi riyal announcement
The production implementation must follow applicable Saudi Central Bank symbol guidelines.
The symbol must not be inaccurately recreated, distorted or independently redesigned.
If reliable symbol rendering is unavailable, the approved textual fallback must be used.
6.4 Numerical amount formatting
Property	Standard
Whole amount	150
Fractional amount	150.50 where applicable
Thousands grouping	1,250
Decimal separator	Period under approved numeral configuration
Ordinary discovery price	Omit unnecessary decimal zeros
Financial records	Preserve required monetary precision
Percentage	Locale-aware presentation
Price range	Preserve lower and upper values
Currency conversion	No automatic conversion
Formatting must never change the underlying monetary value.
6.5 Hybrid pricing presentation
The approved hybrid pricing architecture remains authoritative.
Price type	Arabic presentation
Fixed	150 ر.س
Starting price	تبدأ من 150 ر.س
Estimated range	150–250 ر.س تقريبًا
Consultation-based	يُحدد السعر بعد الاستشارة
Additional charge	إضافة الخدمة مقابل 50 ر.س
Estimated total	الإجمالي التقديري
Final total	الإجمالي
Payment arrangement	الدفع في الصالون
The traditional currency abbreviation is shown here as a rendering-safe fallback.
Applicable price qualifiers must remain visible throughout discovery, service selection, checkout and booking management.
6.6 Calendar policy
The Gregorian calendar is the primary operational booking calendar.
Context	Calendar
Appointment selection	Gregorian
Booking confirmation	Gregorian
Booking history	Gregorian
Rescheduling	Gregorian
Ramadan context	Hijri where relevant
Eid context	Verified applicable dates
Legal records	Applicable document requirements
Optional dual-date display	Where justified
Hijri dates must use an approved calendar implementation, such as Umm al-Qura where appropriate.
Religious occasion dates that depend on official announcements must not be presented as definitively established before reliable confirmation.
6.7 Week structure
The default week begins on Sunday.
Friday and Saturday constitute the conventional weekend.
Weekend dates must not automatically be disabled. Salon operating schedules and authoritative appointment availability determine which dates can be booked.
6.8 Date formatting
Context	Arabic example	English example
Compact	15 ديسمبر	15 Dec
Full	15 ديسمبر 2026	15 December 2026
Appointment	الثلاثاء، 15 ديسمبر	Tuesday, 15 December
Relative	اليوم	Today
Next day	غدًا	Tomorrow
Range	15–20 ديسمبر	15–20 December
Ambiguous numerical-only date formats should be avoided for essential booking information.
Complete absolute dates must remain accessible when relative labels are used.
6.9 Time formatting
Context	Arabic example
Compact afternoon slot	4:30 م
Full afternoon time	4:30 مساءً
Morning time	10:00 صباحًا
Noon	12:00 ظهرًا
Midnight	12:00 منتصف الليل
Short duration	45 دقيقة
Combined duration	ساعة و30 دقيقة
Time range	4:30–5:15 مساءً
Time ranges crossing noon or midnight must be unambiguous.
6.10 Time zone policy
Appointments must be displayed in the applicable salon-local time zone.
For Saudi locations, the approved time zone is Asia/Riyadh.
Scenario	Required behaviour
Customer in Saudi Arabia	Saudi-local appointment time
Customer travelling abroad	Preserve salon-local appointment time
Booking confirmation	Actual appointment date and time
Reminder scheduling	Actual authoritative appointment time
Appointment after midnight	Correct subsequent calendar date
Device time-zone change	Do not silently change appointment meaning
Where necessary, communicate:
جميع المواعيد بتوقيت السعودية.
6.11 Saudi telephone formatting
Format	Example
National	0501234567
International	+966501234567
Readable display	+966 50 123 4567
Canonical storage	+966501234567
The application should support appropriate normalization of ordinary Saudi mobile number formats and supported digit systems.
Format validation alone does not establish:
* Actual number allocation.
* Active number status.
* Customer ownership.
* Successful verification.
* Authorization to access an account.
Supported countries and authentication rules remain governed by the functional specification.

07. Location and cultural conventions
7.1 Location hierarchy
Level	Example
Country	المملكة العربية السعودية
Administrative region	منطقة الرياض
City	الرياض
Neighbourhood	حي الواحة
Street	Verified street name
Branch	Actual salon branch
Detailed address	Verified address
Coordinates	Verified geographical location
The customer-facing discovery experience should prioritize city and neighbourhood information.
7.2 Address presentation
Destination	Required location information
Homepage	Relevant city or neighbourhood
Search results	Neighbourhood, city and distance where available
Salon profile	Verified detailed address
Branch selection	Actual branch and location
Booking confirmation	Actual booked branch
Directions	Verified map destination
The full National Address structure should be retained where relevant to operational requirements without unnecessarily crowding discovery interfaces.
7.3 Location permission
Customers must be able to discover salons by manually selecting a city or neighbourhood.
Precise location permission must not be an unnecessary prerequisite for ordinary browsing.
Distance, nearby ranking and location-based information must only use actual supported location data.
7.4 Measurement units
Measurement	Arabic	English
Short distance	500 م	500 m
Longer distance	2.3 كم	2.3 km
Short duration	30 دقيقة	30 min
Longer duration	ساعتان	2 hours
Combined duration	ساعة و30 دقيقة	1 hr 30 min
Distance must remain distinct from estimated travel time.
Travel times require appropriate routing information.
7.5 Seasonal operating schedules
Scenario	Required behaviour
Ramadan schedule	Actual branch operating hours
Eid closure	Verified closure information
Extended opening hours	Actual applicable availability
Appointment after midnight	Correct calendar date
Seasonal offers	Actual validity and eligibility
Special holiday schedule	Authorized schedule override
Prayer-time closure	Actual branch-specific operating rule
Salona must not assume that all salons use identical seasonal or religious operating schedules.
7.6 Cultural communication
Customer communication must use natural, familiar and respectful Arabic.
Avoid	Preferred direction
يا عزيزتي	Natural direct communication
سيدتي الجميلة	Omit unnecessary titles
انطلقي في رحلة جمالك	استكشاف الصالونات
احجزي تجربة لا مثيل لها	احجزي الآن
دللي نفسك اليوم	عرض الخدمات
ننتظرك بكل حب	موعدك غدًا
لا تفوّتي الفرصة الرائعة	Actual offer conditions
Use feminine language naturally where appropriate to the customer audience.
Avoid excessive local slang, exaggerated compliments and patronizing language.
7.7 Seasonal visual identity
Occasion	Permitted product relevance
Ramadan	Actual hours and relevant available services
Eid al-Fitr	Relevant booking collections
Eid al-Adha	Verified seasonal offers
Saudi National Day	Approved campaign content
Saudi Founding Day	Approved campaign content
Wedding seasons	Relevant service discovery
School holidays	Actual relevant demand and availability
Seasonal content must not independently replace the core white canvas, approved typography, navigation or ordinary component system.
Artificial scarcity, unsupported popularity claims and fabricated discounts are prohibited.
7.8 Cultural relevance and privacy
Area	Requirement
Specialist portraits	Appropriate consent
Customer photographs	Explicit appropriate permission
Before-and-after imagery	Authorized use
Reviews	Protect unnecessary personal details
Appointment reminders	Avoid unnecessary sensitive information
Customer names	Appropriate privacy
Salon imagery	Authentic representation
Service eligibility	Actual approved policy
Personal information	Collect only necessary information
Language, names and location must not be used to infer nationality, religious beliefs or personal preferences without an appropriate basis.

08. Visual accessibility
8.1 Accessibility baseline
Salona adopts WCAG 2.2 Level AA as its baseline web accessibility target.
Equivalent applicable accessibility outcomes must be implemented in supported native applications using platform-specific requirements.
Approval of this target does not constitute a claim of completed accessibility conformance.
8.2 Contrast requirements
Element	Minimum applicable contrast
Ordinary text	4.5:1
Large text	3:1
Essential graphical indicators	3:1
Essential active control boundaries	3:1
Enhanced ordinary-text target	7:1
Enhanced large-text target	4.5:1
Applicable exemptions and definitions must follow the relevant accessibility criterion.
Large text must satisfy the actual WCAG size and weight definition. An element is not automatically exempt from normal-text requirements merely because it is classified as a heading within Salona's design system.
8.3 Approved neutral palette usage
Colour	Approved accessibility application
#FFFFFF	Canvas and appropriate inverse text
#FAFAFA	Subtle surfaces
#F5F5F5	Functional surfaces
#EEEEEE	Inactive surfaces and skeletons
#E5E5E5	Decorative dividers and skeletons
#D4D4D4	Structural grouping where nonessential
#A3A3A3	Genuinely disabled or decorative elements
#737373	Muted text on qualifying backgrounds; functional boundaries
#525252	Secondary information
#404040	Body text
#262626	Status text
#171717	Primary text and actions
#0A0A0A	Exceptional high-emphasis dark elements
The approved palette is retained.
Accessibility is achieved through controlled colour usage rather than unnecessary visual expansion.
8.4 Contrast compatibility register
Approximate calculated contrast ratios for approved foreground colours:
Foreground	White #FFFFFF	Functional grey #F5F5F5
#171717	17.93:1	16.44:1
#404040	10.37:1	9.50:1
#525252	7.81:1	7.16:1
#737373	4.74:1	4.34:1
#A3A3A3	2.52:1	2.31:1
#21835A	4.66:1	4.27:1
#A66A16	4.50:1	4.12:1
#C53B3B	5.13:1	4.70:1
Ratios are illustrative calculations for solid, fully opaque colour combinations.
Exact unrounded values must be used for pass/fail decisions in the production audit. Opacity, backgrounds and adjacent colours must be evaluated separately.
8.5 Critical neutral colour restriction
Use #525252 instead of #737373 for ordinary secondary text on light-grey functional surfaces.
The muted #737373 token is permitted for ordinary text only when its actual foreground/background combination meets the applicable contrast requirement.
The disabled #A3A3A3 token must not be used for ordinary readable information.
8.6 Typography colour hierarchy
Text role	Approved direction
Page and section headings	#171717
Service name	#171717
Price	#171717
Booking date and time	#171717
Body description	#404040
Supporting information	#525252
Form labels	#404040
Input placeholders	#525252
Muted metadata	#737373 on qualifying surfaces
Cancellation conditions	#404040 or #525252
Error explanation	#262626 or #525252
Genuinely disabled control label	#A3A3A3
Essential commercial information must not be visually weakened through excessively light colour treatment.
8.7 Semantic Minimalism
Semantic role	Indicator colour	Supporting meaning
Success	#21835A	Verified success label or check
Warning	#A66A16	Actual attention requirement
Error	#C53B3B	Descriptive error and relevant indicator
Pending	#737373	Neutral pending label
Cancelled	#737373	Actual cancellation label
Ordinary status	#262626	Readable descriptive text
Semantic colours must be supported by recognizable indicators or text.
Entire sections must not receive coloured backgrounds merely because their content represents a system state.
8.8 Interactive boundaries
Border role	Colour
Decorative divider	#E5E5E5
Structural grouping	#D4D4D4
Functional control boundary	#737373
Selected boundary	#171717
Focus boundary	#171717 or contrasting equivalent
Input error boundary	#C53B3B
Not every divider requires functional contrast.
A boundary necessary to identify or operate a control must satisfy the applicable non-text contrast requirement.
8.9 Accessible selection indicators
Component	Additional state indicator
Checkbox	Checkmark
Radio	Inner selected indicator
Service selection	Plus-to-check change
Favourite	Filled versus outlined appearance
Time slot	Checkmark or independently distinguishable selected treatment
Date tile	Distinct selected treatment
Toggle	Thumb position
Navigation	Active indicator and appropriate label
Validation error	Descriptive error message
Booking status	Actual text label
Selected states must also be communicated programmatically.
Colour alone must not establish selection, availability, success or failure.
8.10 Text enlargement
Applicable web text must support enlargement to 200% without loss of content or functionality, subject to the relevant WCAG provisions.
Native interfaces must support appropriate platform accessibility text sizes.
Component	Enlargement behaviour
Button	Expand vertically where necessary
Service row	Allow text wrapping
Price	Preserve full amount and qualifier
Booking status	Preserve complete meaning
Calendar	Adapt presentation or provide accessible alternative
Form	Preserve labels, input and errors
Dialog	Expand or scroll appropriately
Bottom sheet	Preserve access to content and actions
Sticky footer	Avoid obstruction
Navigation	Preserve access to destinations
The approved default visual dimensions are baselines, not restrictions against accessibility adaptation.
8.11 Responsive reflow
Applicable web content must support WCAG reflow requirements, including vertically scrolling content at an equivalent width of 320 CSS pixels, subject to defined exceptions.
Essential content must not require unnecessary horizontal scrolling.
Calendar grids, maps and other specialized content must receive appropriate accessible treatment.
8.12 Text-spacing tolerance
Applicable web content must tolerate the following customer-controlled adjustments:
Property	WCAG test adjustment
Line height	1.5 times font size
Paragraph spacing	2 times font size
Letter spacing	0.12 times font size
Word spacing	0.16 times font size
Exceptions for languages and scripts that do not use particular spacing properties must be respected.
These are accessibility testing conditions, not Salona's default typography values.
8.13 Arabic typography accessibility
Requirement	Standard
Arabic shaping	Correct contextual letter forms
Line height	Appropriate for approved Arabic typeface
Diacritics	No clipping
Text weight	Follow Chapter 03
Artificial stretching	Prohibited
Artificial compression	Prohibited
Unsupported glyphs	Appropriate fallback
Enlarged text	Maintain readability
Bidirectional content	Preserve correct meaning
Arabic typography must be validated using actual production fonts.
8.14 Text over imagery
Essential information should normally appear on a stable white or neutral surface rather than directly over uncontrolled photographs.
Where approved imagery overlays are used, text and functional controls must maintain appropriate contrast throughout the actual image region.
8.15 Disabled controls
Reduced-contrast styling is reserved for genuinely inactive controls.
Read-only information, unavailable appointment explanations and reasons for disabled actions must remain understandable.
Disabled styling must not be used as a general treatment for secondary active functionality.

09. Interactive accessibility
9.1 Visual versus interactive size
The visible size of a component and its interactive area are distinct.
Salona may retain compact visible controls while providing larger accessible interaction targets.
Platform	Approved internal target
iOS	44 × 44 pt
Android	48 × 48 dp
Mobile web	Prefer 48 × 48 CSS px
Desktop web	Prefer 48 × 48 CSS px for standalone controls
The applicable WCAG 2.2 AA web minimum target-size criterion and its exceptions remain independently mandatory.
Inline links and specialized controls may require different treatment where justified.
9.2 Component interaction register
Component	Visual dimension	Interactive treatment
Small icon	16–20	Accessible platform target
Navigation icon	24	Full navigation item
Favourite	20–24	Accessible platform target
Add service	32	Accessible platform target
Compact button	32–36 height	Expanded interaction area
Standard button	40–44 height	Accessible platform target
Primary button	48 height	Full accessible control
Filter chip	32–36 height	Accessible interaction area
Checkbox	20	Associated label and control
Radio	20	Associated label and control
Toggle	44 × 26	Larger interaction area
Time slot	40–48 height	Accessible platform target
Input	48–52 height	Full field
Calendar date	Responsive	Platform target where feasible
All dimensions follow the approved Chapter 05 component architecture.
9.3 Interaction spacing
Requirement	Standard
Overlapping targets	Prohibited where activation becomes ambiguous
Adjacent actions	Sufficient separation
Independent controls	Individually identifiable
Destructive actions	Distinguishable
Small icon controls	Appropriate extended interaction area
Dense layouts	Adapt when accessible targets cannot fit
The entire row may activate a single selection when that row has no conflicting independent action.
A service row containing separate details and selection actions must preserve clear interaction boundaries.
9.4 Assistive technology support
Salona must support applicable platform accessibility services.
Capability	Representative service
iOS screen reader	VoiceOver
Android screen reader	TalkBack
Voice-based interaction	Voice Control / Voice Access
Switch interaction	Switch Control / Switch Access
Keyboard interaction	Supported physical or external keyboard
Magnification	Platform magnification tools
Text scaling	Dynamic Type and platform font scaling
Motion preference	Reduced Motion
Contrast preference	Supported system contrast settings
Basic accessibility functionality must not require a separate Salona accessibility mode.
9.5 Accessible component information
Meaningful controls must expose appropriate:
* Accessible name.
* Semantic role.
* Current state or value.
* Supporting description when necessary.
Decorative visual elements should not create unnecessary accessibility navigation stops.
9.6 Semantic component register
Component	Semantic requirement
Primary action	Button
Navigation destination	Link or platform navigation item
Favourite	Toggle button with state
Independent service selection	Checkbox or equivalent
Exclusive specialist selection	Radio or equivalent
Exclusive appointment selection	Single-selection group
Filter chip	Appropriate toggle or selection
Segmented control	Appropriate selection group
Notification setting	Switch
Expandable content	Expanded/collapsed state
Progress indicator	Progress semantics
Input	Associated accessible label
Modal dialog	Dialog semantics
Booking status	Readable status information
Roles must reflect actual functionality rather than visual appearance.
9.7 Accessible name register
Control	Arabic accessible name direction
Back	رجوع
Close	إغلاق
Search	البحث
Filters	الفلاتر
Sort	ترتيب النتائج
Add favourite	إضافة إلى المفضلة
Remove favourite	إزالة من المفضلة
Add service	إضافة followed by service name
Remove service	إزالة followed by service name
Clear search	مسح البحث
Share salon	مشاركة الصالون
Copy booking reference	نسخ رقم الحجز
Change location	تغيير الموقع
Notifications	الإشعارات
Expand details	عرض التفاصيل
Collapse details	إخفاء التفاصيل
Repeated similar controls must include enough context to be distinguishable.
For visible text controls, the accessible name must contain the visible wording where required for label-in-name accessibility.

10. Keyboard, focus and assistive behaviour
10.1 Keyboard interaction
Key	Expected applicable behaviour
Tab	Next focusable control
Shift + Tab	Previous focusable control
Enter	Activate appropriate control
Space	Activate appropriate button or selection
Arrow keys	Navigate supported composite components
Escape	Dismiss temporary interface where safe
Home / End	Navigate supported collections
Keyboard behaviour must follow established component and platform conventions.
Customers must not become trapped in an interface without an accessible exit.
10.2 Reading and focus order
Visual presentation, semantic reading order and keyboard navigation must support the same meaningful customer task.
Direction-aware layout must not create contradictory accessibility sequences.
Decorative icons, dividers, shadows and skeletons must not create unnecessary focus stops.
10.3 Focus management register
Situation	Required behaviour
Open destination	Appropriate heading or relevant content focus
Open modal	Move focus into active interface
Close modal	Restore appropriate previous focus
Validation failure	Guide to relevant error or field
Expand content	Preserve relevant current focus
Search results update	Preserve search context
Booking confirmed	Focus meaningful outcome
Focused item removed	Nearest meaningful remaining control
Return to previous destination	Restore relevant focus where appropriate
Programmatic focus must not unnecessarily open the software keyboard.
10.4 Visible focus
Property	Salona baseline
Outline width	2 logical units
Outline offset	2–3 where appropriate
Light surface focus	#171717
Dark surface focus	Appropriate contrasting alternative
Layout movement	Avoid
Focus removal	Prohibited without accessible replacement
Focused controls should remain fully visible wherever practical.
Applicable WCAG focus-visibility and focus-obstruction criteria must be satisfied.
10.5 Sticky controls and obstruction
Sticky headers, booking footers, navigation bars and temporary interfaces must account for:
* Focused controls.
* Software keyboard.
* Safe areas.
* Enlarged text.
* Available scroll space.
* Active accessibility navigation.
Essential focused content must not be inaccessible behind fixed interface regions.
10.6 Gesture alternatives
Gesture	Accessible alternative
Swipe dismissal	Visible close control
Drag sheet	Accessible dismissal and content controls
Pinch zoom	Appropriate alternative zoom interaction
Pull to refresh	Equivalent refresh action
Gallery swipe	Previous and next controls
Long press	Accessible menu or ordinary action
Drag-based selection	Single-pointer alternative where applicable
Essential functionality must not depend exclusively on complex gestures when an applicable alternative is required.
10.7 Accessible temporary interfaces
Requirement	Standard
Accessible title	Required
Opening focus	Appropriate active content
Background interaction	Inactive while modal
Focus containment	Appropriate
Accessible exit	Required where dismissal is permitted
Closing focus	Restore meaningful context
Long content	Scrollable
Text enlargement	Supported
Swipe dismissal	Optional rather than exclusive
Consequential actions	Explicit
Unsaved information	Approved preservation and recovery
Bottom sheets must not depend solely on drag handles.

11. Accessible forms, content and authentication
11.1 Accessible forms
Property	Requirement
Input label	Persistent and associated
Placeholder	Supporting example
Required state	Clearly communicated
Optional state	Communicated where useful
Supporting description	Associated with input
Validation error	Associated with affected field
Keyboard type	Appropriate to input
Autofill	Supported where applicable
Paste	Supported where safe
Valid existing information	Preserved
Error recovery	Specific and understandable
Placeholder-only labels and colour-only validation are prohibited for ordinary forms.
11.2 Authentication accessibility
Requirement	Standard
Mobile entry	Appropriate keyboard and normalization
Verification code	One logical accessible input
OTP autofill	Support where available
OTP paste	Permit
Verification errors	Specific accessible feedback
Resend	Accessible action under approved policy
Authentication recovery	Preserve eligible customer context
Security	Maintain approved restrictions
Cognitive challenges	Accessible alternative or assistance where required
Password manager support	Where applicable
Accessibility must not independently weaken approved authentication security.
11.3 Image alternatives
Image type	Accessibility treatment
Meaningful salon photograph	Concise actual description
Service result	Relevant visible description
Specialist portrait	Identify where useful
Brand logo	Accessible business name when necessary
Decorative image	Avoid redundant announcement
Functional image	Describe actual action
Gallery	Image position and accessible navigation
Image descriptions must represent actual content.
11.4 Calendar accessibility
Calendar controls must communicate:
* Complete applicable date.
* Selected state.
* Availability where relevant.
* Current month and year.
* Appropriate previous and next navigation.
* Meaningful keyboard and assistive behaviour.
An alternative accessible date-selection presentation must be available where the ordinary calendar grid cannot provide usable access.
11.5 System announcements
Event	Required communication
Ordinary selection	Programmatic selection state
Service removed	Updated state
Total changes	Relevant updated amount
Search results retrieved	Meaningful result information
Filters applied	Updated results
Appointments retrieved	Relevant availability
Validation failure	Associated error
Loading	Meaningful busy state
Request submitted	Actual request status
Booking confirmed	Verified confirmation
Unknown transaction	Explicit uncertainty
Booking cancelled	Verified cancellation
Announcements must be proportionate.
Routine synchronization must not continually interrupt assistive technology output.
Important transaction information must remain persistently accessible.
11.6 Time-sensitive interaction
Situation	Requirement
Ordinary form	No unnecessary time restriction
Commercial conditions	Adequate review opportunity
OTP expiry	Approved authentication policy
Temporary appointment hold	Actual expiry where supported
Session expiry	Preserve eligible context
Offer expiry	Actual commercial change
Temporary toast	Noncritical information only
Applicable accessible time-limit adjustment or extension requirements must be respected, subject to relevant exceptions.
Salona must not introduce artificial urgency.

12. Inclusive design
12.1 Inclusive design framework
Salona must accommodate different permanent, temporary and situational access needs.
Customer need	Design response
Low vision	Contrast and enlargement
Blindness	Screen-reader compatibility
Colour vision differences	Non-colour-dependent communication
Limited mobility	Accessible targets and alternative interaction
Hand tremor	Interaction separation
Motion sensitivity	Reduced-motion support
Reading difficulties	Understandable content
Cognitive accessibility needs	Predictable journeys
Hearing impairment	No essential audio-only communication
Temporary physical limitation	Alternative interaction
Bright environment	Readable information
Slow connectivity	Progressive loading and recovery
Limited digital confidence	Natural labels and understandable controls
The system must not infer individual customer conditions.
12.2 Inclusive visual architecture
Accessibility must use the existing design system.
The ordinary interface remains compact, white and visually restrained.
Larger text, increased spacing or alternative control arrangements must be provided where accessibility requirements justify them.
12.3 Inclusive customer research
Representative customer evaluation should include, where applicable:
* Arabic-first customers.
* English-speaking residents.
* Screen-reader users.
* Customers with low vision.
* Customers with limited mobility.
* Customers with colour vision differences.
* Customers with limited digital confidence.
* Returning salon customers.
Participants may belong to multiple groups.
Research must be appropriately consented, voluntary and respectful of privacy.
Medical information must not be unnecessarily collected to evaluate ordinary product interaction.

13. Technical implementation architecture
13.1 Proposed centralized locale configuration
type SalonaLocaleConfig = {
  language: "ar" | "en";
  locale: "ar-SA" | "en-SA";
  direction: "rtl" | "ltr";
  country: "SA";
  currency: "SAR";
  timeZone: "Asia/Riyadh";
  calendar: "gregory";
  numberingSystem: "latn";
  hourCycle: "h12";
  firstDayOfWeek: "sunday";
  measurementSystem: "metric";
};
This configuration represents approved product presentation direction.
Actual implementation must account for supported runtime and platform capabilities.
13.2 Document language and direction
Arabic web configuration:
<html lang="ar-SA" dir="rtl">
English web configuration:
<html lang="en-SA" dir="ltr">
Equivalent native application language and layout-direction behaviour must be implemented through appropriate platform APIs.
13.3 Direction-aware layout
.salona-service-row {
  display: flex;
  align-items: center;
  gap: var(--space-12);
  padding-inline: var(--space-16);
  padding-block: var(--space-12);
}

.salona-service-information {
  flex: 1;
  min-inline-size: 0;
  text-align: start;
}

.salona-trailing-action {
  margin-inline-start: auto;
}
13.4 Bidirectional isolation
<p dir="rtl">
  رقم الحجز:
  <bdi dir="ltr">SLN-10284</bdi>
</p>
<p dir="rtl">
  الصالون:
  <bdi dir="auto">The Hair Studio</bdi>
</p>
<input type="tel" dir="ltr" autocomplete="tel">

<input type="email" dir="ltr" autocomplete="email">

<textarea dir="auto"></textarea>
Dynamic text must be safely rendered and must not introduce uncontrolled executable content.
13.5 Number formatting
const formatNumber = (
  value: number,
  language: "ar" | "en"
) => new Intl.NumberFormat(
  `${language}-SA`,
  {
    numberingSystem: "latn"
  }
).format(value);
13.6 Date formatting
const formatAppointmentDate = (
  date: Date,
  language: "ar" | "en"
) => new Intl.DateTimeFormat(
  `${language}-SA`,
  {
    calendar: "gregory",
    numberingSystem: "latn",
    timeZone: "Asia/Riyadh",
    day: "numeric",
    month: "long",
    year: "numeric"
  }
).format(date);
Authoritative appointment timestamps and their applicable local dates must be preserved independently from display formatting.
13.7 Accessible control example
<button
  type="button"
  aria-label="إضافة صالون لافندر إلى المفضلة"
>
  <svg aria-hidden="true">
    <!-- Favourite icon -->
  </svg>
</button>
Actual toggle implementations must communicate the applicable state consistently.
13.8 Accessible form example
<label for="mobile">
  رقم الجوال
</label>

<input
  id="mobile"
  type="tel"
  dir="ltr"
  autocomplete="tel"
  aria-invalid="true"
  aria-describedby="mobile-error"
>

<p id="mobile-error">
  أدخلي رقم جوال صحيحًا.
</p>
13.9 Dynamic announcement example
<div role="status">
  تم حفظ التغييرات
</div>
Announcement regions must not duplicate information unnecessarily.
13.10 Keyboard focus reference
.salona-interactive:focus-visible {
  outline: 2px solid var(--focus-color);
  outline-offset: 2px;
}
The actual focus colour must contrast appropriately with the surrounding surface.
13.11 Accessibility token register
:root {
  --a11y-text-primary: var(--text-primary);
  --a11y-text-body: var(--text-body);
  --a11y-text-secondary: var(--text-secondary);

  --a11y-text-muted: #737373;
  --a11y-disabled-text: #A3A3A3;

  --a11y-interactive-border: #737373;
  --a11y-disabled-surface: #EEEEEE;

  --touch-target-preferred: 48px;

  --focus-width: 2px;
  --focus-offset: 2px;
  --focus-color: var(--text-primary);

  --focus-scroll-clearance: 16px;
}
Native target dimensions must use platform-appropriate units.
Accessibility aliases must reference existing approved global tokens rather than create a competing design system.
The code examples are implementation references, not verified production code.

14. Accessibility testing architecture
14.1 Evaluation methods
ID	Evaluation method	Purpose
AE-01	Design review	Identify issues before implementation
AE-02	Automated evaluation	Detect machine-testable defects
AE-03	Manual evaluation	Verify meaningful behaviour
AE-04	Assistive technology testing	Evaluate actual accessible interaction
AE-05	Inclusive customer evaluation	Identify real customer barriers
No single method independently establishes complete accessibility conformance.
14.2 Development lifecycle
Stage	Required activity
Product specification	Identify applicable access requirements
UX design	Evaluate customer journeys
UI design	Validate visual and interaction standards
Prototype	Evaluate intended behaviour
Development	Implement accessible semantics
Component testing	Verify reusable components
Integration	Test complete journeys
Pre-release	Complete applicable accessibility audit
Production	Investigate reported barriers
Product updates	Perform regression testing
14.3 Representative platform coverage
Device or platform	Required evaluation
Small supported iPhone	Compact interface
Standard supported iPhone	Ordinary experience
Large supported iPhone	Expanded mobile layout
Entry-level supported Android	Performance and operability
Standard supported Android	Ordinary experience
Large supported Android	Expanded layout
Tablet	Where supported
Mobile browser	Where supported
Desktop browser	Where supported
Actual test devices must reflect supported operating systems, device coverage and customer usage.
14.4 Viewport testing
Width	Test purpose
320	Applicable narrow reflow
360	Compact mobile
390	Standard mobile
430	Large mobile
600	Expanded presentation
768	Tablet
1024	Large tablet or desktop
1440	Desktop web
These widths are representative testing conditions and do not replace Chapter 04 responsive breakpoints.
14.5 Accessibility settings coverage
Test configuration	Required evaluation
Arabic RTL	Independent evaluation
English LTR	Independent evaluation
Enlarged text	Supported platform settings
Web zoom	Applicable web requirements
Screen reader	Supported technologies
External keyboard	Applicable interfaces
Voice interaction	Supported services
Switch input	Supported services
Reduced motion	Functional alternative
Increased contrast	Supported settings
Magnification	Relevant usage
Text-spacing overrides	Applicable web content
14.6 Representative testing tools
Platform	Tool
iOS	Xcode Accessibility Inspector
iOS	VoiceOver
iOS	Voice Control
iOS	Switch Control
Android	Accessibility Scanner
Android	TalkBack
Android	Voice Access
Android	Switch Access
Web	axe-core / axe DevTools
Web	Lighthouse
Web	NVDA
Web	VoiceOver with Safari
Web	Browser accessibility inspection
Tool selection must reflect actual supported platforms and implementation frameworks.
Automated scores must not substitute for actual customer journey evaluation.

15. Critical customer journey testing
15.1 Customer journey register
ID	Journey	Priority
AJ-01	Launch and discover salons	Critical
AJ-02	Search for services	Critical
AJ-03	Apply and remove filters	High
AJ-04	Select city and neighbourhood	Critical
AJ-05	Open salon profile	Critical
AJ-06	Review service prices and duration	Critical
AJ-07	Select services and variants	Critical
AJ-08	Select applicable specialist	Critical
AJ-09	Select appointment	Critical
AJ-10	Authenticate or register	Critical
AJ-11	Review commercial conditions	Critical
AJ-12	Confirm instant booking	Critical
AJ-13	Submit booking request	Critical
AJ-14	Understand actual booking status	Critical
AJ-15	Access booking management	Critical
AJ-16	Reschedule	Critical
AJ-17	Cancel	Critical
AJ-18	Recover from booking failure	Critical
AJ-19	Reconcile unknown transaction	Critical
AJ-20	Manage favourites	High
AJ-21	Change language	High
AJ-22	Manage personal information	High
AJ-23	Submit eligible review	High
AJ-24	Rebook eligible service	High
AJ-25	Access support	Critical
Actual test coverage must reconcile this register with the approved functional screen and journey architecture.
15.2 End-to-end booking test
A customer using an applicable assistive interaction method must be able to:
1. Identify and discover salons.
2. Understand actual salon information.
3. Review available services.
4. Understand price, duration and applicable qualifiers.
5. Select services and eligible options.
6. Select a verified available appointment.
7. Authenticate where required.
8. Review commercial and cancellation conditions.
9. Explicitly authorize the transaction.
10. Understand processing and actual outcome.
11. Distinguish confirmed appointments from pending requests.
12. Retrieve the booking and applicable management controls.
This is a testing sequence, not a fixed replacement for Salona's conditional booking journey.

16. Master accessibility scenario register
16.1 Arabic and localization scenarios
ID	Scenario	Expected result
AT-AR01	Arabic launch	Correct language and direction
AT-AR02	Arabic typography	Readable shaping and hierarchy
AT-AR03	English salon name	Correct mixed-direction rendering
AT-AR04	Multilingual review	Meaningful reading sequence
AT-AR05	Saudi mobile number	Correct digit order
AT-AR06	Verification code	Correct numerical sequence
AT-AR07	Saudi riyal symbol	Correct rendering and accessible meaning
AT-AR08	Estimated price	Complete range and qualifier
AT-AR09	Calendar navigation	Correct chronology
AT-AR10	Arabic error	Understandable message
AT-AR11	Arabic plurals	Correct localized wording
AT-AR12	Enlarged Arabic text	No relevant clipping
AT-AR13	Language switching	Preserve eligible context
AT-AR14	RTL keyboard interaction	Meaningful focus order
16.2 Visual scenarios
ID	Scenario	Expected result
AT-V01	Primary text contrast	Applicable requirement satisfied
AT-V02	Secondary text on grey	Applicable contrast satisfied
AT-V03	Semantic icon	Accessible meaning
AT-V04	Functional input border	Identifiable control
AT-V05	Grayscale	Essential distinctions remain
AT-V06	Colour vision simulation	No colour-only dependency
AT-V07	Web text at 200%	No applicable functionality loss
AT-V08	Native accessibility text sizes	Essential actions remain accessible
AT-V09	Narrow viewport	Applicable reflow
AT-V10	Text-spacing overrides	No applicable clipping
AT-V11	Text over imagery	Appropriate contrast
AT-V12	Keyboard focus	Visible indicator
AT-V13	Disabled action	Understandable reason where relevant
AT-V14	System contrast preference	Readable interface
16.3 Interactive scenarios
ID	Scenario	Expected result
AT-I01	Compact service action	Accessible target
AT-I02	Adjacent controls	No ambiguous activation
AT-I03	Icon-only controls	Meaningful accessible names
AT-I04	Service selection	Correct semantic state
AT-I05	Specialist selection	Appropriate selection role
AT-I06	Date and time selection	Complete accessible information
AT-I07	Keyboard-only navigation	Meaningful order
AT-I08	Open modal	Focus enters active interface
AT-I09	Close modal	Appropriate focus restoration
AT-I10	Gesture alternative	Equivalent essential functionality
AT-I11	Invalid input	Accessible error association
AT-I12	OTP interaction	Appropriate paste and autofill
AT-I13	Software keyboard	Relevant input remains accessible
AT-I14	Sticky footer	No essential obstruction
AT-I15	Gallery	Accessible content and navigation
AT-I16	Reduced motion	Functional alternative
16.4 Transactional scenarios
ID	Scenario	Expected result
AT-T01	Accessible booking confirmation	Explicit authorization
AT-T02	Pending booking request	Distinct from confirmation
AT-T03	Estimated amount	Complete qualifier
AT-T04	Additional charge	Accessible explicit approval
AT-T05	Changed price	Accurate review before commitment
AT-T06	Unavailable appointment	Accessible recovery
AT-T07	Processing	Meaningful status
AT-T08	Unknown result	Accessible uncertainty and recovery
AT-T09	Confirmed booking	Complete outcome details
AT-T10	Cancellation	Applicable consequences communicated
AT-T11	Rescheduling	Actual new appointment
AT-T12	Copy reference	Exact identifier
AT-T13	Pay at salon	No false payment confirmation
AT-T14	Back after confirmation	No duplicate transaction
16.5 Situational scenarios
ID	Scenario	Expected result
AT-S01	Slow connection	Progressive loading
AT-S02	Interrupted connection	Eligible progress preserved
AT-S03	Lower-performance device	Responsive interaction
AT-S04	Bright viewing environment	Essential information readable
AT-S05	One-handed usage	Practical interaction
AT-S06	Keyboard open	Relevant controls accessible
AT-S07	Application interrupted	Appropriate context restoration
AT-S08	Incoming call	No unnecessary progress loss
AT-S09	Device rotation	Essential content preserved where supported
AT-S10	Language changes during booking	Valid selections preserved
17. Accessibility measurement and governance
17.1 Evaluation metrics
Metric	Purpose
Independent completion	Ability to complete essential tasks
Assisted completion	Identify assistance requirements
Time on task	Evaluate interaction efficiency
Navigation errors	Identify confusing controls
Accidental activation	Evaluate target precision
Recovery success	Evaluate correction behaviour
Repeated interactions	Identify unnecessary effort
Commercial comprehension	Understand prices and conditions
Outcome comprehension	Understand actual transaction result
Reported barriers	Identify real customer difficulties
Metrics must be evaluated within meaningful conditions.
Customers using accessibility services must not automatically be classified as unsuccessful because their task completion takes longer.
17.2 Defect severity
Severity	Definition	Required response
P0	Critical barrier to essential functionality, informed authorization or transaction integrity	Block release
P1	Major barrier to important functionality	Block affected release until resolved
P2	Meaningful difficulty with an effective alternative	Prioritized remediation
P3	Limited friction without essential task obstruction	Scheduled remediation
Severity must reflect actual customer impact.
An applicable WCAG AA failure must be resolved before claiming AA conformance, regardless of internal defect severity.
17.3 Release-blocking conditions
ID	Condition
RB-01	Essential journey cannot be completed using supported assistive interaction.
RB-02	Essential pricing cannot be understood.
RB-03	Additional charges cannot be explicitly authorized.
RB-04	Pending and confirmed bookings cannot be distinguished.
RB-05	Authentication creates an inaccessible essential barrier.
RB-06	Customer becomes trapped in a component.
RB-07	Essential cancellation or rescheduling is inaccessible.
RB-08	Overlays or focus obstruction prevent essential interaction.
RB-09	Enlarged text conceals essential information or actions.
RB-10	Interaction ambiguity creates unsafe accidental activation.
RB-11	Unknown transaction outcome is inaccessible or misleading.
RB-12	Essential error recovery is inaccessible.
RB-13	Private customer information is exposed.
RB-14	Essential Arabic functionality fails due to direction or language defects.
A high automated accessibility score cannot override a release-blocking defect.
17.4 Accessibility release gate
A new or modified feature is eligible for release only after:
1. Applicable design review is completed.
2. Implemented component behaviour is evaluated.
3. Critical customer journeys are tested.
4. Arabic and English presentation is verified.
5. Applicable assistive technology testing is completed.
6. Release-blocking defects are resolved.
7. Corrections are retested.
8. Evidence and outstanding limitations are documented.
Other applicable product, security and regulatory release requirements remain mandatory.
17.5 Defect record template
Field	Required information
Defect ID	Unique identifier
Screen or component	Affected product element
Functional module	Governing source
Platform	Actual platform
Device	Tested device
Build	Tested application version
Language	Arabic or English
Accessibility settings	Actual configuration
Assistive technology	Tool and version where applicable
Reproduction	Required steps
Expected result	Accessible behaviour
Actual result	Observed behaviour
Reference	Relevant criterion or Salona rule
Severity	P0–P3
Customer impact	Identified barrier
Evidence	Screenshot, recording or test output
Owner	Responsible person
Status	Open, fixed, retested or closed
Retest result	Actual verified result
A defect must not be marked closed solely because a developer has implemented a proposed correction.
17.6 Ownership
Responsibility	Owner role
Requirement approval	Product owner
Accessible journeys	UX designer
Visual accessibility	UI designer
Semantic implementation	Developer
Test execution	QA evaluator
Linguistic accuracy	Localization reviewer
Specialist evaluation	Accessibility specialist where necessary
Inclusive customer research	Customer research owner
A small founding team may combine responsibilities, but accountability must remain clear.
17.7 Regression testing
Product change	Required reevaluation
New screen	Applicable full review
Shared component change	Affected component uses
Colour change	Relevant contrast combinations
Typography change	Readability and enlargement
Booking logic change	Affected accessible journeys
Localization change	Language and direction
OS update	Relevant platform accessibility
Customer complaint	Actual reported barrier
New integration	Integration accessibility
Shared component defects should be corrected centrally.

18. Consolidated governing rules
18.1 Arabic and bilingual architecture
ID	Mandatory rule
AA-R01	Arabic is Salona's primary design language.
AA-R02	Arabic screens must be designed and evaluated first.
AA-R03	English must provide equivalent approved functionality.
AA-R04	Both languages must use shared components.
AA-R05	Approved language-specific typography must be used.
AA-R06	Interface strings must use centralized localization resources.
AA-R07	Natural equivalent wording takes precedence over literal translation.
AA-R08	Actual brand and personal identities must be preserved.
AA-R09	Explicit customer language preferences must be respected.
AA-R10	Language changes must preserve eligible customer context.
AA-R11	Language changes must not alter business functionality.
AA-R12	Missing translations must follow controlled fallback behaviour.
18.2 Direction and bidirectional behaviour
ID	Mandatory rule
AA-R13	Interface direction must follow the selected language.
AA-R14	Direction-dependent layout must use logical positioning.
AA-R15	Directional navigation icons must mirror appropriately.
AA-R16	Nondirectional icons must retain their intended appearance.
AA-R17	Photographs and brand assets must preserve orientation.
AA-R18	Numbers and identifiers must preserve exact sequences.
AA-R19	Mixed-language content must use appropriate bidirectional isolation.
AA-R20	Appointment presentation must preserve chronological meaning.
AA-R21	Language must not alter search ranking.
AA-R22	Maps must preserve geographical meaning.
AA-R23	Arabic shaping must remain correct.
AA-R24	Visual and assistive reading orders must remain meaningful.
18.3 Saudi localization
ID	Mandatory rule
AA-R25	Use the approved Saudi regional configuration.
AA-R26	Use consistent default numerical formatting.
AA-R27	Normalize supported Arabic numeral inputs.
AA-R28	Preserve actual monetary amounts and currency.
AA-R29	Follow official Saudi riyal symbol guidance.
AA-R30	Provide accessible currency fallback.
AA-R31	Preserve all applicable price qualifiers.
AA-R32	Use the Gregorian primary booking calendar.
AA-R33	Supporting Hijri information must remain accurate.
AA-R34	Appointment dates and times must remain unambiguous.
AA-R35	Display the applicable salon-local appointment time.
AA-R36	Normalize supported Saudi mobile formats.
AA-R37	Manual location selection must remain available.
AA-R38	Display verified branch locations and distances.
AA-R39	Use metric measurements.
AA-R40	Seasonal operating information must reflect actual schedules.
AA-R41	Cultural communication must remain natural and professional.
AA-R42	Localization must respect customer privacy.
18.4 Visual accessibility
ID	Mandatory rule
AA-R43	WCAG 2.2 AA is the approved web accessibility target.
AA-R44	Apply relevant text contrast requirements.
AA-R45	Apply relevant non-text contrast requirements.
AA-R46	Validate actual foreground and background combinations.
AA-R47	Essential information must remain readable.
AA-R48	Very light greys must not represent active essential text.
AA-R49	Semantic meaning must not depend on colour alone.
AA-R50	Functional boundaries must remain identifiable.
AA-R51	Focus indicators must remain visible.
AA-R52	Text enlargement must preserve essential functionality.
AA-R53	Essential pricing and booking information must remain complete.
AA-R54	Arabic text must preserve natural shaping.
AA-R55	Applicable reflow and text-spacing requirements must be satisfied.
AA-R56	Essential text over imagery requires verified contrast.
AA-R57	Disabled styling must represent genuinely inactive controls.
18.5 Interaction accessibility
ID	Mandatory rule
AA-R58	Visual and interactive dimensions must remain distinct where necessary.
AA-R59	Touch targets must follow approved platform standards.
AA-R60	Adjacent interaction areas must not create ambiguity.
AA-R61	Controls must expose meaningful accessible names.
AA-R62	Semantic roles must reflect actual functionality.
AA-R63	Relevant control states must be programmatically available.
AA-R64	Essential journeys must support applicable keyboard and assistive interaction.
AA-R65	Focus must be managed appropriately.
AA-R66	Essential functionality must provide applicable gesture alternatives.
AA-R67	Forms must have persistent accessible labels.
AA-R68	Validation errors must be associated with affected inputs.
AA-R69	Authentication must support applicable accessible mechanisms.
AA-R70	Meaningful images require appropriate alternatives.
AA-R71	Calendar controls must communicate actual date and availability.
AA-R72	System announcements must remain accurate and proportionate.
AA-R73	Important transaction information must remain accessible.
18.6 Inclusive design and verification
ID	Mandatory rule
AA-R74	Accessibility must be integrated throughout development.
AA-R75	Essential journeys require end-to-end accessibility testing.
AA-R76	Automated testing must be supplemented by manual evaluation.
AA-R77	Arabic and English require independent evaluation.
AA-R78	Representative supported devices must be tested.
AA-R79	Applicable assistive technologies must be evaluated.
AA-R80	Inclusive research must respect consent and privacy.
AA-R81	Accessibility must take precedence over decorative preferences.
AA-R82	Defect severity must reflect actual customer impact.
AA-R83	Release-blocking accessibility defects must be resolved.
AA-R84	Corrections must be retested.
AA-R85	Accessibility evaluation requires traceable evidence.
AA-R86	Shared component defects must be corrected centrally.
AA-R87	Product updates require appropriate regression testing.
AA-R88	AI-generated interfaces require equivalent quality verification.
AA-R89	Accessibility compliance must not be claimed without sufficient evidence.
AA-R90	Applicable functional and security requirements remain authoritative.
19. Prohibited design and implementation patterns
19.1 Arabic and localization
Prohibited pattern	Reason
English-first translation-only design	Produces unnatural Arabic experience
Duplicate Arabic and English business logic	Creates inconsistency
Hardcoded interface strings	Prevents consistent localization
Raw localization keys	Exposes implementation details
Literal translation that changes intended meaning	Reduces understanding
Invented Arabic brand names	Misrepresents businesses
Artificial Arabic letter spacing	Disrupts shaping
Essential untranslated commercial conditions	Prevents informed decisions
Language change resets booking	Unnecessary loss of progress
19.2 Direction and formatting
Prohibited pattern	Reason
Global horizontal interface mirroring	Reverses meaningful content
Reversing phone numbers	Changes actual information
Reversing booking identifiers	Incorrect reference
Mirroring photographs or logos	Misrepresents assets
Mirroring geographical maps	Incorrect physical meaning
Reversing business ranking by language	Changes intended discovery order
Ambiguous essential dates	Booking confusion
Invented seasonal schedules	Misrepresents availability
19.3 Visual accessibility
Prohibited pattern	Reason
Extremely light essential text	Poor readability
Colour-only status	Inaccessible meaning
Unidentifiable active controls	Interaction difficulty
Removing focus outline without replacement	Inaccessible focus
Fixed heights that conceal enlarged text	Content loss
Uncontrolled text overlays on imagery	Unreliable contrast
Disabled styling for active information	Misleading presentation
Clipped Arabic letters or diacritics	Reduced readability
19.4 Interaction accessibility
Prohibited pattern	Reason
Tiny active targets	Difficult activation
Ambiguous overlapping targets	Accidental actions
Unnamed icon buttons	Unclear purpose
Gesture-only essential functionality	Excludes alternative interaction
Placeholder-only ordinary form labels	Inadequate identification
Unnecessary restriction on OTP paste	Authentication barrier
Focus trapped behind modal	Incorrect interaction
Sticky controls hiding essential focus	Accessibility barrier
Excessive decorative announcements	Increased navigation effort
Separate accessibility mode required for basic use	Unnecessary fragmentation
19.5 Verification and governance
Prohibited pattern	Reason
Treating automated score as full conformance	Insufficient evidence
Approving accessibility based solely on visual design	Implementation unverified
Testing only English	Misses Arabic-specific barriers
Testing only one device	Insufficient coverage
Ignoring failed transactional accessibility	Commercial risk
Closing defects without retesting	Unverified correction
Claiming compliance without evidence	Unsupported representation
20. Consolidated acceptance audit
20.1 Arabic and localization
ID	Acceptance criterion
AA-QA01	Arabic is correctly established as the primary design experience.
AA-QA02	English provides equivalent approved functionality.
AA-QA03	Both languages use shared components.
AA-QA04	Approved IBM Plex typography is implemented.
AA-QA05	Arabic letter shaping and diacritics are correct.
AA-QA06	Interface content uses centralized localization resources.
AA-QA07	Approved terminology is consistent.
AA-QA08	Language switching preserves eligible context.
AA-QA09	Actual brand and customer content is preserved.
AA-QA10	Missing translation behaviour is controlled.
AA-QA11	Numerical formatting follows approved Saudi configuration.
AA-QA12	Saudi riyal presentation is verified.
AA-QA13	Pricing qualifiers remain complete.
AA-QA14	Date and time formatting is unambiguous.
AA-QA15	Actual appointment time zone is preserved.
AA-QA16	Saudi mobile normalization is correct.
AA-QA17	Manual location selection works.
AA-QA18	Seasonal operating information is accurate.
20.2 RTL and mixed content
ID	Acceptance criterion
AA-QA19	RTL and LTR direction is correctly established.
AA-QA20	Logical positioning is used appropriately.
AA-QA21	Directional icons mirror correctly.
AA-QA22	Nondirectional assets remain unchanged.
AA-QA23	Phone numbers and identifiers preserve sequence.
AA-QA24	Mixed-language text retains correct meaning.
AA-QA25	Calendars preserve chronological relationships.
AA-QA26	Appointment ordering remains chronological.
AA-QA27	Search ranking is preserved.
AA-QA28	Physical geography is preserved.
20.3 Visual accessibility
ID	Acceptance criterion
AA-QA29	Normal text meets applicable contrast requirements.
AA-QA30	Large text meets applicable contrast requirements.
AA-QA31	Essential non-text elements meet applicable contrast requirements.
AA-QA32	Neutral palette usage follows approved roles.
AA-QA33	Information does not depend on colour alone.
AA-QA34	Active controls remain visually identifiable.
AA-QA35	Input labels and placeholders remain readable.
AA-QA36	Focus indicators remain visible.
AA-QA37	Enlarged text preserves essential content.
AA-QA38	Applicable web reflow requirements are satisfied.
AA-QA39	Applicable text-spacing requirements are satisfied.
AA-QA40	Text over imagery maintains applicable contrast.
AA-QA41	Disabled styling is correctly applied.
AA-QA42	Colour vision accessibility is evaluated.
20.4 Interaction accessibility
ID	Acceptance criterion
AA-QA43	Touch targets meet approved platform standards.
AA-QA44	Compact controls retain accessible interaction areas.
AA-QA45	Interaction targets do not overlap ambiguously.
AA-QA46	Controls have meaningful accessible names.
AA-QA47	Roles and states reflect actual functionality.
AA-QA48	Assistive navigation follows meaningful order.
AA-QA49	Keyboard interaction supports essential journeys.
AA-QA50	Focus remains appropriately visible and accessible.
AA-QA51	Modals manage and restore focus.
AA-QA52	Forms provide persistent labels.
AA-QA53	Validation errors are programmatically associated.
AA-QA54	Authentication supports applicable accessible input mechanisms.
AA-QA55	Essential gestures have accessible alternatives.
AA-QA56	Image galleries support accessible navigation.
AA-QA57	Calendar controls expose actual date and state.
AA-QA58	Transactional announcements are accurate.
20.5 Testing and release
ID	Acceptance criterion
AA-QA59	Representative supported devices are tested.
AA-QA60	Arabic and English are independently evaluated.
AA-QA61	Relevant assistive technology testing is completed.
AA-QA62	Automated and manual evidence is recorded.
AA-QA63	Inclusive customer evaluation is completed as applicable.
AA-QA64	Critical booking journeys are independently operable.
AA-QA65	Commercial information is accessible.
AA-QA66	Unknown transaction outcomes have accessible recovery.
AA-QA67	Cancellation and rescheduling remain accessible.
AA-QA68	Release-blocking defects are resolved.
AA-QA69	Corrections are retested.
AA-QA70	Outstanding limitations are documented.
21. AI, designer and developer instructions
21.1 Mandatory screen design workflow
Step	Required activity
1	Identify approved functional screen and objective.
2	Establish natural Arabic content.
3	Design RTL hierarchy first.
4	Adapt shared components to English.
5	Apply approved typography and localization.
6	Validate selective mirroring.
7	Preserve numerical and commercial information.
8	Validate actual contrast combinations.
9	Establish accessible interaction targets.
10	Define component names, roles and states.
11	Establish keyboard and focus behaviour.
12	Support enlarged text and reduced motion.
13	Define appropriate gesture alternatives.
14	Validate forms and authentication.
15	Validate system states and transactional communication.
16	Identify relevant accessibility tests.
17	Document unresolved technical dependencies.
18	Complete implementation verification before release.
21.2 Required screen specification fields
Field	Required content
Screen ID	Approved identifier
Functional module	Governing specification
Arabic content	Approved wording
English content	Equivalent wording
Direction behaviour	RTL/LTR
Mixed-language rules	Applicable isolation
Localization keys	Centralized identifiers
Number formatting	Approved configuration
Date and time formatting	Applicable presentation
Text colour	Approved role and actual contrast
Visual control size	Approved component dimensions
Interactive size	Applicable platform target
Accessible name	Meaningful label
Semantic role	Actual function
State communication	Selected, expanded, disabled or relevant state
Focus order	Meaningful sequence
Enlarged text	Adaptation behaviour
Reduced motion	Applicable alternative
Gesture alternative	Where required
Error and outcome communication	Approved system states
Accessibility tests	Applicable scenarios
Technical dependencies	Outstanding implementation requirements
21.3 AI implementation restrictions
AI systems must not independently:
* Change the approved primary language.
* Create separate Arabic business logic.
* Replace approved typography.
* Invent translation terminology inconsistently.
* Reverse numerical strings.
* Redesign official currency assets.
* Introduce unsupported Hijri conversion assumptions.
* Invent addresses or salon operating hours.
* Use inaccessible colours to achieve visual minimalism.
* Restrict accessible text enlargement.
* Remove essential keyboard interaction.
* Create unnamed functional icons.
* Introduce exclusive gesture interactions.
* Alter approved authentication security.
* Misrepresent booking or financial information.
* Claim accessibility implementation or compliance without actual evidence.
Unresolved implementation questions must be documented rather than converted into unsupported permanent product decisions.

22. External reference register
The following sources support applicable internationalization, Saudi localization and accessibility guidance.
Reference	Application
W3C WCAG 2.2	Web accessibility requirements
W3C WCAG Understanding Documents	Interpretation of individual criteria
W3C Internationalization guidance	RTL and bidirectional text
W3C ARIA Authoring Practices	Accessible component behaviour
W3C Accessibility Evaluation guidance	Evaluation methodology
Apple Human Interface Guidelines	Native interface direction and accessibility
Apple Accessibility Testing guidance	iOS evaluation
Android Accessibility guidance	Android implementation and evaluation
Unicode CLDR	Regional locale and calendar conventions
Saudi Central Bank	Official Saudi riyal symbol guidance
CST National Numbering Plan	Saudi telephone numbering
Saudi Post / SPL National Address	Address structure
These references distinguish external standards and guidance from internal Salona design decisions.

23. Decision register
23.1 Approved design systems
Reference	System	Status
AA-01	Native Arabic Experience System	Approved
AA-02	Direction-Aware Interface System	Approved
AA-03	Saudi-Native Localization System	Approved
AA-04	Accessible Visual Minimalism System	Approved
AA-05	Accessible Interaction System	Approved
AA-06	Inclusive Design and Verification System	Approved
23.2 Consolidated design decisions
Subject	Approved direction
Primary language	Arabic
Secondary language	English
First-launch default	Arabic
Component library	Shared
Typography	Approved IBM Plex families
Direction	Native RTL and LTR
Mirroring	Selective and meaning-aware
Numbers	0–9 by default
Currency	Official Saudi riyal symbol
Currency fallback	ر.س / SAR
Calendar	Gregorian
Hijri	Contextual supporting information
Week starts	Sunday
Time	12-hour default
Time zone	Asia/Riyadh
Telephone	+966 default
Location	City and neighbourhood
Distance	Metric
Seasonal operation	Actual salon schedule
Accessibility baseline	WCAG 2.2 AA for web
Visual identity	Existing approved palette retained
Secondary text on grey	#525252
Compact controls	Retained
iOS interaction target	44 × 44 pt
Android interaction target	48 × 48 dp
Web interaction target	Prefer 48 × 48 CSS px
Assistive technology	Supported as applicable
Gesture alternatives	Required where applicable
Accessibility testing	Automated, manual, assistive and inclusive
Defect severity	P0–P3
Critical accessibility failures	Release-blocking
Compliance claims	Evidence required
23.3 Outstanding implementation validation
Subject	Required verification
Arabic first-launch configuration	Actual application behaviour
Language preference persistence	Supported storage and synchronization
IBM Plex fonts	Actual rendering and accessibility scaling
RTL direction	Representative native and web environments
Mixed-language text	Actual bidirectional rendering
Saudi riyal symbol	Official asset or supported glyph
Currency accessibility	Assistive pronunciation
Number formatting	Platform locale behaviour
Calendar implementation	Gregorian dates and optional Hijri accuracy
Time-zone handling	Authoritative appointment storage and display
Saudi mobile input	Authentication policy and number validation
Address information	Verified location data
Seasonal operating hours	Actual scheduling integration
Contrast	Production colours and component states
Text enlargement	Actual supported accessibility settings
Touch targets	Real implemented interaction bounds
Screen readers	Complete customer journeys
Keyboard	Supported platform navigation
Voice and switch interaction	Applicable system services
Authentication accessibility	Actual OTP and security behaviour
Calendar accessibility	Complete interaction testing
Transactional communication	Authoritative system integration
Production component APIs	Existing codebase reconciliation
Accessibility testing coverage	Actual devices and builds
Inclusive customer research	Representative participant evaluation
Compliance	Appropriate documented verification
Approval of this chapter establishes design direction and release expectations.
It does not establish completed production implementation, verified accessibility compliance or confirmed support for every proposed technical capability.

24. Final governing statement
Salona must feel native to Arabic-speaking customers and provide an equally functional English experience.
Arabic must influence the original design rather than be applied afterward.
Direction must preserve meaning.
Localization must preserve numerical, geographical and commercial accuracy.
Accessibility must preserve independence.
Customers must be able to understand services, pricing, appointments, contractual conditions and transactional outcomes without unnecessary barriers.
The product must remain compact and visually restrained by default, while adapting to legitimate accessibility needs.
Every essential accessibility requirement must be verified through appropriate evidence before release.
Native Arabic. Accurate localization. Accessible interaction. Verified quality.
End of Chapter 08: Arabic & Accessibility.