# SALONA Component Anatomy Register

Version 1.0.0, 2026-12-14. Subject to final product owner approval.
Registry REG-04. References: Ch05 (51 components), Ch06, Ch07, Ch08, Ch10 · REG-01 Colour v1.1.0 (approved) · REG-02 Typography v1.0.0 (pending) · REG-03 Tokens v1.0.0 (pending).
Application implementation and test evidence: **not available** (CM-D02). Design Center demos are reference renderings only.

Elements use logical start and end. Dimensions resolve from REG-03.

## BT-01 Primary button · زر أساسي
- **Purpose:** The one main action in a task region. **Use:** Confirm, continue, submit registration, apply filters. **Avoid:** Repeated list items; more than one per region; decoration.
- **Required:** Container, Label (or icon with accessible name for BT-07)
- **Optional:** Leading or trailing icon (logical start/end), Loading indicator (replaces label, keeps size)
- **Width:** Content, equal, proportionate, full available (focused tasks only) or icon (§3.4)
- **Dimensions:** `button.sm.min-height` 32px, `button.md.min-height` 40px, `button.primary.min-height` 48px, `button.lg.min-height` 52px, `button.*.padding-inline`, `button.*.radius`, `button.*.icon`, `button.icon-gap` 8px, `touch.target` 48px
- **Composed of:** LD-02, CR-FD-01
- **Source:** Ch05 §3.2–3.7

## BT-02 Secondary button · زر ثانوي
- **Purpose:** Alternative action next to a primary. **Use:** Change appointment, clear filters, view booking. **Avoid:** Competing with the primary at equal emphasis.
- **Required:** Container, Label (or icon with accessible name for BT-07)
- **Optional:** Leading or trailing icon (logical start/end), Loading indicator (replaces label, keeps size)
- **Width:** Content, equal, proportionate, full available (focused tasks only) or icon (§3.4)
- **Dimensions:** `button.sm.min-height` 32px, `button.md.min-height` 40px, `button.primary.min-height` 48px, `button.lg.min-height` 52px, `button.*.padding-inline`, `button.*.radius`, `button.*.icon`, `button.icon-gap` 8px, `touch.target` 48px
- **Composed of:** —
- **Source:** Ch05 §3.2

## BT-03 Tertiary button · زر ثالثي
- **Purpose:** Low-emphasis action on a neutral fill. **Use:** View all inside sections. **Avoid:** Primary commitments.
- **Required:** Container, Label (or icon with accessible name for BT-07)
- **Optional:** Leading or trailing icon (logical start/end), Loading indicator (replaces label, keeps size)
- **Width:** Content, equal, proportionate, full available (focused tasks only) or icon (§3.4)
- **Dimensions:** `button.sm.min-height` 32px, `button.md.min-height` 40px, `button.primary.min-height` 48px, `button.lg.min-height` 52px, `button.*.padding-inline`, `button.*.radius`, `button.*.icon`, `button.icon-gap` 8px, `touch.target` 48px
- **Composed of:** —
- **Source:** Ch05 §3.2

## BT-04 Text action · إجراء نصي
- **Purpose:** Inline low-emphasis action. **Use:** View all, resend verification code. **Avoid:** Material commitments; standalone primary actions.
- **Required:** Container, Label (or icon with accessible name for BT-07)
- **Optional:** Leading or trailing icon (logical start/end), Loading indicator (replaces label, keeps size)
- **Width:** Content, equal, proportionate, full available (focused tasks only) or icon (§3.4)
- **Dimensions:** `button.sm.min-height` 32px, `button.md.min-height` 40px, `button.primary.min-height` 48px, `button.lg.min-height` 52px, `button.*.padding-inline`, `button.*.radius`, `button.*.icon`, `button.icon-gap` 8px, `touch.target` 48px
- **Composed of:** —
- **Source:** Ch05 §3.2, §3.5

## BT-05 Destructive button · زر حذف
- **Purpose:** Confirm an irreversible or consequential action. **Use:** Delete account in a confirmation dialog. **Avoid:** Cancel actions that are not destructive; first-level screens.
- **Required:** Container, Label (or icon with accessible name for BT-07)
- **Optional:** Leading or trailing icon (logical start/end), Loading indicator (replaces label, keeps size)
- **Width:** Content, equal, proportionate, full available (focused tasks only) or icon (§3.4)
- **Dimensions:** `button.sm.min-height` 32px, `button.md.min-height` 40px, `button.primary.min-height` 48px, `button.lg.min-height` 52px, `button.*.padding-inline`, `button.*.radius`, `button.*.icon`, `button.icon-gap` 8px, `touch.target` 48px
- **Composed of:** —
- **Source:** Ch05 §3.2, §3.5

## BT-06 Destructive text action · إجراء حذف نصي
- **Purpose:** Entry point to a consequential action. **Use:** Cancel booking link on booking details. **Avoid:** Final confirmation (use BT-05 in OV-03).
- **Required:** Container, Label (or icon with accessible name for BT-07)
- **Optional:** Leading or trailing icon (logical start/end), Loading indicator (replaces label, keeps size)
- **Width:** Content, equal, proportionate, full available (focused tasks only) or icon (§3.4)
- **Dimensions:** `button.sm.min-height` 32px, `button.md.min-height` 40px, `button.primary.min-height` 48px, `button.lg.min-height` 52px, `button.*.padding-inline`, `button.*.radius`, `button.*.icon`, `button.icon-gap` 8px, `touch.target` 48px
- **Composed of:** —
- **Source:** Ch05 §3.2, §3.5

## BT-07 Icon action · زر أيقونة
- **Purpose:** Compact recognisable action. **Use:** Favourite, share, close, more. **Avoid:** Actions that are not recognisable from an icon alone.
- **Required:** Icon, Accessible name
- **Optional:** Neutral or outlined container (§6.7), Filled icon for saved state
- **Width:** Content, equal, proportionate, full available (focused tasks only) or icon (§3.4)
- **Dimensions:** `button.sm.min-height` 32px, `button.md.min-height` 40px, `button.primary.min-height` 48px, `button.lg.min-height` 52px, `button.*.padding-inline`, `button.*.radius`, `button.*.icon`, `button.icon-gap` 8px, `touch.target` 48px
- **Composed of:** —
- **Source:** Ch05 §3.2, §3.8

## IN-01 Standard text input · حقل نص
- **Purpose:** Names and personal information. **Use:** Full name. **Avoid:** Choices from a short list.
- **Required:** Visible label, Field container, Value or placeholder
- **Optional:** Helper text, Error text, Leading/trailing icon, Clear action
- **Width:** Full available width inside screen margins
- **Dimensions:** `input.default.min-height` 48px, `input.sm.min-height` 40px, `input.lg.min-height` 52px, `input.radius` 8px, `input.padding-inline` 12px, `input.label-gap` 8px, `input.helper-gap` 4px, `space.form.field-gap` 16px, `border.interactive` 1px, `border.focus` 2px
- **Composed of:** —
- **Source:** Ch05 §4.2–4.5

## IN-02 Search input · حقل البحث
- **Purpose:** Salon and service discovery. **Use:** Home, Explore, Search. **Avoid:** Ordinary form fields.
- **Required:** Search icon, Field, Accessible name (visible label optional)
- **Optional:** Clear action, Adjacent filter action
- **Width:** Full available width inside screen margins
- **Dimensions:** `search.min-height` 44px, `search.radius` 10px, `space.12` 12px, `space.icon-label` 8px, `icon.size.md` 20px
- **Composed of:** CR-FD-01, BT-07
- **Source:** Ch05 §4.6

## IN-03 Phone number input · رقم الجوال
- **Purpose:** Authentication and contact. **Use:** Sign-in, contact details. **Avoid:** Other numbers.
- **Required:** Visible label, Field container, Value or placeholder
- **Optional:** Helper text, Error text, Leading/trailing icon, Clear action
- **Width:** Full available width inside screen margins
- **Dimensions:** `input.default.min-height` 48px, `input.sm.min-height` 40px, `input.lg.min-height` 52px, `input.radius` 8px, `input.padding-inline` 12px, `input.label-gap` 8px, `input.helper-gap` 4px, `space.form.field-gap` 16px, `border.interactive` 1px, `border.focus` 2px
- **Composed of:** —
- **Source:** Ch05 §4.7

## IN-04 OTP input · رمز التحقق
- **Purpose:** Verification. **Use:** Sign-in verification. **Avoid:** Any other numeric entry.
- **Required:** Visible label, Field container, Value or placeholder
- **Optional:** Helper text, Error text, Leading/trailing icon, Clear action
- **Width:** Full available width inside screen margins
- **Dimensions:** `input.default.min-height` 48px, `input.sm.min-height` 40px, `input.lg.min-height` 52px, `input.radius` 8px, `input.padding-inline` 12px, `input.label-gap` 8px, `input.helper-gap` 4px, `space.form.field-gap` 16px, `border.interactive` 1px, `border.focus` 2px
- **Composed of:** —
- **Source:** Ch05 §4.8

## IN-05 Email input · البريد الإلكتروني
- **Purpose:** Communication and account details. **Use:** Account details. **Avoid:** Required fields where email is not needed.
- **Required:** Visible label, Field container, Value or placeholder
- **Optional:** Helper text, Error text, Leading/trailing icon, Clear action
- **Width:** Full available width inside screen margins
- **Dimensions:** `input.default.min-height` 48px, `input.sm.min-height` 40px, `input.lg.min-height` 52px, `input.radius` 8px, `input.padding-inline` 12px, `input.label-gap` 8px, `input.helper-gap` 4px, `space.form.field-gap` 16px, `border.interactive` 1px, `border.focus` 2px
- **Composed of:** —
- **Source:** Ch05 §4.2, §4.14

## IN-06 Numeric input · حقل رقمي
- **Purpose:** Numerical information. **Use:** Quantity. **Avoid:** Identifiers like phone numbers.
- **Required:** Visible label, Field container, Value or placeholder
- **Optional:** Helper text, Error text, Leading/trailing icon, Clear action
- **Width:** Full available width inside screen margins
- **Dimensions:** `input.default.min-height` 48px, `input.sm.min-height` 40px, `input.lg.min-height` 52px, `input.radius` 8px, `input.padding-inline` 12px, `input.label-gap` 8px, `input.helper-gap` 4px, `space.form.field-gap` 16px, `border.interactive` 1px, `border.focus` 2px
- **Composed of:** —
- **Source:** Ch05 §4.2, §4.14

## IN-07 Multiline text input · نص متعدد الأسطر
- **Purpose:** Notes, reviews and descriptions. **Use:** Notes for the salon (optional). **Avoid:** Mandatory questionnaires.
- **Required:** Visible label, Field container, Value or placeholder
- **Optional:** Helper text, Error text, Leading/trailing icon, Clear action
- **Width:** Full available width inside screen margins
- **Dimensions:** `textarea.min-height` 96px, `input.radius` 8px, `space.12` 12px
- **Composed of:** —
- **Source:** Ch05 §4.10

## IN-08 Selection field · حقل اختيار
- **Purpose:** Controlled option selection. **Use:** Neighbourhood (opens searchable sheet). **Avoid:** Small sets (use radios or segmented control).
- **Required:** Visible label, Field container, Value or placeholder
- **Optional:** Helper text, Error text, Leading/trailing icon, Clear action
- **Width:** Full available width inside screen margins
- **Dimensions:** `input.default.min-height` 48px, `input.sm.min-height` 40px, `input.lg.min-height` 52px, `input.radius` 8px, `input.padding-inline` 12px, `input.label-gap` 8px, `input.helper-gap` 4px, `space.form.field-gap` 16px, `border.interactive` 1px, `border.focus` 2px
- **Composed of:** —
- **Source:** Ch05 §4.9

## IN-09 Date input · اختيار التاريخ
- **Purpose:** Date selection. **Use:** Appointment date (rendered as SL-10 date tiles). **Avoid:** Free-text dates.
- **Required:** Visible label, Field container, Value or placeholder
- **Optional:** Helper text, Error text, Leading/trailing icon, Clear action
- **Width:** Full available width inside screen margins
- **Dimensions:** `input.default.min-height` 48px, `input.sm.min-height` 40px, `input.lg.min-height` 52px, `input.radius` 8px, `input.padding-inline` 12px, `input.label-gap` 8px, `input.helper-gap` 4px, `space.form.field-gap` 16px, `border.interactive` 1px, `border.focus` 2px
- **Composed of:** SL-10
- **Source:** Ch05 §4.9, §7.11
- **Note:** Implemented through SL-10; kept as its own ID because Ch05 lists it

## IN-10 Time input · اختيار الوقت
- **Purpose:** Time selection. **Use:** Appointment time (rendered as SL-10 time slots). **Avoid:** Free-text times.
- **Required:** Visible label, Field container, Value or placeholder
- **Optional:** Helper text, Error text, Leading/trailing icon, Clear action
- **Width:** Full available width inside screen margins
- **Dimensions:** `input.default.min-height` 48px, `input.sm.min-height` 40px, `input.lg.min-height` 52px, `input.radius` 8px, `input.padding-inline` 12px, `input.label-gap` 8px, `input.helper-gap` 4px, `space.form.field-gap` 16px, `border.interactive` 1px, `border.focus` 2px
- **Composed of:** SL-10
- **Source:** Ch05 §4.9, §7.12
- **Note:** Implemented through SL-10

## IN-11 Checkbox and radio input · اختيارات
- **Purpose:** Structured choices and consent. **Use:** Grouping wrapper for SL-06 and SL-07 inside forms. **Avoid:** Duplicating SL-06/SL-07.
- **Required:** Visible label, Field container, Value or placeholder
- **Optional:** Helper text, Error text, Leading/trailing icon, Clear action
- **Width:** Full available width inside screen margins
- **Dimensions:** `input.default.min-height` 48px, `input.sm.min-height` 40px, `input.lg.min-height` 52px, `input.radius` 8px, `input.padding-inline` 12px, `input.label-gap` 8px, `input.helper-gap` 4px, `space.form.field-gap` 16px, `border.interactive` 1px, `border.focus` 2px
- **Composed of:** SL-06, SL-07
- **Source:** Ch05 §4.2 → §7.7–7.8
- **Note:** Ch05 says these are governed by §7; the registry treats IN-11 as the form group that composes SL-06/SL-07

## IN-12 File and image input · رفع صورة
- **Purpose:** Approved uploads. **Use:** Review photo (where functionally approved). **Avoid:** Unapproved data collection.
- **Required:** Visible label, Field container, Value or placeholder
- **Optional:** Helper text, Error text, Leading/trailing icon, Clear action
- **Width:** Full available width inside screen margins
- **Dimensions:** `input.default.min-height` 48px, `input.sm.min-height` 40px, `input.lg.min-height` 52px, `input.radius` 8px, `input.padding-inline` 12px, `input.label-gap` 8px, `input.helper-gap` 4px, `space.form.field-gap` 16px, `border.interactive` 1px, `border.focus` 2px
- **Composed of:** —
- **Source:** Ch05 §4.2; Ch07 SS-26/27
- **Note:** No Design Center demo. Ch05 gives no dimensions; upload copy exists (§4.12)

## CL-01 Salon discovery card · بطاقة صالون
- **Purpose:** Borderless photographic listing for comparison. **Use:** Home, Explore grids. **Avoid:** Adding borders, shadows or promotional badges.
- **Required:** Photo 4:3 r10, Salon name, Location
- **Optional:** Rating + review count, Distance, Starting price, Favourite (BT-07)
- **Width:** Full width inside screen margins
- **Dimensions:** `salon.image-ratio` 4 / 3, `salon.image-radius` 10px, `space.8` 8px, `space.text.related` 4px, `salon.grid-gap` 12px, `layout.discovery.min-column` 160px
- **Composed of:** CR-TX-02, CR-CT-01, BT-07, CR-FD-01
- **Source:** Ch05 §5.3

## CL-02 Salon search result · نتيجة بحث
- **Purpose:** Compact horizontal result row. **Use:** Search results. **Avoid:** Cards with borders.
- **Required:** Thumbnail 1:1 96–112 r10, Name, Location
- **Optional:** Rating, Price, Availability
- **Width:** Full width inside screen margins
- **Dimensions:** `salon.search-image` 100px, `salon.image-radius` 10px, `space.12` 12px, `border.divider` 1px
- **Composed of:** CR-TX-02, CR-CT-01, CR-FD-02
- **Source:** Ch05 §5.4

## CL-03 Service row · صف خدمة
- **Purpose:** Flat list row for choosing services. **Use:** Salon services, booking review. **Avoid:** Decorative cards; preselecting paid options.
- **Required:** Name, Duration, Price with qualifier, Add control (32, r6, 48 target)
- **Optional:** Description, Thumbnail 72–80 r8, Variant chooser
- **Width:** Full width inside screen margins
- **Dimensions:** `service-row.min-height` 64px, `service-row.padding-block` 12px, `service-row.gap` 8px, `service-row.action` 32px, `service-row.action-radius` 6px, `service-row.thumb` 72px, `space.text.related` 4px
- **Composed of:** CR-TX-02, SL-10, CR-FD-02, OV-01
- **Source:** Ch05 §5.5–5.6, §7.13

## CL-04 Service category · فئة الخدمات
- **Purpose:** Open section that groups services. **Use:** Section heading over service rows. **Avoid:** Cards around categories.
- **Required:** Category heading
- **Optional:** Count, Expand/collapse (OV-01)
- **Width:** Full width inside screen margins
- **Dimensions:** `space.text.related` 4px, `border.divider` 1px
- **Composed of:** —
- **Source:** Ch05 §5.2
- **Note:** No Design Center demo; no dimensions in Ch05 beyond typography (REG-02 section title)

## CL-05 Specialist row · صف المختصة
- **Purpose:** Choose a specialist. **Use:** Time step. **Avoid:** Invented qualifications or availability.
- **Required:** Portrait (circle, initials fallback), Name, Role
- **Optional:** Rating, Availability, Selection indicator (radio)
- **Width:** Full width inside screen margins
- **Dimensions:** `specialist.row-min-height` 64px, `specialist.avatar` 48px, `radius.role.avatar` 50%
- **Composed of:** SL-07, CR-CT-01
- **Source:** Ch05 §5.7

## CL-06 Specialist gallery item · معرض المختصات
- **Purpose:** Portrait with open information. **Use:** Salon profile team section. **Avoid:** Cards with shadows.
- **Required:** —
- **Optional:** —
- **Width:** Full width inside screen margins
- **Dimensions:** `space.text.related` 4px, `border.divider` 1px
- **Composed of:** —
- **Source:** Ch05 §5.2
- **Note:** Shown inside the SpecialistRow card; no separate dimensions in Ch05

## CL-07 Upcoming booking card · بطاقة الحجز القادم
- **Purpose:** Structured container for an upcoming appointment. **Use:** Home, Bookings. **Avoid:** Showing unverified status or payment.
- **Required:** Salon, Services, Date and time, Status (SL-04)
- **Optional:** Specialist, Price and payment arrangement, Reference, Next action
- **Width:** Full width inside screen margins
- **Dimensions:** `card.radius` 12px, `card.padding` 16px, `border.structural` 1px, `card.elevation` none
- **Composed of:** SL-04, CR-TX-02, BT-02, BT-04, CR-FD-01
- **Source:** Ch05 §5.8

## CL-08 Previous booking row · حجز سابق
- **Purpose:** Compact history row. **Use:** Bookings → previous. **Avoid:** Cards.
- **Required:** Salon, Date, Status where relevant
- **Optional:** Thumbnail, Rebook action
- **Width:** Full width inside screen margins
- **Dimensions:** `list-row.padding-block` 12px, `border.divider` 1px
- **Composed of:** SL-04, BT-04, CR-FD-02
- **Source:** Ch05 §5.8

## CL-09 Review row · صف مراجعة
- **Purpose:** Open customer review. **Use:** Salon profile. **Avoid:** Fabricated or implied-verified reviews.
- **Required:** Reviewer display name, Rating, Date, Text
- **Optional:** Photo, Expand (OV-01), Verified mark only if verification exists, Salon response
- **Width:** Full width inside screen margins
- **Dimensions:** `space.text.related` 4px, `border.divider` 1px
- **Composed of:** CR-CT-01, OV-01
- **Source:** Ch05 §5.9

## CL-10 Notification row · صف إشعار
- **Purpose:** Flat notification item. **Use:** Notifications. **Avoid:** Colour-only unread state.
- **Required:** Title, Timestamp
- **Optional:** Status icon, Supporting text
- **Width:** Full width inside screen margins
- **Dimensions:** `list-row.min-height` 48px, `icon.size.md` 20px, `space.12` 12px
- **Composed of:** CR-FD-01, SL-05, CR-FD-02
- **Source:** Ch05 §5.10

## CL-11 Settings row · صف إعدادات
- **Purpose:** Flat functional list row. **Use:** Account. **Avoid:** Cards.
- **Required:** Label
- **Optional:** Leading icon 20, Value, Chevron 16 (mirrors), Toggle (SL-08)
- **Width:** Full width inside screen margins
- **Dimensions:** `list-row.min-height` 48px, `list-row.padding-block` 12px, `icon.size.md` 20px, `icon.size.sm` 16px, `space.12` 12px
- **Composed of:** CR-FD-01, SL-08, CR-FD-02
- **Source:** Ch05 §5.10

## CL-12 Pricing summary · ملخص السعر
- **Purpose:** Open structured commercial information. **Use:** Review, Confirmed, Manage. **Avoid:** Calculating prices in the component.
- **Required:** Line items, Total or estimated total (labelled)
- **Optional:** Additional charges, Discount, Payment arrangement, Cancellation fee
- **Width:** Full width inside screen margins
- **Dimensions:** `space.text.related` 4px, `border.divider` 1px
- **Composed of:** CR-TX-02, CR-FD-02, CL-14
- **Source:** Ch05 §5.2; Ch03 pricing

## CL-13 Promotional card · بطاقة ترويجية
- **Purpose:** Approved imagery or brand treatment. **Use:** Verified offers only. **Avoid:** False urgency, scarcity or popularity.
- **Required:** —
- **Optional:** —
- **Width:** Full width inside screen margins
- **Dimensions:** `radius.role.image` 10px, `radius.role.container` 12px
- **Composed of:** —
- **Source:** Ch05 §5.2, §5.13, §7.5
- **Note:** No Design Center demo

## CL-14 Contextual information container · معلومة سياقية
- **Purpose:** Neutral supporting surface. **Use:** Cancellation conditions, notes, warnings. **Avoid:** Large tinted banners.
- **Required:** —
- **Optional:** —
- **Width:** Full width inside screen margins
- **Dimensions:** `context.radius` 8px, `context.padding` 12px
- **Composed of:** —
- **Source:** Ch05 §5.12

## CL-15 Selection card · بطاقة اختيار
- **Purpose:** Functional boundary for a selectable choice. **Use:** Service variant, payment arrangement. **Avoid:** Decoration.
- **Required:** Label, Indicator (radio or check)
- **Optional:** Supporting text, Price
- **Width:** Full width inside screen margins
- **Dimensions:** `radius.role.control` 8px, `space.12` 12px, `border.interactive` 1px, `border.selected` 2px
- **Composed of:** SL-07, SL-06
- **Source:** Ch05 §5.11
- **Note:** No Design Center demo

## SL-01 Filter chip · شريحة تصفية
- **Purpose:** Refine displayed results. **Use:** Search, Explore. **Avoid:** Navigation.
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** `chip.height` 32px, `chip.radius` 6px, `chip.padding-inline` 12px, `chip.gap` 8px, `chip.icon` 16px
- **Composed of:** CR-FD-01
- **Source:** Ch05 §7.3

## SL-02 Selected chip · شريحة مختارة
- **Purpose:** Show active selection. **Use:** Active filters. **Avoid:** Colour-only selection (check mark required, REG-01).
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** `chip.height` 32px, `chip.radius` 6px
- **Composed of:** —
- **Source:** Ch05 §7.3
- **Note:** A state of SL-01 visually; Ch05 keeps its own ID

## SL-03 Removable chip · شريحة قابلة للإزالة
- **Purpose:** Remove an active filter or selection. **Use:** Active filter bar. **Avoid:** Undo of non-reversible actions.
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** —
- **Composed of:** CR-FD-01
- **Source:** Ch05 §7.3

## SL-04 Status indicator · مؤشر الحالة
- **Purpose:** Communicate an actual system state. **Use:** Booking status. **Avoid:** Invented or optimistic statuses.
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** —
- **Composed of:** —
- **Source:** Ch05 §7.4; Ch07 ST-*

## SL-05 Numerical badge · شارة رقمية
- **Purpose:** Relevant counts. **Use:** Unread notifications. **Avoid:** Zero counts (hide).
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** `badge.min-size` 16px
- **Composed of:** —
- **Source:** Ch05 §7.6

## SL-06 Checkbox · مربع اختيار
- **Purpose:** Independent multiple choices and consent. **Use:** Optional add-ons, explicit consent. **Avoid:** Preselected paid add-ons or consent.
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** `checkbox.size` 20px, `checkbox.radius` 4px, `checkbox.check` 16px, `touch.target` 48px
- **Composed of:** —
- **Source:** Ch05 §7.7
- **Note:** Partially selected not supported in Ch05

## SL-07 Radio button · زر اختيار
- **Purpose:** Mutually exclusive choices. **Use:** Service variant, specialist. **Avoid:** Independent choices.
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** `radio.size` 20px, `radio.indicator` 10px, `touch.target` 48px
- **Composed of:** —
- **Source:** Ch05 §7.8

## SL-08 Toggle · مفتاح
- **Purpose:** Ongoing binary preference. **Use:** Notification settings. **Avoid:** Confirming bookings, charges or legal agreements.
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** `toggle.width` 44px, `toggle.height` 26px, `toggle.thumb` 20px, `toggle.radius` 9999px, `motion.toggle` 150ms
- **Composed of:** —
- **Source:** Ch05 §7.9

## SL-09 Segmented control · تبديل العرض
- **Purpose:** Switch closely related views. **Use:** Bookings upcoming / previous. **Avoid:** More than 4 segments; long labels.
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** `segment.height` 40px, `segment.radius` 8px, `segment.selected-radius` 6px
- **Composed of:** —
- **Source:** Ch05 §7.10

## SL-10 Selection tile · خانة اختيار
- **Purpose:** Select a date, time or structured option. **Use:** Time step date tiles and slots. **Avoid:** Implying a reservation.
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** `date-tile.min-height` 56px, `date-tile.radius` 8px, `time-slot.min-height` 40px, `time-slot.radius` 8px, `time-slot.gap` 8px
- **Composed of:** —
- **Source:** Ch05 §7.11–7.13

## OV-01 Inline expansion · توسيع
- **Purpose:** Show additional content in place. **Use:** Service description, review text. **Avoid:** Hiding essential information.
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** `motion.expand` 200ms, `motion.collapse` 200ms
- **Composed of:** —
- **Source:** Ch05 §8.2–8.3
- **Note:** No Design Center demo

## OV-02 Bottom sheet · ورقة سفلية
- **Purpose:** Contextual selection. **Use:** Filters, service variants, neighbourhood. **Avoid:** Stacking sheets; committing on dismiss.
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** `sheet.radius` 24px, `sheet.padding` 16px, `sheet.section-gap` 24px, `sheet.handle-width` 32px, `sheet.handle-height` 4px, `footer.padding-bottom` calc(12px + env(safe-area-inset-bottom, 0px)), `motion.sheet.enter` 260ms, `motion.sheet.exit` 200ms, `opacity.scrim` 0.4, `layer.modal` 500
- **Composed of:** BT-01, BT-07, SL-01, SL-07
- **Source:** Ch05 §8.4–8.6

## OV-03 Modal dialog · نافذة حوار
- **Purpose:** Consequential decision. **Use:** Cancel confirmed booking, delete account. **Avoid:** Redundant confirmations (submit reviewed booking).
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** `dialog.max-width` 360px, `dialog.margin` 24px, `dialog.padding` 24px, `dialog.radius` 16px, `dialog.elevation` 0 8px 24px rgba(0, 0, 0, 0.12), `motion.dialog.enter` 200ms, `motion.dialog.exit` 150ms, `opacity.scrim` 0.4, `layer.modal` 500
- **Composed of:** BT-05, BT-02
- **Source:** Ch05 §8.7–8.8

## OV-04 Popover · قائمة منبثقة
- **Purpose:** Small contextual menu. **Use:** Sort, more actions. **Avoid:** Long content (use sheet).
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** `popover.min-width` 180px, `popover.max-width` 260px, `popover.radius` 12px, `popover.padding` 8px, `popover.row-min-height` 44px, `popover.elevation` 0 4px 12px rgba(0, 0, 0, 0.08), `motion.popover.enter` 150ms, `motion.popover.exit` 100ms
- **Composed of:** —
- **Source:** Ch05 §8.9

## OV-05 Toast · رسالة عابرة
- **Purpose:** Noncritical verified feedback. **Use:** Favourite saved. **Avoid:** Being the only place for booking, money or recovery information.
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** `toast.radius` 8px, `toast.padding-inline` 16px, `toast.padding-block` 12px, `toast.duration` 3000ms, `motion.toast.enter` 150ms, `layer.notification` 600
- **Composed of:** —
- **Source:** Ch05 §8.10

## OV-06 Snackbar · شريط إشعار
- **Purpose:** Temporary feedback with optional action. **Use:** Undo a genuinely reversible action. **Avoid:** Undo for irreversible operations.
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** —
- **Composed of:** —
- **Source:** Ch05 §8.11
- **Note:** No dimensions in Ch05; registry reuses toast tokens (proposed)

## OV-07 Full-screen modal · شاشة كاملة مؤقتة
- **Purpose:** Immersive temporary task. **Use:** Gallery, image preview, map. **Avoid:** Short messages and ordinary selections.
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** —
- **Composed of:** —
- **Source:** Ch05 §8.12
- **Note:** No Design Center demo

## CR-FD-01 Icon · أيقونة
- **Purpose:** Lucide outline icon. **Use:** All functional icons. **Avoid:** Decorative icons on ordinary buttons.
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** `icon.size.*`, `icon.stroke` 1.75
- **Composed of:** —
- **Source:** Ch05 §6 (CD-04)
- **Note:** Ch05 §11 excludes icons from the 51 count; registered here as a shared primitive

## CR-FD-02 Divider · فاصل
- **Purpose:** Separate rows and sections. **Use:** Lists. **Avoid:** Boxes around content.
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** `border.divider` 1px
- **Composed of:** —
- **Source:** Ch02 §7.2
- **Note:** Used by most rows; no Ch05 ID

## CR-TX-01 Sticky booking action · شريط الحجز الثابت
- **Purpose:** Persistent booking footer. **Use:** Salon, Time, Review. **Avoid:** Covering essential content or conditions.
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** `footer.margin-inline` 16px, `footer.padding-top` 12px, `footer.padding-bottom` calc(12px + env(safe-area-inset-bottom, 0px)), `button.primary.min-height` 48px, `elevation.sticky` 0 1px 3px rgba(0, 0, 0, 0.06)
- **Composed of:** BT-01, CR-TX-02, CR-FD-02
- **Source:** Ch05 §3.9
- **Note:** Approved spec without a Ch05 ID; Ch05 §11.1 names SalonaBookingFooter

## CR-TX-02 Price display · عرض السعر
- **Purpose:** One way to show amounts and qualifiers. **Use:** Service rows, cards, summary, footer. **Avoid:** Dropping qualifiers; calculating.
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** —
- **Composed of:** —
- **Source:** Ch03 pricing; Ch05 §5.5
- **Note:** Shared primitive inside CL-01/03/07/12 and the footer. Uses a no-break space before ر.س (T-D13)

## CR-CT-01 Rating summary · ملخص التقييم
- **Purpose:** Rating value and review count. **Use:** Cards, salon profile. **Avoid:** Showing a rating with no reviews.
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** `icon.size.sm` 16px
- **Composed of:** —
- **Source:** Ch05 §5.3, §5.9

## CR-NV-01 Header · الترويسة
- **Purpose:** Screen title and navigation actions. **Use:** Every screen. **Avoid:** Decorative panels (Tina, 2026-12-14: white headers).
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** `nav.header.height` 52px, `nav.header.icon` 24px, `layout.margin.standard` 16px
- **Composed of:** CR-NV-03, BT-07
- **Source:** Ch06 §3.7–3.8

## CR-NV-02 Bottom navigation · التنقل السفلي
- **Purpose:** Four primary destinations. **Use:** Root screens; hidden in focused booking flow. **Avoid:** Adding destinations; elevation.
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** `nav.bottom.height` 60px, `nav.bottom.icon` 24px, `nav.bottom.icon-label` 4px, `safe-area.footer` env(safe-area-inset-bottom, 0px)
- **Composed of:** CR-FD-01, SL-05
- **Source:** Ch06 §3.2, §3.5, §8.6

## CR-NV-03 Back action · رجوع
- **Purpose:** Return to previous screen. **Use:** HD-03, HD-05. **Avoid:** Using close for back.
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** `nav.header.icon` 24px, `touch.target` 48px
- **Composed of:** —
- **Source:** Ch05 §6.8; Ch06
- **Note:** Variant of BT-07 with direction rule

## LD-01 Inline loading indicator · مؤشر تحميل
- **Purpose:** Progressive loading. **Use:** While content or an operation loads. **Avoid:** Fake percentages or time estimates.
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** `loading.delay` 150ms, `skeleton.text-radius` 4px, `skeleton.text-height` 12px, `skeleton.heading-height` 20px, `progress.height` 4px
- **Composed of:** —
- **Source:** Ch07 loading register; §14.2
- **Note:** Ch07 ID

## LD-02 Button loading indicator · تحميل الزر
- **Purpose:** Progressive loading. **Use:** While content or an operation loads. **Avoid:** Fake percentages or time estimates.
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** `loading.delay` 150ms, `skeleton.text-radius` 4px, `skeleton.text-height` 12px, `skeleton.heading-height` 20px, `progress.height` 4px
- **Composed of:** —
- **Source:** Ch07 loading register; §14.2
- **Note:** Ch07 ID

## LD-03 Text skeleton · هيكل نص
- **Purpose:** Progressive loading. **Use:** While content or an operation loads. **Avoid:** Fake percentages or time estimates.
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** `loading.delay` 150ms, `skeleton.text-radius` 4px, `skeleton.text-height` 12px, `skeleton.heading-height` 20px, `progress.height` 4px
- **Composed of:** —
- **Source:** Ch07 loading register; §14.2
- **Note:** Ch07 ID

## LD-04 Image skeleton · هيكل صورة
- **Purpose:** Progressive loading. **Use:** While content or an operation loads. **Avoid:** Fake percentages or time estimates.
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** `loading.delay` 150ms, `skeleton.text-radius` 4px, `skeleton.text-height` 12px, `skeleton.heading-height` 20px, `progress.height` 4px
- **Composed of:** —
- **Source:** Ch07 loading register; §14.2
- **Note:** Ch07 ID

## LD-05 List skeleton · هيكل قائمة
- **Purpose:** Progressive loading. **Use:** While content or an operation loads. **Avoid:** Fake percentages or time estimates.
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** `loading.delay` 150ms, `skeleton.text-radius` 4px, `skeleton.text-height` 12px, `skeleton.heading-height` 20px, `progress.height` 4px
- **Composed of:** —
- **Source:** Ch07 loading register; §14.2
- **Note:** Ch07 ID

## LD-06 Determinate progress indicator · مؤشر تقدم
- **Purpose:** Progressive loading. **Use:** While content or an operation loads. **Avoid:** Fake percentages or time estimates.
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** `loading.delay` 150ms, `skeleton.text-radius` 4px, `skeleton.text-height` 12px, `skeleton.heading-height` 20px, `progress.height` 4px
- **Composed of:** —
- **Source:** Ch07 loading register; §14.2
- **Note:** Ch07 ID

## CR-SS-01 Empty state · حالة فارغة
- **Purpose:** Communicate a verified absence. **Use:** No bookings, no results, no favourites. **Avoid:** Using it for retrieval failures; illustrations.
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** `icon.size.display` 48px, `space.group.compact` 12px
- **Composed of:** CR-FD-01, BT-02
- **Source:** Ch07 ES-01…ES-07

## CR-SS-02 Error and recovery state · حالة خطأ
- **Purpose:** Show the verified problem and a safe recovery. **Use:** Retrieval, network, availability, commercial change. **Avoid:** Presenting unknown outcomes as failures.
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** —
- **Composed of:** CR-FD-01, BT-02, CL-14
- **Source:** Ch07 ER-01…ER-12, EP-01…EP-03

## CR-SS-03 Unknown outcome · نتيجة غير مؤكدة
- **Purpose:** Booking result not verified. **Use:** After a submission whose result is unknown. **Avoid:** Retry that could duplicate a booking.
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** —
- **Composed of:** BT-02, LD-01
- **Source:** Ch07 ST-20; Ch06 §7.13

## CR-SS-04 Dedicated outcome · شاشة النتيجة
- **Purpose:** Verified booking outcome. **Use:** Confirmed screen. **Avoid:** Showing success before verification.
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** —
- **Composed of:** —
- **Source:** Ch07 FB-05

## SH-01 Root screen template · قالب جذر
- **Purpose:** Root screen class. **Use:** Screen composition. **Avoid:** Screen-specific component variants.
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** `layout.margin`, `space.section` 24px
- **Composed of:** CR-NV-01, CR-NV-02, IN-02, CL-01, CL-07
- **Source:** Ch06 §4.1

## SH-02 Collection screen template · قالب مجموعة
- **Purpose:** Collection screen class. **Use:** Screen composition. **Avoid:** Screen-specific component variants.
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** `layout.margin`, `space.section` 24px
- **Composed of:** CR-NV-01, CL-02, SL-01, CR-SS-01
- **Source:** Ch06 §4.1

## SH-03 Entity screen template · قالب كيان
- **Purpose:** Entity screen class. **Use:** Screen composition. **Avoid:** Screen-specific component variants.
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** `layout.margin`, `space.section` 24px
- **Composed of:** CR-NV-01, CL-03, CL-09, CR-TX-01
- **Source:** Ch06 §4.1

## SH-04 Task screen template · قالب مهمة
- **Purpose:** Task screen class. **Use:** Screen composition. **Avoid:** Screen-specific component variants.
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** `layout.margin`, `space.section` 24px
- **Composed of:** CR-NV-01, SL-10, CL-05, CR-TX-01, IN-01
- **Source:** Ch06 §4.1

## SH-05 Outcome screen template · قالب نتيجة
- **Purpose:** Outcome screen class. **Use:** Screen composition. **Avoid:** Screen-specific component variants.
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** `layout.margin`, `space.section` 24px
- **Composed of:** CR-SS-04, CL-12, BT-01
- **Source:** Ch06 §4.1

## SH-06 Supporting screen template · قالب مساندة
- **Purpose:** Supporting screen class. **Use:** Screen composition. **Avoid:** Screen-specific component variants.
- **Required:** —
- **Optional:** —
- **Width:** Content-driven
- **Dimensions:** `layout.margin`, `space.section` 24px
- **Composed of:** CR-NV-01, CL-11
- **Source:** Ch06 §4.1
