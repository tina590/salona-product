# SALONA Typography Accessibility Report
> Master Typography Registry v1.0.0 · 2026-12-14 · **Subject to final owner approval.** It consolidates approved Ch03 values and changes nothing in the customer app.

## Method
- Contrast uses WCAG 2.2 AA relative luminance, measured on token values against the surfaces each style sits on. Large text is 24px and above (18.66px bold needs weight 700, which no ordinary style uses).
- Text enlargement was checked by rendering the scale with the root font size at 100% and 200% in headless Chrome with the real web fonts. Evidence screenshots are `evidence/scale-100.png` and `evidence/scale-200.png`.
- Font weights were verified from the font files (usWeightClass, variable axis), not from appearance.
- Not verified: native Dynamic Type and Android scaling (no app yet), screen readers, and real devices.

## Contrast by text role
| Role | Colour | Canvas | Cream-100 | Peach-200 | Rule |
|---|---|---|---|---|---|
| Primary / body | #3A1A10 | 15.73:1 | 14.74:1 | 11.77:1 | Any surface |
| Secondary | #7A5A4E | 6.18:1 | 5.79:1 | 4.62:1 | Any surface except peach (4.62, passes narrowly) |
| Muted | #86685D | 5.06:1 | 4.74:1 | 3.78:1 | Canvas and cream only |
| Brand / link | #BB4E24 | 4.97:1 | 4.65:1 | 3.72:1 | Canvas and cream only |
| Error | #C53B3B | 5.17:1 | 4.84:1 | 3.87:1 | Canvas and cream |
| Warning | #946414 | 5.13:1 | 4.81:1 | 3.84:1 | Canvas and cream |
| Success | #397949 | 5.24:1 | 4.91:1 | 3.92:1 | Canvas and cream |
| Disabled | #8B7A72 | 4.10:1 | 3.84:1 | 3.07:1 | Inactive controls only (exempt) |

## Size rules
- Essential information is 14 or larger. TYPE-08 (13) is limited to non-critical metadata, and ordinary duration uses the secondary colour. TYPE-09 (12) is limited to navigation labels, weekdays and badges (Ch03 §5.10, §26.1).
- Inputs use 16, which also stops iOS Safari from zooming on focus.

## Text enlargement (200%)
- Every style keeps its line height in rem, so the lines scale with the text and nothing overlaps.
- Components must grow in height. Fixed heights on buttons, chips and slots become minimum heights.
- The bottom navigation label (12) reaches 24px at 200%. Labels must wrap or the bar must grow; they must not be truncated.

## Findings
- **T-D05** Arabic headings sit tighter than the font's natural 1.5em line height: TYPE-01 (1.375), TYPE-03 (1.40), TYPE-02 (1.42). Measured Arabic glyph extent is 0.925em above and 0.45em below the baseline.
- **T-D06** The new Saudi riyal sign (U+20C1) is not in IBM Plex Sans Arabic or IBM Plex Sans.
- **T-D07** The screen mockups used values outside the scale: weight 700 on 4 headings, 28/38 and 22/32 titles, 15/24 and 13/22 lines, and 11px and 12/16 annotation text.
- **T-D08** The Master Colour Registry card used IBM Plex Mono and 10–11px text for codes.
- **T-D13** Rendering test: at 16 and 15px the amount 120 wrapped to one line and ر.س to the next (evidence/scale-100.png).
- **T-D11** Tabular figures: neither Plex file has a tnum feature, but Western digits are already a fixed 600 units wide in every weight.
