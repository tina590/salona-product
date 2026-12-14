# SALONA Token Compliance Report

Version 1.0.0, 2026-12-14. Subject to final owner approval.
Registry REG-03. References: REG-01 Master Colour Registry v1.1.0 (approved) · REG-02 Master Typography Registry v1.0.0 (pending approval) · REG-03 this registry.

Audit run 2026-12-14 with generator/tok_build.py over the Design Center working copy (site/project: tokens.css, 38 card previews, components/bundle.css) and the 11 mockup screens. No customer-app code was available or touched.

## 1. Validation
| Check | Result |
|---|---|
| Duplicate token names | 0 |
| Duplicate CSS names | 0 |
| Invalid references | 0 |
| Reference cycles | 0 |
| Missing values | 0 |
| Wrong type or unit | 0 |
| Token that is also a group | 0 |
| Active token referencing a deprecated one | 0 |
| Total errors | **0** |

Warnings (same value in one family, kept on purpose because the roles differ):
- same value in family border: border-width.2, focus.offset = 2px
- same value in family image: aspect.listing, aspect.gallery = 4 / 3

Unitless values, all documented: `icon.stroke` 1.75 and `icon.viewbox` 24 (SVG user units), `layer.*` (z-index), `grid.columns.*` (counts), `opacity.scrim`. Every length has px; every duration has ms.

CSS variables used by Design Center cards and not defined anywhere: `--ar`, `--en` (local helpers inside the TypographyStudio card).

## 2. Reconciliation with existing Design Center tokens
Existing non-colour, non-typography variables in tokens.css: 88. Same value under the same name: 71. Kept as compatibility alias: 17. Value differs: 0. Not in registry: 0.

| Existing variable | Existing value | Registry token | Registry value | Result |
|---|---|---|---|---|
| `--elevation-none` | `none` | `shadow.none` | `none` | alias kept |
| `--elevation-low` | `0 1px 3px rgba(0, 0, 0, 0.06)` | `shadow.low` | `0 1px 3px rgba(0, 0, 0, 0.06)` | alias kept |
| `--elevation-medium` | `0 4px 12px rgba(0, 0, 0, 0.08)` | `shadow.medium` | `0 4px 12px rgba(0, 0, 0, 0.08)` | alias kept |
| `--elevation-high` | `0 8px 24px rgba(0, 0, 0, 0.12)` | `shadow.high` | `0 8px 24px rgba(0, 0, 0, 0.12)` | alias kept |
| `--space-0` | `0` | `space.0` | `0` | same |
| `--space-2` | `2px` | `space.2` | `2px` | same |
| `--space-4` | `4px` | `space.4` | `4px` | same |
| `--space-8` | `8px` | `space.8` | `8px` | same |
| `--space-12` | `12px` | `space.12` | `12px` | same |
| `--space-16` | `16px` | `space.16` | `16px` | same |
| `--space-20` | `20px` | `space.20` | `20px` | same |
| `--space-24` | `24px` | `space.24` | `24px` | same |
| `--space-32` | `32px` | `space.32` | `32px` | same |
| `--space-40` | `40px` | `space.40` | `40px` | same |
| `--space-48` | `48px` | `space.48` | `48px` | same |
| `--space-64` | `64px` | `space.64` | `64px` | same |
| `--screen-margin` | `16px` | `layout.margin.standard` | `16px` | alias kept |
| `--grid-gutter` | `12px` | `layout.gutter.mobile` | `12px` | alias kept |
| `--radius-none` | `0` | `radius.none` | `0` | same |
| `--radius-xs` | `4px` | `radius.xs` | `4px` | same |
| `--radius-sm` | `6px` | `radius.sm` | `6px` | same |
| `--radius-md` | `8px` | `radius.md` | `8px` | same |
| `--radius-image` | `10px` | `radius.image` | `10px` | same |
| `--radius-lg` | `12px` | `radius.lg` | `12px` | same |
| `--radius-xl` | `16px` | `radius.xl` | `16px` | same |
| `--radius-sheet` | `24px` | `radius.sheet` | `24px` | same |
| `--radius-circle` | `50%` | `radius.circle` | `50%` | same |
| `--radius-pill` | `9999px` | `radius.pill` | `9999px` | same |
| `--button-height-sm` | `32px` | `button.sm.min-height` | `32px` | same |
| `--button-height-md` | `40px` | `button.md.min-height` | `40px` | same |
| `--button-height-primary` | `48px` | `button.primary.min-height` | `48px` | same |
| `--button-height-lg` | `52px` | `button.lg.min-height` | `52px` | same |
| `--input-height-sm` | `40px` | `input.sm.min-height` | `40px` | same |
| `--input-height-default` | `48px` | `input.default.min-height` | `48px` | same |
| `--input-height-lg` | `52px` | `input.lg.min-height` | `52px` | same |
| `--search-height` | `44px` | `search.min-height` | `44px` | same |
| `--list-row-min-height` | `48px` | `list-row.min-height` | `48px` | same |
| `--service-row-min-height` | `64px` | `service-row.min-height` | `64px` | same |
| `--specialist-row-min-height` | `64px` | `specialist.row-min-height` | `64px` | same |
| `--specialist-avatar-size` | `48px` | `specialist.avatar` | `48px` | same |
| `--salon-search-image-size` | `100px` | `salon.search-image` | `100px` | same |
| `--service-action-visual-size` | `32px` | `service-row.action` | `32px` | same |
| `--chip-height` | `32px` | `chip.height` | `32px` | same |
| `--checkbox-size` | `20px` | `checkbox.size` | `20px` | same |
| `--radio-indicator-size` | `10px` | `radio.indicator` | `10px` | same |
| `--toggle-width` | `44px` | `toggle.width` | `44px` | same |
| `--toggle-height` | `26px` | `toggle.height` | `26px` | same |
| `--toggle-thumb-size` | `20px` | `toggle.thumb` | `20px` | same |
| `--segment-height` | `40px` | `segment.height` | `40px` | same |
| `--date-tile-min-height` | `56px` | `date-tile.min-height` | `56px` | same |
| `--time-slot-min-height` | `40px` | `time-slot.min-height` | `40px` | same |
| `--badge-min-size` | `16px` | `badge.min-size` | `16px` | same |
| `--icon-size-xs` | `12px` | `icon.size.xs` | `12px` | same |
| `--icon-size-sm` | `16px` | `icon.size.sm` | `16px` | same |
| `--icon-size-md` | `20px` | `icon.size.md` | `20px` | same |
| `--icon-size-lg` | `24px` | `icon.size.lg` | `24px` | same |
| `--icon-size-xl` | `32px` | `icon.size.xl` | `32px` | same |
| `--icon-size-display` | `48px` | `icon.size.display` | `48px` | same |
| `--sheet-handle-width` | `32px` | `sheet.handle-width` | `32px` | same |
| `--sheet-handle-height` | `4px` | `sheet.handle-height` | `4px` | same |
| `--modal-max-width` | `360px` | `dialog.max-width` | `360px` | same |
| `--navigation-bottom-height` | `60px` | `nav.bottom.height` | `60px` | same |
| `--navigation-header-height` | `52px` | `nav.header.height` | `52px` | same |
| `--touch-target-min` | `48px` | `touch.target` | `48px` | alias kept |
| `--content-max-auth` | `480px` | `layout.content.auth` | `480px` | alias kept |
| `--content-max-form` | `560px` | `layout.content.form` | `560px` | alias kept |
| `--content-max-booking` | `640px` | `layout.content.booking` | `640px` | alias kept |
| `--content-max-reading` | `720px` | `layout.content.reading` | `720px` | alias kept |
| `--content-max-wide` | `1200px` | `layout.content.wide` | `1200px` | alias kept |
| `--border-width-default` | `1px` | `border-width.1` | `1px` | alias kept |
| `--border-width-selected` | `2px` | `border-width.2` | `2px` | alias kept |
| `--border-width-focus` | `2px` | `border-width.2` | `2px` | alias kept |
| `--duration-instant` | `0ms` | `duration.instant` | `0ms` | same |
| `--duration-micro` | `100ms` | `duration.micro` | `100ms` | same |
| `--duration-selection` | `120ms` | `motion.selection` | `120ms` | alias kept |
| `--duration-fast` | `150ms` | `duration.fast` | `150ms` | same |
| `--duration-standard` | `200ms` | `duration.standard` | `200ms` | same |
| `--duration-medium` | `260ms` | `duration.medium` | `260ms` | same |
| `--duration-extended` | `320ms` | `duration.extended` | `320ms` | same |
| `--duration-toast` | `3000ms` | `duration.display.toast` | `3000ms` | alias kept |
| `--ease-linear` | `linear` | `easing.linear` | `linear` | same |
| `--ease-enter` | `cubic-bezier(0, 0, 0.2, 1)` | `easing.enter` | `cubic-bezier(0, 0, 0.2, 1)` | same |
| `--ease-exit` | `cubic-bezier(0.4, 0, 1, 1)` | `easing.exit` | `cubic-bezier(0.4, 0, 1, 1)` | same |
| `--ease-standard` | `cubic-bezier(0.4, 0, 0.2, 1)` | `easing.standard` | `cubic-bezier(0.4, 0, 0.2, 1)` | same |
| `--breakpoint-standard` | `360px` | `breakpoint.standard` | `360px` | same |
| `--breakpoint-medium` | `600px` | `breakpoint.medium` | `600px` | same |
| `--breakpoint-expanded` | `840px` | `breakpoint.expanded` | `840px` | same |
| `--breakpoint-wide` | `1200px` | `breakpoint.wide` | `1200px` | same |

New in the registry (not in the Design Center yet): semantic spacing roles, margins per class, layers, scrim opacity, safe-area tokens, test widths, aspect ratios, per-size button padding and icon tokens, popover, toast, sheet motion, skeleton and loading tokens, focus offset. Deprecated: Ch04 button heights 36 and 44.

## 3. Hardcoded values
Raw px lengths in spacing, size, radius and position properties: component cards 144 (10 off-scale), shared bundle.css 35 (16 off-scale), mockups 973 (273 off-scale). On-scale literals are correct values that should still become var() references when the cards are re-themed.

### Off-scale values in component cards
| Card | Property | Value | Count |
|---|---|---|---|
| BookingFooter | height | 110px | 1 |
| BottomNav | height | 120px | 1 |
| BottomSheet | height | 500px | 1 |
| Dialog | height | 460px | 1 |
| Header | height | 120px | 1 |
| Popover | height | 340px | 1 |
| ScreenTemplates | gap | 6px | 1 |
| ScreenTemplates | height | 460px | 1 |
| Toast | bottom | 76px | 1 |
| Toast | height | 280px | 1 |

### Off-scale values in shared bundle.css
| Rule | Property | Value | Count |
|---|---|---|---|
| bundle.css .dc-seg button | min-height | 28px | 1 |
| bundle.css .dc-seg button | padding | 10px | 1 |
| bundle.css .dc-specs | min-width | 240px | 1 |
| bundle.css .dc-specs td | padding | 3px | 2 |
| bundle.css .sl-btn--sm | padding | 6px | 1 |
| bundle.css .sl-check__box svg | height | 14px | 1 |
| bundle.css .sl-check__box svg | width | 14px | 1 |
| bundle.css .sl-error svg | margin-block-start | 3px | 1 |
| bundle.css .sl-info svg | margin-block-start | 3px | 1 |
| bundle.css .sl-meta svg | height | 14px | 1 |
| bundle.css .sl-meta svg | width | 14px | 1 |
| bundle.css .sl-state p | max-width | 300px | 1 |
| bundle.css .sl-toggle.is-on .sl-toggle__track::afte | inset-inline-start | 21px | 1 |
| bundle.css .sl-toggle__track::after | inset-inline-start | 3px | 1 |
| bundle.css .sl-toggle__track::after | top | 3px | 1 |

### Explanation
| Value | Finding |
|---|---|
| 72px | Textarea min-height is 72 but Ch05 §12 sets 96 → fix |
| 14px | Check mark and meta icons at 14: inside the Ch05 14–16 check range, but 14 is not an icon size → use 16 (TK-D10) |
| 3px | Optical alignment offsets (toggle thumb (26−20)/2, icon nudge) derived from tokens → acceptable, compute with calc() |
| 21px | Toggle thumb travel 44−20−3 → derive with calc() |
| 6px | Small button vertical padding (TK-D03) |
| 10px | Design Center chrome control, not a Salona component |
| 28px | Design Center chrome control |
| 240px | Design Center spec table |
| 300px | Empty-state text measure; no chapter value → use layout.content.auth or remove |
| 110px | Preview stage height, not a component value |
| 120px | Preview stage height |
| 460px | Preview stage height |
| 500px | Preview stage height |
| 340px | Preview stage height |
| 280px | Preview stage height |
| 76px | Toast offset above demo nav (60 + 16) → calc(nav + space.16) |

### Mockups
Top off-scale values: 28px ×78, 10px ×51, 5px ×39, 110px ×39, 844px ×15, 6px ×13, 390px ×11, 740px ×4, 320px ×4, 18px ×4, 3px ×4, 88px ×4. Most are colour-board legend chips (28×28 swatches, gap 10, padding 5, label width 110) and frame sizes (390×844, 740). Physical left/right properties in mockups: 10. The mockups are visual references, not implementation, and were not changed.

## 4. §39 restriction check
| Restriction | Result |
|---|---|
| New spacing values | None. 6 (small button) is flagged, not added (TK-D03). |
| Arbitrary dimensions | None. Each size primitive cites its chapter. |
| Larger components for decoration | None. |
| Oversized radii | None above 16 except the sheet top (24). |
| Unnecessary shadows | Shadows only where Ch02 §8.3 lists them. |
| Competing grids | One grid. |
| Colour tokens redefined | No. Borders reference REG-01 names. |
| Typography redefined | No. Line heights in the action check are read from REG-02. |
| Arbitrary durations | None. 120 is Ch07's own token; 220 not added. |
| Smaller interaction areas | No. 48 web target kept separate from visible size. |
| Hardcoded safe areas | No. env() only. |
| Screen-specific systems | None. |
| Automatic approval of experiments | The playground cannot write tokens. |
| Production app modified | No. |

## 5. Outstanding decisions
| ID | State | Item | Finding | Recommendation |
|---|---|---|---|---|
| TK-D01 | open | Ch04 still reads 'Proposed for approval' | All spacing, margin, grid, breakpoint, test-width and content-width tokens are provisional. Approved Ch05 consumes the 4–24 spacing values, but that does not approve the scale itself. | Confirm Ch04 as approved, then promote the provisional tokens in one change. |
| TK-D03 | open | Small button vertical padding 6 | Ch05 §3.3 gives 6, which is not on the spacing scale. A secondary small button has 6+20+6 = 32 plus a 1px border on each side = 34, above its 32 height. | Treat heights as min-height with centred content, draw borders inset (box-shadow inset, as the Design Center already does), and do not tokenise vertical padding. Or add 6 to the spacing scale. |
| TK-D05 | open | Scrim opacity 40% | Ch02 calls 0.40 an initial value to be checked (colour D-15). | Confirm 40% after a contrast check against real screens. |
| TK-D06 | open | Layer numbers | No chapter gives z-index values. Order is taken from Ch05 §8.14 and the brief; the numbers 0/1/100/…/600 are a proposal. | Approve the order and numbers, or replace them with the app's existing values once the app is visible. |
| TK-D08 | open | Native units | Tokens are CSS px for the web reference. iOS pt and Android dp mapping waits for the app platform (same as T-D09). | Tell us the app stack. |
| TK-D10 | open | Toast vertical padding 10–12 and checkbox check 14–16 | Lower ends 10 and 14 are off-scale. The registry uses 12 and 16, which are inside the approved ranges. | Confirm the upper values. |

## 6. Integration recommendations
1. Approve Ch04 (TK-D01) so 59 provisional tokens can be promoted together.
2. Decide TK-D03 (small button padding) before buttons are coded in the app.
3. When the app repository is available, scan it with tok_build.py's audit (point DC at the app source), map its existing variables to these names, and keep its names as aliases where they differ.
4. Re-theme the 34 Design Center cards to use var() for the 134 on-scale literals and fix the textarea 72 → 96 mismatch.
5. Map px to pt and dp once the platform is known (TK-D08).
