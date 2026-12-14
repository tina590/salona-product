# SALONA Responsive Template Registry

Version 1.0.0, 2026-12-14. Registry REG-05. Subject to final product owner approval.
References: Ch01 §6, Ch04 (Proposed), Ch05, Ch06, Ch07, Ch08, Ch09, Ch10 §8–10, §23 · REG-01 Colour v1.1.0 (approved) · REG-02 Typography v1.0.0 · REG-03 Tokens v1.0.0 · REG-04 Components v1.0.0 (pending approval).
Template IDs use the prefix **TP** with the brief's numbers (brief ST-01–ST-16 kept as aliases; decision SR-D01).
Application implementation and test evidence: **not available** (SR-D11). Nothing in this registry is marked passed.

Values come from REG-03, which takes them from Ch04 (still Proposed, SR-D09). Breakpoints: narrow <360, standard 360–599, medium 600–839, expanded 840–1199, wide ≥1200.

## Test widths (Ch04 §21.1)
| Width | Margin | Grid columns | Gutter |
|---|---|---|---|
| 320 | 12 | 4 | 12 |
| 360 | 16 | 4 | 12 |
| 390 | 16 | 4 | 12 |
| 430 | 16 | 4 | 12 |
| 600 | 24 | 8 | 16 |
| 768 | 24 | 8 | 16 |
| 1024 | 24 | 8 | 16 |
| 1440 | 32 | 12 | 24 |

## Content width per template
The content column is min(viewport − 2 × margin, max width).

| Template | Max width token | 320 | 360 | 390 | 430 | 600 | 768 | 1024 | 1440 |
|---|---|---|---|---|---|---|---|---|---|
| TP-01 Root discovery | layout.content.wide | 296 | 328 | 358 | 398 | 552 | 720 | 976 | 1200 |
| TP-02 Search and exploration | layout.content.wide | 296 | 328 | 358 | 398 | 552 | 720 | 976 | 1200 |
| TP-03 Collection | layout.content.booking | 296 | 328 | 358 | 398 | 552 | 640 | 640 | 640 |
| TP-04 Entity profile | layout.content.booking | 296 | 328 | 358 | 398 | 552 | 640 | 640 | 640 |
| TP-05 Authentication | layout.content.auth | 296 | 328 | 358 | 398 | 480 | 480 | 480 | 480 |
| TP-06 Standard form | layout.content.form | 296 | 328 | 358 | 398 | 552 | 560 | 560 | 560 |
| TP-07 Focused selection | layout.content.booking | 296 | 328 | 358 | 398 | 552 | 640 | 640 | 640 |
| TP-08 Configuration | layout.content.booking | 296 | 328 | 358 | 398 | 552 | 640 | 640 | 640 |
| TP-09 Scheduling | layout.content.booking | 296 | 328 | 358 | 398 | 552 | 640 | 640 | 640 |
| TP-10 Transaction review | layout.content.booking | 296 | 328 | 358 | 398 | 552 | 640 | 640 | 640 |
| TP-11 Transaction outcome | layout.content.booking | 296 | 328 | 358 | 398 | 552 | 640 | 640 | 640 |
| TP-12 Booking management | layout.content.booking | 296 | 328 | 358 | 398 | 552 | 640 | 640 | 640 |
| TP-13 Account and settings | layout.content.form | 296 | 328 | 358 | 398 | 552 | 560 | 560 | 560 |
| TP-14 Supporting content | layout.content.reading | 296 | 328 | 358 | 398 | 552 | 720 | 720 | 720 |
| TP-15 Temporary interface | sheet full width | sheet | sheet | sheet | sheet | sheet | sheet | sheet | sheet |
| TP-16 System recovery | layout.content.form | 296 | 328 | 358 | 398 | 552 | 560 | 560 | 560 |

## Behaviour by width
| Rule | Detail |
|---|---|
| Narrow (320) | Margin 12; long Arabic names wrap to two lines then truncate with full name in the accessible label; footer total may stack above the button |
| Standard (360–430) | Reference design width; one column |
| Medium (600–839) | Margin 24; discovery grids use 8 columns at min 160 per card; forms and booking stay at their max width, centred |
| Expanded and wide (840+) | Margin 24/32; content capped at template max width; navigation pattern not specified in Ch06 (SR-D13) — previews keep bottom nav within the content column |
| Enlarged text | Rows grow in height; no fixed-height text containers; horizontal scroll never needed for text (Ch08) |
| Safe areas | env() insets, never device constants (REG-03 TK-SA) |
| Keyboard | Sticky actions ride above the keyboard; focused field gets 16 clearance |

## Arabic and English
| Aspect | RTL (Arabic, default) | LTR (English) |
|---|---|---|
| Direction | dir="rtl"; logical properties only | dir="ltr" |
| Back icon | Points right | Points left |
| Horizontal collections | Start at the right | Start at the left |
| Phone, OTP, booking reference, Latin brand names | LTR isolated inside RTL | — |
| Numerals and currency | Ch08 policy; ر.س after the amount; riyal sign pending (T-D06) | SAR before the amount |
| Fonts | IBM Plex Sans Arabic (REG-02) | IBM Plex Sans |
