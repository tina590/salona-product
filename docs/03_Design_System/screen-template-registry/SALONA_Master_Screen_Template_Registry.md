# SALONA Master Screen Template Registry

Version 1.0.0, 2026-12-14. Registry REG-05. Subject to final product owner approval.
References: Ch01 §6, Ch04 (Proposed), Ch05, Ch06, Ch07, Ch08, Ch09, Ch10 §8–10, §23 · REG-01 Colour v1.1.0 (approved) · REG-02 Typography v1.0.0 · REG-03 Tokens v1.0.0 · REG-04 Components v1.0.0 (pending approval).
Template IDs use the prefix **TP** with the brief's numbers (brief ST-01–ST-16 kept as aliases; decision SR-D01).
Application implementation and test evidence: **not available** (SR-D11). Nothing in this registry is marked passed.

## 1. What this registry is
Three levels stay separate:

| Level | Registry | Example |
|---|---|---|
| Component | REG-04 | CL-03 Service row |
| Screen template | REG-05 (this file) | TP-07 Focused selection |
| Functional screen | Functional Blueprint (not yet available) | SCR-BOOK-SERVICES, the actual service selection screen |

A template fixes regions, layout, component slots, hierarchy and state coverage. It does not set business rules, booking steps, prices or policies. Templates govern structure without forcing unrelated content into identical compositions (Ch10 §10.8).

## 2. Reconciliation with approved structures
REG-05 does not replace anything approved. It extends:
- **Ch06 §4.1 screen classes SH-01–06** (kept as each template's classification, and as REG-04 C09 components).
- **Ch10 §10.8 shared templates** (9 named templates; each maps to one TP template below).
- **The 12 Design Center templates** already published in the ScreenTemplates card (all kept; see SALONA_Existing_Screen_Reconciliation.md).
- **Ch06 §4.8 screen IDs** (all 12 kept unchanged).

| ID | Brief ID | Template | Arabic | Family | Ch06 class | Ch10 §10.8 | Existing DC template | Header | Nav | Density | Action | Basis |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| TP-01 | ST-01 | Root discovery | الاكتشاف الرئيسي | Discovery | SH-01 Root | — | Homepage | HD-01 | Visible | Medium | — | Derived from approved chapters |
| TP-02 | ST-02 | Search and exploration | البحث والاستكشاف | Discovery | SH-01 Root (Explore) / SH-02 Collection (results) | Collection (search) | Search results | HD-02 | Visible on Explore | Medium–high | — | Derived from approved chapters |
| TP-03 | ST-03 | Collection | القائمة | Collection | SH-02 Collection | Collection | Collection | HD-03 | Context-dependent | Medium–high / High | — | Derived from approved chapters |
| TP-04 | ST-04 | Entity profile | ملف الجهة | Entity | SH-03 Entity | Entity | Entity profile | HD-04 | Context-dependent | Medium | PA-04 | Derived from approved chapters |
| TP-05 | ST-05 | Authentication | تسجيل الدخول | Task | SH-04 Task | — | Authentication | HD-05 | Hidden | Low | PA-02 | Derived from approved chapters |
| TP-06 | ST-06 | Standard form | نموذج قياسي | Task | SH-04 Task / SH-06 Supporting | Form | Form | HD-03 | Context-dependent | Low–medium (SR-D08) | PA-02 | Derived from approved chapters |
| TP-07 | ST-07 | Focused selection | اختيار مركّز | Booking task | SH-04 Task | Focused selection | Service selection | HD-05 | Hidden (replaced by the action footer) | High (services) / Medium–high (specialists) | PA-04 | Derived from approved chapters |
| TP-08 | ST-08 | Configuration | إعداد الخدمة | Booking task | SH-04 Task (conditional stage) | Focused selection / Temporary interface | — (new) | HD-05 when shown as a step; OV-02 sheet title when temporary | Hidden | Medium | PA-04 | New structure proposed from approved rules |
| TP-09 | ST-09 | Scheduling | اختيار الموعد | Booking task | SH-04 Task | Focused selection (appointment) | Appointment selection | HD-05 | Hidden | High | PA-04 | Derived from approved chapters |
| TP-10 | ST-10 | Transaction review | مراجعة الحجز | Booking task | SH-04 Task | Transaction review | Booking review | HD-05 | Hidden | Medium–high | PA-06 | Derived from approved chapters |
| TP-11 | ST-11 | Transaction outcome | نتيجة الحجز | Outcome | SH-05 Outcome | Outcome | Confirmation | None | Hidden | Low | PA-05 | Derived from approved chapters |
| TP-12 | ST-12 | Booking management | إدارة الحجوزات | Management | SH-01 Root (Bookings) / SH-03 Entity (booking details) | Collection (booking history) | — (Collection + Entity) | HD-02 | Visible on root | Medium–high (upcoming) / High (history) | PA-05 | New structure proposed from approved rules |
| TP-13 | ST-13 | Account and settings | الحساب والإعدادات | Account | SH-01 Root (Account) / SH-06 Supporting (settings) | Settings | Settings | HD-02 | Visible on root | High | PA-01 | Derived from approved chapters |
| TP-14 | ST-14 | Supporting content | محتوى مساند | Supporting | SH-06 Supporting | Supporting content | Supporting information | HD-03 | Context-dependent | Medium | PA-01 | Derived from approved chapters |
| TP-15 | ST-15 | Temporary interface | واجهة مؤقتة | Temporary | Not a destination (Ch06 §4.1) | Temporary interface | — | Sheet or dialog title with close | Underlying context kept | Medium | PA-05 | Derived from approved chapters |
| TP-16 | ST-16 | System recovery | الاستعادة | System | Screen-level state EP-03 (not a destination) | — | — | HD-03 with a meaningful fallback back target | Context-dependent | Low | PA-05 | New structure proposed from approved rules |

## 3. Universal screen shell
Every destination is built from one shell. Regions stack in this order; a template switches each region on, off or conditional (SALONA_Screen_Anatomy_Registry.md).

| Layer | Region | Rule | Tokens |
|---|---|---|---|
| 1 | Safe area top | Respect device inset, never hardcode | `safe-area.top` env(safe-area-inset-top, 0px) |
| 2 | RG-01 Header | Fixed; no elevation; title not duplicated in content | `nav.header.height` 52px |
| 3 | RG-02 Context | Under the header; may pin | `context.padding` 12px |
| 4 | Scroll body: RG-03…RG-09 | One vertical scroll; horizontal scroll only inside collections | `layout.margin.standard` 16px, `space.section` 24px |
| 5 | RG-10 Action | Inline, end-of-content or sticky footer | `footer.padding-top` 12px, `footer.padding-bottom` calc(12px + env(safe-area-inset-bottom, 0px)) |
| 6 | RG-11 Navigation | Bottom nav where Ch06 §3.9 allows; replaced by a sticky action in focused tasks | `nav.bottom.height` 60px |
| 7 | Safe area bottom | Included in footer or nav padding | `safe-area.bottom` env(safe-area-inset-bottom, 0px) |
| 8 | RG-12 Overlay | Above everything; keeps the underlying context | `layer.overlay` 400, `layer.modal` 500 |

Content width: the scroll body is centred and capped at the template's max width token from 600 wide (REG-03 layout.content.*).
Keyboard: focused fields scroll into view with `focus.scroll-clearance` 16px; sticky actions sit above the keyboard; the keyboard is not restored automatically (Ch06 §7.4).

## 4. Header variants (Ch06 §3.7–3.8, REG-04 CR-NV-01)
| Variant | Name | Content | Used by |
|---|---|---|---|
| HD-01 | Home | Location, notifications, shortcuts | TP-01 |
| HD-02 | Primary destination | Page title (page-title 24/34/600) | TP-02 Explore root, TP-12 Bookings root, TP-13 Account root |
| HD-03 | Child | Back + compact title (nav-title 18/26/600) | TP-03, TP-06, TP-13 children, TP-14, TP-16 |
| HD-04 | Contextual | Back, entity title, entity actions | TP-02 search results, TP-04, TP-12 booking details |
| HD-05 | Focused task | Task title with back or exit (distinct behaviours) | TP-05, TP-07, TP-08, TP-09, TP-10 |
| — | No header: dedicated outcome layout | Outcome uses its own completion layout (Ch06 §3.9, FB-05) | TP-11 |

Height 52 (48–56), compact title 18/600, page title 24/600, nav icon 24, actions 8–12 apart, no elevation. Back رجوع and close إغلاق have distinct behaviours (Ch06 §4.6). White headers only; no decorative panels (owner preference, 2026-12-14).

## 5. Content region types
| ID | Type | Use | Components | Tokens |
|---|---|---|---|---|
| CT-01 | Vertical list | Repeated rows separated by dividers | CL-02, CL-03, CL-05, CL-08, CL-09, CL-10, CL-11 | list-row.*, service-row.*, space.group.compact |
| CT-02 | Horizontal collection | Scrollable row of cards inside a titled section | CL-01, CL-04, CL-06 | salon.*, space.group.standard |
| CT-03 | Responsive grid | Cards in columns from 4/8/12-column grid; min column 160 (provisional) | CL-01 | grid.columns.*, layout.gutter.*, layout.discovery.min-column |
| CT-04 | Sectioned profile | Titled sections in the approved profile order | CL-03, CL-05, CL-09, CL-14, CR-CT-01 | space.section, space.section-major |
| CT-05 | Form stack | One column of labelled fields with helper and error text | IN-01…IN-10, SL-06 | space.form.field-gap, layout.content.form |
| CT-06 | Selection list | Single or multiple choice between eligible options with visible selected state and check mark | CL-03, CL-05, CL-15, SL-06, SL-07 | list-row.*, border.selected |
| CT-07 | Scheduling | Date strip and time-slot grid on one screen where practical | SL-10, IN-09, IN-10 | date-tile.*, time-slot.* |
| CT-08 | Summary | Grouped read-only sections, each with its own edit action | CL-12, CL-14, CR-TX-02, BT-04 | space.section |
| CT-09 | Reading document | Long text at a readable measure | CL-14, OV-01 | layout.content.reading |
| CT-10 | Status block | Outcome or recovery message with status and next action | CR-SS-01…04, SL-04 | space.section-major |
| CT-11 | Settings groups | Grouped settings rows with toggles and links | CL-11, SL-08 | list-row.* |

## 6. Primary action regions
| ID | Region | Rule | Components | Source |
|---|---|---|---|---|
| PA-01 | Inline action | Action inside the content flow (expand, view all, edit section) | BT-02, BT-03, BT-04 | Ch05 §4; Ch06 §4.6 |
| PA-02 | Full-width action | Full-width primary at the end of a short task; stays visible above the keyboard | BT-01 | Ch05 §4; footer.margin-inline |
| PA-03 | Sticky action | Fixed footer with one primary action; content scrolls behind with clearance | BT-01, CR-TX-01 | footer.*, safe-area.footer, layer.sticky |
| PA-04 | Commercial summary + action | Sticky footer showing selection count, total with qualifier and the next step | CR-TX-01, CR-TX-02 | Ch09 §8.4, §9.2; footer.* |
| PA-05 | Primary + supporting group | One filled primary with secondary or text actions; one filled action per view | BT-01, BT-02, BT-04, BT-05, BT-06 | Ch05 §4; REG-01 one-fill rule |
| PA-06 | Confirmation | Final commitment: total and qualifier, الدفع في الصالون, booking-model label (تأكيد الحجز or إرسال طلب الحجز), no extra confirmation dialog | CR-TX-01, CR-TX-02, BT-01 | Ch09 §9.4–9.5, §10.1; Ch06 §5.14 |

Booking labels (Ch09 §10.1): **تأكيد الحجز** for instant booking, **إرسال طلب الحجز** for request-based booking. Payment: **الدفع في الصالون**; no card entry or deposit unless separately approved (Ch09 §9.5).

## 7. Density (Ch01 §6.1–6.2)
| ID | Level | Character | Examples |
|---|---|---|---|
| DN-L | Low | One task, generous spacing | Authentication, OTP, booking confirmation |
| DN-M | Medium | Salona default | Homepage, salon, specialist and service profiles |
| DN-H | High | Scannable rows, compact controls | Service list, date and time selection, booking history, notifications, settings |

## 8. Template specifications

### TP-01 Root discovery · الاكتشاف الرئيسي
*Brief ID ST-01 · Discovery · SH-01 Root · Derived from approved chapters · Proposed in REG-05 v1.0.0 (awaiting owner approval)*

**Purpose.** Start point for discovery and returning-customer shortcuts. Leads to search, nearby salons and the customer's own upcoming booking.

| Field | Specification |
|---|---|
| Modules | Home |
| Presentation mode (Ch06 §3.10) | Browsing |
| Ch10 §10.8 template | — |
| Existing Design Center template | Homepage |
| Header | HD-01 |
| Bottom navigation | Visible |
| Density | Medium |
| Max content width | `layout.content.wide` 1200px |
| Margins / grid | `--layout-margin` (12 below 360, 16, 24 from 600, 32 from 1200) · grid 4/8/12 · gutters 12/16/24 |
| Section spacing | `space.section` 24px · major `space.section-major` 32px |
| Scroll | Vertical page scroll; horizontal collections inside sections |
| Safe area / keyboard | Insets from env(); action above keyboard; focused field clearance `focus.scroll-clearance` 16px |
| Regions | Header Required; Context Conditional; Discovery Required; Content Required; Supporting Optional; Feedback Conditional; Navigation Required; Overlay Conditional |
| Content types | CT-02, CT-03, CT-01 |
| Action region | — |
| Required components | CR-NV-01 Header, IN-02 Search input, CL-01 Salon discovery card, CR-NV-02 Bottom navigation |
| Optional components | CL-04 Service category, CL-07 Upcoming booking card, CR-CT-01 Rating summary, CR-TX-02 Price display, CL-13 Promotional card, BT-07 Icon action |
| Conditional components | CL-14 Contextual information container, SL-05 Numerical badge, LD-04 Image skeleton, LD-05 List skeleton, CR-SS-01 Empty state, CR-SS-02 Error and recovery state, OV-02 Bottom sheet |
| Applicable states | default, loading, partial, empty, retrieval failure, recovery |
| Screens | SCR-HOME |
| Journeys (Ch06 §5.15) | Nearby discovery |
| Sources | Ch06 §3.3, §3.7 HD-01, §3.9, §4.2, §7.7; Ch09 §5.2, §11.5–11.7; Ch01 §6.2 |
| Implementation | Unknown (no app access) |
| Verification | Not run |

**Information hierarchy.** Search entry → Upcoming appointment preview (when one exists) → Unfinished booking continuation أكملي حجزك (when an eligible draft exists) → Nearby salons → Discovery collections → Recently viewed and favourites shortcut. Exact section order follows the approved homepage specification (not yet available, SR-D10).

**Interaction.**
- Search field opens Explore search (Ch06 §3.3)
- Card opens the canonical salon profile (Ch06 §4.3)
- Continuation shows the draft is not confirmed (Ch06 §7.7)
- No intrusive promotional pop-ups

**Localisation.**
- Header and collections mirror in RTL; horizontal collections start at the inline start
- Distance and prices use Ch08 numerals and ر.س placement

**Accessibility.**
- One h1 (screen name, can be visually hidden when HD-01 shows location)
- Sections are landmarks with headings
- Carousels are lists with visible scroll affordance; not auto-advancing

**Acceptance criteria** (status: Not run).
- [ ] Bottom navigation visible with الرئيسية active
- [ ] No peach header panel or decorative arches (owner preference)
- [ ] Every listing shows identity, price with qualifier, location, rating and count (Ch09 §7.1)
- [ ] Continuation component only when an eligible draft exists

**Scenarios.** NS-01, NS-03, NS-07, NS-28, NS-29 (Ch06 §14).

### TP-02 Search and exploration · البحث والاستكشاف
*Brief ID ST-02 · Discovery · SH-01 Root (Explore) / SH-02 Collection (results) · Derived from approved chapters · Proposed in REG-05 v1.0.0 (awaiting owner approval)*

**Purpose.** Find salons and services by query, category, filter and sort, and compare them in consistent listings.

| Field | Specification |
|---|---|
| Modules | Explore |
| Presentation mode (Ch06 §3.10) | Browsing |
| Ch10 §10.8 template | Collection (search) |
| Existing Design Center template | Search results |
| Header | HD-02 (Explore root) / HD-04 (results with query) |
| Bottom navigation | Visible on Explore; visible where appropriate on results |
| Density | Medium–high |
| Max content width | `layout.content.wide` 1200px |
| Margins / grid | `--layout-margin` (12 below 360, 16, 24 from 600, 32 from 1200) · grid 4/8/12 · gutters 12/16/24 |
| Section spacing | `space.section` 24px · major `space.section-major` 32px |
| Scroll | Vertical results; discovery controls may stay pinned under the header |
| Safe area / keyboard | Insets from env(); action above keyboard; focused field clearance `focus.scroll-clearance` 16px |
| Regions | Header Required; Context Conditional; Discovery Required; Content Required; Supporting Optional; Feedback Conditional; Navigation Required; Overlay Conditional |
| Content types | CT-01, CT-03 |
| Action region | — |
| Required components | CR-NV-01 Header, IN-02 Search input, CL-02 Salon search result, CR-NV-02 Bottom navigation |
| Optional components | CL-04 Service category, SL-01 Filter chip, SL-02 Selected chip, SL-03 Removable chip, CR-CT-01 Rating summary, CR-TX-02 Price display |
| Conditional components | LD-05 List skeleton, CR-SS-01 Empty state, CR-SS-02 Error and recovery state, OV-02 Bottom sheet, OV-04 Popover |
| Applicable states | default, loading, partial, empty, selected, retrieval failure, recovery |
| Screens | SCR-EXPLORE, SCR-SEARCH |
| Journeys (Ch06 §5.15) | Service search, Salon comparison |
| Sources | Ch06 §3.3, §3.9, §4.2, §7.4–7.5; Ch09 §5.3–5.5, §6, §7.1–7.3; Ch01 §6.2 |
| Implementation | Unknown (no app access) |
| Verification | Not run |

**Information hierarchy.** Query and applied filters → Result count and sort → Results with comparable information: service, price, qualifier, duration, location, rating, count, availability. A service-specific search shows the matching service price, not a salon-wide starting price (Ch09 §7.1).

**Interaction.**
- Filters open in a bottom sheet (TP-15) and preserve query
- Returning from a profile restores query, filters, sort and scroll (Ch06 §7.4)
- Map view only where supported (Ch06 §4.2, not specified here)

**Localisation.**
- Query text keeps its own direction (bidi isolation)
- Chip order follows reading direction

**Accessibility.**
- Result count announced politely after changes
- Filter chips expose selected state and check mark
- Sort and filter reachable without gestures

**Acceptance criteria** (status: Not run).
- [ ] Search results reuse CL-02, not a new card
- [ ] Applied filters visible and removable
- [ ] No-results state offers a way to broaden the search

**Scenarios.** NS-02, NS-04, NS-05, NS-06, NS-07 (Ch06 §14).

### TP-03 Collection · القائمة
*Brief ID ST-03 · Collection · SH-02 Collection · Derived from approved chapters · Proposed in REG-05 v1.0.0 (awaiting owner approval)*

**Purpose.** A list of items of one kind: favourites, notifications, reviews or booking history.

| Field | Specification |
|---|---|
| Modules | Account, Bookings, Explore |
| Presentation mode (Ch06 §3.10) | Contextual |
| Ch10 §10.8 template | Collection |
| Existing Design Center template | Collection |
| Header | HD-03 (child) or HD-02 when the collection is a primary destination |
| Bottom navigation | Context-dependent |
| Density | Medium–high / High |
| Max content width | `layout.content.booking` 640px |
| Margins / grid | `--layout-margin` (12 below 360, 16, 24 from 600, 32 from 1200) · grid 4/8/12 · gutters 12/16/24 |
| Section spacing | `space.section` 24px · major `space.section-major` 32px |
| Scroll | Vertical list; paging or incremental loading |
| Safe area / keyboard | Insets from env(); action above keyboard; focused field clearance `focus.scroll-clearance` 16px |
| Regions | Header Required; Context Conditional; Discovery Optional; Content Required; Supporting Optional; Feedback Conditional; Navigation Conditional; Overlay Conditional |
| Content types | CT-01 |
| Action region | — |
| Required components | CR-NV-01 Header |
| Optional components | SL-01 Filter chip, SL-09 Segmented control, SL-05 Numerical badge, CR-FD-02 Divider |
| Conditional components | CL-02 Salon search result, CL-08 Previous booking row, CL-09 Review row, CL-10 Notification row, LD-05 List skeleton, CR-SS-01 Empty state, CR-SS-02 Error and recovery state, OV-05 Toast, OV-06 Snackbar |
| Applicable states | default, loading, partial, empty, retrieval failure, recovery |
| Screens | SCR-FAVOURITES, SCR-NOTIFICATIONS |
| Journeys (Ch06 §5.15) | Favourite management |
| Sources | Ch10 §10.8 Collection; Ch06 §4.1, §4.2; Ch09 §11.8, §14.3; Ch01 §6.2 |
| Implementation | Unknown (no app access) |
| Verification | Not run |

**Information hierarchy.** Collection title and count → Optional segment or filter → Items, most relevant first. Item component depends on content: CL-02 favourites, CL-10 notifications, CL-09 reviews, CL-08 booking history.

**Interaction.**
- Removing a favourite is direct and reversible with undo snackbar (Ch06 §5.15)
- Items open their canonical destination

**Localisation.**
- Dates and times in salon-local time, Ch08 formats

**Accessibility.**
- List semantics with item count
- Undo reachable by keyboard and screen reader before it times out

**Acceptance criteria** (status: Not run).
- [ ] One item component per collection
- [ ] Empty state names what is missing and how to add it

**Scenarios.** NS-07, NS-34 (Ch06 §14).

### TP-04 Entity profile · ملف الجهة
*Brief ID ST-04 · Entity · SH-03 Entity · Derived from approved chapters · Proposed in REG-05 v1.0.0 (awaiting owner approval)*

**Purpose.** Canonical profile of a salon, specialist or service. Each destination has one implementation reused from every entry point.

| Field | Specification |
|---|---|
| Modules | Explore, Home |
| Presentation mode (Ch06 §3.10) | Contextual |
| Ch10 §10.8 template | Entity |
| Existing Design Center template | Entity profile |
| Header | HD-04 (back, entity title, favourite/share) — existing template used HD-03 (SR-D05) |
| Bottom navigation | Context-dependent; hidden while the sticky booking action shows (SR-D04) |
| Density | Medium |
| Max content width | `layout.content.booking` 640px |
| Margins / grid | `--layout-margin` (12 below 360, 16, 24 from 600, 32 from 1200) · grid 4/8/12 · gutters 12/16/24 |
| Section spacing | `space.section` 24px · major `space.section-major` 32px |
| Scroll | Vertical sectioned scroll; header title appears after the identity block scrolls away |
| Safe area / keyboard | Insets from env(); action above keyboard; focused field clearance `focus.scroll-clearance` 16px |
| Regions | Header Required; Context Conditional; Content Required; Selection Conditional; Configuration Conditional; Commercial Conditional; Supporting Required; Feedback Conditional; Action Conditional; Navigation Conditional; Overlay Conditional |
| Content types | CT-04, CT-01, CT-02 |
| Action region | PA-04 |
| Required components | CR-NV-01 Header, CR-CT-01 Rating summary, CL-03 Service row |
| Optional components | CL-04 Service category, CL-05 Specialist row, CL-06 Specialist gallery item, CL-09 Review row, CL-14 Contextual information container, OV-01 Inline expansion, CR-FD-02 Divider |
| Conditional components | CR-TX-01 Sticky booking action, CR-TX-02 Price display, LD-03 Text skeleton, LD-04 Image skeleton, CR-SS-01 Empty state, CR-SS-02 Error and recovery state, OV-02 Bottom sheet, OV-07 Full-screen modal, CR-NV-02 Bottom navigation |
| Applicable states | default, loading, partial, empty, selected, disabled, retrieval failure, recovery |
| Screens | SCR-SALON, SCR-SERVICE, SCR-SPECIALIST |
| Journeys (Ch06 §5.15) | Nearby discovery, Service search, Salon evaluation, Service selection |
| Sources | Ch10 §10.8 Entity; Ch06 §4.3 canonical destinations, §3.7 HD-04; Ch09 §7.4–7.7; Ch01 §6.2 |
| Implementation | Unknown (no app access) |
| Verification | Not run |

**Information hierarchy.** Identity (name, branch, verification) → Photography → Rating and location → Services with price, qualifier and duration → Specialists → Availability → Reviews → Working hours, facilities, policies → Address and contact. The approved salon profile module sets the final section sequence (Ch09 §7.6).

**Interaction.**
- Adding a service shows the sticky commercial action with count and total
- Gallery opens full-screen (OV-07) with nav hidden
- Expand descriptions inline (OV-01)

**Localisation.**
- Mixed Latin brand names isolated
- Working hours with Arabic day names and salon-local time

**Accessibility.**
- Each section has a heading for rotor navigation
- Images have meaningful alt text or are decorative
- Sticky action never covers the last item (focus.scroll-clearance)

**Acceptance criteria** (status: Not run).
- [ ] Same profile from Home, Explore and deep link (NS-03, NS-04, NS-08)
- [ ] Price qualifiers never hidden
- [ ] No reviews state handled without fake ratings

**Scenarios.** NS-03, NS-04, NS-08, NS-10 (Ch06 §14).

### TP-05 Authentication · تسجيل الدخول
*Brief ID ST-05 · Task · SH-04 Task · Derived from approved chapters · Proposed in REG-05 v1.0.0 (awaiting owner approval)*

**Purpose.** Verify the customer's mobile number when a protected action needs it, then return to the stage they came from.

| Field | Specification |
|---|---|
| Modules | Account, Booking |
| Presentation mode (Ch06 §3.10) | Focused task |
| Ch10 §10.8 template | — |
| Existing Design Center template | Authentication |
| Header | HD-05 (close or back; distinct behaviours) |
| Bottom navigation | Hidden |
| Density | Low |
| Max content width | `layout.content.auth` 480px |
| Margins / grid | `--layout-margin` (12 below 360, 16, 24 from 600, 32 from 1200) · grid 4/8/12 · gutters 12/16/24 |
| Section spacing | `space.section` 24px · major `space.section-major` 32px |
| Scroll | Usually fits; scrolls when keyboard and enlarged text need it |
| Safe area / keyboard | Insets from env(); action above keyboard; focused field clearance `focus.scroll-clearance` 16px |
| Regions | Header Required; Context Conditional; Content Required; Supporting Optional; Feedback Conditional; Action Required; Navigation Prohibited |
| Content types | CT-05 |
| Action region | PA-02 |
| Required components | CR-NV-01 Header, IN-03 Phone number input, BT-01 Primary button |
| Optional components | BT-04 Text action, CL-14 Contextual information container |
| Conditional components | IN-04 OTP input, LD-02 Button loading indicator, CR-SS-02 Error and recovery state, OV-05 Toast |
| Applicable states | default, disabled, validation error, retrieval failure, processing, verified success, verified failure, recovery |
| Screens | SCR-AUTH, SCR-OTP |
| Journeys (Ch06 §5.15) | Booking submission |
| Sources | Ch06 §3.9 (nav hidden), §5.5–5.6; Ch09 §4.7; Ch05 IN-03/IN-04; Ch01 §6.2 (Low) |
| Implementation | Unknown (no app access) |
| Verification | Not run |

**Information hierarchy.** Why sign-in is needed now (context) → Mobile number with +966 default → Primary continue action → Terms and privacy reference. OTP step reuses this template with IN-04.

**Interaction.**
- Return to the valid booking stage after verification; never auto-submit (Ch06 §5.6)
- Resend code is a text action with countdown
- Paste and SMS autofill supported for OTP

**Localisation.**
- Phone number and OTP digits always LTR inside RTL layout
- Country code fixed at +966 by default and editable

**Accessibility.**
- Field labels persist (not placeholder-only)
- Errors announced and tied to the field
- OTP is one accessible group, not six unlabeled boxes

**Acceptance criteria** (status: Not run).
- [ ] No onboarding questionnaire (brief §47)
- [ ] Guest browsing never forced through this screen (Ch06 §5.5)
- [ ] Interrupted sign-in resumes the booking (FX-11)

**Scenarios.** NS-09, NS-16, NS-31, NS-32 (Ch06 §14).

### TP-06 Standard form · نموذج قياسي
*Brief ID ST-06 · Task · SH-04 Task / SH-06 Supporting · Derived from approved chapters · Proposed in REG-05 v1.0.0 (awaiting owner approval)*

**Purpose.** Enter or edit information in one form: profile details, review submission, contact details.

| Field | Specification |
|---|---|
| Modules | Account, Bookings |
| Presentation mode (Ch06 §3.10) | Focused task |
| Ch10 §10.8 template | Form |
| Existing Design Center template | Form |
| Header | HD-03 (back) or HD-05 inside a task |
| Bottom navigation | Context-dependent |
| Density | Low–medium (SR-D08) |
| Max content width | `layout.content.form` 560px |
| Margins / grid | `--layout-margin` (12 below 360, 16, 24 from 600, 32 from 1200) · grid 4/8/12 · gutters 12/16/24 |
| Section spacing | `space.section` 24px · major `space.section-major` 32px |
| Scroll | Vertical; focused field scrolls into view above keyboard |
| Safe area / keyboard | Insets from env(); action above keyboard; focused field clearance `focus.scroll-clearance` 16px |
| Regions | Header Required; Context Optional; Content Required; Supporting Optional; Feedback Conditional; Action Required; Navigation Conditional; Overlay Conditional |
| Content types | CT-05 |
| Action region | PA-02 |
| Required components | CR-NV-01 Header, IN-01 Standard text input, BT-01 Primary button |
| Optional components | IN-03 Phone number input, IN-05 Email input, IN-06 Numeric input, IN-07 Multiline text input, IN-08 Selection field, IN-09 Date input, SL-06 Checkbox, SL-07 Radio button, BT-02 Secondary button |
| Conditional components | LD-02 Button loading indicator, CR-SS-02 Error and recovery state, OV-03 Modal dialog, OV-05 Toast, IN-12 File and image input, LD-06 Determinate progress indicator |
| Applicable states | default, loading, selected, disabled, validation error, retrieval failure, processing, verified success, verified failure, recovery |
| Screens | SCR-REVIEW-SUBMIT, SCR-PROFILE-EDIT |
| Journeys (Ch06 §5.15) | Review submission |
| Sources | Ch10 §10.8 Form; Ch06 §5.10–5.11, §7.14; Ch05 §5 inputs |
| Implementation | Unknown (no app access) |
| Verification | Not run |

**Information hierarchy.** Form purpose → Fields in task order with labels and helper text → Save or submit. Reuse verified information instead of asking again (Ch06 §5.10).

**Interaction.**
- Validation on submit and on blur for format errors
- Unsaved-changes warning only when changes are meaningful (Ch06 §7.14)

**Localisation.**
- Email and numbers LTR inside RTL fields
- Labels on the inline start

**Accessibility.**
- Focus moves to the first error on submit
- Required fields marked in text, not colour alone

**Acceptance criteria** (status: Not run).
- [ ] One form, one primary action
- [ ] No pre-selected optional marketing consent (Ch06 §5.9)

**Scenarios.** NS-33, NS-34 (Ch06 §14).

### TP-07 Focused selection · اختيار مركّز
*Brief ID ST-07 · Booking task · SH-04 Task · Derived from approved chapters · Proposed in REG-05 v1.0.0 (awaiting owner approval)*

**Purpose.** Choose services, specialist or branch for a booking, with the running total always visible.

| Field | Specification |
|---|---|
| Modules | Booking |
| Presentation mode (Ch06 §3.10) | Focused task |
| Ch10 §10.8 template | Focused selection |
| Existing Design Center template | Service selection |
| Header | HD-05 |
| Bottom navigation | Hidden (replaced by the action footer) |
| Density | High (services) / Medium–high (specialists) |
| Max content width | `layout.content.booking` 640px |
| Margins / grid | `--layout-margin` (12 below 360, 16, 24 from 600, 32 from 1200) · grid 4/8/12 · gutters 12/16/24 |
| Section spacing | `space.section` 24px · major `space.section-major` 32px |
| Scroll | Vertical list; category tabs may pin under the header |
| Safe area / keyboard | Insets from env(); action above keyboard; focused field clearance `focus.scroll-clearance` 16px |
| Regions | Header Required; Context Conditional; Discovery Optional; Content Optional; Selection Required; Configuration Conditional; Commercial Required; Supporting Conditional; Feedback Conditional; Action Required; Navigation Prohibited; Overlay Conditional |
| Content types | CT-06, CT-01 |
| Action region | PA-04 |
| Required components | CR-NV-01 Header, CL-03 Service row, CR-TX-01 Sticky booking action, CR-TX-02 Price display |
| Optional components | CL-04 Service category, SL-09 Segmented control, SL-01 Filter chip, CL-14 Contextual information container |
| Conditional components | CL-05 Specialist row, CL-15 Selection card, SL-07 Radio button, SL-06 Checkbox, LD-05 List skeleton, CR-SS-01 Empty state, CR-SS-02 Error and recovery state, OV-02 Bottom sheet |
| Applicable states | default, loading, partial, empty, selected, disabled, retrieval failure, recovery |
| Screens | SCR-BOOK-SERVICES, SCR-BOOK-SPECIALIST |
| Journeys (Ch06 §5.15) | Service selection, Rebooking |
| Sources | Ch10 §10.8 Focused selection; Ch06 §3.9, §5.4, §5.11; Ch09 §8.3–8.6; Ch01 §6.2 |
| Implementation | Unknown (no app access) |
| Verification | Not run |

**Information hierarchy.** Booking context (salon, branch) → Options with name, price and qualifier, duration → Selected state with check mark → Running count and total with qualifier. Single eligible branch or specialist is resolved without a selection step (Ch09 §8.3).

**Interaction.**
- Selection is immediate and reversible
- Optional paid additions default unselected (Ch09 §8.5)
- Changing a service revalidates only affected selections (Ch06 §5.12)

**Localisation.**
- Totals and qualifiers in the Ch08 format with ر.س

**Accessibility.**
- Selected state announced; not colour alone
- Footer total announced politely on change

**Acceptance criteria** (status: Not run).
- [ ] No bottom navigation
- [ ] Flexible specialist never shown as a named assignment (Ch09 §8.6)
- [ ] Total never shown as final when uncertain (Ch09 §9.2)

**Scenarios.** NS-11, NS-13, NS-14, NS-15 (Ch06 §14).

### TP-08 Configuration · إعداد الخدمة
*Brief ID ST-08 · Booking task · SH-04 Task (conditional stage) · New structure proposed from approved rules · Proposed in REG-05 v1.0.0 (awaiting owner approval)*

**Purpose.** Resolve required variants and optional add-ons for a selected service, only when the service needs it.

| Field | Specification |
|---|---|
| Modules | Booking |
| Presentation mode (Ch06 §3.10) | Focused task or Temporary |
| Ch10 §10.8 template | Focused selection / Temporary interface |
| Existing Design Center template | — (new) |
| Header | HD-05 when shown as a step; OV-02 sheet title when temporary |
| Bottom navigation | Hidden |
| Density | Medium |
| Max content width | `layout.content.booking` 640px |
| Margins / grid | `--layout-margin` (12 below 360, 16, 24 from 600, 32 from 1200) · grid 4/8/12 · gutters 12/16/24 |
| Section spacing | `space.section` 24px · major `space.section-major` 32px |
| Scroll | Fits in a sheet; scrolls when options are long |
| Safe area / keyboard | Insets from env(); action above keyboard; focused field clearance `focus.scroll-clearance` 16px |
| Regions | Header Required; Context Conditional; Selection Required; Configuration Required; Commercial Required; Supporting Optional; Feedback Conditional; Action Required; Navigation Prohibited; Overlay Conditional |
| Content types | CT-06 |
| Action region | PA-04 |
| Required components | CL-15 Selection card, CR-TX-02 Price display, BT-01 Primary button |
| Optional components | CL-14 Contextual information container, OV-01 Inline expansion, CR-NV-01 Header |
| Conditional components | SL-07 Radio button, SL-06 Checkbox, OV-02 Bottom sheet, CR-SS-02 Error and recovery state, CR-TX-01 Sticky booking action |
| Applicable states | default, loading, selected, disabled, validation error, retrieval failure, recovery |
| Screens | SCR-BOOK-CONFIG |
| Journeys (Ch06 §5.15) | Service selection |
| Sources | Ch06 §5.4, §5.11 (inline or bottom sheet), §5.12; Ch09 §8.3, §8.5 |
| Implementation | Unknown (no app access) |
| Verification | Not run |

**Information hierarchy.** Service being configured → Required variant (one choice) → Optional add-ons with +price and +duration → Updated total. Default presentation is inline or a bottom sheet (Ch06 §5.11). A full-screen configuration step needs approval (SR-D06).

**Interaction.**
- Skipped entirely when the service has no variants (NS-11)
- Required variant blocks continue until chosen, with a clear message

**Localisation.**
- +50 ر.س format for additions

**Accessibility.**
- Variant group is a radio group with a group label
- Add-ons are checkboxes with price in the accessible name

**Acceptance criteria** (status: Not run).
- [ ] Never auto-selects paid add-ons
- [ ] Price and duration change shown before continuing

**Scenarios.** NS-11, NS-12, NS-15 (Ch06 §14).

### TP-09 Scheduling · اختيار الموعد
*Brief ID ST-09 · Booking task · SH-04 Task · Derived from approved chapters · Proposed in REG-05 v1.0.0 (awaiting owner approval)*

**Purpose.** Choose a verified available date and time in salon-local time, for a new booking or a reschedule.

| Field | Specification |
|---|---|
| Modules | Booking, Bookings |
| Presentation mode (Ch06 §3.10) | Focused task |
| Ch10 §10.8 template | Focused selection (appointment) |
| Existing Design Center template | Appointment selection |
| Header | HD-05 |
| Bottom navigation | Hidden |
| Density | High |
| Max content width | `layout.content.booking` 640px |
| Margins / grid | `--layout-margin` (12 below 360, 16, 24 from 600, 32 from 1200) · grid 4/8/12 · gutters 12/16/24 |
| Section spacing | `space.section` 24px · major `space.section-major` 32px |
| Scroll | Date strip scrolls horizontally; slots scroll vertically |
| Safe area / keyboard | Insets from env(); action above keyboard; focused field clearance `focus.scroll-clearance` 16px |
| Regions | Header Required; Context Conditional; Selection Required; Commercial Conditional; Supporting Optional; Feedback Conditional; Action Required; Navigation Prohibited; Overlay Conditional |
| Content types | CT-07 |
| Action region | PA-04 |
| Required components | CR-NV-01 Header, SL-10 Selection tile, IN-10 Time input, CR-TX-01 Sticky booking action |
| Optional components | CL-05 Specialist row, CL-14 Contextual information container, CR-TX-02 Price display |
| Conditional components | LD-05 List skeleton, CR-SS-01 Empty state, CR-SS-02 Error and recovery state, OV-02 Bottom sheet |
| Applicable states | default, loading, partial, empty, selected, disabled, retrieval failure, recovery |
| Screens | SCR-BOOK-TIME, SCR-RESCHEDULE |
| Journeys (Ch06 §5.15) | Appointment selection, Rescheduling, Rebooking |
| Sources | Ch06 §5.11 (date and time on one screen), §7.10; Ch09 §8.7; Ch01 §6.2 (High) |
| Implementation | Unknown (no app access) |
| Verification | Not run |

**Information hierarchy.** Booking context and duration → Dates with availability → Time slots, unavailable ones distinguishable → Selected appointment in the footer. A selected appointment is not necessarily reserved (Ch09 §8.7); hold behaviour follows the booking engine.

**Interaction.**
- Changing date retrieves new slots and keeps unaffected choices
- Unavailable slot on return asks for a replacement (NS-22)

**Localisation.**
- Arabic day and month names; time with صباحًا/مساءً per Ch08
- Date strip starts at the inline start

**Accessibility.**
- Each slot has full date and time in its accessible name
- Unavailable slots are disabled and announced as unavailable

**Acceptance criteria** (status: Not run).
- [ ] Date and time on one screen where practical
- [ ] Times in salon-local time
- [ ] Reschedule keeps the existing booking context (Ch06 §5.15)

**Scenarios.** NS-14, NS-22 (Ch06 §14).

### TP-10 Transaction review · مراجعة الحجز
*Brief ID ST-10 · Booking task · SH-04 Task · Derived from approved chapters · Proposed in REG-05 v1.0.0 (awaiting owner approval)*

**Purpose.** One coherent summary of the material commercial commitment, followed by one explicit booking action.

| Field | Specification |
|---|---|
| Modules | Booking |
| Presentation mode (Ch06 §3.10) | Focused task |
| Ch10 §10.8 template | Transaction review |
| Existing Design Center template | Booking review |
| Header | HD-05 |
| Bottom navigation | Hidden |
| Density | Medium–high |
| Max content width | `layout.content.booking` 640px |
| Margins / grid | `--layout-margin` (12 below 360, 16, 24 from 600, 32 from 1200) · grid 4/8/12 · gutters 12/16/24 |
| Section spacing | `space.section` 24px · major `space.section-major` 32px |
| Scroll | Vertical summary; confirmation footer fixed |
| Safe area / keyboard | Insets from env(); action above keyboard; focused field clearance `focus.scroll-clearance` 16px |
| Regions | Header Required; Context Conditional; Commercial Required; Supporting Required; Feedback Conditional; Action Required; Navigation Prohibited; Overlay Conditional |
| Content types | CT-08 |
| Action region | PA-06 |
| Required components | CR-NV-01 Header, CL-12 Pricing summary, CR-TX-02 Price display, CL-14 Contextual information container, CR-TX-01 Sticky booking action, BT-01 Primary button |
| Optional components | IN-07 Multiline text input, BT-04 Text action, OV-01 Inline expansion |
| Conditional components | LD-02 Button loading indicator, CR-SS-02 Error and recovery state, CR-SS-03 Unknown outcome, OV-02 Bottom sheet |
| Applicable states | default, loading, partial, disabled, validation error, retrieval failure, processing, verified failure, unknown, recovery |
| Screens | SCR-BOOK-REVIEW |
| Journeys (Ch06 §5.15) | Booking submission, Rebooking |
| Sources | Ch10 §10.8; Ch09 §9.2–9.5, §10.1; Ch06 §5.8, §5.14, §7.13; Ch01 §6.2 |
| Implementation | Unknown (no app access) |
| Verification | Not run |

**Information hierarchy.** Salon and branch → Services, variants and authorized add-ons → Specialist or assignment policy → Date, time and duration → Price, qualifiers and total → Payment arrangement: الدفع في الصالون → Cancellation and rescheduling conditions → Final action. Each section has its own edit action that does not reset the booking (Ch09 §9.4).

**Interaction.**
- Final label: تأكيد الحجز (instant) or إرسال طلب الحجز (request-based), known before submit
- No extra confirmation dialog after the final action (Ch06 §5.14)
- Processing state disables repeat submission

**Localisation.**
- Total range and qualifier in Ch08 format
- Booking model stated in plain Arabic

**Accessibility.**
- Summary uses headings and description lists
- Processing and outcome announced

**Acceptance criteria** (status: Not run).
- [ ] No card entry or deposit unless separately approved (Ch09 §9.5)
- [ ] Cancellation terms visible before commitment
- [ ] Uncertain totals never shown as final

**Scenarios.** NS-16, NS-23, NS-25, NS-26 (Ch06 §14).

### TP-11 Transaction outcome · نتيجة الحجز
*Brief ID ST-11 · Outcome · SH-05 Outcome · Derived from approved chapters · Proposed in REG-05 v1.0.0 (awaiting owner approval)*

**Purpose.** Communicate the authoritative booking result and the next action on one screen.

| Field | Specification |
|---|---|
| Modules | Booking, Bookings |
| Presentation mode (Ch06 §3.10) | Outcome |
| Ch10 §10.8 template | Outcome |
| Existing Design Center template | Confirmation |
| Header | None (dedicated outcome layout) with a close action |
| Bottom navigation | Hidden |
| Density | Low |
| Max content width | `layout.content.booking` 640px |
| Margins / grid | `--layout-margin` (12 below 360, 16, 24 from 600, 32 from 1200) · grid 4/8/12 · gutters 12/16/24 |
| Section spacing | `space.section` 24px · major `space.section-major` 32px |
| Scroll | Usually fits; booking record scrolls if long |
| Safe area / keyboard | Insets from env(); action above keyboard; focused field clearance `focus.scroll-clearance` 16px |
| Regions | Header Optional; Context Conditional; Content Required; Commercial Optional; Supporting Optional; Feedback Required; Action Required; Navigation Prohibited |
| Content types | CT-10, CT-08 |
| Action region | PA-05 |
| Required components | CR-SS-04 Dedicated outcome, SL-04 Status indicator, BT-01 Primary button |
| Optional components | CL-12 Pricing summary, CL-14 Contextual information container, BT-02 Secondary button, BT-04 Text action |
| Conditional components | CR-SS-03 Unknown outcome, CR-SS-02 Error and recovery state, LD-01 Inline loading indicator |
| Applicable states | default, loading, pending, verified success, verified failure, unknown, recovery |
| Screens | SCR-BOOK-OUTCOME |
| Journeys (Ch06 §5.15) | Booking submission, Rescheduling, Cancellation, Rebooking |
| Sources | Ch06 §3.9, §7.8, §7.13; Ch09 §10.1–10.4; Ch07 FB-05, ST-17–ST-20; Ch01 §6.2 (Low) |
| Implementation | Unknown (no app access) |
| Verification | Not run |

**Information hierarchy.** Status headline → Booking reference → Salon, services, date and time → Amount or qualifier and payment arrangement → Next action. Variants: request submitted, pending acceptance, confirmed, rescheduled, cancelled, completed, verified failure, unknown.

**Interaction.**
- Back does not return to the submitted review (NS-27)
- Unknown outcome verifies before any retry (Ch06 §7.13)

**Localisation.**
- Arabic copy from Ch09 §10.2; booking reference LTR

**Accessibility.**
- Status headline is the h1 and is announced on arrival
- Status uses icon and text, not colour alone

**Acceptance criteria** (status: Not run).
- [ ] Request submitted is never presented as confirmed
- [ ] Confirmation distinct from payment confirmation (Ch09 §9.5)
- [ ] Unknown state offers عرض حجوزاتي and no blind retry

**Scenarios.** NS-26, NS-27 (Ch06 §14).

### TP-12 Booking management · إدارة الحجوزات
*Brief ID ST-12 · Management · SH-01 Root (Bookings) / SH-03 Entity (booking details) · New structure proposed from approved rules · Proposed in REG-05 v1.0.0 (awaiting owner approval)*

**Purpose.** See upcoming, pending and previous bookings, open one booking record and manage it: reschedule, cancel, rebook, review.

| Field | Specification |
|---|---|
| Modules | Bookings |
| Presentation mode (Ch06 §3.10) | Browsing / Contextual |
| Ch10 §10.8 template | Collection (booking history) |
| Existing Design Center template | — (Collection + Entity) |
| Header | HD-02 (حجوزاتي root) / HD-04 (booking details) |
| Bottom navigation | Visible on root; context-dependent on details |
| Density | Medium–high (upcoming) / High (history) |
| Max content width | `layout.content.booking` 640px |
| Margins / grid | `--layout-margin` (12 below 360, 16, 24 from 600, 32 from 1200) · grid 4/8/12 · gutters 12/16/24 |
| Section spacing | `space.section` 24px · major `space.section-major` 32px |
| Scroll | Vertical |
| Safe area / keyboard | Insets from env(); action above keyboard; focused field clearance `focus.scroll-clearance` 16px |
| Regions | Header Required; Context Conditional; Discovery Optional; Content Required; Commercial Optional; Supporting Optional; Feedback Conditional; Action Conditional; Navigation Required; Overlay Conditional |
| Content types | CT-01, CT-08, CT-10 |
| Action region | PA-05 |
| Required components | CR-NV-01 Header, SL-09 Segmented control, CL-07 Upcoming booking card, SL-04 Status indicator |
| Optional components | CL-08 Previous booking row, CL-12 Pricing summary, CL-14 Contextual information container, BT-02 Secondary button, BT-04 Text action |
| Conditional components | BT-05 Destructive button, BT-06 Destructive text action, OV-03 Modal dialog, OV-02 Bottom sheet, LD-05 List skeleton, CR-SS-01 Empty state, CR-SS-02 Error and recovery state, CR-SS-03 Unknown outcome, CR-NV-02 Bottom navigation |
| Applicable states | default, loading, partial, empty, selected, disabled, validation error, retrieval failure, processing, pending, verified success, verified failure, unknown, recovery |
| Screens | SCR-BOOKINGS, SCR-BOOKING |
| Journeys (Ch06 §5.15) | Upcoming booking access, Rescheduling, Cancellation, Rebooking, Review submission |
| Sources | Ch06 §4.2 Bookings, §4.3, §5.15; Ch09 §10.4–10.5, §12.7, §17.2–17.3 |
| Implementation | Unknown (no app access) |
| Verification | Not run |

**Information hierarchy.** Segment: upcoming, pending requests, previous → Booking cards with status, salon, date, services → Booking details: reference, status, appointment, services, price, payment, policies → Management actions. Reschedule reuses TP-09; cancellation reuses TP-15 with consequences; review submission reuses TP-06.

**Interaction.**
- Cancellation explains consequences before commitment (Ch09 §10.5)
- Rescheduling preserves the existing booking context
- Rebook restores eligible choices and revalidates

**Localisation.**
- Status labels from Ch09 §10.2
- Dates in salon-local time

**Accessibility.**
- Segmented control exposes selected tab
- Destructive action is distinct and confirmed proportionately

**Acceptance criteria** (status: Not run).
- [ ] Pending requests separate from confirmed bookings
- [ ] No invented cancellation deadlines or fees (Ch09 §10.5)
- [ ] Empty state leads to discovery

**Scenarios.** NS-09, NS-27, NS-30 (Ch06 §14).

### TP-13 Account and settings · الحساب والإعدادات
*Brief ID ST-13 · Account · SH-01 Root (Account) / SH-06 Supporting (settings) · Derived from approved chapters · Proposed in REG-05 v1.0.0 (awaiting owner approval)*

**Purpose.** Personal information, favourites, notification preferences, language, help, legal and account management.

| Field | Specification |
|---|---|
| Modules | Account |
| Presentation mode (Ch06 §3.10) | Browsing / Contextual |
| Ch10 §10.8 template | Settings |
| Existing Design Center template | Settings |
| Header | HD-02 (حسابي root) / HD-03 (settings child) |
| Bottom navigation | Visible on root; context-dependent on children |
| Density | High |
| Max content width | `layout.content.form` 560px |
| Margins / grid | `--layout-margin` (12 below 360, 16, 24 from 600, 32 from 1200) · grid 4/8/12 · gutters 12/16/24 |
| Section spacing | `space.section` 24px · major `space.section-major` 32px |
| Scroll | Vertical grouped list |
| Safe area / keyboard | Insets from env(); action above keyboard; focused field clearance `focus.scroll-clearance` 16px |
| Regions | Header Required; Context Optional; Content Required; Supporting Optional; Feedback Conditional; Action Optional; Navigation Conditional; Overlay Conditional |
| Content types | CT-11 |
| Action region | PA-01 |
| Required components | CR-NV-01 Header, CL-11 Settings row |
| Optional components | SL-08 Toggle, SL-07 Radio button, CR-FD-02 Divider, BT-06 Destructive text action |
| Conditional components | OV-03 Modal dialog, OV-02 Bottom sheet, OV-05 Toast, CR-SS-02 Error and recovery state, CR-NV-02 Bottom navigation, LD-01 Inline loading indicator |
| Applicable states | default, loading, partial, selected, disabled, validation error, retrieval failure, processing, verified success, verified failure, recovery |
| Screens | SCR-ACCOUNT, SCR-SETTINGS, SCR-NOTIF-PREFS, SCR-ACCOUNT-MANAGE |
| Journeys (Ch06 §5.15) | — |
| Sources | Ch10 §10.8 Settings; Ch06 §4.2 Account; Ch09 §14.5, §18.3–18.4; Ch01 §6.2 (High) |
| Implementation | Unknown (no app access) |
| Verification | Not run |

**Information hierarchy.** Customer identity → Groups: account, preferences, support and legal → Sign out and account management last. Account deletion follows Ch09 §18.4 with proportionate confirmation.

**Interaction.**
- Toggles apply immediately with feedback
- Language change re-renders direction without losing context

**Localisation.**
- Language switch flips direction; icons that imply direction mirror

**Accessibility.**
- Toggles are switches with state
- Groups have headings

**Acceptance criteria** (status: Not run).
- [ ] No pre-selected marketing consent
- [ ] Sign out clears private context (NS-31)

**Scenarios.** NS-31, NS-32, NS-35, NS-36 (Ch06 §14).

### TP-14 Supporting content · محتوى مساند
*Brief ID ST-14 · Supporting · SH-06 Supporting · Derived from approved chapters · Proposed in REG-05 v1.0.0 (awaiting owner approval)*

**Purpose.** Help, terms, privacy and policies at a readable measure, reachable from the relevant context.

| Field | Specification |
|---|---|
| Modules | Account, Explore, Booking |
| Presentation mode (Ch06 §3.10) | Contextual |
| Ch10 §10.8 template | Supporting content |
| Existing Design Center template | Supporting information |
| Header | HD-03 |
| Bottom navigation | Context-dependent |
| Density | Medium |
| Max content width | `layout.content.reading` 720px |
| Margins / grid | `--layout-margin` (12 below 360, 16, 24 from 600, 32 from 1200) · grid 4/8/12 · gutters 12/16/24 |
| Section spacing | `space.section` 24px · major `space.section-major` 32px |
| Scroll | Vertical reading |
| Safe area / keyboard | Insets from env(); action above keyboard; focused field clearance `focus.scroll-clearance` 16px |
| Regions | Header Required; Context Conditional; Content Required; Supporting Required; Feedback Conditional; Navigation Conditional; Overlay Conditional |
| Content types | CT-09, CT-01 |
| Action region | PA-01 |
| Required components | CR-NV-01 Header, CL-14 Contextual information container |
| Optional components | OV-01 Inline expansion, CL-11 Settings row, BT-04 Text action, CR-FD-02 Divider |
| Conditional components | LD-03 Text skeleton, CR-SS-02 Error and recovery state, CR-NV-02 Bottom navigation |
| Applicable states | default, loading, partial, empty, retrieval failure, recovery |
| Screens | SCR-HELP, SCR-TERMS, SCR-PRIVACY |
| Journeys (Ch06 §5.15) | Customer support |
| Sources | Ch10 §10.8 Supporting content; Ch06 §4.2, §5.15 customer support |
| Implementation | Unknown (no app access) |
| Verification | Not run |

**Information hierarchy.** Title → Last updated (where applicable) → Sections with headings → Related links or contact. Legal text comes from the approved source; this template sets layout only.

**Interaction.**
- Long sections expand inline
- Links open in-app where possible and keep the return path

**Localisation.**
- Reading measure applies to both scripts; Arabic line height from REG-02

**Accessibility.**
- Real headings, not bold paragraphs
- Supports enlarged text without horizontal scroll

**Acceptance criteria** (status: Not run).
- [ ] Reading width ≤ layout.content.reading
- [ ] No decorative cards around text

**Scenarios.** NS-33, NS-34 (Ch06 §14).

### TP-15 Temporary interface · واجهة مؤقتة
*Brief ID ST-15 · Temporary · Not a destination (Ch06 §4.1) · Derived from approved chapters · Proposed in REG-05 v1.0.0 (awaiting owner approval)*

**Purpose.** Filters, sorting, variant choice, cancellation confirmation, gallery and messages over the current screen, without leaving it.

| Field | Specification |
|---|---|
| Modules | All |
| Presentation mode (Ch06 §3.10) | Temporary |
| Ch10 §10.8 template | Temporary interface |
| Existing Design Center template | — |
| Header | Sheet or dialog title with close (inside OV-02/OV-03); OV-07 full-screen has its own close |
| Bottom navigation | Underlying context kept; nav hidden in full-screen gallery |
| Density | Medium |
| Max content width | sheet full width; dialog.max-width |
| Margins / grid | `--layout-margin` (12 below 360, 16, 24 from 600, 32 from 1200) · grid 4/8/12 · gutters 12/16/24 |
| Section spacing | `space.section` 24px · major `space.section-major` 32px |
| Scroll | Sheet content scrolls; dialog fits |
| Safe area / keyboard | Insets from env(); action above keyboard; focused field clearance `focus.scroll-clearance` 16px |
| Regions | Header Required; Content Optional; Selection Optional; Configuration Optional; Supporting Optional; Feedback Conditional; Action Optional; Navigation Prohibited; Overlay Required |
| Content types | CT-06, CT-09 |
| Action region | PA-05 |
| Required components | OV-02 Bottom sheet |
| Optional components | SL-01 Filter chip, SL-07 Radio button, SL-06 Checkbox, BT-01 Primary button, BT-02 Secondary button, BT-04 Text action |
| Conditional components | OV-03 Modal dialog, OV-04 Popover, OV-05 Toast, OV-06 Snackbar, OV-07 Full-screen modal, BT-05 Destructive button |
| Applicable states | default, loading, partial, empty, selected, disabled, validation error, retrieval failure, processing, recovery |
| Screens | SCR-CANCEL, SCR-GALLERY |
| Journeys (Ch06 §5.15) | Cancellation |
| Sources | Ch10 §10.8 Temporary interface; Ch06 §3.9, §4.1; Ch05 §10 OV-01–07 |
| Implementation | Unknown (no app access) |
| Verification | Not run |

**Information hierarchy.** Title → Options or message → Apply / confirm and cancel. Temporary interfaces are not destinations and get no screen ID.

**Interaction.**
- Focus moves in, is contained and returns on close
- Escape and scrim tap close where dismissal is safe

**Localisation.**
- Sheet handle and actions mirror; close sits at the inline end

**Accessibility.**
- Dialog role and accessible name
- Scrim not the only way to close

**Acceptance criteria** (status: Not run).
- [ ] Underlying context preserved (Ch06 §3.9)
- [ ] No stacked dialogs

**Scenarios.** NS-05, NS-06 (Ch06 §14).

### TP-16 System recovery · الاستعادة
*Brief ID ST-16 · System · Screen-level state EP-03 (not a destination) · New structure proposed from approved rules · Proposed in REG-05 v1.0.0 (awaiting owner approval)*

**Purpose.** Explain why the destination cannot show and give a meaningful way forward: retry, sign in, fallback destination.

| Field | Specification |
|---|---|
| Modules | All |
| Presentation mode (Ch06 §3.10) | Contextual |
| Ch10 §10.8 template | — |
| Existing Design Center template | — |
| Header | HD-03 with a meaningful fallback back target (Ch06 §6.5) |
| Bottom navigation | Context-dependent |
| Density | Low |
| Max content width | `layout.content.form` 560px |
| Margins / grid | `--layout-margin` (12 below 360, 16, 24 from 600, 32 from 1200) · grid 4/8/12 · gutters 12/16/24 |
| Section spacing | `space.section` 24px · major `space.section-major` 32px |
| Scroll | Usually fits |
| Safe area / keyboard | Insets from env(); action above keyboard; focused field clearance `focus.scroll-clearance` 16px |
| Regions | Header Required; Content Optional; Supporting Optional; Feedback Required; Action Required; Navigation Conditional; Overlay Prohibited |
| Content types | CT-10 |
| Action region | PA-05 |
| Required components | CR-SS-02 Error and recovery state, BT-01 Primary button |
| Optional components | BT-04 Text action, CR-NV-01 Header, CR-NV-03 Back action |
| Conditional components | CR-SS-01 Empty state, LD-02 Button loading indicator, CR-NV-02 Bottom navigation |
| Applicable states | default, retrieval failure, processing, recovery |
| Screens | SCR-RECOVERY |
| Journeys (Ch06 §5.15) | — |
| Sources | Ch07 EP-03, ER-01–12, ST-14/15/21/22; Ch06 §6.3–6.5, §7.10 |
| Implementation | Unknown (no app access) |
| Verification | Not run |

**Information hierarchy.** What happened in plain language → What the customer can do → Retry or fallback action. Cases: offline, invalid link, removed salon, unavailable service, expired offer, unauthorized, authentication required, expired draft.

**Interaction.**
- Never a dead end (Ch06 §6.4)
- Private information is never exposed by a link alone (Ch06 §6.3)

**Localisation.**
- Copy from Ch07 ER register

**Accessibility.**
- Message announced on arrival
- Retry keeps focus on the action

**Acceptance criteria** (status: Not run).
- [ ] Every case has a next action
- [ ] Fallback is Explore, Home, حجوزاتي or the relevant recovery (Ch06 §6.5)

**Scenarios.** NS-08, NS-09, NS-10, NS-25 (Ch06 §14).

## 9. Ch10 §08 integration
Every functional screen specification (Ch10 §8.1–8.13) names its template. The template supplies §8.6 layout, the slot list for §8.7 component inventory, the state list for §8.9 and the baseline for §8.10. The screen specification still owns §8.2 objective, §8.4 functional requirements, §8.8 data, §8.11 analytics and §8.13 approvals. A screen that departs from its template records an exception (SALONA_Template_Integration_Plan.md §3).

## 10. Decisions
| ID | Subject | Status | Detail |
|---|---|---|---|
| SR-D01 | Template ID prefix | Open | The brief names templates ST-01–ST-16, but Ch07 already uses ST-01–ST-22 for system states, and REG-04 maps states to those IDs. Recommendation: TP-01–TP-16 with the same numbers; the brief ID is kept as an alias. One constant in the generator switches it. |
| SR-D02 | Screen IDs not in Ch06 §4.8 | Open | Ch06 §4.8 proposes 12 SCR IDs. The booking, authentication, legal and help screens have none; REG-05 proposes 20 IDs marked 'REG-05 proposed'. All must be reconciled with the codebase routes (Ch06 §16.2) before use. |
| SR-D03 | Design Center section limit | Resolved (reversible) | The Design Center holds 24 sections and all were used. Version history (18) was merged into Change management (17), sections 19–24 moved up one, and Screen templates became section 24. |
| SR-D04 | Bottom nav and sticky action together | Open | Ch06 §3.9 hides nav in focused booking and lets the action footer replace it. The salon profile is 'context-dependent'. Proposed rule: nav and the sticky commercial action never stack; once a service is selected the footer replaces the nav. |
| SR-D05 | Entity header | Open | The existing Entity template uses HD-03; Ch06 §3.7 defines HD-04 for back + entity title + actions. Proposed: HD-04 when favourite or share actions exist, otherwise HD-03. |
| SR-D06 | Configuration presentation | Open | Ch06 §5.11 sets inline or bottom sheet for configuration. A full-screen configuration step is not specified and is not introduced without approval (no new booking steps, brief §47). |
| SR-D07 | Rescheduled outcome copy | Open | Ch09 §10.2 lists Arabic copy for nine states but not for rescheduled. Copy needed from the owner or Ch03. |
| SR-D08 | Form density | Open | Ch01 §6.2 has no Form row. Low–medium carried from the existing template, marked for confirmation. |
| SR-D09 | Layout values provisional | Open | Margins, widths, grid and max widths come from REG-03, which takes them from Ch04 (still 'Proposed', TK-D01). |
| SR-D10 | Homepage section order | Open | Ch06 §7.7 and Ch09 §11.5–11.6 defer exact order to the approved homepage specification, which is not available. |
| SR-D11 | Implementation and tests | Open | No app and no Functional Blueprint available (CM-D01, CM-D02). Implementation is Unknown and every test is Not run. |
| SR-D12 | Splash screen | Open | Ch09 §4.2 defines a splash; none of the 16 templates covers it. Proposed: no template (system launch). |
| SR-D13 | Wide-screen navigation | Open | Ch06 specifies bottom navigation only. Behaviour at 840+ widths is not specified; previews keep bottom nav inside the content width. |
