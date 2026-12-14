# SALONA Master Typography Registry v1.0.0
> Master Typography Registry v1.0.0 · 2026-12-14 · **Subject to final owner approval.** It consolidates approved Ch03 values and changes nothing in the customer app.

## 1. What this registry is
It is the single reference for every text style in Salona. It has three token levels. **Primitives** are families, sizes, weights and line heights. **Semantic styles** are the nine Ch03 TYPE levels plus the weight variants that Ch03 §7 approves. **Component tokens** point at semantic styles only. Nothing in it is new. Every value comes from Ch03, and the places where Ch03 gives a range are listed as decisions.

## 2. Typeface registry (verified against the font files, 2026-12-14)

| | IBM Plex Sans Arabic | IBM Plex Sans | Noto Sans Arabic |
|---|---|---|---|
| Language | Arabic (primary design language) | English | Arabic fallback |
| Scripts | Arabic, Latin, Cyrillic-ext (Google Fonts subsets: arabic, latin, latin-ext, cyrillic-ext) | Latin, Latin-ext, Cyrillic, Greek, Vietnamese | Arabic |
| Weights | 100–700 static files; Salona uses 400, 500, 600 (700 exceptional) | Variable wght 100–700 (Google Fonts v23, Version 3.201); Salona uses 400, 500, 600 (700 exceptional) | 100–900 |
| Resources | github.com/IBM/plex (authoritative); Google Fonts v15, Version 1.101 (verified 2026-12-14) | github.com/IBM/plex; Google Fonts v23 | Google Fonts / notofonts GitHub |
| Licence | SIL Open Font License 1.1 (name table ID 14: scripts.sil.org/OFL) | SIL Open Font License 1.1 | SIL Open Font License 1.1 |
| Fallback sequence | "IBM Plex Sans Arabic", "Noto Sans Arabic", sans-serif | "IBM Plex Sans", sans-serif | then system sans-serif |
| Formats | WOFF2 (web); TTF/OTF for native bundling | WOFF2 variable (web); static TTF/OTF for native | WOFF2 |
| Implementation reference | --font-arabic; Ch03 §3.3, §25.2 | --font-english; Ch03 §3.3, §25.2 | second entry of --font-arabic |
| Loading | font-display: swap; preload the arabic subset at 400 and 500; one static file per weight (verified: separate files, usWeightClass 400/500/600/700) | font-display: swap; one variable file serves every weight (real interpolated weights, not synthetic bold) | Loaded only if Plex Sans Arabic fails (Ch03 §3.3 requires testing this path) |
| Rendering limits | No tnum feature (not needed: Western digits are already 600 units wide in every weight). No glyph for the new Saudi riyal sign U+20C1 (use ر.س, U-S1). Arabic glyphs reach 0.925em above and 0.45em below the baseline; natural line height is 1.5em. | Digits tabular by default (600 units). No tnum/lnum toggles needed. Natural line height 1.3em. | Different proportions from Plex; layouts must not depend on exact text width. |

## 3. Weight registry (Ch03 §4)

| Token | Weight | Use |
|---|---|---|
| `--font-weight-regular` | 400 | Body and supporting information |
| `--font-weight-medium` | 500 | Functional labels and controlled emphasis |
| `--font-weight-semibold` | 600 | Page titles and section headings |
| `--font-weight-bold` | 700 | Exceptional emphasis only; never ordinary headings or buttons |

Both families ship real files for every approved weight. Plex Sans Arabic has one static file per weight, and Plex Sans is a variable font from 100 to 700. Browsers therefore never need synthetic bold. No weight other than these four is used.

## 4. Primitive scale

| Token | Logical | CSS |
|---|---|---|
| `--font-size-display` | 32 | 2rem |
| `--font-size-page-title` | 24 | 1.5rem |
| `--font-size-section-title` | 20 | 1.25rem |
| `--font-size-content-title` | 18 | 1.125rem |
| `--font-size-body` | 16 | 1rem |
| `--font-size-label` | 15 | 0.9375rem |
| `--font-size-secondary` | 14 | 0.875rem |
| `--font-size-caption` | 13 | 0.8125rem |
| `--font-size-small` | 12 | 0.75rem |
| `--line-height-44` | 44 | 2.75rem |
| `--line-height-34` | 34 | 2.125rem |
| `--line-height-28` | 28 | 1.75rem |
| `--line-height-26` | 26 | 1.625rem |
| `--line-height-24` | 24 | 1.5rem |
| `--line-height-22` | 22 | 1.375rem |
| `--line-height-20` | 20 | 1.25rem |
| `--line-height-18` | 18 | 1.125rem |
| `letter-spacing` | 0 always | Arabic spacing prohibited |
| `word-spacing` | normal | — |

## 5. Semantic styles

These apply to both languages. Arabic uses IBM Plex Sans Arabic and English uses IBM Plex Sans. Both use logical start alignment. Letter spacing is 0.

| ID | Token | Size / line | Weight | Use | Prohibited | Colour token | Arabic line-box overflow* | Source |
|---|---|---|---|---|---|---|---|---|
| TYPE-01 | `type.display` | 32/44 | 600 | Exceptional display: a justified major outcome or brand moment. | Ordinary page titles, navigation, service selection, checkout. | `color.text.primary` | 3.1px | Ch03 §5.1–5.2 |
| TYPE-02 | `type.page-title` | 24/34 | 600 | Main page titles (الرئيسية, حجوزاتي, ملخص الحجز); salon profile title; dedicated outcome title. | Marketing headlines on functional screens (§10.3). | `color.text.primary` | 1.8px | Ch03 §5.3, §7.1, §7.10 |
| TYPE-04 · 600 | `type.nav-title` | 18/26 | 600 | Compact header title in pushed screens. | — | `color.text.primary` | 1.1px | Ch03 §5.3, §7.1 (500–600; 600 used, T-D03) |
| TYPE-03 | `type.section-title` | 20/28 | 600 | Section headings, service category heading, dialog and bottom-sheet titles, final total. | Ordinary list items. | `color.text.primary` | 1.7px | Ch03 §5.4, §7.5, §7.8, §7.10 |
| TYPE-04 | `type.content-heading` | 18/26 | 500 | Compact content groups, month title, empty-state title. | — | `color.text.primary` | 1.1px | Ch03 §5.5 |
| TYPE-05 | `type.body` | 16/24 | 400 | Descriptions, explanations, input values, placeholders, dialog explanations. | Prices and names (use body-strong). | `color.text.body` | 0.6px | Ch03 §5.6, §7.3 |
| TYPE-05 · 500 | `type.body-strong` | 16/24 | 500 | Salon, service and specialist names; individual prices; date number; large button. | Paragraphs. | `color.text.primary` | 0.6px | Ch03 §4.2, §7.4–7.8 |
| TYPE-06 | `type.label` | 15/22 | 500 | Standard and primary button labels, prominent functional labels. | Body copy. | `color.text.on-action / color.text.primary` | 0.8px | Ch03 §5.7, §7.2 |
| TYPE-07 | `type.secondary` | 14/22 | 400 | Locations, descriptions, availability, inline errors, payment arrangement, policy text. | Material information in muted colour on functional surfaces. | `color.text.secondary` | 0px | Ch03 §5.8, §7.3–7.10 |
| TYPE-07 · 500 | `type.secondary-strong` | 14/22 | 500 | Input labels, rating value, time slot, booking reference, location label, selection label. | — | `color.text.primary` | 0px | Ch03 §7.1–7.8 |
| TYPE-08 | `type.caption` | 13/20 | 400 | Review count, ordinary duration, helper text, review date, navigation support. | Prices, conditions, decision-critical duration (§26.1). | `color.text.muted` | 0.2px | Ch03 §5.9 |
| TYPE-08 · 500 | `type.caption-strong` | 13/20 | 500 | Small button and filter chip labels. | — | `color.text.primary` | 0.2px | Ch03 §7.2 |
| TYPE-09 | `type.compact` | 12/18 | 500 | Bottom navigation label, weekday, badges (non-critical). | Prices, contractual conditions, outcomes, instructions (§5.10). | `color.nav.inactive` | 0.4px | Ch03 §5.10, §7.1, §7.7 |
| TYPE-09 · 600 | `type.compact-selected` | 12/18 | 600 | Selected bottom navigation label. | — | `color.nav.active` | 0.4px | Ch03 §4.2, §7.1 |
| TYPE-02 · 500 | `type.otp` | 24/34 | 500 | One-time code digits. | — | `color.text.primary` | 1.8px | Ch03 §7.3 |
| TYPE-03 | `type.total` | 20/28 | 600 | Final or applicable total. | Estimated totals without their qualifier. | `color.text.primary` | 1.7px | Ch03 §7.8 |

*This is how far the deepest Arabic glyph reaches below the line box, measured from the font metrics. It does not matter unless a container clips its text (T-D05).

**Responsive behaviour.** Sizes are fixed logical values that scale only with the user's text setting, never with the viewport. Text wraps and containers grow. Font size is never reduced to fit (Ch03 §11.4).

**Accessibility.** Under WCAG 2.2, only TYPE-01 and TYPE-02 (24px and above) count as large text. 20/600 is not bold enough to qualify, so every other style needs 4.5:1.

## 6. Heading hierarchy

| Heading | Style |
|---|---|
| Exceptional display | type.display 32/44/600, at most once, on an outcome or brand moment |
| Main page title | type.page-title 24/34/600 |
| Compact navigation title | type.nav-title 18/26/600 |
| Section title | type.section-title 20/28/600 |
| Content heading | type.content-heading 18/26/500 |
| Dialog and bottom-sheet title | type.section-title 20/28/600 |
| Empty-state heading | type.content-heading 18/26/500 (600 allowed, T-D04) |
| Confirmation heading | type.page-title 24/34/600, not display |

An ordinary screen uses at most three heading levels: page title, section title and content heading.

## 7. Text colour mapping (Colour Registry 1.1.0)

| Role | Token | Value | On canvas | On cream-100 | On peach-200 |
|---|---|---|---|---|---|
| Primary | `color.text.primary` | #3A1A10 | 15.73:1 | 14.74:1 | 11.77:1 |
| Body | `color.text.body` | #3A1A10 | 15.73:1 | 14.74:1 | 11.77:1 |
| Secondary | `color.text.secondary` | #7A5A4E | 6.18:1 | 5.79:1 | 4.62:1 |
| Muted | `color.text.muted` | #86685D | 5.06:1 | 4.74:1 | **3.78:1 ✗** |
| Disabled (inactive controls only) | `color.text.disabled` | #8B7A72 | **4.10:1 ✗** | **3.84:1 ✗** | **3.07:1 ✗** |
| Inverse | `color.text.inverse` | #FFFFFF | on dark fills only | on dark fills only | on dark fills only |
| Brand and link | `color.brand.text` | #BB4E24 | 4.97:1 | 4.65:1 | **3.72:1 ✗** |
| Error message | `color.feedback.error` | #C53B3B | 5.17:1 | 4.84:1 | **3.87:1 ✗** |
| Warning message | `color.feedback.warning` | #946414 | 5.13:1 | 4.81:1 | **3.84:1 ✗** |
| Success message | `color.feedback.success` | #397949 | 5.24:1 | 4.91:1 | **3.92:1 ✗** |

The Ch03 §6 values (#171717, #404040, #525252, #737373, #A3A3A3) are superseded by Colour Registry 1.1.0 (T-D02). Typography tokens hold no hex values. Body text uses #3A1A10 in the approved palette.

## 8. Commercial patterns (Ch03 §13)

| Pattern | Arabic | Style |
|---|---|---|
| Fixed | 120 ر.س | type.body-strong |
| Starting | تبدأ من 120 ر.س | Qualifier in the same style and line as the amount |
| Estimated range | 120–180 ر.س تقريبًا | Same; never shortened to "120 ر.س" |
| Consultation | يُحدد السعر بعد الاستشارة | type.secondary, not a caption |
| Final total | الإجمالي 300 ر.س | type.total 20/28/600 |
| Estimated total | الإجمالي التقديري 300–400 ر.س | type.total, keeps "التقديري" |

Amounts, qualifiers, dates, times, material durations and payment arrangements are never truncated (§11.2).

## 9. Discrepancies and decisions

- **T-D01** Token names differ between chapters: Ch05–07 use --font-size-small-label and --font-size-content-heading; Ch03 §25.2 defines --font-size-small and --font-size-content-title (U-T1). Registry uses the Ch03 names and keeps the others as aliases. *Status: Open.*
- **T-D02** Ch03 §6 text colours (#171717, #404040, #525252, #737373, #A3A3A3) and §6.5 icon colours are superseded by Colour Registry 1.1.0 (approved 2026-12-14). Typography tokens reference color.text.* only; no hex is duplicated. *Status: Open.*
- **T-D03** Compact navigation title weight is a range (500–600). Design Center 1.0 used 600 (Ch05 header). Registry keeps 600. *Status: Open.*
- **T-D04** Ch03 gives ranges, not single values, for 14 component roles (text action 14–15, subtotal 14–16, cancellation 14–16, review body 14–16, month title 16–18, toast 400–500, empty-state title 500–600 and others). Tab labels have no Ch03 value. Each range resolves to existing scale steps only; the registry lists both steps and proposes the default shown in the mapping. *Status: Open.*
- **T-D05** Arabic headings sit tighter than the font's natural 1.5em line height: TYPE-01 (1.375), TYPE-03 (1.40), TYPE-02 (1.42). Measured Arabic glyph extent is 0.925em above and 0.45em below the baseline. Fine for single lines. Multi-line Arabic titles with deep descenders can touch neighbouring lines; containers must never clip with overflow hidden (§9.4). *Status: Open.*
- **T-D06** The new Saudi riyal sign (U+20C1) is not in IBM Plex Sans Arabic or IBM Plex Sans. Registry uses the approved fallback ر.س / SAR (U-S1). *Status: Open.*
- **T-D07** The screen mockups used values outside the scale: weight 700 on 4 headings, 28/38 and 22/32 titles, 15/24 and 13/22 lines, and 11px and 12/16 annotation text. Corrected in the mockups to the nearest approved token (see changelog). The Home headline is also promotional copy (TC-P04), which is a content decision. *Status: Corrected; content open.*
- **T-D08** The Master Colour Registry card used IBM Plex Mono and 10–11px text for codes. Corrected to IBM Plex Sans at 12px and above. *Status: Corrected.*
- **T-D09** The app framework is unknown, so native units (iOS Dynamic Type, Android sp) cannot be mapped yet. Web export uses rem (1rem = 16 logical units). Native mapping waits for the codebase. *Status: Open.*
- **T-D10** OTP length is unresolved (U-A1). Typography is defined; the number of digits is not. — *Status: Open.*
- **T-D12** Number ranges in RTL. With default Unicode bidi, "120–180 ر.س" shows 120 on the right, so it reads first in Arabic order. An LTR isolate would show 120 on the left. Ch03 gives the logical order only. Registry uses default bidi (no manual reversal) and keeps a range on one line. *Status: Open.*
- **T-D13** Rendering test: at 16 and 15px the amount 120 wrapped to one line and ر.س to the next (evidence/scale-100.png). Join an amount and its currency with a no-break space (U+00A0), and keep a range on one line. This is a formatting rule, not a size change. *Status: Open.*
- **T-D11** Tabular figures: neither Plex file has a tnum feature, but Western digits are already a fixed 600 units wide in every weight. No font-feature setting needed; amounts align by default. *Status: Recorded.*

## 10. Integration recommendations
1. Approve this registry and decide T-D03, T-D04 and T-D05.
2. When the codebase is connected, map `type.*` to the app's shared Text component. Native apps map logical units to iOS Dynamic Type and Android sp (T-D09).
3. Load Plex Sans Arabic 400/500/600 and Plex Sans (variable) as WOFF2 with `font-display: swap`. Test the Noto fallback.
4. Re-theme the Design Center component cards to the approved colours and these text styles in one pass.

## 11. Version history
| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-12-14 | First registry, built from Ch03 and verified against the font files. Subject to owner approval. |

## Appendix A. Master records (components)

| Group | Component | Size | Line | Weight | Semantic | Colour | Wrapping | Truncation | Source | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| Navigation | Main page title | 24 | 34 | 600 | `type.page-title` | `color.text.primary` | Wrap | Never | Ch03 §7.1 | approved |
| Navigation | Compact navigation title | 18 | 26 | 500–600 (600 used) | `type.nav-title` | `color.text.primary` | Wrap or 1 line + accessible full title | Limited | Ch03 §7.1 | approved |
| Navigation | Bottom navigation label | 12 | 18 | 500 | `type.compact` | `color.nav.inactive` | 1 line, 1–2 words | No | Ch03 §7.1 | approved |
| Navigation | Selected navigation label | 12 | 18 | 600 | `type.compact-selected` | `color.nav.active` | 1 line | No | Ch03 §7.1 | approved |
| Navigation | Location label | 14 | 22 | 500 | `type.secondary-strong` | `color.text.primary` | 1 line | Limited | Ch03 §7.1 | approved |
| Navigation | Navigation supporting information | 13 | 20 | 400 | `type.caption` | `color.text.secondary` | Wrap | Limited | Ch03 §7.1 | approved |
| Navigation | Tab / segmented label | 14 | 22 | 500 | `type.secondary-strong` | `color.text.primary` | 1 line | No | Ch05 SL; §7.1 | proposed default (Ch03 has no tab row; 14/500 used (T-D04)) |
| Navigation | Settings row title | 16 | 24 | 400 | `type.body` | `color.text.primary` | Wrap | No | Ch05 CL settings row | approved |
| Actions | Small button | 13 | 20 | 500 | `type.caption-strong` | `per button colour` | Wrap; height grows | Never | Ch03 §7.2 | approved |
| Actions | Standard / primary / secondary / tertiary / destructive button | 15 | 22 | 500 | `type.label` | `per button colour` | Wrap; height grows | Never | Ch03 §7.2 | approved |
| Actions | Exceptional large button | 16 | 24 | 500 | `type.body-strong` | `per button colour` | Wrap | Never | Ch03 §7.2 | approved |
| Actions | Text action | 14–15 (15 proposed) | 22 | 500 | `type.label` | `color.action.text.fg` | Wrap | Never | Ch03 §7.2 | proposed default (T-D04) |
| Actions | Filter chip | 13 | 20 | 500 | `type.caption-strong` | `color.text.primary / selection.fg` | 1 line | Limited | Ch03 §7.2 | approved |
| Forms | Input value | 16 | 24 | 400 | `type.body` | `color.text.primary` | Single-line scrolls; multiline wraps | No | Ch03 §7.3 | approved |
| Forms | Input label | 14 | 22 | 500 | `type.secondary-strong` | `color.text.body` | Wrap | Never | Ch03 §7.3 | approved |
| Forms | Placeholder | 16 | 24 | 400 | `type.body` | `color.text.secondary` | 1 line | Yes (hint only) | Ch03 §7.3, §17.3 | approved |
| Forms | Supporting text | 13 | 20 | 400 | `type.caption` | `color.text.secondary` | Wrap | Never | Ch03 §7.3 | approved |
| Forms | Validation error | 14 | 22 | 400 | `type.secondary` | `color.feedback.error + icon` | Wrap | Never | Ch03 §7.3 | approved |
| Forms | OTP digit | 24 | 34 | 500 | `type.otp` | `color.text.primary` | — | — | Ch03 §7.3 | approved |
| Forms | Search query | 16 | 24 | 400 | `type.body` | `color.text.primary` | 1 line | Scrolls | Ch03 §7.3 | approved |
| Discovery | Salon listing name | 16 | 24 | 500 | `type.body-strong` | `color.text.primary` | Wrap ≤2 lines | Limited, full name accessible | Ch03 §7.4, §11.2 | approved |
| Discovery | Salon profile title | 24 | 34 | 600 | `type.page-title` | `color.text.primary` | Wrap | Never | Ch03 §7.4, §11.2 | approved |
| Discovery | Salon location | 14 | 22 | 400 | `type.secondary` | `color.text.secondary` | Wrap | Limited | Ch03 §7.4 | approved |
| Discovery | Rating value | 14 | 22 | 500 | `type.secondary-strong` | `color.text.primary` | — | Never | Ch03 §7.4 | approved |
| Discovery | Review count | 13 | 20 | 400 | `type.caption` | `color.text.muted` | — | Never | Ch03 §7.4 | approved |
| Discovery | Relevant service price | 16 | 24 | 500 | `type.body-strong` | `color.text.primary` | Wrap with qualifier | Never | Ch03 §7.4, §13.3 | approved |
| Discovery | Supporting salon information | 13–14 | per step | 400 | `type.caption / type.secondary` | `color.text.secondary` | Wrap | Limited | Ch03 §7.4 | proposed default (T-D04) |
| Discovery | Discovery section heading | 20 | 28 | 600 | `type.section-title` | `color.text.primary` | Wrap | Never | Ch03 §5.4 | approved |
| Services | Service name | 16 | 24 | 500 | `type.body-strong` | `color.text.primary` | Wrap | Limited in discovery; never once selected | Ch03 §7.5, §11.2 | approved |
| Services | Service price | 16 | 24 | 500 | `type.body-strong` | `color.text.primary` | Wrap with qualifier | Never | Ch03 §7.5 | approved |
| Services | Service description | 14 | 22 | 400 | `type.secondary` | `color.text.secondary` | Wrap; preview clamp allowed | Preview only, with expansion | Ch03 §7.5, §11.5 | approved |
| Services | Ordinary duration | 13 | 20 | 400 | `type.caption` | `color.text.secondary` | — | Never | Ch03 §7.5 | approved |
| Services | Decision-critical duration | 14 | 22 | 400 | `type.secondary` | `color.text.secondary` | — | Never | Ch03 §7.5 | approved |
| Services | Service category heading | 20 | 28 | 600 | `type.section-title` | `color.text.primary` | Wrap | Never | Ch03 §7.5 | approved |
| Services | Variant name / additional price | 14–16 | per step | 500 | `type.secondary-strong / type.body-strong` | `color.text.primary` | Wrap | Never | Ch03 §7.5 | proposed default (T-D04) |
| Specialists | Specialist name | 16 | 24 | 500 | `type.body-strong` | `color.text.primary` | Wrap | Limited | Ch03 §7.6 | approved |
| Specialists | Specialist role | 14 | 22 | 400 | `type.secondary` | `color.text.secondary` | Wrap | Limited | Ch03 §7.6 | approved |
| Specialists | Rating | 14 | 22 | 500 | `type.secondary-strong` | `color.text.primary` | — | Never | Ch03 §7.6 | approved |
| Specialists | Selection label | 14 | 22 | 500 | `type.secondary-strong` | `color.text.primary` | — | Never | Ch03 §7.6 | approved |
| Appointment | Month title | 16–18 | per step | 500 | `type.body-strong / type.content-heading` | `color.text.primary` | 1 line | Never | Ch03 §7.7 | proposed default (T-D04) |
| Appointment | Weekday | 12 | 18 | 500 | `type.compact` | `color.text.secondary` | — | Never | Ch03 §7.7 | approved |
| Appointment | Date number | 16 | 24 | 500 | `type.body-strong` | `color.text.primary / selection.fg` | — | Never | Ch03 §7.7 | approved |
| Appointment | Time slot | 14 | 22 | 500 | `type.secondary-strong` | `color.text.primary / selection.fg` | — | Never | Ch03 §7.7 | approved |
| Appointment | Selected appointment summary | 14–16 | per step | 500 | `type.secondary-strong / type.body-strong` | `color.text.primary` | Wrap | Never | Ch03 §7.7 | proposed default (T-D04) |
| Appointment | Availability message | 14 | 22 | 400 | `type.secondary` | `color.text.secondary` | Wrap | Never | Ch03 §7.7 | approved |
| Booking | Booking title | 24 | 34 | 600 | `type.page-title` | `color.text.primary` | Wrap | Never | Ch03 §7.8 | approved |
| Booking | Booking service name / salon name | 16 | 24 | 500 | `type.body-strong` | `color.text.primary` | Wrap | Never | Ch03 §7.8 | approved |
| Booking | Individual amount | 16 | 24 | 500 | `type.body-strong` | `color.text.primary` | Wrap with qualifier | Never | Ch03 §7.8 | approved |
| Booking | Subtotal | 14–16 | per step | 400 | `type.secondary / type.body` | `color.text.body` | — | Never | Ch03 §7.8 | proposed default (T-D04) |
| Booking | Discount | 14 | 22 | 400 | `type.secondary` | `color.text.body` | — | Never | Ch03 §7.8 | approved |
| Booking | Final or applicable total | 20 | 28 | 600 | `type.total` | `color.text.primary` | Wrap with qualifier | Never | Ch03 §7.8 | approved |
| Booking | Payment arrangement | 14 | 22 | 400 | `type.secondary` | `color.text.body` | Wrap | Never | Ch03 §7.8 | approved |
| Booking | Cancellation conditions | 14–16 | per step | 400 | `type.secondary / type.body` | `color.text.body` | Wrap | Never | Ch03 §7.8 | proposed default (T-D04) |
| Booking | Booking reference | 14 | 22 | 500 | `type.secondary-strong` | `color.text.primary` | LTR isolate | Never | Ch03 §7.8, §9.2 | approved |
| Booking | Booking status | 14 | 22 | 400 | `type.secondary` | `color.text.status + status icon` | Wrap | Never | Ch07; §20.1 | approved |
| Reviews | Reviewer name | 14–16 | per step | 500 | `type.secondary-strong / type.body-strong` | `color.text.primary` | Wrap | Limited | Ch03 §7.9 | proposed default (T-D04) |
| Reviews | Review body | 14–16 | per step | 400 | `type.secondary / type.body` | `color.text.body` | Wrap; preview clamp with expansion | Preview only | Ch03 §7.9 | approved |
| Reviews | Review date | 13 | 20 | 400 | `type.caption` | `color.text.muted` | — | Never | Ch03 §7.9 | approved |
| Reviews | Salon response label / response | 14 | 22 | 500 / 400 | `type.secondary-strong / type.secondary` | `color.text.primary / body` | Wrap | Preview only | Ch03 §7.9 | approved |
| Reviews | Policy and help content | 14–16 | per step | 400 | `type.secondary / type.body` | `color.text.body` | Wrap | Never | Ch03 §7.9 | proposed default (T-D04) |
| System states | Empty-state title | 18 | 26 | 500–600 | `type.content-heading` | `color.text.primary` | Wrap | Never | Ch03 §7.10 | proposed default (T-D04) |
| System states | Empty-state explanation | 14 | 22 | 400 | `type.secondary` | `color.text.secondary` | Wrap | Never | Ch03 §7.10 | approved |
| System states | Inline error | 14 | 22 | 400 | `type.secondary` | `color.feedback.error + icon` | Wrap | Never | Ch03 §7.10 | approved |
| System states | Toast message | 14 | 22 | 400–500 | `type.secondary` | `color.text.inverse` | Wrap ≤2 lines | Never | Ch03 §7.10 | proposed default (T-D04) |
| System states | Dialog / bottom-sheet title | 20 | 28 | 600 | `type.section-title` | `color.text.primary` | Wrap | Never | Ch03 §7.10 | approved |
| System states | Dialog explanation | 16 | 24 | 400 | `type.body` | `color.text.body` | Wrap | Never | Ch03 §7.10 | approved |
| System states | Dedicated outcome title (confirmation, pending, unknown) | 24 | 34 | 600 | `type.page-title` | `color.text.primary` | Wrap | Never | Ch03 §7.10, §20 | approved |
| System states | Outcome explanation | 14–16 | per step | 400 | `type.secondary / type.body` | `color.text.body` | Wrap | Never | Ch03 §7.10 | proposed default (T-D04) |
| System states | Loading information | 14 | 22 | 400 | `type.secondary` | `color.text.secondary` | Wrap | Never | Ch07 | approved |
