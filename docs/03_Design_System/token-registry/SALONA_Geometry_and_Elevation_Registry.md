# SALONA Geometry and Elevation Registry

Version 1.0.0, 2026-12-14. Subject to final owner approval.
Registry REG-03. References: REG-01 Master Colour Registry v1.1.0 (approved) · REG-02 Master Typography Registry v1.0.0 (pending approval) · REG-03 this registry.

Ch02 VI-03-G Controlled Geometry and VI-03-E Zero-Elevation Default. All approved.

## Radius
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

No radius above 16 except the sheet top corners (24). `circle` is for avatars and radios, `pill` for the toggle track only. There is no separate 'full' token (TK-D07).

## Borders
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

Divider, structural, interactive and error borders are 1px. Selected and focus are 2px. Focus ring: 2px with a 2px offset in the REG-01 focus colour.

## Elevation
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

Default is no shadow. Shadows appear only on popovers (medium), toasts (medium, when necessary), dialogs (high, only when needed) and the sticky footer (low, only when content scrolls under it). Cards, rows, sheets, headers and navigation have none.

## Layers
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

Order: base < content < sticky < navigation < floating < overlay (scrim) < modal (sheet, dialog) < notification (toast). Only one modal or sheet at a time (Ch05 §8.14). The numbers are proposed (TK-D06).

## Scrim
| ID | Token | Level | Value | Source | Status | Design Center use |
|---|---|---|---|---|---|---|
| TK-OP-P01 | `opacity.scrim`<br>`--opacity-scrim` | primitive | `0.4` | Ch02 §3.3; Ch05 §8.7; Ch07 §5.7 | open | — |

Provisional: black at 40%, not approved (TK-D05, colour D-15).

## Image ratios
| ID | Token | Level | Value | Source | Status | Design Center use |
|---|---|---|---|---|---|---|
| TK-IM-P01 | `aspect.listing`<br>`--aspect-listing` | primitive | `4 / 3` | Ch02 §9.4 VI-04 | approved | — |
| TK-IM-P02 | `aspect.cover`<br>`--aspect-cover` | primitive | `16 / 9` | Ch02 §9.4 VI-04 | approved | — |
| TK-IM-P03 | `aspect.gallery`<br>`--aspect-gallery` | primitive | `4 / 3` | Ch02 §9.4 VI-04 | approved | — |
| TK-IM-P04 | `aspect.square`<br>`--aspect-square` | primitive | `1 / 1` | Ch02 §9.4 VI-04 | approved | — |
| TK-IM-C01 | `salon.image-ratio`<br>`--salon-image-ratio` | component | `{aspect.listing}` → `4 / 3` | Ch02 §9.4 | approved | — |

Salon listing 4:3 radius 10 · cover 16:9 radius 10 · gallery 4:3 radius 10 · service and category 1:1 radius 8 · specialist and customer avatars circular. Do not mirror photos, logos or numbers in RTL.
