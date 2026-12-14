# SALONA Spacing and Layout Registry

Version 1.0.0, 2026-12-14. Subject to final owner approval.
Registry REG-03. References: REG-01 Master Colour Registry v1.1.0 (approved) · REG-02 Master Typography Registry v1.0.0 (pending approval) · REG-03 this registry.

All values in this file come from Ch04, whose header still reads 'Proposed for approval'. They are provisional until TK-D01 is closed, even where approved Ch05 uses them.

## Spacing scale
| ID | Token | Level | Value | Source | Status | Design Center use |
|---|---|---|---|---|---|---|
| TK-SP-P01 | `space.0`<br>`--space-0` | primitive | `0` | Ch04 §4.2 LS-01-A | provisional | — |
| TK-SP-P02 | `space.2`<br>`--space-2` | primitive | `2px` | Ch04 §4.2 LS-01-A | provisional | — |
| TK-SP-P03 | `space.4`<br>`--space-4` | primitive | `4px` | Ch04 §4.2 LS-01-A | provisional | bundle.css |
| TK-SP-P04 | `space.8`<br>`--space-8` | primitive | `8px` | Ch04 §4.2 LS-01-A | provisional | bundle.css |
| TK-SP-P05 | `space.12`<br>`--space-12` | primitive | `12px` | Ch04 §4.2 LS-01-A | provisional | bundle.css |
| TK-SP-P06 | `space.16`<br>`--space-16` | primitive | `16px` | Ch04 §4.2 LS-01-A | provisional | bundle.css |
| TK-SP-P07 | `space.20`<br>`--space-20` | primitive | `20px` | Ch04 §4.2 LS-01-A | provisional | bundle.css |
| TK-SP-P08 | `space.24`<br>`--space-24` | primitive | `24px` | Ch04 §4.2 LS-01-A | provisional | bundle.css |
| TK-SP-P09 | `space.32`<br>`--space-32` | primitive | `32px` | Ch04 §4.2 LS-01-A | provisional | — |
| TK-SP-P10 | `space.40`<br>`--space-40` | primitive | `40px` | Ch04 §4.2 LS-01-A | provisional | — |
| TK-SP-P11 | `space.48`<br>`--space-48` | primitive | `48px` | Ch04 §4.2 LS-01-A | provisional | — |
| TK-SP-P12 | `space.64`<br>`--space-64` | primitive | `64px` | Ch04 §4.2 LS-01-A | provisional | — |

Routine spacing stays between 4 and 24. 2 is for optical correction only. 32 and above are used selectively (Ch04 §4.2).

## Semantic spacing
| ID | Token | Level | Value | Source | Status | Design Center use |
|---|---|---|---|---|---|---|
| TK-SP-S01 | `space.text.related`<br>`--space-text-related` | semantic | `{space.4}` → `4px` | Ch04 §4.3; Ch05 §5.5 | provisional | — |
| TK-SP-S02 | `space.icon-label`<br>`--space-icon-label` | semantic | `{space.8}` → `8px` | Ch04 §4.3; Ch05 §3.3 | provisional | — |
| TK-SP-S03 | `space.inline`<br>`--space-inline` | semantic | `{space.8}` → `8px` | Ch04 §4.3 | provisional | — |
| TK-SP-S04 | `space.label-field`<br>`--space-label-field` | semantic | `{space.8}` → `8px` | Ch04 §7.1; Ch05 §4.2 | provisional | — |
| TK-SP-S05 | `space.field-helper`<br>`--space-field-helper` | semantic | `{space.4}` → `4px` | Ch04 §7.1; Ch05 §12 | provisional | — |
| TK-SP-S06 | `space.group.compact`<br>`--space-group-compact` | semantic | `{space.12}` → `12px` | Ch04 §4.3 | provisional | — |
| TK-SP-S07 | `space.group.standard`<br>`--space-group-standard` | semantic | `{space.16}` → `16px` | Ch04 §4.3 | provisional | — |
| TK-SP-S08 | `space.section`<br>`--space-section` | semantic | `{space.24}` → `24px` | Ch04 §4.3 | provisional | — |
| TK-SP-S09 | `space.section-major`<br>`--space-section-major` | semantic | `{space.32}` → `32px` | Ch04 §4.3 | provisional | — |
| TK-SP-S10 | `space.form.field-gap`<br>`--space-form-field-gap` | semantic | `{space.16}` → `16px` | Ch05 §12 --form-field-gap | provisional | — |
| TK-SP-S11 | `space.nav.icon-label`<br>`--space-nav-icon-label` | semantic | `{space.4}` → `4px` | Ch05 §6.6; Ch06 | provisional | — |

## Margins
| ID | Token | Level | Value | Source | Status | Design Center use |
|---|---|---|---|---|---|---|
| TK-LO-S01 | `layout.margin.narrow`<br>`--layout-margin-narrow` | semantic | `{space.12}` → `12px` | Ch04 §5.1, §20.4 (<360) | provisional | — |
| TK-LO-S02 | `layout.margin.standard`<br>`--layout-margin-standard` | semantic | `{space.16}` → `16px` | Ch04 §5.1 | provisional | bundle.css |
| TK-LO-S03 | `layout.margin.large`<br>`--layout-margin-large` | semantic | `{space.16}` → `16px` | Ch04 §5.1 | provisional | — |
| TK-LO-S04 | `layout.margin.tablet`<br>`--layout-margin-tablet` | semantic | `{space.24}` → `24px` | Ch04 §5.1, §20.4 (≥600) | provisional | — |
| TK-LO-S05 | `layout.margin.desktop`<br>`--layout-margin-desktop` | semantic | `{space.32}` → `32px` | Ch04 §5.1, §20.4 (≥1200) | provisional | — |

Responsive rule (Ch04 §20.4): below 360 → 12 · 360–599 → 16 · 600–1199 → 24 · 1200 and up → 32. The CSS exposes this as `--layout-margin`.

Edge-to-edge exceptions (no screen margin): salon cover and gallery photography, full-width dividers between list sections, bottom navigation and sticky footer surfaces (their content keeps the margin), full-screen gallery (Ch04 §5, Ch05 §8). Use `padding-inline` and `margin-inline` so the same values work in RTL and LTR.

## Component padding (from Ch05; Ch04 §6.2 ranges in brackets)
| ID | Token | Level | Value | Source | Status | Design Center use |
|---|---|---|---|---|---|---|
| TK-SP-C01 | `button.sm.padding-inline`<br>`--button-padding-sm` | component | `{space.12}` → `12px` | Ch05 §3.3 | approved | bundle.css |
| TK-SP-C02 | `button.sm.padding-block`<br>`--button-sm-padding-block` | component | `6px` | Ch05 §3.3 (6); Ch04 §6.2 (6–8) | open | — |
| TK-SP-C03 | `button.md.padding-inline`<br>`--button-padding-md` | component | `{space.16}` → `16px` | Ch05 §3.3 | approved | bundle.css |
| TK-SP-C04 | `button.md.padding-block`<br>`--button-md-padding-block` | component | `{space.8}` → `8px` | Ch05 §3.3 | approved | — |
| TK-SP-C05 | `button.primary.padding-inline`<br>`--button-padding-primary` | component | `{space.20}` → `20px` | Ch05 §3.3 | approved | bundle.css |
| TK-SP-C06 | `button.primary.padding-block`<br>`--button-primary-padding-block` | component | `{space.12}` → `12px` | Ch05 §3.3 | approved | — |
| TK-SP-C07 | `button.lg.padding-inline`<br>`--button-padding-lg` | component | `{space.24}` → `24px` | Ch05 §3.3 | approved | bundle.css |
| TK-SP-C08 | `button.lg.padding-block`<br>`--button-lg-padding-block` | component | `{space.12}` → `12px` | Ch05 §3.3 | approved | — |
| TK-SP-C09 | `button.icon-gap`<br>`--button-icon-gap` | component | `{space.icon-label}` → `8px` | Ch05 §3.3 | approved | — |
| TK-SP-C10 | `footer.margin-inline`<br>`--footer-margin-inline` | component | `{layout.margin.standard}` → `16px` | Ch05 §3.9 | approved | — |
| TK-SP-C11 | `footer.padding-top`<br>`--footer-padding-top` | component | `{space.12}` → `12px` | Ch05 §3.9 | approved | — |
| TK-SP-C12 | `footer.padding-bottom`<br>`--footer-padding-bottom` | component | `calc(12px + env(safe-area-inset-bottom, 0px))` | Ch05 §3.9 (12 plus safe area) | approved | — |
| TK-SP-C13 | `input.padding-inline`<br>`--input-padding-inline` | component | `{space.12}` → `12px` | Ch05 §12 (12–16) | approved | bundle.css |
| TK-SP-C14 | `input.label-gap`<br>`--input-label-gap` | component | `{space.label-field}` → `8px` | Ch05 §4.2 | approved | bundle.css |
| TK-SP-C15 | `input.helper-gap`<br>`--input-helper-gap` | component | `{space.field-helper}` → `4px` | Ch05 §12 | approved | — |
| TK-SP-C16 | `chip.padding-inline`<br>`--chip-padding-inline` | component | `{space.12}` → `12px` | Ch05 §7.3 | approved | — |
| TK-SP-C17 | `chip.gap`<br>`--chip-gap` | component | `{space.inline}` → `8px` | Ch05 §7.3 | approved | — |
| TK-SP-C18 | `time-slot.gap`<br>`--time-slot-gap` | component | `{space.inline}` → `8px` | Ch05 §7.12 | approved | — |
| TK-SP-C19 | `card.padding`<br>`--card-padding` | component | `{space.16}` → `16px` | Ch05 §12 | approved | — |
| TK-SP-C20 | `list-row.padding-block`<br>`--list-row-padding-block` | component | `{space.12}` → `12px` | Ch05 §12 | approved | — |
| TK-SP-C21 | `service-row.padding-block`<br>`--service-row-padding-block` | component | `{space.12}` → `12px` | Ch05 §5.5 | approved | — |
| TK-SP-C22 | `service-row.gap`<br>`--service-row-gap` | component | `{space.inline}` → `8px` | Ch05 §12 | approved | — |
| TK-SP-C23 | `salon.grid-gap`<br>`--salon-grid-gap` | component | `{space.12}` → `12px` | Ch05 §12 | approved | — |
| TK-SP-C24 | `sheet.padding`<br>`--sheet-padding` | component | `{space.16}` → `16px` | Ch05 §8.4 | approved | — |
| TK-SP-C25 | `sheet.section-gap`<br>`--sheet-section-gap` | component | `{space.section}` → `24px` | Ch05 §12 | approved | — |
| TK-SP-C26 | `dialog.margin`<br>`--modal-screen-gap` | component | `{space.24}` → `24px` | Ch05 §8.7 | approved | — |
| TK-SP-C27 | `dialog.padding`<br>`--modal-padding` | component | `{space.24}` → `24px` | Ch05 §8.7 | approved | — |
| TK-SP-C28 | `popover.padding`<br>`--popover-padding` | component | `{space.8}` → `8px` | Ch05 §12 (8–12) | approved | — |
| TK-SP-C29 | `toast.padding-inline`<br>`--toast-padding-inline` | component | `{space.16}` → `16px` | Ch05 §8.10 | approved | — |
| TK-SP-C30 | `toast.padding-block`<br>`--toast-padding-block` | component | `{space.12}` → `12px` | Ch05 §8.10 (10–12) | approved | — |
| TK-SP-C31 | `nav.bottom.icon-label`<br>`--nav-bottom-icon-label` | component | `{space.nav.icon-label}` → `4px` | Ch05 §6.6 | approved | — |
| TK-SP-C32 | `context.padding`<br>`--context-padding` | component | `{space.12}` → `12px` | Ch05 §12 | approved | — |

## Grid
| ID | Token | Level | Value | Source | Status | Design Center use |
|---|---|---|---|---|---|---|
| TK-GR-P01 | `grid.columns.mobile`<br>`--grid-columns-mobile` | primitive | `4` | Ch04 §8.1 LS-02-A | provisional | — |
| TK-GR-P02 | `grid.columns.tablet`<br>`--grid-columns-tablet` | primitive | `8` | Ch04 §8.1 LS-02-A | provisional | — |
| TK-GR-P03 | `grid.columns.wide`<br>`--grid-columns-wide` | primitive | `12` | Ch04 §8.1 LS-02-A | provisional | — |
| TK-GR-S01 | `layout.gutter.mobile`<br>`--layout-gutter-mobile` | semantic | `{space.12}` → `12px` | Ch04 §8.1 | provisional | bundle.css |
| TK-GR-S02 | `layout.gutter.tablet`<br>`--layout-gutter-tablet` | semantic | `{space.16}` → `16px` | Ch04 §8.1 | provisional | — |
| TK-GR-S03 | `layout.gutter.wide`<br>`--layout-gutter-wide` | semantic | `{space.24}` → `24px` | Ch04 §8.1 | provisional | — |
| TK-GR-S04 | `layout.discovery.min-column`<br>`--layout-discovery-min-column` | semantic | `{size.160}` → `160px` | Ch04 §8.1 | provisional | — |

One grid system only. Mobile 4 columns / 12 gutter, tablet 8 / 16, wide 12 / 24. The discovery grid uses `minmax(var(--layout-discovery-min-column), 1fr)`.

## Breakpoints and test widths
| ID | Token | Level | Value | Source | Status | Design Center use |
|---|---|---|---|---|---|---|
| TK-BP-P01 | `breakpoint.standard`<br>`--breakpoint-standard` | primitive | `360px` | Ch04 §13.2 LS-04-A | provisional | — |
| TK-BP-P02 | `breakpoint.medium`<br>`--breakpoint-medium` | primitive | `600px` | Ch04 §13.2 LS-04-A | provisional | — |
| TK-BP-P03 | `breakpoint.expanded`<br>`--breakpoint-expanded` | primitive | `840px` | Ch04 §13.2 LS-04-A | provisional | — |
| TK-BP-P04 | `breakpoint.wide`<br>`--breakpoint-wide` | primitive | `1200px` | Ch04 §13.2 LS-04-A | provisional | — |

Narrow is any width below 360.

| ID | Token | Level | Value | Source | Status | Design Center use |
|---|---|---|---|---|---|---|
| TK-VW-P01 | `viewport.test.320`<br>`--viewport-test-320` | primitive | `320px` | Ch04 §21.1 | provisional | — |
| TK-VW-P02 | `viewport.test.360`<br>`--viewport-test-360` | primitive | `360px` | Ch04 §21.1 | provisional | — |
| TK-VW-P03 | `viewport.test.390`<br>`--viewport-test-390` | primitive | `390px` | Ch04 §21.1 | provisional | — |
| TK-VW-P04 | `viewport.test.430`<br>`--viewport-test-430` | primitive | `430px` | Ch04 §21.1 | provisional | — |
| TK-VW-P05 | `viewport.test.600`<br>`--viewport-test-600` | primitive | `600px` | Ch04 §21.1 | provisional | — |
| TK-VW-P06 | `viewport.test.768`<br>`--viewport-test-768` | primitive | `768px` | Ch04 §21.1 | provisional | — |
| TK-VW-P07 | `viewport.test.1024`<br>`--viewport-test-1024` | primitive | `1024px` | Ch04 §21.1 | provisional | — |
| TK-VW-P08 | `viewport.test.1440`<br>`--viewport-test-1440` | primitive | `1440px` | Ch04 §21.1 | provisional | — |

Test widths are for checking only. Do not write media queries at test widths.

## Content widths
| ID | Token | Level | Value | Source | Status | Design Center use |
|---|---|---|---|---|---|---|
| TK-LO-S06 | `layout.content.auth`<br>`--layout-content-auth` | semantic | `{size.480}` → `480px` | Ch04 §13.4 LS-04-B | provisional | — |
| TK-LO-S07 | `layout.content.form`<br>`--layout-content-form` | semantic | `{size.560}` → `560px` | Ch04 §13.4 LS-04-B | provisional | — |
| TK-LO-S08 | `layout.content.booking`<br>`--layout-content-booking` | semantic | `{size.640}` → `640px` | Ch04 §13.4 LS-04-B | provisional | — |
| TK-LO-S09 | `layout.content.reading`<br>`--layout-content-reading` | semantic | `{size.720}` → `720px` | Ch04 §13.4 LS-04-B | provisional | — |
| TK-LO-S10 | `layout.content.wide`<br>`--layout-content-wide` | semantic | `{size.1200}` → `1200px` | Ch04 §13.4 LS-04-B | provisional | — |
