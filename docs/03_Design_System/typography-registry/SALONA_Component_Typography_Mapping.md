# SALONA Component Typography Mapping
> Master Typography Registry v1.0.0 · 2026-12-14 · **Subject to final owner approval.** It consolidates approved Ch03 values and changes nothing in the customer app.

Every component text element points at a semantic style. Logical values are shown for review only, and nothing here defines a new size.


## Navigation

| Element | Size / line / weight | Semantic style | Colour | Wrap | Truncate | Note |
|---|---|---|---|---|---|---|
| Main page title | 24/34/600 | `type.page-title` | `color.text.primary` | Wrap | Never | — |
| Compact navigation title | 18/26/500–600 (600 used) | `type.nav-title` | `color.text.primary` | Wrap or 1 line + accessible full title | Limited | T-D03 |
| Bottom navigation label | 12/18/500 | `type.compact` | `color.nav.inactive` | 1 line, 1–2 words | No | — |
| Selected navigation label | 12/18/600 | `type.compact-selected` | `color.nav.active` | 1 line | No | — |
| Location label | 14/22/500 | `type.secondary-strong` | `color.text.primary` | 1 line | Limited | — |
| Navigation supporting information | 13/20/400 | `type.caption` | `color.text.secondary` | Wrap | Limited | — |
| Tab / segmented label | 14/22/500 | `type.secondary-strong` | `color.text.primary` | 1 line | No | Ch03 has no tab row; 14/500 used (T-D04) |
| Settings row title | 16/24/400 | `type.body` | `color.text.primary` | Wrap | No | — |

## Actions

| Element | Size / line / weight | Semantic style | Colour | Wrap | Truncate | Note |
|---|---|---|---|---|---|---|
| Small button | 13/20/500 | `type.caption-strong` | `per button colour` | Wrap; height grows | Never | — |
| Standard / primary / secondary / tertiary / destructive button | 15/22/500 | `type.label` | `per button colour` | Wrap; height grows | Never | — |
| Exceptional large button | 16/24/500 | `type.body-strong` | `per button colour` | Wrap | Never | — |
| Text action | 14–15 (15 proposed)/22/500 | `type.label` | `color.action.text.fg` | Wrap | Never | T-D04 |
| Filter chip | 13/20/500 | `type.caption-strong` | `color.text.primary / selection.fg` | 1 line | Limited | — |

## Forms

| Element | Size / line / weight | Semantic style | Colour | Wrap | Truncate | Note |
|---|---|---|---|---|---|---|
| Input value | 16/24/400 | `type.body` | `color.text.primary` | Single-line scrolls; multiline wraps | No | 16 also prevents iOS zoom on focus |
| Input label | 14/22/500 | `type.secondary-strong` | `color.text.body` | Wrap | Never | Persistent; never replaced by placeholder |
| Placeholder | 16/24/400 | `type.body` | `color.text.secondary` | 1 line | Yes (hint only) | — |
| Supporting text | 13/20/400 | `type.caption` | `color.text.secondary` | Wrap | Never | Uses secondary, not muted, when it is an instruction |
| Validation error | 14/22/400 | `type.secondary` | `color.feedback.error + icon` | Wrap | Never | — |
| OTP digit | 24/34/500 | `type.otp` | `color.text.primary` | — | — | Code length unresolved (U-A1) |
| Search query | 16/24/400 | `type.body` | `color.text.primary` | 1 line | Scrolls | — |

## Discovery

| Element | Size / line / weight | Semantic style | Colour | Wrap | Truncate | Note |
|---|---|---|---|---|---|---|
| Salon listing name | 16/24/500 | `type.body-strong` | `color.text.primary` | Wrap ≤2 lines | Limited, full name accessible | — |
| Salon profile title | 24/34/600 | `type.page-title` | `color.text.primary` | Wrap | Never | — |
| Salon location | 14/22/400 | `type.secondary` | `color.text.secondary` | Wrap | Limited | — |
| Rating value | 14/22/500 | `type.secondary-strong` | `color.text.primary` | — | Never | — |
| Review count | 13/20/400 | `type.caption` | `color.text.muted` | — | Never | — |
| Relevant service price | 16/24/500 | `type.body-strong` | `color.text.primary` | Wrap with qualifier | Never | — |
| Supporting salon information | 13–14/—/400 | `type.caption / type.secondary` | `color.text.secondary` | Wrap | Limited | T-D04 |
| Discovery section heading | 20/28/600 | `type.section-title` | `color.text.primary` | Wrap | Never | — |

## Services

| Element | Size / line / weight | Semantic style | Colour | Wrap | Truncate | Note |
|---|---|---|---|---|---|---|
| Service name | 16/24/500 | `type.body-strong` | `color.text.primary` | Wrap | Limited in discovery; never once selected | — |
| Service price | 16/24/500 | `type.body-strong` | `color.text.primary` | Wrap with qualifier | Never | — |
| Service description | 14/22/400 | `type.secondary` | `color.text.secondary` | Wrap; preview clamp allowed | Preview only, with expansion | — |
| Ordinary duration | 13/20/400 | `type.caption` | `color.text.secondary` | — | Never | Uses secondary colour because duration is material |
| Decision-critical duration | 14/22/400 | `type.secondary` | `color.text.secondary` | — | Never | — |
| Service category heading | 20/28/600 | `type.section-title` | `color.text.primary` | Wrap | Never | — |
| Variant name / additional price | 14–16/—/500 | `type.secondary-strong / type.body-strong` | `color.text.primary` | Wrap | Never | T-D04 |

## Specialists

| Element | Size / line / weight | Semantic style | Colour | Wrap | Truncate | Note |
|---|---|---|---|---|---|---|
| Specialist name | 16/24/500 | `type.body-strong` | `color.text.primary` | Wrap | Limited | — |
| Specialist role | 14/22/400 | `type.secondary` | `color.text.secondary` | Wrap | Limited | — |
| Rating | 14/22/500 | `type.secondary-strong` | `color.text.primary` | — | Never | — |
| Selection label | 14/22/500 | `type.secondary-strong` | `color.text.primary` | — | Never | — |

## Appointment

| Element | Size / line / weight | Semantic style | Colour | Wrap | Truncate | Note |
|---|---|---|---|---|---|---|
| Month title | 16–18/—/500 | `type.body-strong / type.content-heading` | `color.text.primary` | 1 line | Never | T-D04 |
| Weekday | 12/18/500 | `type.compact` | `color.text.secondary` | — | Never | — |
| Date number | 16/24/500 | `type.body-strong` | `color.text.primary / selection.fg` | — | Never | — |
| Time slot | 14/22/500 | `type.secondary-strong` | `color.text.primary / selection.fg` | — | Never | — |
| Selected appointment summary | 14–16/—/500 | `type.secondary-strong / type.body-strong` | `color.text.primary` | Wrap | Never | T-D04 |
| Availability message | 14/22/400 | `type.secondary` | `color.text.secondary` | Wrap | Never | — |

## Booking

| Element | Size / line / weight | Semantic style | Colour | Wrap | Truncate | Note |
|---|---|---|---|---|---|---|
| Booking title | 24/34/600 | `type.page-title` | `color.text.primary` | Wrap | Never | — |
| Booking service name / salon name | 16/24/500 | `type.body-strong` | `color.text.primary` | Wrap | Never | — |
| Individual amount | 16/24/500 | `type.body-strong` | `color.text.primary` | Wrap with qualifier | Never | — |
| Subtotal | 14–16/—/400 | `type.secondary / type.body` | `color.text.body` | — | Never | T-D04 |
| Discount | 14/22/400 | `type.secondary` | `color.text.body` | — | Never | Never success green |
| Final or applicable total | 20/28/600 | `type.total` | `color.text.primary` | Wrap with qualifier | Never | — |
| Payment arrangement | 14/22/400 | `type.secondary` | `color.text.body` | Wrap | Never | — |
| Cancellation conditions | 14–16/—/400 | `type.secondary / type.body` | `color.text.body` | Wrap | Never | T-D04 |
| Booking reference | 14/22/500 | `type.secondary-strong` | `color.text.primary` | LTR isolate | Never | — |
| Booking status | 14/22/400 | `type.secondary` | `color.text.status + status icon` | Wrap | Never | — |

## Reviews

| Element | Size / line / weight | Semantic style | Colour | Wrap | Truncate | Note |
|---|---|---|---|---|---|---|
| Reviewer name | 14–16/—/500 | `type.secondary-strong / type.body-strong` | `color.text.primary` | Wrap | Limited | T-D04 |
| Review body | 14–16/—/400 | `type.secondary / type.body` | `color.text.body` | Wrap; preview clamp with expansion | Preview only | — |
| Review date | 13/20/400 | `type.caption` | `color.text.muted` | — | Never | — |
| Salon response label / response | 14/22/500 / 400 | `type.secondary-strong / type.secondary` | `color.text.primary / body` | Wrap | Preview only | — |
| Policy and help content | 14–16/—/400 | `type.secondary / type.body` | `color.text.body` | Wrap | Never | T-D04 |

## System states

| Element | Size / line / weight | Semantic style | Colour | Wrap | Truncate | Note |
|---|---|---|---|---|---|---|
| Empty-state title | 18/26/500–600 | `type.content-heading` | `color.text.primary` | Wrap | Never | T-D04 |
| Empty-state explanation | 14/22/400 | `type.secondary` | `color.text.secondary` | Wrap | Never | — |
| Inline error | 14/22/400 | `type.secondary` | `color.feedback.error + icon` | Wrap | Never | — |
| Toast message | 14/22/400–500 | `type.secondary` | `color.text.inverse` | Wrap ≤2 lines | Never | T-D04 |
| Dialog / bottom-sheet title | 20/28/600 | `type.section-title` | `color.text.primary` | Wrap | Never | — |
| Dialog explanation | 16/24/400 | `type.body` | `color.text.body` | Wrap | Never | — |
| Dedicated outcome title (confirmation, pending, unknown) | 24/34/600 | `type.page-title` | `color.text.primary` | Wrap | Never | — |
| Outcome explanation | 14–16/—/400 | `type.secondary / type.body` | `color.text.body` | Wrap | Never | T-D04 |
| Loading information | 14/22/400 | `type.secondary` | `color.text.secondary` | Wrap | Never | — |
