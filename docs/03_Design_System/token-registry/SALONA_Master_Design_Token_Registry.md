# SALONA Master Design Token Registry v1.0.0

Version 1.0.0, 2026-12-14. Subject to final owner approval.
Registry REG-03. References: REG-01 Master Colour Registry v1.1.0 (approved) · REG-02 Master Typography Registry v1.0.0 (pending approval) · REG-03 this registry.

## 1. What this is
One source for every reusable non-colour, non-typography design property: spacing, layout, dimensions, radius, borders, elevation, layers, icons, image ratios, motion, breakpoints, accessibility targets and safe areas. It consolidates what Ch02, Ch04, Ch05, Ch06, Ch07 and Ch08 already set. It adds no new visual system.
Colour is owned by REG-01 and typography by REG-02. This registry only points to them (for example a border token names its colour token).

## 2. Architecture
```
Constitution chapter (Ch02/04/05/06/07/08)
  → primitive  (raw value, one per approved number: space.16, size.48, radius.md, duration.fast)
    → semantic (role: space.section, radius.role.dialog, motion.sheet.enter, touch.target)
      → component (Ch05 §12 names kept: --button-height-primary, --sheet-radius)
        → Design Center component card (components/<Name>/preview.html, bundle.css)
          → reference screens (mockups canvas). The customer app is not connected yet.
```
Components may only reference semantic or primitive tokens. Screens may only reference component or semantic tokens. No screen-local values (Ch05 §12.1).

## 3. Counts
Tokens: **298** (primitive 110, semantic 65, component 123).

| Status | Count | Meaning |
|---|---|---|
| approved | 224 | Approved in an approved chapter (Ch02, Ch05, Ch06, Ch07, Ch08) |
| provisional | 59 | From Ch04, whose header still reads 'Proposed for approval' (U-L1). Used, but not final |
| proposed | 8 | Registry technical decision with no chapter value. Needs owner approval |
| open | 2 | Conflict or missing value. Owner decision required before use |
| deprecated | 2 | Superseded. Do not use for new work |
| external | 3 | External platform rule or standard, not a Salona decision |

Validation: 0 errors, 2 warnings (see Compliance Report). Families: accessibility, border, breakpoint, dimension, elevation, grid, icon, image, layer, layout, motion, opacity, radius, safe-area, spacing, test-width, timing.

## 4. Record format
Every record in salona-design-tokens.json carries: id, technical name (DTCG path), CSS name, level, family, value or reference, resolved value, unit (in $value), source chapter and decision, purpose, permitted or prohibited use where stated, range, reduced-motion value, owner component, Design Center consumers, status and version. Responsive, accessibility and direction rules are in the family registers.

## 5. Files
| File | Content |
|---|---|
| salona-design-tokens.json | Authoritative DTCG export with all fields |
| salona-design-tokens.css | CSS custom properties, aliases, responsive margin, reduced motion |
| SALONA_Spacing_and_Layout_Registry.md | Spacing, margins, padding, grid, breakpoints, widths |
| SALONA_Component_Dimension_Registry.md | Heights, action specs, controls, overlays, navigation, icons, touch |
| SALONA_Geometry_and_Elevation_Registry.md | Radius, borders, elevation, layers, scrim, image ratios |
| SALONA_Motion_Registry.md | Durations, easing, semantic motion, reduced motion |
| SALONA_Token_Dependency_Map.md | Constitution → primitive → semantic → component → card → screen |
| SALONA_Token_Compliance_Report.md | Validation, hardcoded audit, reconciliation, §39 checks |
| SALONA_Token_Changelog.md | Version history and change governance |
| generator/ | tok_data.py (single source), tok_build.py (validate + audit), tok_write.py, tok_card.py |

## 6. Decisions
| ID | State | Item | Finding | Recommendation |
|---|---|---|---|---|
| TK-D01 | open | Ch04 still reads 'Proposed for approval' | All spacing, margin, grid, breakpoint, test-width and content-width tokens are provisional. Approved Ch05 consumes the 4–24 spacing values, but that does not approve the scale itself. | Confirm Ch04 as approved, then promote the provisional tokens in one change. |
| TK-D02 | resolved | Standard button 40 vs 40–44 | Ch05 CD-01 sets 40 and supersedes Ch04's 44. The Ch04 values 36 and 44 are kept as deprecated tokens only. | None. 40 is used. |
| TK-D03 | open | Small button vertical padding 6 | Ch05 §3.3 gives 6, which is not on the spacing scale. A secondary small button has 6+20+6 = 32 plus a 1px border on each side = 34, above its 32 height. | Treat heights as min-height with centred content, draw borders inset (box-shadow inset, as the Design Center already does), and do not tokenise vertical padding. Or add 6 to the spacing scale. |
| TK-D04 | resolved | Motion 120 and 220 ms | 120 is an explicit Ch07 §14.1 token (--motion-selection), kept as a named override and not rounded. 220 is only the top of the Ch07 §5.5 expand range; §14.1 sets expand to 200, so 220 is not tokenised. | None. |
| TK-D05 | open | Scrim opacity 40% | Ch02 calls 0.40 an initial value to be checked (colour D-15). | Confirm 40% after a contrast check against real screens. |
| TK-D06 | open | Layer numbers | No chapter gives z-index values. Order is taken from Ch05 §8.14 and the brief; the numbers 0/1/100/…/600 are a proposal. | Approve the order and numbers, or replace them with the app's existing values once the app is visible. |
| TK-D07 | resolved | Brief's 'full' radius | Ch02 has two values: circle 50% (avatars, radio) and pill 9999px (toggle track only). No 'full' token is added. The Design Center card that uses 999px is flagged. | None. |
| TK-D08 | open | Native units | Tokens are CSS px for the web reference. iOS pt and Android dp mapping waits for the app platform (same as T-D09). | Tell us the app stack. |
| TK-D09 | resolved | Ch05 §8.15 motion ranges | Ch05 calls these indicative and hands motion to Ch07. Ch07 §5.7–5.8 values are used. | None. |
| TK-D10 | open | Toast vertical padding 10–12 and checkbox check 14–16 | Lower ends 10 and 14 are off-scale. The registry uses 12 and 16, which are inside the approved ranges. | Confirm the upper values. |
| TK-D11 | resolved | Icon stroke 1.75 is unitless | SVG stroke-width uses viewBox units and must scale with the icon. Documented exception to 'no unitless CSS'. Grid columns and z-index are unitless by CSS definition. | None. |

## 7. Change governance (Ch10)
A token change needs: token ID, current and proposed value, reason, chapter reference, affected semantic and component tokens and cards (from the Dependency Map), accessibility impact, owner approval and a version bump. Patch = documentation or alias. Minor = new token or promoted status. Major = changed value or removed token. Deprecated tokens stay with a replaced_by pointer for one minor version before removal. Experimental values from the playground never enter this file without that process.

## 8. Full inventory

### accessibility

| ID | Token | Level | Value | Source | Status | Design Center use |
|---|---|---|---|---|---|---|
| TK-AC-P01 | `touch.ios`<br>`--touch-ios` | primitive | `44pt` | Ch08 §11.3 (Apple HIG) | external | — |
| TK-AC-P02 | `touch.android`<br>`--touch-android` | primitive | `48dp` | Ch08 §11.3 (Material) | external | — |
| TK-AC-P03 | `touch.wcag-min`<br>`--touch-wcag-min` | primitive | `24px` | WCAG 2.2 SC 2.5.8 Target Size (Minimum), AA | external | — |
| TK-AC-P04 | `focus.scroll-clearance`<br>`--focus-scroll-clearance` | primitive | `16px` | Ch08 §13 --focus-scroll-clearance | approved | — |
| TK-AC-S01 | `touch.target`<br>`--touch-target` | semantic | `{size.48}` → `48px` | Ch08 §11.3 --touch-target-preferred; Ch05 | approved | bundle.css |

### border

| ID | Token | Level | Value | Source | Status | Design Center use |
|---|---|---|---|---|---|---|
| TK-BD-P01 | `border-width.0`<br>`--border-width-0` | primitive | `0` | Ch02 §7.2 | approved | — |
| TK-BD-P02 | `border-width.1`<br>`--border-width-1` | primitive | `1px` | Ch02 §7.2 | approved | Cover, bundle.css |
| TK-BD-P03 | `border-width.2`<br>`--border-width-2` | primitive | `2px` | Ch02 §7.2 | approved | bundle.css |
| TK-BD-P04 | `focus.offset`<br>`--focus-offset` | primitive | `2px` | Ch08 §13 --focus-offset | approved | — |
| TK-BD-S01 | `border.divider`<br>`--border-divider` | semantic | `{border-width.1}` → `1px` | Ch02 §7.2 decorative | approved | BottomSheet, Radio, ScreenTemplates, Toggle … |
| TK-BD-S02 | `border.structural`<br>`--border-structural` | semantic | `{border-width.1}` → `1px` | Ch02 §7.2 subtle | approved | — |
| TK-BD-S03 | `border.interactive`<br>`--border-interactive` | semantic | `{border-width.1}` → `1px` | Ch02 §7.2 | approved | bundle.css |
| TK-BD-S04 | `border.selected`<br>`--border-selected` | semantic | `{border-width.2}` → `2px` | Ch02 §7.2 | approved | bundle.css |
| TK-BD-S05 | `border.focus`<br>`--border-focus` | semantic | `{border-width.2}` → `2px` | Ch02 §7.2; Ch08 §10.4 | approved | bundle.css |
| TK-BD-S06 | `border.error`<br>`--border-error` | semantic | `{border-width.1}` → `1px` | Ch02 §7.2 | approved | bundle.css |
| TK-BD-S07 | `focus.width`<br>`--focus-width` | semantic | `{border-width.2}` → `2px` | Ch08 §13 | approved | — |
| TK-BD-S08 | `focus.ring-offset`<br>`--focus-ring-offset` | semantic | `{focus.offset}` → `2px` | Ch08 §13 | approved | — |
| TK-BD-C01 | `input.border`<br>`--input-border` | component | `{border.interactive}` → `1px` | Ch05 §4.2 | approved | — |
| TK-BD-C02 | `input.border-focus`<br>`--input-border-focus` | component | `{border.focus}` → `2px` | Ch05 §4.2 | approved | — |

### breakpoint

| ID | Token | Level | Value | Source | Status | Design Center use |
|---|---|---|---|---|---|---|
| TK-BP-P01 | `breakpoint.standard`<br>`--breakpoint-standard` | primitive | `360px` | Ch04 §13.2 LS-04-A | provisional | — |
| TK-BP-P02 | `breakpoint.medium`<br>`--breakpoint-medium` | primitive | `600px` | Ch04 §13.2 LS-04-A | provisional | — |
| TK-BP-P03 | `breakpoint.expanded`<br>`--breakpoint-expanded` | primitive | `840px` | Ch04 §13.2 LS-04-A | provisional | — |
| TK-BP-P04 | `breakpoint.wide`<br>`--breakpoint-wide` | primitive | `1200px` | Ch04 §13.2 LS-04-A | provisional | — |

### dimension

| ID | Token | Level | Value | Source | Status | Design Center use |
|---|---|---|---|---|---|---|
| TK-DM-P01 | `size.4`<br>`--size-4` | primitive | `4px` | Ch05 §8.4 sheet handle height; Ch07 §14.2 progress height | approved | — |
| TK-DM-P02 | `size.10`<br>`--size-10` | primitive | `10px` | Ch05 §7.8 radio inner indicator | approved | — |
| TK-DM-P03 | `size.12`<br>`--size-12` | primitive | `12px` | Ch05 §6.3 icon xs; Ch07 §14.2 skeleton text | approved | — |
| TK-DM-P04 | `size.16`<br>`--size-16` | primitive | `16px` | Ch05 §6.3 icon sm; badge min | approved | — |
| TK-DM-P05 | `size.20`<br>`--size-20` | primitive | `20px` | Ch05 §6.3 icon md; checkbox, radio, toggle thumb | approved | — |
| TK-DM-P06 | `size.24`<br>`--size-24` | primitive | `24px` | Ch05 §6.3 icon lg; nav icon | approved | — |
| TK-DM-P07 | `size.26`<br>`--size-26` | primitive | `26px` | Ch05 §7.9 toggle height | approved | — |
| TK-DM-P08 | `size.32`<br>`--size-32` | primitive | `32px` | Ch05 §3.3 small button; chip; add control; icon xl; sheet handle width | approved | — |
| TK-DM-P09 | `size.36`<br>`--size-36` | primitive | `36px` | Ch05 §12 chip comfortable | approved | — |
| TK-DM-P10 | `size.40`<br>`--size-40` | primitive | `40px` | Ch05 §3.3 medium button; compact input; segment; time slot | approved | — |
| TK-DM-P11 | `size.44`<br>`--size-44` | primitive | `44px` | Ch05 §4 search; toggle width; popover row; iOS target | approved | — |
| TK-DM-P12 | `size.48`<br>`--size-48` | primitive | `48px` | Ch05 §3.3 primary button; input; list row; avatar; icon display; Ch08 touch target | approved | — |
| TK-DM-P13 | `size.52`<br>`--size-52` | primitive | `52px` | Ch05 §3.3 large button; input lg; Ch06 header baseline | approved | — |
| TK-DM-P14 | `size.56`<br>`--size-56` | primitive | `56px` | Ch05 §7.11 date tile min | approved | — |
| TK-DM-P15 | `size.60`<br>`--size-60` | primitive | `60px` | Ch06 bottom nav baseline | approved | — |
| TK-DM-P16 | `size.64`<br>`--size-64` | primitive | `64px` | Ch05 §5.5 service row min; specialist row | approved | — |
| TK-DM-P17 | `size.80`<br>`--size-80` | primitive | `80px` | Ch04 §11.2 service row max; Ch05 §5.5 64–80 | provisional | — |
| TK-DM-P18 | `size.72`<br>`--size-72` | primitive | `72px` | Ch05 §5.6 image-supported service thumbnail (72–80) | approved | — |
| TK-DM-P19 | `size.96`<br>`--size-96` | primitive | `96px` | Ch05 §12 textarea min | approved | — |
| TK-DM-P20 | `size.100`<br>`--size-100` | primitive | `100px` | Ch05 §12 salon search image | approved | — |
| TK-DM-P21 | `size.160`<br>`--size-160` | primitive | `160px` | Ch04 §8.1 discovery grid minmax (provisional) | provisional | — |
| TK-DM-P22 | `size.180`<br>`--size-180` | primitive | `180px` | Ch05 §8.9 popover min width | approved | — |
| TK-DM-P23 | `size.260`<br>`--size-260` | primitive | `260px` | Ch05 §8.9 popover max width | approved | — |
| TK-DM-P24 | `size.360`<br>`--size-360` | primitive | `360px` | Ch05 §8.7 dialog max width | approved | — |
| TK-DM-P25 | `size.480`<br>`--size-480` | primitive | `480px` | Ch04 §13.4 auth width | provisional | — |
| TK-DM-P26 | `size.560`<br>`--size-560` | primitive | `560px` | Ch04 §13.4 form width | provisional | — |
| TK-DM-P27 | `size.640`<br>`--size-640` | primitive | `640px` | Ch04 §13.4 booking width | provisional | — |
| TK-DM-P28 | `size.720`<br>`--size-720` | primitive | `720px` | Ch04 §13.4 reading width | provisional | — |
| TK-DM-P29 | `size.1200`<br>`--size-1200` | primitive | `1200px` | Ch04 §13.4 wide width | provisional | — |
| TK-DM-C01 | `button.sm.min-height`<br>`--button-height-sm` | component | `{size.32}` → `32px` | Ch05 §3.3 CD-01 | approved | bundle.css |
| TK-DM-C02 | `button.md.min-height`<br>`--button-height-md` | component | `{size.40}` → `40px` | Ch05 §3.3 CD-01 | approved | bundle.css |
| TK-DM-C03 | `button.primary.min-height`<br>`--button-height-primary` | component | `{size.48}` → `48px` | Ch05 §3.3 CD-01 | approved | bundle.css |
| TK-DM-C04 | `button.lg.min-height`<br>`--button-height-lg` | component | `{size.52}` → `52px` | Ch05 §3.3 CD-01 | approved | bundle.css |
| TK-DM-C05 | `button.height-sm.ch04`<br>`--button-height-sm-ch04` | component | `36px` | Ch04 §20 | deprecated | — |
| TK-DM-C06 | `button.height-md.ch04`<br>`--button-height-md-ch04` | component | `44px` | Ch04 §20 | deprecated | — |
| TK-DM-C07 | `input.sm.min-height`<br>`--input-height-sm` | component | `{size.40}` → `40px` | Ch05 §4.4 | approved | bundle.css |
| TK-DM-C08 | `input.default.min-height`<br>`--input-height-default` | component | `{size.48}` → `48px` | Ch05 §4.4 | approved | bundle.css |
| TK-DM-C09 | `input.lg.min-height`<br>`--input-height-lg` | component | `{size.52}` → `52px` | Ch05 §4.4 | approved | bundle.css |
| TK-DM-C10 | `textarea.min-height`<br>`--textarea-min-height` | component | `{size.96}` → `96px` | Ch05 §12 | approved | bundle.css |
| TK-DM-C11 | `search.min-height`<br>`--search-height` | component | `{size.44}` → `44px` | Ch05 §12 (Ch04 44–48) | approved | bundle.css |
| TK-DM-C12 | `chip.height`<br>`--chip-height` | component | `{size.32}` → `32px` | Ch05 §7.3 (32–36) | approved | bundle.css |
| TK-DM-C13 | `chip.height-comfortable`<br>`--chip-height-comfortable` | component | `{size.36}` → `36px` | Ch05 §12 | approved | — |
| TK-DM-C14 | `checkbox.size`<br>`--checkbox-size` | component | `{size.20}` → `20px` | Ch05 §7.7 | approved | bundle.css |
| TK-DM-C15 | `radio.size`<br>`--radio-size` | component | `{size.20}` → `20px` | Ch05 §7.8 | approved | — |
| TK-DM-C16 | `radio.indicator`<br>`--radio-indicator-size` | component | `{size.10}` → `10px` | Ch05 §7.8 | approved | bundle.css |
| TK-DM-C17 | `toggle.width`<br>`--toggle-width` | component | `{size.44}` → `44px` | Ch05 §7.9 | approved | bundle.css |
| TK-DM-C18 | `toggle.height`<br>`--toggle-height` | component | `{size.26}` → `26px` | Ch05 §7.9 | approved | bundle.css |
| TK-DM-C19 | `toggle.thumb`<br>`--toggle-thumb-size` | component | `{size.20}` → `20px` | Ch05 §7.9 | approved | bundle.css |
| TK-DM-C20 | `segment.height`<br>`--segment-height` | component | `{size.40}` → `40px` | Ch05 §7.10 (40–44) | approved | bundle.css |
| TK-DM-C21 | `date-tile.min-height`<br>`--date-tile-min-height` | component | `{size.56}` → `56px` | Ch05 §7.11 (56–64) | approved | bundle.css |
| TK-DM-C22 | `time-slot.min-height`<br>`--time-slot-min-height` | component | `{size.40}` → `40px` | Ch05 §7.12 | approved | bundle.css |
| TK-DM-C23 | `badge.min-size`<br>`--badge-min-size` | component | `{size.16}` → `16px` | Ch05 §12 | approved | bundle.css |
| TK-DM-C24 | `list-row.min-height`<br>`--list-row-min-height` | component | `{size.48}` → `48px` | Ch05 §12 (Ch04 48–56) | approved | bundle.css |
| TK-DM-C25 | `service-row.min-height`<br>`--service-row-min-height` | component | `{size.64}` → `64px` | Ch05 §5.5 (64–80) | approved | — |
| TK-DM-C26 | `service-row.thumb`<br>`--service-row-thumb` | component | `{size.72}` → `72px` | Ch05 §5.6 (72–80, radius 8) | approved | — |
| TK-DM-C27 | `service-row.action`<br>`--service-action-visual-size` | component | `{size.32}` → `32px` | Ch05 §7.13 | approved | bundle.css |
| TK-DM-C28 | `salon.search-image`<br>`--salon-search-image-size` | component | `{size.100}` → `100px` | Ch05 §12 (96–112) | approved | bundle.css |
| TK-DM-C29 | `specialist.row-min-height`<br>`--specialist-row-min-height` | component | `{size.64}` → `64px` | Ch05 §12 | approved | — |
| TK-DM-C30 | `specialist.avatar`<br>`--specialist-avatar-size` | component | `{size.48}` → `48px` | Ch05 §12 | approved | bundle.css |
| TK-DM-C31 | `sheet.handle-width`<br>`--sheet-handle-width` | component | `{size.32}` → `32px` | Ch05 §8.4 | approved | bundle.css |
| TK-DM-C32 | `sheet.handle-height`<br>`--sheet-handle-height` | component | `{size.4}` → `4px` | Ch05 §8.4 | approved | bundle.css |
| TK-DM-C33 | `dialog.max-width`<br>`--modal-max-width` | component | `{size.360}` → `360px` | Ch05 §8.7 | approved | bundle.css |
| TK-DM-C34 | `popover.min-width`<br>`--popover-min-width` | component | `{size.180}` → `180px` | Ch05 §8.9 | approved | — |
| TK-DM-C35 | `popover.max-width`<br>`--popover-max-width` | component | `{size.260}` → `260px` | Ch05 §8.9 | approved | — |
| TK-DM-C36 | `popover.row-min-height`<br>`--popover-row-min-height` | component | `{size.44}` → `44px` | Ch05 §8.9 (44–48) | approved | — |
| TK-DM-C37 | `nav.bottom.height`<br>`--navigation-bottom-height` | component | `{size.60}` → `60px` | Ch06 §8 baseline (56–64), plus safe area | approved | bundle.css |
| TK-DM-C38 | `nav.header.height`<br>`--navigation-header-height` | component | `{size.52}` → `52px` | Ch06 baseline (48–56) | approved | bundle.css |
| TK-DM-C39 | `skeleton.text-height`<br>`--skeleton-text-height` | component | `{size.12}` → `12px` | Ch07 §14.2 | approved | — |
| TK-DM-C40 | `skeleton.heading-height`<br>`--skeleton-heading-height` | component | `{size.20}` → `20px` | Ch07 §14.2 | approved | — |
| TK-DM-C41 | `progress.height`<br>`--progress-height` | component | `{size.4}` → `4px` | Ch07 §14.2 | approved | — |

### elevation

| ID | Token | Level | Value | Source | Status | Design Center use |
|---|---|---|---|---|---|---|
| TK-EL-P01 | `shadow.none`<br>`--shadow-none` | primitive | `none` | Ch02 §8.2 VI-03-E Zero-Elevation | approved | — |
| TK-EL-P02 | `shadow.low`<br>`--shadow-low` | primitive | `0 1px 3px rgba(0, 0, 0, 0.06)` | Ch02 §8.2 VI-03-E Zero-Elevation | approved | — |
| TK-EL-P03 | `shadow.medium`<br>`--shadow-medium` | primitive | `0 4px 12px rgba(0, 0, 0, 0.08)` | Ch02 §8.2 VI-03-E Zero-Elevation | approved | bundle.css |
| TK-EL-P04 | `shadow.high`<br>`--shadow-high` | primitive | `0 8px 24px rgba(0, 0, 0, 0.12)` | Ch02 §8.2 VI-03-E Zero-Elevation | approved | bundle.css |
| TK-EL-S01 | `elevation.flat`<br>`--elevation-flat` | semantic | `{shadow.none}` → `none` | Ch02 §8.3 | approved | — |
| TK-EL-S02 | `elevation.popover`<br>`--elevation-popover` | semantic | `{shadow.medium}` → `0 4px 12px rgba(0, 0, 0, 0.08)` | Ch02 §8.3 | approved | — |
| TK-EL-S03 | `elevation.toast`<br>`--elevation-toast` | semantic | `{shadow.medium}` → `0 4px 12px rgba(0, 0, 0, 0.08)` | Ch02 §8.3 | approved | — |
| TK-EL-S04 | `elevation.dialog`<br>`--elevation-dialog` | semantic | `{shadow.high}` → `0 8px 24px rgba(0, 0, 0, 0.12)` | Ch02 §8.3 | approved | — |
| TK-EL-S05 | `elevation.sticky`<br>`--elevation-sticky` | semantic | `{shadow.low}` → `0 1px 3px rgba(0, 0, 0, 0.06)` | Ch02 §8.3 | approved | — |
| TK-EL-C01 | `footer.elevation`<br>`--footer-elevation` | component | `{elevation.sticky}` → `0 1px 3px rgba(0, 0, 0, 0.06)` | Ch02 §8.3 | approved | — |
| TK-EL-C02 | `card.elevation`<br>`--card-shadow` | component | `{elevation.flat}` → `none` | Ch05 §12 | approved | — |
| TK-EL-C03 | `sheet.elevation`<br>`--sheet-elevation` | component | `{elevation.flat}` → `none` | Ch02 §8.3 (scrim separates) | approved | — |
| TK-EL-C04 | `dialog.elevation`<br>`--dialog-elevation` | component | `{elevation.dialog}` → `0 8px 24px rgba(0, 0, 0, 0.12)` | Ch05 §8.7 | approved | — |
| TK-EL-C05 | `popover.elevation`<br>`--popover-elevation` | component | `{elevation.popover}` → `0 4px 12px rgba(0, 0, 0, 0.08)` | Ch05 §12 | approved | — |

### grid

| ID | Token | Level | Value | Source | Status | Design Center use |
|---|---|---|---|---|---|---|
| TK-GR-P01 | `grid.columns.mobile`<br>`--grid-columns-mobile` | primitive | `4` | Ch04 §8.1 LS-02-A | provisional | — |
| TK-GR-P02 | `grid.columns.tablet`<br>`--grid-columns-tablet` | primitive | `8` | Ch04 §8.1 LS-02-A | provisional | — |
| TK-GR-P03 | `grid.columns.wide`<br>`--grid-columns-wide` | primitive | `12` | Ch04 §8.1 LS-02-A | provisional | — |
| TK-GR-S01 | `layout.gutter.mobile`<br>`--layout-gutter-mobile` | semantic | `{space.12}` → `12px` | Ch04 §8.1 | provisional | bundle.css |
| TK-GR-S02 | `layout.gutter.tablet`<br>`--layout-gutter-tablet` | semantic | `{space.16}` → `16px` | Ch04 §8.1 | provisional | — |
| TK-GR-S03 | `layout.gutter.wide`<br>`--layout-gutter-wide` | semantic | `{space.24}` → `24px` | Ch04 §8.1 | provisional | — |
| TK-GR-S04 | `layout.discovery.min-column`<br>`--layout-discovery-min-column` | semantic | `{size.160}` → `160px` | Ch04 §8.1 | provisional | — |

### icon

| ID | Token | Level | Value | Source | Status | Design Center use |
|---|---|---|---|---|---|---|
| TK-IC-P01 | `icon.stroke`<br>`--icon-stroke` | primitive | `1.75` | Ch05 §6.2 | approved | bundle.css |
| TK-IC-P02 | `icon.viewbox`<br>`--icon-viewbox` | primitive | `24` | Ch05 §6.2 | approved | — |
| TK-IC-C01 | `button.sm.icon`<br>`--button-sm-icon` | component | `{size.16}` → `16px` | Ch05 §3.3 | approved | — |
| TK-IC-C02 | `button.md.icon`<br>`--button-md-icon` | component | `{size.20}` → `20px` | Ch05 §3.3 | approved | — |
| TK-IC-C03 | `button.primary.icon`<br>`--button-primary-icon` | component | `{size.20}` → `20px` | Ch05 §3.3 | approved | — |
| TK-IC-C04 | `button.lg.icon`<br>`--button-lg-icon` | component | `{size.20}` → `20px` | Ch05 §3.3 | approved | — |
| TK-IC-C05 | `chip.icon`<br>`--chip-icon` | component | `{size.16}` → `16px` | Ch05 §7.3 | approved | — |
| TK-IC-C06 | `checkbox.check`<br>`--checkbox-check` | component | `{size.16}` → `16px` | Ch05 §7.7 (14–16) | approved | — |
| TK-IC-C07 | `icon.size.xs`<br>`--icon-size-xs` | component | `{size.12}` → `12px` | Ch05 §6.3 | approved | — |
| TK-IC-C08 | `icon.size.sm`<br>`--icon-size-sm` | component | `{size.16}` → `16px` | Ch05 §6.3 | approved | bundle.css |
| TK-IC-C09 | `icon.size.md`<br>`--icon-size-md` | component | `{size.20}` → `20px` | Ch05 §6.3 | approved | bundle.css |
| TK-IC-C10 | `icon.size.lg`<br>`--icon-size-lg` | component | `{size.24}` → `24px` | Ch05 §6.3 | approved | bundle.css |
| TK-IC-C11 | `icon.size.xl`<br>`--icon-size-xl` | component | `{size.32}` → `32px` | Ch05 §6.3 | approved | bundle.css |
| TK-IC-C12 | `icon.size.display`<br>`--icon-size-display` | component | `{size.48}` → `48px` | Ch05 §6.3 | approved | — |
| TK-IC-C13 | `nav.bottom.icon`<br>`--nav-bottom-icon` | component | `{size.24}` → `24px` | Ch05 §6.6 | approved | — |
| TK-IC-C14 | `nav.header.icon`<br>`--nav-header-icon` | component | `{size.24}` → `24px` | Ch06 | approved | — |

### image

| ID | Token | Level | Value | Source | Status | Design Center use |
|---|---|---|---|---|---|---|
| TK-IM-P01 | `aspect.listing`<br>`--aspect-listing` | primitive | `4 / 3` | Ch02 §9.4 VI-04 | approved | — |
| TK-IM-P02 | `aspect.cover`<br>`--aspect-cover` | primitive | `16 / 9` | Ch02 §9.4 VI-04 | approved | — |
| TK-IM-P03 | `aspect.gallery`<br>`--aspect-gallery` | primitive | `4 / 3` | Ch02 §9.4 VI-04 | approved | — |
| TK-IM-P04 | `aspect.square`<br>`--aspect-square` | primitive | `1 / 1` | Ch02 §9.4 VI-04 | approved | — |
| TK-IM-C01 | `salon.image-ratio`<br>`--salon-image-ratio` | component | `{aspect.listing}` → `4 / 3` | Ch02 §9.4 | approved | — |

### layer

| ID | Token | Level | Value | Source | Status | Design Center use |
|---|---|---|---|---|---|---|
| TK-LY-P01 | `layer.base`<br>`--layer-base` | primitive | `0` | Order from Ch05 §8.14 and brief §20; numbers are a registry proposal (TK-D06) | proposed | — |
| TK-LY-P02 | `layer.content`<br>`--layer-content` | primitive | `1` | Order from Ch05 §8.14 and brief §20; numbers are a registry proposal (TK-D06) | proposed | — |
| TK-LY-P03 | `layer.sticky`<br>`--layer-sticky` | primitive | `100` | Order from Ch05 §8.14 and brief §20; numbers are a registry proposal (TK-D06) | proposed | — |
| TK-LY-P04 | `layer.navigation`<br>`--layer-navigation` | primitive | `200` | Order from Ch05 §8.14 and brief §20; numbers are a registry proposal (TK-D06) | proposed | — |
| TK-LY-P05 | `layer.floating`<br>`--layer-floating` | primitive | `300` | Order from Ch05 §8.14 and brief §20; numbers are a registry proposal (TK-D06) | proposed | — |
| TK-LY-P06 | `layer.overlay`<br>`--layer-overlay` | primitive | `400` | Order from Ch05 §8.14 and brief §20; numbers are a registry proposal (TK-D06) | proposed | — |
| TK-LY-P07 | `layer.modal`<br>`--layer-modal` | primitive | `500` | Order from Ch05 §8.14 and brief §20; numbers are a registry proposal (TK-D06) | proposed | — |
| TK-LY-P08 | `layer.notification`<br>`--layer-notification` | primitive | `600` | Order from Ch05 §8.14 and brief §20; numbers are a registry proposal (TK-D06) | proposed | — |

### layout

| ID | Token | Level | Value | Source | Status | Design Center use |
|---|---|---|---|---|---|---|
| TK-LO-S01 | `layout.margin.narrow`<br>`--layout-margin-narrow` | semantic | `{space.12}` → `12px` | Ch04 §5.1, §20.4 (<360) | provisional | — |
| TK-LO-S02 | `layout.margin.standard`<br>`--layout-margin-standard` | semantic | `{space.16}` → `16px` | Ch04 §5.1 | provisional | bundle.css |
| TK-LO-S03 | `layout.margin.large`<br>`--layout-margin-large` | semantic | `{space.16}` → `16px` | Ch04 §5.1 | provisional | — |
| TK-LO-S04 | `layout.margin.tablet`<br>`--layout-margin-tablet` | semantic | `{space.24}` → `24px` | Ch04 §5.1, §20.4 (≥600) | provisional | — |
| TK-LO-S05 | `layout.margin.desktop`<br>`--layout-margin-desktop` | semantic | `{space.32}` → `32px` | Ch04 §5.1, §20.4 (≥1200) | provisional | — |
| TK-LO-S06 | `layout.content.auth`<br>`--layout-content-auth` | semantic | `{size.480}` → `480px` | Ch04 §13.4 LS-04-B | provisional | — |
| TK-LO-S07 | `layout.content.form`<br>`--layout-content-form` | semantic | `{size.560}` → `560px` | Ch04 §13.4 LS-04-B | provisional | — |
| TK-LO-S08 | `layout.content.booking`<br>`--layout-content-booking` | semantic | `{size.640}` → `640px` | Ch04 §13.4 LS-04-B | provisional | — |
| TK-LO-S09 | `layout.content.reading`<br>`--layout-content-reading` | semantic | `{size.720}` → `720px` | Ch04 §13.4 LS-04-B | provisional | — |
| TK-LO-S10 | `layout.content.wide`<br>`--layout-content-wide` | semantic | `{size.1200}` → `1200px` | Ch04 §13.4 LS-04-B | provisional | — |

### motion

| ID | Token | Level | Value | Source | Status | Design Center use |
|---|---|---|---|---|---|---|
| TK-MO-P01 | `duration.instant`<br>`--duration-instant` | primitive | `0ms` | Ch07 §5.3 master duration scale | approved | — |
| TK-MO-P02 | `duration.micro`<br>`--duration-micro` | primitive | `100ms` | Ch07 §5.3 master duration scale | approved | bundle.css |
| TK-MO-P03 | `duration.fast`<br>`--duration-fast` | primitive | `150ms` | Ch07 §5.3 master duration scale | approved | bundle.css |
| TK-MO-P04 | `duration.standard`<br>`--duration-standard` | primitive | `200ms` | Ch07 §5.3 master duration scale | approved | — |
| TK-MO-P05 | `duration.medium`<br>`--duration-medium` | primitive | `260ms` | Ch07 §5.3 master duration scale | approved | — |
| TK-MO-P06 | `duration.extended`<br>`--duration-extended` | primitive | `320ms` | Ch07 §5.3 master duration scale | approved | — |
| TK-MO-P07 | `easing.linear`<br>`--ease-linear` | primitive | `linear` | Ch07 §5.4 | approved | — |
| TK-MO-P08 | `easing.enter`<br>`--ease-enter` | primitive | `cubic-bezier(0, 0, 0.2, 1)` | Ch07 §5.4 | approved | — |
| TK-MO-P09 | `easing.exit`<br>`--ease-exit` | primitive | `cubic-bezier(0.4, 0, 1, 1)` | Ch07 §5.4 | approved | — |
| TK-MO-P10 | `easing.standard`<br>`--ease-standard` | primitive | `cubic-bezier(0.4, 0, 0.2, 1)` | Ch07 §5.4 | approved | bundle.css |
| TK-MO-S01 | `motion.selection`<br>`--motion-selection` | semantic | `120ms` | Ch07 §14.1 --motion-selection; §5.5 100–120 | approved | bundle.css |
| TK-MO-S02 | `motion.focus`<br>`--motion-focus` | semantic | `{duration.micro}` → `100ms` | Ch07 §14.1 | approved | — |
| TK-MO-S03 | `motion.press`<br>`--motion-press` | semantic | `{duration.micro}` → `100ms` | Ch07 §5.5 0–100 | approved | — |
| TK-MO-S04 | `motion.toggle`<br>`--motion-toggle` | semantic | `{duration.fast}` → `150ms` | Ch07 §14.1 (range 150–200) | approved | — |
| TK-MO-S05 | `motion.icon`<br>`--motion-icon` | semantic | `{duration.fast}` → `150ms` | Ch07 §14.1 | approved | — |
| TK-MO-S06 | `motion.expand`<br>`--motion-expand` | semantic | `{duration.standard}` → `200ms` | Ch07 §14.1 (range 150–220) | approved | — |
| TK-MO-S07 | `motion.collapse`<br>`--motion-collapse` | semantic | `{duration.standard}` → `200ms` | Ch07 §14.1 (range 150–200) | approved | — |
| TK-MO-S08 | `motion.sheet.enter`<br>`--motion-sheet-enter` | semantic | `{duration.medium}` → `260ms` | Ch07 §5.7 | approved | — |
| TK-MO-S09 | `motion.sheet.exit`<br>`--motion-sheet-exit` | semantic | `{duration.standard}` → `200ms` | Ch07 §5.7 | approved | — |
| TK-MO-S10 | `motion.dialog.enter`<br>`--motion-dialog-enter` | semantic | `{duration.standard}` → `200ms` | Ch07 §5.8 | approved | — |
| TK-MO-S11 | `motion.dialog.exit`<br>`--motion-dialog-exit` | semantic | `{duration.fast}` → `150ms` | Ch07 §5.8 | approved | — |
| TK-MO-S12 | `motion.popover.enter`<br>`--motion-popover-enter` | semantic | `{duration.fast}` → `150ms` | Ch07 §5.8 | approved | — |
| TK-MO-S13 | `motion.popover.exit`<br>`--motion-popover-exit` | semantic | `{duration.micro}` → `100ms` | Ch07 §5.8 | approved | — |
| TK-MO-S14 | `motion.screen`<br>`--motion-screen` | semantic | `{duration.medium}` → `260ms` | Ch07 §5.5 | approved | — |
| TK-MO-S15 | `motion.toast.enter`<br>`--motion-toast-enter` | semantic | `{duration.fast}` → `150ms` | Ch07 §14.1 | approved | — |
| TK-MO-S16 | `motion.feedback.inline`<br>`--motion-feedback-inline` | semantic | `{duration.fast}` → `150ms` | Ch07 §14.1 | approved | — |
| TK-MO-C01 | `sheet.motion.enter`<br>`--sheet-motion-enter` | component | `{motion.sheet.enter}` → `260ms` | Ch07 §5.7 | approved | — |
| TK-MO-C02 | `sheet.motion.exit`<br>`--sheet-motion-exit` | component | `{motion.sheet.exit}` → `200ms` | Ch07 §5.7 | approved | — |
| TK-MO-C03 | `dialog.motion.enter`<br>`--dialog-motion-enter` | component | `{motion.dialog.enter}` → `200ms` | Ch07 §5.8 | approved | — |
| TK-MO-C04 | `dialog.motion.exit`<br>`--dialog-motion-exit` | component | `{motion.dialog.exit}` → `150ms` | Ch07 §5.8 | approved | — |

### opacity

| ID | Token | Level | Value | Source | Status | Design Center use |
|---|---|---|---|---|---|---|
| TK-OP-P01 | `opacity.scrim`<br>`--opacity-scrim` | primitive | `0.4` | Ch02 §3.3; Ch05 §8.7; Ch07 §5.7 | open | — |

### radius

| ID | Token | Level | Value | Source | Status | Design Center use |
|---|---|---|---|---|---|---|
| TK-RD-P01 | `radius.none`<br>`--radius-none` | primitive | `0` | Ch02 §6.2–6.3 VI-03-G | approved | — |
| TK-RD-P02 | `radius.xs`<br>`--radius-xs` | primitive | `4px` | Ch02 §6.2–6.3 VI-03-G | approved | bundle.css |
| TK-RD-P03 | `radius.sm`<br>`--radius-sm` | primitive | `6px` | Ch02 §6.2–6.3 VI-03-G | approved | bundle.css |
| TK-RD-P04 | `radius.md`<br>`--radius-md` | primitive | `8px` | Ch02 §6.2–6.3 VI-03-G | approved | Cover, DateSelector, TimeSlots, bundle.css |
| TK-RD-P05 | `radius.image`<br>`--radius-image` | primitive | `10px` | Ch02 §6.2–6.3 VI-03-G | approved | Cover, SearchField, SystemStates, bundle.css |
| TK-RD-P06 | `radius.lg`<br>`--radius-lg` | primitive | `12px` | Ch02 §6.2–6.3 VI-03-G | approved | bundle.css |
| TK-RD-P07 | `radius.xl`<br>`--radius-xl` | primitive | `16px` | Ch02 §6.2–6.3 VI-03-G | approved | bundle.css |
| TK-RD-P08 | `radius.sheet`<br>`--radius-sheet` | primitive | `24px` | Ch02 §6.2–6.3 VI-03-G | approved | bundle.css |
| TK-RD-P09 | `radius.circle`<br>`--radius-circle` | primitive | `50%` | Ch02 §6.2–6.3 VI-03-G | approved | bundle.css |
| TK-RD-P10 | `radius.pill`<br>`--radius-pill` | primitive | `9999px` | Ch02 §6.2–6.3 VI-03-G | approved | bundle.css |
| TK-RD-S01 | `radius.role.control`<br>`--radius-role-control` | semantic | `{radius.md}` → `8px` | Ch02 §6.3; Ch05 | approved | — |
| TK-RD-S02 | `radius.role.control-sm`<br>`--radius-role-control-sm` | semantic | `{radius.sm}` → `6px` | Ch02 §6.3; Ch05 | approved | — |
| TK-RD-S03 | `radius.role.image`<br>`--radius-role-image` | semantic | `{radius.image}` → `10px` | Ch02 §6.3; Ch05 | approved | — |
| TK-RD-S04 | `radius.role.container`<br>`--radius-role-container` | semantic | `{radius.lg}` → `12px` | Ch02 §6.3; Ch05 | approved | — |
| TK-RD-S05 | `radius.role.dialog`<br>`--radius-role-dialog` | semantic | `{radius.xl}` → `16px` | Ch02 §6.3; Ch05 | approved | — |
| TK-RD-S06 | `radius.role.sheet`<br>`--radius-role-sheet` | semantic | `{radius.sheet}` → `24px` | Ch02 §6.3; Ch05 | approved | — |
| TK-RD-S07 | `radius.role.avatar`<br>`--radius-role-avatar` | semantic | `{radius.circle}` → `50%` | Ch02 §6.3; Ch05 | approved | — |
| TK-RD-S08 | `radius.role.toggle`<br>`--radius-role-toggle` | semantic | `{radius.pill}` → `9999px` | Ch02 §6.3; Ch05 | approved | — |
| TK-RD-S09 | `radius.role.checkbox`<br>`--radius-role-checkbox` | semantic | `{radius.xs}` → `4px` | Ch02 §6.3; Ch05 | approved | — |
| TK-RD-C01 | `button.sm.radius`<br>`--button-sm-radius` | component | `{radius.role.control-sm}` → `6px` | Ch05 §3.3 | approved | — |
| TK-RD-C02 | `button.md.radius`<br>`--button-md-radius` | component | `{radius.role.control}` → `8px` | Ch05 §3.3 | approved | — |
| TK-RD-C03 | `button.primary.radius`<br>`--button-primary-radius` | component | `{radius.role.control}` → `8px` | Ch05 §3.3 | approved | — |
| TK-RD-C04 | `button.lg.radius`<br>`--button-lg-radius` | component | `{radius.role.control}` → `8px` | Ch05 §3.3 | approved | — |
| TK-RD-C05 | `input.radius`<br>`--input-radius` | component | `{radius.role.control}` → `8px` | Ch05 §4.2 | approved | — |
| TK-RD-C06 | `search.radius`<br>`--search-radius` | component | `{radius.role.image}` → `10px` | Ch05 §4 | approved | — |
| TK-RD-C07 | `chip.radius`<br>`--chip-radius` | component | `{radius.role.control-sm}` → `6px` | Ch05 §7.3 | approved | — |
| TK-RD-C08 | `checkbox.radius`<br>`--checkbox-radius` | component | `{radius.role.checkbox}` → `4px` | Ch05 §7.7 | approved | — |
| TK-RD-C09 | `toggle.radius`<br>`--toggle-radius` | component | `{radius.role.toggle}` → `9999px` | Ch05 §7.9 | approved | — |
| TK-RD-C10 | `segment.radius`<br>`--segment-radius` | component | `{radius.role.control}` → `8px` | Ch05 §7.10 | approved | — |
| TK-RD-C11 | `segment.selected-radius`<br>`--segment-selected-radius` | component | `{radius.role.control-sm}` → `6px` | Ch05 §7.10 | approved | — |
| TK-RD-C12 | `date-tile.radius`<br>`--date-tile-radius` | component | `{radius.role.control}` → `8px` | Ch05 §7.11 | approved | — |
| TK-RD-C13 | `time-slot.radius`<br>`--time-slot-radius` | component | `{radius.role.control}` → `8px` | Ch05 §7.12 | approved | — |
| TK-RD-C14 | `card.radius`<br>`--card-radius` | component | `{radius.role.container}` → `12px` | Ch05 §12 | approved | — |
| TK-RD-C15 | `service-row.action-radius`<br>`--service-row-action-radius` | component | `{radius.role.control-sm}` → `6px` | Ch05 §7.13 | approved | — |
| TK-RD-C16 | `salon.image-radius`<br>`--salon-image-radius` | component | `{radius.role.image}` → `10px` | Ch05 §12 | approved | — |
| TK-RD-C17 | `sheet.radius`<br>`--sheet-radius` | component | `{radius.role.sheet}` → `24px` | Ch05 §8.4 (top corners) | approved | — |
| TK-RD-C18 | `dialog.radius`<br>`--modal-radius` | component | `{radius.role.dialog}` → `16px` | Ch05 §8.7 | approved | — |
| TK-RD-C19 | `popover.radius`<br>`--popover-radius` | component | `{radius.role.container}` → `12px` | Ch05 §8.9 | approved | — |
| TK-RD-C20 | `toast.radius`<br>`--toast-radius` | component | `{radius.role.control}` → `8px` | Ch05 §8.10 | approved | — |
| TK-RD-C21 | `skeleton.text-radius`<br>`--skeleton-text-radius` | component | `{radius.xs}` → `4px` | Ch07 §14.2 | approved | — |
| TK-RD-C22 | `context.radius`<br>`--context-radius` | component | `{radius.role.control}` → `8px` | Ch05 §12 | approved | — |

### safe-area

| ID | Token | Level | Value | Source | Status | Design Center use |
|---|---|---|---|---|---|---|
| TK-SA-P01 | `safe-area.top`<br>`--safe-area-top` | primitive | `env(safe-area-inset-top, 0px)` | Ch05 CD-R65; Ch06 dynamic safe area | approved | — |
| TK-SA-P02 | `safe-area.right`<br>`--safe-area-right` | primitive | `env(safe-area-inset-right, 0px)` | Ch05 CD-R65; Ch06 dynamic safe area | approved | — |
| TK-SA-P03 | `safe-area.bottom`<br>`--safe-area-bottom` | primitive | `env(safe-area-inset-bottom, 0px)` | Ch05 CD-R65; Ch06 dynamic safe area | approved | — |
| TK-SA-P04 | `safe-area.left`<br>`--safe-area-left` | primitive | `env(safe-area-inset-left, 0px)` | Ch05 CD-R65; Ch06 dynamic safe area | approved | — |
| TK-SA-S01 | `safe-area.footer`<br>`--safe-area-footer` | semantic | `{safe-area.bottom}` → `env(safe-area-inset-bottom, 0px)` | Ch05 §3.9, §8.4 | approved | — |

### spacing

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

### test-width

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

### timing

| ID | Token | Level | Value | Source | Status | Design Center use |
|---|---|---|---|---|---|---|
| TK-TM-P01 | `duration.display.toast`<br>`--duration-display-toast` | primitive | `3000ms` | Ch05 §8.10 | approved | — |
| TK-TM-P02 | `duration.display.loading-delay`<br>`--duration-display-loading-delay` | primitive | `150ms` | Ch07 §14.2 | approved | — |
| TK-TM-P03 | `duration.display.spinner-cycle`<br>`--duration-display-spinner-cycle` | primitive | `1000ms` | Ch07 §14.2 | approved | — |
| TK-TM-C01 | `toast.duration`<br>`--toast-duration` | component | `{duration.display.toast}` → `3000ms` | Ch05 §8.10 | approved | — |
| TK-TM-C02 | `loading.delay`<br>`--loading-delay` | component | `{duration.display.loading-delay}` → `150ms` | Ch07 §14.2 | approved | — |
