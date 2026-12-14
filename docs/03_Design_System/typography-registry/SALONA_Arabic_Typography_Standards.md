# SALONA Arabic Typography Standards
> Master Typography Registry v1.0.0 · 2026-12-14 · **Subject to final owner approval.** It consolidates approved Ch03 values and changes nothing in the customer app.

## Shaping
- IBM Plex Sans Arabic provides `ccmp`, `init`, `medi`, `fina`, `rlig` and `calt` (verified in the font). These must never be disabled.
- Letter spacing is always 0, and there is no tracking on headings or buttons (Ch03 §3.4, TC-R14). Word spacing stays normal.
- Do not use disconnected letters or synthetic bold or italic.

## Line height
- The approved line heights are kept. The font's natural line height is 1.5em, and Arabic glyphs reach 0.925em above and 0.45em below the baseline.
- Measured overflow of the deepest glyph below the line box is 3.1px at TYPE-01, 1.8px at TYPE-02, 1.7px at TYPE-03 and 1.1px at TYPE-04. From TYPE-05 down it is under 1px. So text containers must never use fixed heights with `overflow: hidden` (T-D05).

## Alignment and direction
- Use logical start alignment (`text-align: start`). Centring is allowed only on outcome screens.
- Wrap phone numbers, booking references and Latin brand names in `<bdi>` or `dir="ltr"` isolates. Never reverse digits by hand.

| Case | Example | Treatment |
|---|---|---|
| Mixed name | صالون Lavender | Natural bidi; brand name untranslated |
| Product | علاج Olaplex للشعر | Natural bidi |
| Reference | الحجز رقم <bdi>SLN-10284</bdi> | LTR isolate |
| Phone | <bdi>+966 50 123 4567</bdi> | LTR isolate |
| Rating | 4.8 ★ · 128 تقييمًا | Western digits |
| Duration | ساعة و30 دقيقة | Locale-aware plural rules, no string concatenation |
| Price | 1,250 ر.س · 120.50 ر.س | Exact precision; ر.س until U+20C1 is supported (T-D06) |

## Amounts and currency
Join an amount and its currency with a no-break space (U+00A0), for example 120 ر.س. The rendering test split them across lines without it (T-D13).

## Numerals
Use Western digits 0–9 in both languages (Ch03 §12.1). Accept Arabic-Indic digits typed into inputs and normalise them. Plex digits are already fixed-width, so totals do not jitter.

## Plurals
Use CLDR Arabic plural categories (zero, one, two, few, many, other) from the localisation layer, for example تقييم واحد · تقييمان · 3 تقييمات · 11 تقييمًا · 128 تقييمًا.

## Long content
Long Arabic salon names wrap to two lines in listings, and the full name stays accessible. They are never shrunk. Profiles show the full name.
