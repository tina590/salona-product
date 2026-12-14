# SALONA | PRODUCT DESIGN CONSTITUTION

# Chapter 03: Typography & Content

**Module:** 00 — Product Design Constitution  
**Version:** 1.0.0  
**Status:** Consolidated design reference  
**Dependencies:** Chapters 01 and 02  
**Owner:** Salona Product Management  
**Applicability:** All customer-facing interfaces, shared components and applicable supporting experiences

---

# 01. Purpose and scope

This chapter establishes Salona's universal typography, text hierarchy, interface content and UX writing standards.

Typography must help customers understand information, compare services, make decisions and complete bookings efficiently.

Salona must maintain a consistent typographic identity across all screens, regardless of whether they are designed by a human designer, Claude or another AI implementation tool.

This chapter governs:

- Arabic and English typefaces.
- Font weights.
- Font sizes.
- Line heights.
- Text hierarchy.
- Component typography.
- Text alignment.
- Content density.
- Text wrapping and truncation.
- Numerical information.
- Commercial information.
- Arabic UX writing.
- English UX writing.
- Interface terminology.
- Error and system messages.
- Content localization.
- Typography accessibility.
- Content governance.

Typography is a functional part of the product, not a decorative layer.

---

# 02. Governing typography systems

| Reference | System | Governing principle |
|---|---|---|
| TC-01 | Unified Typeface System | Maintain one coherent Arabic and English typographic identity. |
| TC-02 | Functional Typography Scale | Establish hierarchy through controlled sizes and weights. |
| TC-03 | Adaptive Content System | Preserve readability across realistic content and screen sizes. |
| TC-04 | Minimum Necessary Content System | Communicate clearly using concise, useful language. |

These system labels organize the consolidated chapter.

## 2.1 Typography priorities

| Priority | Requirement |
|---:|---|
| 1 | Accuracy |
| 2 | Accessibility |
| 3 | Readability |
| 4 | Information hierarchy |
| 5 | Customer comprehension |
| 6 | Consistency |
| 7 | Information efficiency |
| 8 | Visual refinement |
| 9 | Decorative expression |

Visual refinement must never override readability or accurate commercial information.

## 2.2 Typography philosophy

Salona typography must be:

- Clean.
- Compact.
- Structured.
- Readable.
- Native to Arabic.
- Consistent across screens.
- Appropriate to actual content.
- Free from unnecessary visual emphasis.

Salona must not use typography to make ordinary functional screens appear like marketing landing pages.

---

# 03. Approved typeface system

## 3.1 Primary typefaces

| Language | Approved typeface |
|---|---|
| Arabic | IBM Plex Sans Arabic |
| English | IBM Plex Sans |
| Arabic numerals and mixed content | Appropriate approved IBM Plex font |
| System-controlled interface | Applicable native system typeface |

IBM Plex Sans Arabic is the primary typeface for Salona's Arabic-first experience.

IBM Plex Sans provides the corresponding English experience.

The two families must be used consistently to maintain visual compatibility across languages.

## 3.2 Typeface application

| Interface element | Typeface |
|---|---|
| Page titles | Approved IBM Plex family |
| Section headings | Approved IBM Plex family |
| Service names | Approved IBM Plex family |
| Salon names | Approved IBM Plex family |
| Prices | Approved IBM Plex family |
| Buttons | Approved IBM Plex family |
| Input labels | Approved IBM Plex family |
| Input values | Appropriate approved IBM Plex family |
| Navigation labels | Approved IBM Plex family |
| Error messages | Approved IBM Plex family |
| Notifications | Approved family where platform permits |
| Customer reviews | Appropriate approved IBM Plex family |

Different functional purposes do not require different typefaces.

## 3.3 Typeface fallback

| Language | Primary | Fallback |
|---|---|---|
| Arabic | IBM Plex Sans Arabic | Noto Sans Arabic, then supported system sans-serif |
| English | IBM Plex Sans | Supported system sans-serif |
| Unsupported script | Appropriate system fallback | Readable script-compatible font |

Fallback fonts must preserve natural script rendering and readable content.

Fallback behaviour must be tested when primary font resources are unavailable.

## 3.4 Typeface restrictions

The following are prohibited by default:

| Pattern | Reason |
|---|---|
| Multiple unrelated Arabic fonts | Inconsistent identity |
| Decorative display fonts | Weak functional consistency |
| Artificial Arabic character spacing | Damages Arabic shaping |
| Synthetic bold | Unreliable typographic appearance |
| Synthetic italic | Unnatural script presentation |
| Random screen-specific fonts | Design drift |
| Condensed fonts used to force text into containers | Readability risk |
| Decorative number fonts | Numerical inconsistency |

Brand logos and approved external brand assets may retain their original typography.

---

# 04. Font weight system

## 4.1 Approved weights

| Weight | Name | Usage |
|---:|---|---|
| 400 | Regular | Body text and supporting information |
| 500 | Medium | Functional labels and controlled emphasis |
| 600 | SemiBold | Page titles and section headings |
| 700 | Bold | Exceptional emphasis only |

The default text experience should rely primarily on weights 400, 500 and 600.

Weight 700 must not become the ordinary heading or button treatment.

## 4.2 Weight hierarchy

| Content | Default weight |
|---|---:|
| Exceptional display title | 600 |
| Page title | 600 |
| Section title | 600 |
| Service name | 500 |
| Salon listing name | 500 |
| Primary action | 500 |
| Input label | 500 |
| Selected navigation label | 600 |
| Unselected navigation label | 500 |
| Body text | 400 |
| Description | 400 |
| Supporting information | 400 |
| Legal and policy content | 400 |
| Caption | 400 |
| Compact functional label | 500 |

## 4.3 Emphasis policy

Emphasis must communicate actual information priority.

Avoid:

- Making every heading bold.
- Using bold text for entire paragraphs.
- Displaying every price in oversized bold typography.
- Using different font weights merely for decoration.
- Emphasizing supporting information more strongly than primary content.

A screen with too many emphasized elements has no meaningful hierarchy.

---

# 05. Universal typography scale

## 5.1 Approved typography tokens

All values below represent logical design dimensions and must support applicable platform text scaling.

| Token | Size | Line height | Weight | Primary usage |
|---|---:|---:|---:|---|
| TYPE-01 | 32 | 44 | 600 | Exceptional display title |
| TYPE-02 | 24 | 34 | 600 | Page title |
| TYPE-03 | 20 | 28 | 600 | Section heading |
| TYPE-04 | 18 | 26 | 500 | Content heading |
| TYPE-05 | 16 | 24 | 400 | Body text |
| TYPE-06 | 15 | 22 | 500 | Functional label |
| TYPE-07 | 14 | 22 | 400 | Secondary information |
| TYPE-08 | 13 | 20 | 400 | Caption |
| TYPE-09 | 12 | 18 | 500 | Compact noncritical label |

Weight variations are permitted where defined by the relevant component specification.

## 5.2 Display typography

| Property | Value |
|---|---|
| Font size | 32 |
| Line height | 44 |
| Weight | 600 |
| Usage | Exceptional display content |

Display typography is not intended for ordinary customer navigation, service selection or checkout.

It may be used for a justified major outcome or exceptional brand presentation.

## 5.3 Page title

| Property | Value |
|---|---|
| Font size | 24 |
| Line height | 34 |
| Weight | 600 |

Examples:

- الرئيسية
- استكشاف
- حجوزاتي
- حسابي
- اختيار الخدمات
- اختيار الموعد
- ملخص الحجز

Compact navigation headers may use the applicable 18-unit title variant.

## 5.4 Section heading

| Property | Value |
|---|---|
| Font size | 20 |
| Line height | 28 |
| Weight | 600 |

Examples:

- الخدمات
- الأخصائيات
- الأوقات المتاحة
- تقييمات العملاء
- الصالونات بالقرب منك

Section headings should establish clear grouping without becoming visually dominant.

## 5.5 Content heading

| Property | Value |
|---|---|
| Font size | 18 |
| Line height | 26 |
| Weight | 500 |
| Alternative weight | 600 where approved |

Suitable for compact titles, meaningful content groups and supporting destinations.

## 5.6 Body typography

| Property | Value |
|---|---|
| Font size | 16 |
| Line height | 24 |
| Weight | 400 |

Suitable for descriptions, explanations, instructions and ordinary readable content.

## 5.7 Functional labels

| Property | Value |
|---|---|
| Font size | 15 |
| Line height | 22 |
| Weight | 500 |

Suitable for standard buttons, prominent functional labels and relevant action text.

## 5.8 Secondary information

| Property | Value |
|---|---|
| Font size | 14 |
| Line height | 22 |
| Weight | 400 |

Suitable for locations, relevant descriptions, appointment information and supporting commercial details.

## 5.9 Caption

| Property | Value |
|---|---|
| Font size | 13 |
| Line height | 20 |
| Weight | 400 |

Suitable for noncritical metadata, review counts, supporting labels and supplementary information.

## 5.10 Compact labels

| Property | Value |
|---|---|
| Font size | 12 |
| Line height | 18 |
| Weight | 500 |

Suitable for compact navigation labels and noncritical supporting information.

Compact labels must not be used to conceal material prices, contractual conditions, transaction outcomes or essential customer instructions.

---

# 06. Typography colour hierarchy

Typography colours must inherit the approved semantic colour tokens from Chapter 02.

| Text role | Colour | Usage |
|---|---|---|
| Primary | #171717 | Titles, names, prices and important information |
| Body | #404040 | Descriptions, labels and ordinary content |
| Secondary | #525252 | Supporting information and readable metadata |
| Muted | #737373 | Noncritical information on qualifying backgrounds |
| Disabled | #A3A3A3 | Genuinely inactive controls |
| Inverse | #FFFFFF | Text on qualifying dark surfaces |

## 6.1 Primary text

Primary text includes:

- Page titles.
- Salon names.
- Service names.
- Important booking information.
- Prices.
- Selected dates.
- Transaction summaries.

## 6.2 Secondary text

Secondary text includes:

- Locations.
- Supporting descriptions.
- Review metadata.
- Relevant service information.
- Supplementary instructions.

Secondary information must remain readable.

## 6.3 Muted text

Muted text must only be used where:

- The information is genuinely secondary.
- The actual background provides sufficient contrast.
- The customer can still understand the essential experience.

The #737373 token must not automatically be used on every neutral surface.

Use #525252 where additional contrast is necessary.

## 6.4 Disabled text

Disabled text is reserved for genuinely inactive interface controls.

It must not be used for:

- Read-only information.
- Material commercial conditions.
- Important booking restrictions.
- Required instructions.
- Error recovery.
- Customer rights.
- Available secondary actions.

## 6.5 Semantic messages

Ordinary system messages should use neutral readable text with an appropriate semantic indicator.

| Message type | Icon colour |
|---|---|
| Success | #21835A |
| Warning | #A66A16 |
| Error | #C53B3B |
| Information or pending | #737373 |

Colour must not be the only method used to communicate meaning.

---

# 07. Component typography register

## 7.1 Navigation typography

| Component | Size | Line height | Weight |
|---|---:|---:|---:|
| Main page title | 24 | 34 | 600 |
| Compact navigation title | 18 | 26 | 500–600 |
| Bottom navigation label | 12 | 18 | 500 |
| Selected navigation label | 12 | 18 | 600 |
| Location label | 14 | 22 | 500 |
| Navigation supporting information | 13 | 20 | 400 |

Navigation must remain understandable without oversized text.

## 7.2 Action typography

| Component | Size | Line height | Weight |
|---|---:|---:|---:|
| Small button | 13 | 20 | 500 |
| Standard button | 15 | 22 | 500 |
| Primary button | 15 | 22 | 500 |
| Exceptional large button | 16 | 24 | 500 |
| Text action | 14–15 | 22 | 500 |
| Filter chip | 13 | 20 | 500 |

Buttons must use concise action labels.

The label must not be unnecessarily enlarged to fill the available button area.

## 7.3 Input typography

| Component | Size | Line height | Weight |
|---|---:|---:|---:|
| Input value | 16 | 24 | 400 |
| Input label | 14 | 22 | 500 |
| Placeholder | 16 | 24 | 400 |
| Supporting text | 13 | 20 | 400 |
| Validation error | 14 | 22 | 400 |
| OTP digit | 24 | 34 | 500 |
| Search query | 16 | 24 | 400 |

Input labels must remain distinguishable from entered values.

Placeholders must not replace persistent labels when the label is necessary to understand the field.

## 7.4 Salon discovery typography

| Component | Size | Weight |
|---|---:|---:|
| Salon listing name | 16 | 500 |
| Salon profile title | 24 | 600 |
| Salon location | 14 | 400 |
| Rating value | 14 | 500 |
| Review count | 13 | 400 |
| Relevant service price | 16 | 500 |
| Supporting salon information | 13–14 | 400 |

Salon names must take priority over unnecessary promotional labels.

## 7.5 Service typography

| Component | Size | Weight |
|---|---:|---:|
| Service name | 16 | 500 |
| Service price | 16 | 500 |
| Service description | 14 | 400 |
| Ordinary duration | 13 | 400 |
| Decision-critical duration | 14 or above | 400 |
| Service category heading | 20 | 600 |
| Variant name | 14–16 | 500 |
| Additional price | 14–16 | 500 |

Price qualifiers must remain readable and associated with the relevant amount.

## 7.6 Specialist typography

| Component | Size | Weight |
|---|---:|---:|
| Specialist name | 16 | 500 |
| Specialist role | 14 | 400 |
| Supporting information | 13–14 | 400 |
| Rating | 14 | 500 |
| Selection label | 14 | 500 |

Do not use unnecessary labels such as Beauty Expert or Top Specialist unless supported by actual product information.

## 7.7 Appointment typography

| Component | Size | Weight |
|---|---:|---:|
| Month title | 16–18 | 500 |
| Weekday | 12 | 500 |
| Date number | 16 | 500 |
| Time slot | 14 | 500 |
| Selected appointment summary | 14–16 | 500 |
| Availability message | 14 | 400 |

Appointment information must remain unambiguous and readable.

## 7.8 Booking and commercial typography

| Component | Size | Weight |
|---|---:|---:|
| Booking title | 24 | 600 |
| Salon name | 16 | 500 |
| Booking service name | 16 | 500 |
| Individual amount | 16 | 500 |
| Subtotal | 14–16 | 400 |
| Discount | 14 | 400 |
| Final or applicable total | 20 | 600 |
| Payment arrangement | 14 | 400 |
| Cancellation conditions | 14–16 | 400 |
| Booking reference | 14 | 500 |

Booking-critical information must not be reduced to decorative caption sizes.

## 7.9 Reviews and supporting content

| Component | Size | Weight |
|---|---:|---:|
| Reviewer name | 14–16 | 500 |
| Review body | 14–16 | 400 |
| Review date | 13 | 400 |
| Salon response label | 14 | 500 |
| Salon response | 14 | 400 |
| Policy content | 14–16 | 400 |
| Help content | 14–16 | 400 |

## 7.10 System-state typography

| Component | Size | Weight |
|---|---:|---:|
| Empty-state title | 18 | 500–600 |
| Empty-state explanation | 14 | 400 |
| Inline error | 14 | 400 |
| Toast message | 14 | 400–500 |
| Dialog title | 20 | 600 |
| Dialog explanation | 16 | 400 |
| Bottom-sheet title | 20 | 600 |
| Dedicated outcome title | 24 | 600 |
| Outcome explanation | 14–16 | 400 |

System-state typography must follow Chapter 07.

---

# 08. Text hierarchy and information grouping

## 8.1 Hierarchy architecture

Every screen must establish a meaningful hierarchy.

| Level | Information |
|---|---|
| 01 | Screen identity or primary outcome |
| 02 | Primary customer information |
| 03 | Required customer decisions |
| 04 | Supporting information |
| 05 | Noncritical metadata |

Not every screen requires all five levels.

## 8.2 Hierarchy mechanisms

Information hierarchy should be established through:

1. Position.
2. Grouping.
3. Font size.
4. Font weight.
5. Colour.
6. Spacing.

Avoid relying exclusively on bold text, coloured backgrounds or oversized headings.

## 8.3 Information grouping

Related information should remain visually connected.

Example:

صالون لافندر

الواحة، الرياض

4.8 ★ · 128 تقييمًا

These three pieces of information describe the same salon and should form one coherent group.

They should not be separated into three decorative cards.

## 8.4 Screen-specific hierarchy

| Screen | Primary information |
|---|---|
| Homepage | Search and discovery |
| Search results | Salon and service suitability |
| Salon profile | Business identity and relevant services |
| Service selection | Service name, price and duration |
| Specialist selection | Specialist identity and availability |
| Appointment selection | Date and time |
| Booking summary | Selected configuration and commercial commitment |
| Confirmation | Verified outcome |
| Account | Relevant customer actions |

Typography must support the screen's functional purpose.

---

# 09. Arabic typography and alignment

## 9.1 Arabic-first presentation

Arabic is Salona's primary design language.

Arabic interfaces must be designed natively rather than created by simply translating a finished English screen.

## 9.2 Alignment

| Content | Default treatment |
|---|---|
| Arabic titles | Logical start, right aligned |
| Arabic paragraphs | Logical start, right aligned |
| English titles | Logical start, left aligned |
| English paragraphs | Logical start, left aligned |
| Mixed-language names | Appropriate bidirectional treatment |
| Phone numbers | Preserve LTR numerical sequence |
| Booking references | Preserve exact identifier order |
| Centered outcomes | Permitted where appropriate |
| Long explanatory content | Logical start alignment |

## 9.3 Arabic shaping

Arabic text must retain:

- Correct letter connections.
- Natural contextual forms.
- Appropriate line height.
- Normal word spacing.
- Correct diacritic placement.
- Readable punctuation.

Do not apply artificial character spacing to Arabic text.

Do not use manual disconnected letters to imitate a decorative type treatment.

## 9.4 Arabic line height

The approved line heights must accommodate natural Arabic rendering.

Text must not be clipped above or below the line box.

Fixed-height text containers must expand where actual content or accessibility settings require it.

## 9.5 Mixed-language content

Mixed Arabic and English content must preserve correct directional behaviour.

Examples:

- صالون Lavender
- علاج Olaplex للشعر
- الحجز رقم SLN-10284
- +966 50 123 4567

Original brand names must not be translated or modified unnecessarily.

The detailed bidirectional requirements remain governed by Chapter 08.

---

# 10. Content length standards

## 10.1 Editorial length targets

These ranges are writing targets, not technical character limits.

| Content type | Preferred length |
|---|---|
| Page title | 1–4 words |
| Section title | 1–4 words |
| Button | 1–3 words where sufficient |
| Navigation label | 1–2 words |
| Field label | 1–4 words |
| Filter label | 1–3 words |
| Supporting instruction | Approximately 5–15 words |
| Error message | Approximately 5–20 words |
| Empty-state title | Short and functional |
| Empty-state description | One or two useful sentences |
| Toast | One short message |
| Confirmation title | One clear outcome |

Content must be longer when necessary to preserve accurate meaning or customer understanding.

## 10.2 Avoid unnecessary explanation

Incorrect:

مرحبًا بكِ في صالونا، حيث يمكنكِ استكشاف مجموعة متنوعة من أفضل خدمات الجمال والعناية واختيار ما يناسب احتياجاتكِ.

Preferred:

ابحثي عن صالون أو خدمة

Incorrect:

يرجى الضغط على الزر أدناه للانتقال إلى الخطوة التالية من عملية الحجز.

Preferred:

اختيار الموعد

Incorrect:

تم تنفيذ عملية تأكيد الحجز الخاص بكِ بنجاح تام.

Preferred:

تم تأكيد حجزك

## 10.3 Functional headings

| Avoid | Preferred |
|---|---|
| اكتشفي عالمًا من الجمال | استكشاف |
| رحلتك نحو الجمال تبدأ هنا | الرئيسية |
| اختاري تجربتك المثالية | اختيار الخدمات |
| أوقات صُممت خصيصًا لك | الأوقات المتاحة |
| لحظاتك الجميلة معنا | حجوزاتي |
| عالمك الشخصي | حسابي |

Ordinary functional screens do not require promotional headlines.

---

# 11. Text wrapping and truncation

## 11.1 General rule

Content must adapt to the available space.

The interface must not assume that every salon name, service description or customer review will fit within a fixed number of lines.

## 11.2 Truncation policy

| Content type | Treatment |
|---|---|
| Page title | Wrap if needed |
| Salon name in discovery | Limited truncation permitted if full identity remains accessible |
| Salon profile name | Display complete name |
| Service name in discovery | Limited truncation only if meaning remains clear |
| Selected booking service | Preserve complete identity |
| Optional description preview | Truncation permitted with access to full content |
| Review preview | Truncation permitted with expansion |
| Commercial amount | Never truncate |
| Price qualifier | Never truncate |
| Booking date | Never truncate |
| Booking time | Never truncate |
| Material duration | Never truncate |
| Payment arrangement | Never truncate |
| Mandatory fee | Never truncate |
| Cancellation condition | Preserve complete accessible meaning |
| Booking reference | Preserve exact value |
| Required recovery instruction | Never truncate |

## 11.3 Essential information

The following must remain visible or fully accessible wherever necessary for a decision:

- Actual price.
- Starting-price qualifier.
- Estimated-price qualifier.
- Service identity.
- Appointment date and time.
- Material service duration.
- Booking status.
- Additional charges.
- Payment arrangements.
- Cancellation conditions.
- Required customer actions.

## 11.4 Text expansion

When essential content does not fit:

1. Allow wrapping.
2. Expand the containing element.
3. Reorganize supporting content.
4. Adapt the layout.
5. Preserve the required interaction.

Do not automatically reduce the font size below the approved readable scale.

## 11.5 Line-clamp restrictions

Line clamping is permitted for suitable noncritical previews.

It must not conceal material commercial or operational information.

If a customer needs the complete content to make a decision, provide a clear way to access it.

## 11.6 Long-content examples

| Scenario | Expected behaviour |
|---|---|
| Long Arabic salon name | Wrap or provide complete identity |
| Long English service brand | Preserve readable brand name |
| Multiple selected services | Expand summary |
| Long estimated price | Preserve amount and qualifier |
| Enlarged system text | Adapt component height |
| Long cancellation terms | Readable policy content |
| Long customer review | Preview with expansion where appropriate |

---

# 12. Numerical typography

## 12.1 Numerical formatting

Salona must use consistent numerical presentation following Chapter 08.

The default interface uses Western digits:

0 1 2 3 4 5 6 7 8 9

Supported numerical inputs should appropriately accept and normalize Arabic-Indic digits.

## 12.2 Numbers in Arabic interfaces

Numbers must preserve their actual value and sequence.

Do not manually reverse numerical content to match RTL layout.

| Data type | Example |
|---|---|
| Rating | 4.8 |
| Review count | 128 تقييمًا |
| Duration | 45 دقيقة |
| Phone | +966 50 123 4567 |
| Booking reference | SLN-10284 |
| Large amount | 1,250 ر.س |
| Estimated range | 200–350 ر.س تقريبًا |

## 12.3 Numerical emphasis

Important prices and totals may use medium or semibold weights.

Avoid unnecessary large display typography for ordinary prices.

Comparable amounts should use consistent styles.

Where the font and implementation support it, tabular figures may be used for aligned numerical columns and changing totals.

## 12.4 Decimal presentation

| Amount type | Example |
|---|---|
| Ordinary whole amount | 120 ر.س |
| Amount containing fractions | 120.50 ر.س |
| Large amount | 1,250 ر.س |
| Rating | 4.8 |

Actual financial precision must be preserved.

Formatting must not change the underlying commercial value.

---

# 13. Currency and commercial content

## 13.1 Saudi riyal presentation

The official Saudi riyal symbol should be used where its approved implementation has been validated.

Acceptable fallback presentations:

- Arabic: ر.س
- English: SAR

The full Saudi localization requirements remain governed by Chapter 08.

## 13.2 Hybrid pricing terminology

| Pricing type | Arabic example |
|---|---|
| Fixed price | 120 ر.س |
| Starting price | تبدأ من 120 ر.س |
| Estimated range | 120–180 ر.س تقريبًا |
| Consultation-based | يُحدد السعر بعد الاستشارة |
| Additional service | +50 ر.س |

These examples demonstrate the approved hybrid pricing architecture.

## 13.3 Price qualifier policy

Price qualifiers must remain associated with the relevant monetary amount.

Incorrect:

120 ر.س

With the starting-price qualification hidden elsewhere.

Correct:

تبدأ من 120 ر.س

Incorrect:

150 ر.س

When the actual expected range is 150–250 SAR.

Correct:

150–250 ر.س تقريبًا

## 13.4 Commercial summary labels

| English | Approved Arabic direction |
|---|---|
| Subtotal | المجموع الفرعي |
| Discount | الخصم |
| Additional services | خدمات إضافية |
| Additional charges | رسوم إضافية |
| Total | الإجمالي |
| Estimated total | الإجمالي التقديري |
| Current price | السعر الحالي |
| Previous price | السعر السابق |
| Payment method | طريقة الدفع |
| Pay at salon | الدفع في الصالون |
| Cancellation fee | رسوم الإلغاء |

Use only labels applicable to the actual transaction.

## 13.5 Commercial integrity

Do not use:

- Free when an applicable charge exists.
- Final price when the amount remains estimated.
- Paid when payment has not been verified.
- Confirmed price when commercial terms remain unresolved.
- Discount claims without an actual eligible discount.
- Hidden price qualifiers.
- Small unreadable commercial conditions.

The interface must communicate the actual approved financial commitment.

---

# 14. Date, time and duration content

## 14.1 Date presentation

| Context | Arabic example |
|---|---|
| Compact date | 15 ديسمبر |
| Full date | 15 ديسمبر 2026 |
| Date with weekday | الثلاثاء، 15 ديسمبر |
| Relative date | غدًا |

Confirmed booking details must provide an unambiguous actual appointment date.

Relative dates should not be the only reference for persistent bookings.

## 14.2 Time presentation

| Context | Arabic example |
|---|---|
| Compact time | 4:30 م |
| Booking summary | 4:30 مساءً |
| Morning appointment | 10:00 صباحًا |
| Noon | 12:00 ظهرًا |
| Midnight | 12:00 منتصف الليل |

The applicable salon-local time must be used.

## 14.3 Duration presentation

| Duration | Arabic example |
|---|---|
| 15 minutes | 15 دقيقة |
| 30 minutes | 30 دقيقة |
| One hour | ساعة |
| One and a half hours | ساعة و30 دقيقة |
| Two hours | ساعتان |

Use natural Arabic duration formatting.

Do not produce incorrect grammatical structures through manual string concatenation.

## 14.4 Appointment summary

Example:

الثلاثاء، 15 ديسمبر

4:30 مساءً

مدة الخدمة: 45 دقيقة

Material date and time information must remain readable and complete.

---

# 15. Salona UX writing system

## 15.1 Writing philosophy

Salona adopts a Minimum Necessary Content System.

Interface content must communicate what the customer needs to understand and what she can do next.

The product should not sound like:

- An advertisement.
- A chatbot.
- A corporate presentation.
- A legal contract in ordinary interactions.
- An overly enthusiastic beauty assistant.
- A generic AI-generated application.

## 15.2 Brand voice

| Property | Salona direction |
|---|---|
| Tone | Natural and professional |
| Language | Clear |
| Personality | Approachable |
| Formality | Simplified professional Arabic |
| Emotional expression | Restrained |
| Marketing language | Contextual and justified |
| Instructions | Direct |
| Errors | Helpful |
| Confirmations | Factual |
| Commercial content | Transparent |

## 15.3 Arabic language standard

Use simplified, natural Arabic that is familiar to customers in Saudi Arabia.

The default language should remain understandable across Arabic-speaking customers.

Use feminine forms where appropriate to the customer experience.

Examples:

- اختاري الموعد
- أضيفي الخدمة
- راجعي تفاصيل الحجز
- يمكنك تعديل الموعد
- احجزي مرة أخرى

Avoid exaggerated familiarity or unnecessary terms of affection.

## 15.4 Expressions to avoid

| Avoid | Preferred direction |
|---|---|
| يا جميلتي | Direct functional wording |
| يا عزيزتي | Direct functional wording |
| دللي نفسك اليوم | Relevant service information |
| جمالك يستحق الأفضل | Accurate service details |
| لا تهملي جمالك | Optional factual reminder |
| استعدي لتجربة لا تُنسى | Actual booking information |
| عالم من الجمال ينتظرك | Search or category access |
| تجربة مصممة خصيصًا لكِ | Actual personalization reason |

Salona must not use beauty-related guilt or pressure to encourage transactions.

## 15.5 English language standard

English content must provide equivalent functionality and meaning.

Use clear consumer language.

| Avoid | Preferred |
|---|---|
| Proceed to the next stage | Continue |
| Initiate appointment creation | Book appointment |
| Execute reservation cancellation | Cancel booking |
| Modify temporal preference | Reschedule |
| Explore our beauty ecosystem | Explore salons |

English must not be a literal, unnatural translation of Arabic content.

---

# 16. Action label architecture

## 16.1 Button labels

Buttons must communicate the action that will occur.

| Function | Arabic | English |
|---|---|---|
| Continue | متابعة | Continue |
| Search | بحث | Search |
| Select services | اختيار الخدمات | Select services |
| Select appointment | اختيار الموعد | Select appointment |
| Confirm instant booking | تأكيد الحجز | Confirm booking |
| Submit booking request | إرسال طلب الحجز | Send booking request |
| View booking | عرض الحجز | View booking |
| Save changes | حفظ التغييرات | Save changes |
| Reschedule | تغيير الموعد | Reschedule |
| Cancel booking | إلغاء الحجز | Cancel booking |
| Confirm cancellation | تأكيد الإلغاء | Confirm cancellation |
| Keep booking | الإبقاء على الحجز | Keep booking |
| Book again | الحجز مرة أخرى | Book again |
| Retry | إعادة المحاولة | Try again |
| View all | عرض الكل | View all |
| Clear filters | مسح الفلاتر | Clear filters |
| Apply filters | تطبيق الفلاتر | Apply filters |
| Close | إغلاق | Close |
| Done | تم | Done |

## 16.2 Contextual labels

Generic labels such as متابعة are appropriate when the next action is already clear.

Use specific labels for material commitments.

Example:

Incorrect:

متابعة

When the action submits a final booking.

Correct:

تأكيد الحجز

For request-based booking:

إرسال طلب الحجز

## 16.3 Destructive actions

Destructive actions must clearly communicate their consequences.

Examples:

- إلغاء الحجز
- تأكيد الإلغاء
- حذف الحساب
- إزالة الخدمة

Do not disguise a destructive action behind ambiguous wording.

## 16.4 Optional actions

Optional actions must remain understandable.

Examples:

- ليس الآن
- تخطي
- متابعة بدون الإضافة
- عدم الموافقة

Only use these labels when the corresponding action is genuinely available.

---

# 17. Form content

## 17.1 Form labels

| Field | Arabic label |
|---|---|
| Name | الاسم |
| Mobile number | رقم الجوال |
| Email | البريد الإلكتروني |
| Verification code | رمز التحقق |
| City | المدينة |
| Neighbourhood | الحي |
| Search | البحث |
| Additional notes | ملاحظات إضافية |

Exact form fields remain governed by the approved functional modules.

## 17.2 Required and optional fields

Required and optional information must be clearly distinguishable.

Example:

ملاحظات إضافية (اختياري)

Do not imply that an optional field is necessary to continue.

## 17.3 Placeholder policy

Placeholders may provide useful input examples.

| Field | Example placeholder |
|---|---|
| Mobile number | 05XXXXXXXX |
| Search | ابحثي عن صالون أو خدمة |
| Additional notes | أضيفي ملاحظاتك |

Placeholders must not carry important requirements that disappear after the customer starts typing.

## 17.4 Supporting instructions

Supporting text should be included when it improves comprehension.

Example:

سيتم إرسال رمز التحقق إلى رقم جوالك.

Avoid explaining obvious interactions.

---

# 18. Validation and error messages

## 18.1 Error message structure

Error content should communicate:

1. What happened.
2. Which information or operation is affected.
3. What the customer can do next.

Not every error requires three separate sentences.

## 18.2 Input validation examples

| Condition | Arabic message |
|---|---|
| Missing mobile number | أدخلي رقم الجوال. |
| Invalid mobile format | أدخلي رقم جوال صحيحًا. |
| Missing verification code | أدخلي رمز التحقق. |
| Incorrect code | رمز التحقق غير صحيح. |
| Expired code | انتهت صلاحية رمز التحقق. |
| Required field missing | أكملي هذا الحقل. |

Messages must correspond to the actual validation result.

## 18.3 Retrieval errors

| Condition | Arabic message |
|---|---|
| Search retrieval failed | تعذر تحميل نتائج البحث. |
| Services retrieval failed | تعذر تحميل الخدمات. |
| Appointment retrieval failed | تعذر تحميل المواعيد. |
| Booking history retrieval failed | تعذر تحميل الحجوزات. |
| Network unavailable | تحققي من اتصالك بالإنترنت. |

Use a retry action when it is genuinely appropriate.

## 18.4 Functional errors

| Condition | Arabic message |
|---|---|
| Selected appointment no longer available | الموعد المحدد لم يعد متاحًا. اختاري موعدًا آخر. |
| Service unavailable | هذه الخدمة غير متاحة حاليًا. |
| Specialist unavailable | الأخصائية المحددة غير متاحة لهذا الموعد. |
| Price changed | تم تحديث سعر الخدمة. راجعي السعر الحالي. |
| Session expired | سجّلي الدخول للمتابعة. |

## 18.5 Error restrictions

Avoid:

- Something went wrong as the only explanation when the actual issue is known.
- Technical exception messages.
- Raw database errors.
- Internal error codes without meaningful explanation.
- Blaming the customer.
- Unsupported recovery instructions.
- Claiming a transaction failed when its outcome is unknown.

Chapter 07 governs actual error classification and recovery behaviour.

---

# 19. Empty-state content

## 19.1 Empty-state writing

Empty states must communicate a genuine absence of content.

They must not use unnecessary motivational or promotional language.

## 19.2 Approved content direction

| State | Title | Supporting direction |
|---|---|---|
| No search results | لا توجد نتائج مطابقة | جرّبي تعديل البحث أو الفلاتر. |
| No available appointments | لا توجد مواعيد متاحة | اختاري تاريخًا آخر. |
| No favourites | لا توجد صالونات في المفضلة | احفظي الصالونات للوصول إليها لاحقًا. |
| No upcoming bookings | لا توجد حجوزات قادمة | استكشفي الصالونات لحجز موعد. |
| No previous bookings | لا توجد حجوزات سابقة | ستظهر حجوزاتك السابقة هنا. |
| No eligible reviews | لا توجد تقييمات | Omit unnecessary explanation. |

Empty states must only be displayed when the relevant absence has been established.

A failed retrieval must not be presented as an empty collection.

---

# 20. Booking and transactional messages

## 20.1 Booking status terminology

| State | Arabic |
|---|---|
| Draft | حجز غير مكتمل |
| Processing instant booking | جارٍ تأكيد الحجز |
| Submitting request | جارٍ إرسال طلب الحجز |
| Request submitted | تم إرسال طلب الحجز |
| Pending acceptance | بانتظار تأكيد الصالون |
| Confirmed | تم تأكيد حجزك |
| Unknown outcome | لم نتمكن من التحقق من حالة الحجز |
| Verified failure | تعذر إكمال الحجز |
| Rescheduled | تم تغيير الموعد |
| Cancelled | تم إلغاء الحجز |
| Completed | تم إكمال الموعد |

## 20.2 Instant booking

Primary action:

تأكيد الحجز

Verified successful outcome:

تم تأكيد حجزك

Supporting content:

يمكنك مراجعة تفاصيل موعدك من خلال حجوزاتي.

## 20.3 Request-based booking

Primary action:

إرسال طلب الحجز

Verified request submission:

تم إرسال طلب الحجز

Current status:

بانتظار تأكيد الصالون

A submitted request must not be presented as a confirmed appointment.

## 20.4 Unknown booking outcome

Title:

لم نتمكن من التحقق من حالة الحجز

Supporting instruction:

راجعي حجوزاتي قبل إعادة المحاولة.

The actual interface must provide a safe reconciliation mechanism.

The message must not be used as a substitute for transactional recovery.

## 20.5 Pay-at-salon content

Approved direction:

الدفع في الصالون

When accurate for the specific booking:

لن يتم تحصيل أي مبلغ عند تأكيد الحجز.

Booking confirmation must not imply that payment has been completed.

Any separately approved deposit functionality must use its own applicable commercial wording.

## 20.6 Additional service authorization

The interface must identify:

- The proposed service.
- Additional amount.
- Additional duration where relevant.
- Resulting commercial commitment.
- Approval action.
- Rejection action.

Example:

ماسك ترطيب الشعر

السعر الإضافي: 50 ر.س

المدة الإضافية: 20 دقيقة

الموافقة على الخدمة الإضافية

عدم الموافقة

Actual wording must reflect the approved In-Salon Experience module.

---

# 21. Notification content

## 21.1 Communication style

Notifications should:

- Communicate one meaningful purpose.
- Use concise wording.
- Reflect actual booking information.
- Avoid unnecessary urgency.
- Preserve customer privacy.
- Open the appropriate authorized destination.

## 21.2 Notification examples

| Purpose | Title |
|---|---|
| Booking confirmed | تم تأكيد حجزك |
| Appointment reminder | موعدك غدًا |
| Booking request | بانتظار تأكيد الصالون |
| Appointment changed | تم تحديث موعدك |
| Booking cancelled | تم إلغاء الحجز |
| Review invitation | كيف كانت تجربتك؟ |
| Optional retention reminder | إعادة حجز خدمتك السابقة |

Actual notification timing, eligibility and permission requirements are governed by Chapter 09 and the relevant functional specifications.

## 21.3 Notification restrictions

Do not use:

- Fake urgency.
- Unsupported claims.
- Beauty-related guilt.
- Excessive punctuation.
- Repeated promotional slogans.
- Misleading discounts.
- Outdated booking status.

Notifications must remain consistent with authoritative product information.

---

# 22. Master Arabic terminology register

## 22.1 Navigation

| English | Arabic |
|---|---|
| Home | الرئيسية |
| Explore | استكشاف |
| My Bookings | حجوزاتي |
| My Account | حسابي |
| Favourites | المفضلة |
| Notifications | الإشعارات |
| Settings | الإعدادات |
| Help | المساعدة |

## 22.2 Discovery

| English | Arabic |
|---|---|
| Salon | صالون |
| Salons | الصالونات |
| Branch | الفرع |
| Location | الموقع |
| City | المدينة |
| Neighbourhood | الحي |
| Services | الخدمات |
| Categories | الفئات |
| Filters | الفلاتر |
| Search results | نتائج البحث |
| Nearby salons | الصالونات بالقرب منك |
| Recently viewed | شاهدتِ مؤخرًا |
| Recommended for you | مقترحة لك |
| Reviews | التقييمات |

## 22.3 Salon and service information

| English | Arabic |
|---|---|
| Specialist | الأخصائية |
| Specialists | الأخصائيات |
| Service description | وصف الخدمة |
| Service duration | مدة الخدمة |
| Service price | سعر الخدمة |
| Additional services | خدمات إضافية |
| Available appointments | المواعيد المتاحة |
| Working hours | ساعات العمل |
| Salon information | معلومات الصالون |
| Customer reviews | تقييمات العملاء |

## 22.4 Booking

| English | Arabic |
|---|---|
| Booking | الحجز |
| Appointment | الموعد |
| Select services | اختيار الخدمات |
| Select specialist | اختيار الأخصائية |
| Select appointment | اختيار الموعد |
| Booking summary | ملخص الحجز |
| Booking details | تفاصيل الحجز |
| Confirm booking | تأكيد الحجز |
| Booking request | طلب الحجز |
| Send booking request | إرسال طلب الحجز |
| Booking reference | رقم الحجز |
| Upcoming bookings | الحجوزات القادمة |
| Previous bookings | الحجوزات السابقة |
| Reschedule | تغيير الموعد |
| Cancel booking | إلغاء الحجز |
| Book again | الحجز مرة أخرى |

## 22.5 Commercial terminology

| English | Arabic |
|---|---|
| Fixed price | سعر ثابت |
| Starting from | تبدأ من |
| Estimated price | سعر تقديري |
| Consultation | استشارة |
| Total | الإجمالي |
| Estimated total | الإجمالي التقديري |
| Discount | الخصم |
| Additional charge | رسوم إضافية |
| Payment method | طريقة الدفع |
| Pay at salon | الدفع في الصالون |
| Cancellation fee | رسوم الإلغاء |

## 22.6 Account and privacy

| English | Arabic |
|---|---|
| Personal information | المعلومات الشخصية |
| Mobile number | رقم الجوال |
| Email | البريد الإلكتروني |
| Language | اللغة |
| Privacy policy | سياسة الخصوصية |
| Notification preferences | تفضيلات الإشعارات |
| Search history | سجل البحث |
| Viewing history | سجل المشاهدة |
| Sign in | تسجيل الدخول |
| Sign out | تسجيل الخروج |
| Delete account | حذف الحساب |

The localization registry may expand this terminology set through approved additions.

Existing terms must not be independently replaced on individual screens.

---

# 23. Punctuation and formatting

## 23.1 Arabic punctuation

Use natural Arabic punctuation.

| Function | Character |
|---|---|
| Comma | ، |
| Question mark | ؟ |
| Full stop | . |
| Supporting separator | · where appropriate |
| Numerical range | – |

Avoid unnecessary punctuation in ordinary interface labels.

## 23.2 Capitalization

English interface labels should generally use sentence case.

Preferred:

- Select appointment
- Booking details
- Save changes

Avoid excessive uppercase text.

Uppercase treatment may be appropriate for actual acronyms, booking identifiers and brand assets.

## 23.3 Exclamation marks

Ordinary functional interfaces should not rely on exclamation marks.

Avoid:

تم الحجز بنجاح!!!

Preferred:

تم تأكيد حجزك

## 23.4 Emojis

Emojis must not be used as replacements for:

- Navigation icons.
- Functional controls.
- Booking status indicators.
- Commercial warnings.
- Error indicators.

Actual customer-generated content may retain its original emojis.

## 23.5 Decorative characters

Avoid decorative symbols, unnecessary quotation marks, repeated punctuation and ornamental text separators.

---

# 24. Localization architecture

## 24.1 Centralized localization

All ordinary interface text should reference a centralized localization registry.

Illustrative key structure:

| Localization key | Arabic |
|---|---|
| navigation.home | الرئيسية |
| navigation.explore | استكشاف |
| navigation.bookings | حجوزاتي |
| navigation.account | حسابي |
| booking.confirm | تأكيد الحجز |
| booking.request | إرسال طلب الحجز |
| booking.confirmed | تم تأكيد حجزك |
| booking.pending | بانتظار تأكيد الصالون |
| pricing.starting_from | تبدأ من |
| common.retry | إعادة المحاولة |

The actual key architecture must be reconciled with Salona's technical implementation.

## 24.2 Localization restrictions

Do not:

- Hardcode independently translated strings across screens.
- Introduce different Arabic terms for equivalent actions.
- Assemble Arabic sentences through unsafe string concatenation.
- Assume English word order applies to Arabic.
- Display raw localization keys.
- Invent translations for customer-generated or salon-generated content.
- Remove essential information because a translation is unavailable.

## 24.3 Dynamic content

Dynamic content must support:

- Natural plural forms.
- Numerical formatting.
- Variable names.
- Dates.
- Times.
- Price qualifiers.
- Mixed-language brand names.

Use the approved locale-aware formatting architecture.

## 24.4 User-generated content

Preserve the original meaning of:

- Salon names.
- Brand names.
- Customer reviews.
- Specialist names.
- Customer notes.
- Salon responses.

Translations, where supported, must be clearly distinguished from original content.

## 24.5 Missing translations

| Condition | Required treatment |
|---|---|
| Essential interface label missing | Localization defect |
| Required commercial condition missing | Resolve before commitment |
| Optional untranslated description | Appropriate omission where permitted |
| Original business name | Preserve actual name |
| Customer-generated content | Preserve original content |

English and Arabic must provide equivalent approved essential functionality.

---

# 25. Typography implementation

## 25.1 Font resources

The approved IBM Plex font families should be obtained from authoritative distribution sources.

The fonts must be integrated according to their applicable license and supported technical architecture.

Recommended implementation direction:

| Platform | Treatment |
|---|---|
| Web | Optimized supported font resources, such as WOFF2 |
| Native iOS | Appropriate bundled or supported font integration |
| Native Android | Appropriate bundled or supported font integration |
| Hybrid application | Shared approved typography architecture |

Actual integration must follow Salona's chosen development framework.

## 25.2 Illustrative font tokens

The following names demonstrate a potential implementation structure.

```css
:root {
  --font-arabic:
    "IBM Plex Sans Arabic",
    "Noto Sans Arabic",
    sans-serif;

  --font-english:
    "IBM Plex Sans",
    sans-serif;

  --font-weight-regular: 400;
  --font-weight-medium: 500;
  --font-weight-semibold: 600;
  --font-weight-bold: 700;

  --font-size-display: 32;
  --font-size-page-title: 24;
  --font-size-section-title: 20;
  --font-size-content-title: 18;
  --font-size-body: 16;
  --font-size-label: 15;
  --font-size-secondary: 14;
  --font-size-caption: 13;
  --font-size-small: 12;
}
```

The numerical font size tokens are illustrative unitless design values. Production CSS must resolve them to appropriate scalable units.

Token names are not a verified description of Salona's current codebase.

## 25.3 Direction-aware font application

Arabic and English font application must follow the relevant content language and interface direction.

Do not assume every text element in an Arabic screen contains only Arabic characters.

## 25.4 Font rendering

Implementation must preserve:

- Natural Arabic shaping.
- Correct letter connections.
- Supported font weights.
- Accurate line height.
- Readable numerical content.
- System accessibility scaling.
- Appropriate fallback behaviour.

## 25.5 Hardcoded typography

Individual screens must not independently introduce new font sizes and weights.

Use shared text components or approved typography tokens.

A local layout issue must not automatically justify reducing the text size.

---

# 26. Typography accessibility

## 26.1 Readability

Essential text should ordinarily remain at or above 14 logical design units.

Noncritical labels may use approved smaller tokens.

These values are Salona design baselines, not substitutes for applicable accessibility requirements.

## 26.2 Contrast

The applicable Chapter 08 contrast standards remain mandatory.

| Content | Applicable web accessibility baseline |
|---|---|
| Normal text | 4.5:1 |
| Qualifying large text | 3:1 |
| Essential nontext indicators | 3:1 |

Contrast must be evaluated against the actual background and rendered appearance.

## 26.3 Text enlargement

The interface must support applicable system text enlargement and web text-resizing requirements.

When text enlarges:

- Components must adapt.
- Text must wrap naturally.
- Essential information must remain visible.
- Buttons must remain usable.
- Navigation must remain understandable.
- Fixed action regions must not hide content.

## 26.4 Text spacing

The implementation must preserve readable content when applicable accessibility text-spacing settings are used.

Arabic shaping and natural script behaviour must remain intact.

The detailed requirements and applicable script exceptions remain governed by Chapter 08.

## 26.5 Screen readers

Text and controls must communicate meaningful:

- Names.
- Roles.
- Values.
- States.
- Relationships.
- Reading order.

Visually hidden text may be used where necessary to support accessible interpretation.

## 26.6 Numerical accessibility

Prices, dates, phone numbers and booking references must be announced understandably.

Important numerical information must not depend on an unexplained decorative symbol.

---

# 27. Prohibited typography and content patterns

| ID | Prohibited pattern |
|---|---|
| TC-P01 | Unapproved typefaces |
| TC-P02 | Excessive font-family variation |
| TC-P03 | Oversized ordinary page titles |
| TC-P04 | Decorative marketing typography on functional screens |
| TC-P05 | Random font sizes |
| TC-P06 | Artificial Arabic character spacing |
| TC-P07 | Synthetic font weights |
| TC-P08 | Unnecessary bold paragraphs |
| TC-P09 | Excessive uppercase labels |
| TC-P10 | Unreadable supporting information |
| TC-P11 | Disabled text colours for essential information |
| TC-P12 | Truncated commercial amounts |
| TC-P13 | Hidden price qualifiers |
| TC-P14 | Truncated booking-critical information |
| TC-P15 | Shrinking essential text to fit fixed containers |
| TC-P16 | Unnecessary welcome messages |
| TC-P17 | Generic AI-generated marketing copy |
| TC-P18 | Beauty-related guilt language |
| TC-P19 | Unsupported promotional claims |
| TC-P20 | Excessive emotional language |
| TC-P21 | Ambiguous commitment buttons |
| TC-P22 | False success messages |
| TC-P23 | False booking confirmation |
| TC-P24 | Confusing payment and booking status |
| TC-P25 | Technical errors presented without useful explanation |
| TC-P26 | Unnecessary repeated instructions |
| TC-P27 | Inconsistent Arabic terminology |
| TC-P28 | Hardcoded competing translations |
| TC-P29 | Raw localization keys |
| TC-P30 | Fabricated translations of customer content |
| TC-P31 | Unsupported price or availability claims |
| TC-P32 | Decorative emojis replacing functional icons |

---

# 28. Universal typography and content rules

## 28.1 Typeface and hierarchy

| ID | Mandatory rule |
|---|---|
| TC-R01 | IBM Plex Sans Arabic remains the approved Arabic typeface. |
| TC-R02 | IBM Plex Sans remains the approved English typeface. |
| TC-R03 | Font families must remain consistent across applicable screens. |
| TC-R04 | Font sizes must use the approved typography scale. |
| TC-R05 | Font weights must follow the approved hierarchy. |
| TC-R06 | Weight 700 must remain exceptional. |
| TC-R07 | Functional information takes precedence over decorative typography. |
| TC-R08 | Primary and supporting information must remain distinguishable. |
| TC-R09 | Text colours must use approved semantic roles. |
| TC-R10 | Essential information must remain readable. |

## 28.2 Arabic and localization

| ID | Mandatory rule |
|---|---|
| TC-R11 | Arabic remains the primary design language. |
| TC-R12 | English must provide equivalent approved functionality. |
| TC-R13 | Arabic shaping must remain natural. |
| TC-R14 | Artificial Arabic character spacing is prohibited. |
| TC-R15 | Mixed-language information must preserve meaning and direction. |
| TC-R16 | Numerical values must preserve their exact sequence. |
| TC-R17 | Localization resources must remain centralized. |
| TC-R18 | Approved terminology must remain consistent. |
| TC-R19 | Dynamic Arabic content must support natural grammatical forms. |
| TC-R20 | Original business and customer content must not be unnecessarily altered. |

## 28.3 Content presentation

| ID | Mandatory rule |
|---|---|
| TC-R21 | Every text element must communicate a meaningful purpose. |
| TC-R22 | Interface labels must remain concise and functional. |
| TC-R23 | Generic marketing headings must not replace functionality. |
| TC-R24 | Button labels must describe actual actions. |
| TC-R25 | Text must adapt to realistic content lengths. |
| TC-R26 | Essential commercial information must not be truncated. |
| TC-R27 | Price qualifiers must remain associated with their amounts. |
| TC-R28 | Material booking information must remain complete. |
| TC-R29 | Essential instructions must not be hidden in low-contrast captions. |
| TC-R30 | Longer necessary information must not be removed solely for visual simplicity. |

## 28.4 Transactional communication

| ID | Mandatory rule |
|---|---|
| TC-R31 | Booking confirmation requires authoritative verification. |
| TC-R32 | Request submission must remain distinct from confirmation. |
| TC-R33 | Payment status must remain distinct from booking status. |
| TC-R34 | Estimated amounts must remain appropriately qualified. |
| TC-R35 | Material commercial changes require explicit understandable communication. |
| TC-R36 | Error messages must reflect actual conditions. |
| TC-R37 | Recovery instructions must be actionable. |
| TC-R38 | Unknown outcomes must not be represented as verified failure or success. |
| TC-R39 | Notifications must reflect authoritative information. |
| TC-R40 | Manipulative or guilt-based language is prohibited. |

## 28.5 Accessibility and implementation

| ID | Mandatory rule |
|---|---|
| TC-R41 | Typography must support applicable text enlargement. |
| TC-R42 | Text must maintain applicable contrast requirements. |
| TC-R43 | Components must adapt to enlarged and wrapped text. |
| TC-R44 | Required labels must remain available during input. |
| TC-R45 | Errors must remain appropriately associated with affected controls. |
| TC-R46 | Meaning must not depend exclusively on colour. |
| TC-R47 | Essential numerical information must be accessibly communicated. |
| TC-R48 | Shared typography tokens must be maintained centrally. |
| TC-R49 | Individual screens must not independently redefine typography standards. |
| TC-R50 | Actual typography rendering must be evaluated before verification. |

---

# 29. Typography and content scenario register

| ID | Scenario | Expected result |
|---|---|---|
| TS-01 | Arabic first launch | Approved Arabic typeface and hierarchy |
| TS-02 | English language selection | Equivalent English typography |
| TS-03 | Font unavailable | Readable approved fallback |
| TS-04 | Long salon name | Appropriate wrapping or accessible full name |
| TS-05 | Long selected service name | Complete service identity |
| TS-06 | Mixed Arabic and English brand | Correct bidirectional rendering |
| TS-07 | Large booking amount | Correct readable formatting |
| TS-08 | Starting-price service | Complete qualifier |
| TS-09 | Estimated price range | Accurate range and qualifier |
| TS-10 | Consultation-based service | No fabricated final price |
| TS-11 | Additional charge | Explicit readable amount |
| TS-12 | Long cancellation policy | Complete accessible conditions |
| TS-13 | Enlarged system text | Adaptive layout |
| TS-14 | Long customer review | Readable content or expansion |
| TS-15 | Missing required translation | Localization defect recorded |
| TS-16 | Incorrect verification code | Accurate recovery message |
| TS-17 | No available appointments | Verified empty-state wording |
| TS-18 | Appointment retrieval fails | Error rather than empty state |
| TS-19 | Instant booking confirmed | Verified confirmation wording |
| TS-20 | Booking request submitted | Pending/request wording |
| TS-21 | Booking outcome unknown | Safe uncertainty communication |
| TS-22 | Pay-at-salon booking | No false paid status |
| TS-23 | Phone number in Arabic | Correct numerical sequence |
| TS-24 | Booking reference | Exact identifier |
| TS-25 | Multiple selected services | Adaptive commercial summary |
| TS-26 | Small mobile viewport | Readable functional typography |
| TS-27 | Disabled action | Appropriate visual treatment |
| TS-28 | Read-only commercial information | Readable, not disabled styling |
| TS-29 | Promotional message | Genuine and appropriately identified |
| TS-30 | Customer declines optional communication | Respect customer preference |

---

# 30. Master typography and content acceptance audit

## 30.1 Typeface

| ID | Acceptance criterion |
|---|---|
| TC-QA01 | Approved Arabic typeface is applied. |
| TC-QA02 | Approved English typeface is applied. |
| TC-QA03 | Appropriate fallback fonts are configured. |
| TC-QA04 | Unsupported synthetic font treatments are absent. |
| TC-QA05 | Arabic text shaping is correct. |

## 30.2 Typography hierarchy

| ID | Acceptance criterion |
|---|---|
| TC-QA06 | Approved font sizes are applied. |
| TC-QA07 | Approved font weights are applied. |
| TC-QA08 | Line heights support natural reading. |
| TC-QA09 | Page and section titles are distinguishable. |
| TC-QA10 | Supporting text remains readable. |
| TC-QA11 | Excessive emphasis is absent. |
| TC-QA12 | Component typography follows approved specifications. |

## 30.3 Layout and content adaptation

| ID | Acceptance criterion |
|---|---|
| TC-QA13 | Long Arabic names are evaluated. |
| TC-QA14 | Mixed-language content renders correctly. |
| TC-QA15 | Essential content is not truncated. |
| TC-QA16 | Price qualifiers remain visible. |
| TC-QA17 | Booking dates and times remain complete. |
| TC-QA18 | Components adapt to wrapped text. |
| TC-QA19 | Enlarged text preserves functionality. |

## 30.4 UX writing

| ID | Acceptance criterion |
|---|---|
| TC-QA20 | Arabic wording is natural and concise. |
| TC-QA21 | English wording is clear and equivalent. |
| TC-QA22 | Approved terminology is consistent. |
| TC-QA23 | Generic marketing content is absent from functional screens. |
| TC-QA24 | Button labels communicate actual actions. |
| TC-QA25 | Optional and mandatory choices are distinguishable. |
| TC-QA26 | Error messages are understandable. |
| TC-QA27 | Recovery instructions are useful. |
| TC-QA28 | Manipulative language is absent. |

## 30.5 Commercial and transactional content

| ID | Acceptance criterion |
|---|---|
| TC-QA29 | Fixed prices are accurately presented. |
| TC-QA30 | Starting prices remain appropriately qualified. |
| TC-QA31 | Estimated prices are not presented as final. |
| TC-QA32 | Consultation-based pricing is understandable. |
| TC-QA33 | Additional charges are explicitly communicated. |
| TC-QA34 | Instant booking and requests remain distinct. |
| TC-QA35 | Payment and booking status remain distinct. |
| TC-QA36 | Unknown outcomes use appropriate wording. |

## 30.6 Accessibility and localization

| ID | Acceptance criterion |
|---|---|
| TC-QA37 | Applicable text contrast requirements pass. |
| TC-QA38 | Screen-reader labels remain meaningful. |
| TC-QA39 | Numerical values are accessibly communicated. |
| TC-QA40 | Localization resources remain centralized. |
| TC-QA41 | Raw localization keys are absent. |
| TC-QA42 | Required Arabic and English content is complete. |
| TC-QA43 | Applicable text enlargement is verified. |
| TC-QA44 | Actual rendered typography has been inspected. |

No criterion may be marked as passed without appropriate review or testing evidence.

---

# 31. Permanent instructions for Claude

You are working within Salona's approved Product Design Constitution.

All typography, interface content and localization must follow Chapter 03.

## 31.1 Typography

- Use IBM Plex Sans Arabic for Arabic content.
- Use IBM Plex Sans for English content.
- Use the approved typography scale.
- Use weights 400, 500 and 600 as the ordinary standard.
- Reserve weight 700 for exceptional emphasis.
- Do not introduce new font families or arbitrary sizes.
- Maintain natural Arabic letter connections and spacing.
- Use approved semantic text colours.
- Preserve readable supporting information.

## 31.2 Content hierarchy

- Establish one clear page identity.
- Prioritize actual customer information.
- Keep headings concise.
- Use typography and spacing to organize content.
- Avoid oversized marketing headlines.
- Avoid excessive boldness.
- Do not place ordinary information inside unnecessary decorative containers.

## 31.3 UX writing

- Write natural, clear Arabic.
- Use concise functional terminology.
- Use feminine wording where appropriate.
- Avoid generic AI-generated copy.
- Avoid promotional beauty slogans in functional workflows.
- Avoid unnecessary explanations.
- Use explicit labels for consequential actions.
- Communicate the actual customer outcome.

## 31.4 Commercial content

- Preserve complete price values and qualifiers.
- Distinguish fixed, starting, estimated and consultation-based pricing.
- Never present an estimated amount as a confirmed final price.
- Clearly communicate additional charges.
- Preserve the approved payment arrangement.
- Distinguish booking requests from confirmed bookings.
- Never invent prices, fees, discounts or commercial conditions.

## 31.5 Text adaptation

- Allow essential information to wrap.
- Support long Arabic and English names.
- Do not truncate material booking information.
- Do not shrink essential text to force it into fixed containers.
- Preserve accessibility scaling.
- Evaluate realistic content.

## 31.6 Localization

- Use centralized localization resources.
- Maintain approved Arabic terminology.
- Provide equivalent English functionality.
- Preserve original names and customer-generated content.
- Handle numbers and mixed-language content correctly.
- Do not create independent competing translations.

## 31.7 Verification

Before completing any screen, inspect:

1. Font family.
2. Font size.
3. Font weight.
4. Line height.
5. Text colour.
6. Information hierarchy.
7. Arabic shaping.
8. Text wrapping.
9. Content clarity.
10. Commercial accuracy.
11. Terminology consistency.
12. Accessibility.

Report deviations, unresolved content requirements and actual verification results.

Do not claim typography compliance if the rendered implementation has not been inspected.

---

# 32. Consolidated typography decisions

| Subject | Governing direction |
|---|---|
| Arabic typeface | IBM Plex Sans Arabic |
| English typeface | IBM Plex Sans |
| Ordinary font weights | 400, 500 and 600 |
| Exceptional font weight | 700 |
| Page title | 24/34 |
| Section title | 20/28 |
| Content heading | 18/26 |
| Body text | 16/24 |
| Functional label | 15/22 |
| Secondary text | 14/22 |
| Caption | 13/20 |
| Compact label | 12/18 |
| Arabic alignment | Logical start |
| English alignment | Logical start |
| Artificial Arabic character spacing | Prohibited |
| Essential text truncation | Prohibited |
| Generic marketing content | Avoid in functional screens |
| UX writing | Minimum necessary content |
| Arabic style | Natural, simplified professional Arabic |
| Localization | Centralized |
| Numerical format | Approved Saudi localization |
| Prices | Complete with applicable qualifiers |
| Booking outcomes | Authoritatively established |
| Accessibility | Mandatory applicable requirements |

---

# 33. Outstanding implementation validation

The following must be evaluated against Salona's actual implementation.

| Subject | Required verification |
|---|---|
| Font resources | Authoritative approved files |
| Font integration | Actual web or native architecture |
| Font weights | Correct loaded font variants |
| Font fallback | Actual rendering |
| Typography token names | Existing codebase conventions |
| Text components | Shared implementation |
| Arabic shaping | Actual devices and browsers |
| Line heights | Rendered Arabic and English |
| Text contrast | Actual component surfaces |
| Numerical alignment | Supported font features |
| Currency symbol | Approved symbol implementation |
| Localization registry | Actual language resources |
| Dynamic plurals | Locale-aware implementation |
| Long content | Representative testing |
| Text enlargement | Actual accessibility behaviour |
| Booking status messages | Authoritative lifecycle mapping |
| Commercial labels | Approved business requirements |
| Notifications | Actual supported communication system |

Chapter approval establishes typography and content direction.

It does not establish completed technical implementation or verified production accessibility.

---

# 34. Final governing statement

Typography must make Salona understandable.

Content must help customers act confidently.

Arabic must feel native rather than translated.

English must provide equivalent functionality.

Prices must remain transparent.

Booking information must remain complete.

System messages must communicate actual outcomes.

Every word must serve a meaningful purpose.

Every text element must inherit the approved design system.

Salona must remain visually refined, compact and accessible without sacrificing information or functionality.

**Clear typography. Natural Arabic. Useful content. No unnecessary words.**

**End of Chapter 03: Typography & Content.**