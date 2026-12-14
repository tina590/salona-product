# SALONA Component Dimension Registry

Version 1.0.0, 2026-12-14. Subject to final owner approval.
Registry REG-03. References: REG-01 Master Colour Registry v1.1.0 (approved) · REG-02 Master Typography Registry v1.0.0 (pending approval) · REG-03 this registry.

Ch05 is approved and its §3.3 button register (CD-01) supersedes the Ch04 preliminary values. Heights are minimum heights: components grow with content, borders and text enlargement (Ch05 §3.3).

## Action specifications
| Size | Height | Padding inline / block | Radius | Icon | Line height (REG-02) | Content box | Filled fit | Bordered fit |
|---|---|---|---|---|---|---|---|---|
| sm | 32 | 12px / 6px | 6px | 16px | 20 | 32 | exact | overflow by 2px |
| md | 40 | 16px / 8px | 8px | 20px | 22 | 38 | 2px spare | exact |
| primary | 48 | 20px / 12px | 8px | 20px | 22 | 46 | 2px spare | exact |
| lg | 52 | 24px / 12px | 8px | 20px | 24 | 48 | 4px spare | 2px spare |


**Text-metric check.** Only the small button adds up exactly (6 + 20 + 6 = 32). With a 1px border drawn outside the content box, a small secondary button needs 34. Medium, primary and large have 2–4px spare, so their vertical padding is a floor, not the thing that sets height. Recommendation (TK-D03): build buttons with `min-height`, centred content and inset borders; at 200% text the height grows instead of clipping.

## All component dimensions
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

## Brief ranges compared with chapter baselines
| Item | Brief range | Chapter baseline used | Source |
|---|---|---|---|
| Standard action | 40–44 | 40 | Ch05 CD-01 (44 deprecated) |
| Compact action | 32–36 | 32 | Ch05 CD-01 (36 deprecated) |
| Search | 44–48 | 44 | Ch05 §12 |
| Input | 48–52 | 48 default, 52 large | Ch05 §4.4 |
| Chip | 32–36 | 32, comfortable 36 | Ch05 §7.3, §12 |
| List row | 48–56 | min 48 | Ch05 §12 |
| Service row | 64–80 | min 64, grows to 80+ with content | Ch05 §5.5 |
| Top nav | 48–56 | 52 | Ch06 baseline |
| Bottom nav | 56–64 + safe area | 60 + safe area | Ch06 baseline |
| Date selector | 56–64 | min 56 | Ch05 §7.11 |
| Segmented | 40–44 | 40 | Ch05 §12 |
| Popover width | 180–260 | min 180, max 260 | Ch05 §8.9 |
| Popover row | 44–48 | 44 (platform-dependent) | Ch05 §8.9 |

## Icons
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

Lucide outline icons on a 24 viewBox, stroke 1.75, rounded caps and joins (Ch05 §6.2). The stroke scales with the icon; do not set `vector-effect: non-scaling-stroke`.

## Accessibility interaction areas
| ID | Token | Level | Value | Source | Status | Design Center use |
|---|---|---|---|---|---|---|
| TK-AC-P01 | `touch.ios`<br>`--touch-ios` | primitive | `44pt` | Ch08 §11.3 (Apple HIG) | external | — |
| TK-AC-P02 | `touch.android`<br>`--touch-android` | primitive | `48dp` | Ch08 §11.3 (Material) | external | — |
| TK-AC-P03 | `touch.wcag-min`<br>`--touch-wcag-min` | primitive | `24px` | WCAG 2.2 SC 2.5.8 Target Size (Minimum), AA | external | — |
| TK-AC-P04 | `focus.scroll-clearance`<br>`--focus-scroll-clearance` | primitive | `16px` | Ch08 §13 --focus-scroll-clearance | approved | — |
| TK-AC-S01 | `touch.target`<br>`--touch-target` | semantic | `{size.48}` → `48px` | Ch08 §11.3 --touch-target-preferred; Ch05 | approved | bundle.css |

Three separate layers, never merged:
- **Platform rules:** iOS 44 × 44 pt, Android 48 × 48 dp.
- **External standard:** WCAG 2.2 SC 2.5.8 (AA) requires at least 24 × 24 CSS px or enough spacing. It is a floor, not the target.
- **Salona decision:** web interaction area 48 × 48 CSS px (Ch08 §11.3). A 32px visible control (small button, add control, chip) keeps a 48px hit area through padding or a pseudo-element, without growing visually (Ch08 §11.4).

Text scaling: support 200% (Ch08). Reflow: content works at 320 CSS px (Ch08 §8.11). Safe areas: `env(safe-area-inset-*)` only, never device-specific numbers (CD-R65). Keyboard insets: footers and sheets move above the keyboard.
