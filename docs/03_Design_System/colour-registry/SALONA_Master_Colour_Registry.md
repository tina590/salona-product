# SALONA Master Colour Registry v1.0.0
> Master Colour Registry v1.1.0 · 2026-12-14 · **Fresh Coral approved by Tina on 2026-12-14.** Constitution v1.0 colour values are kept for reference as superseded. Nothing here changes the customer app.

## 1. What this registry is
It is the single list of every colour Salona uses or has considered. It covers three token levels. **Primitives** are named by hue, **semantic tokens** are named by role and point at primitives, and **component tokens** point at semantic tokens only.
Each semantic token has two values:
- **Fresh Coral (active).** Tina approved it on 2026-12-14. It supersedes the constitution's neutral action, selection and text values and fills the brand values Ch02 §17.1 left open. Ch02 should be amended through Ch10 change management.
- **Constitution v1.0 (superseded).** These are the Ch02 values, kept for traceability.

In the CSS export, Fresh Coral is in `:root` and the old values are under `[data-salona-palette="constitution-v1"]`.
## 2. Status vocabulary
| Status | Meaning |
|---|---|
| approved | Set in an approved constitution chapter (Module 00). Active. |
| approved (2026-12-14) | Fresh Coral and registry corrections, approved by Tina on 2026-12-14. |
| pending | Still waiting on a source (the banner values sampled from a screenshot). |
| proposed | Registry correction or generated step, needs owner approval. |
| experimental | Explored and not selected. Kept for the record. |
| deprecated | Supplied value that fails a check or conflicts with a rule. Not to be used. |
| unresolved | No value exists yet. Must not be invented. |
## 3. Inventory summary
| Level | Count |
|---|---|
| Primitives | 50 (8 proposed, 35 approved, 3 deprecated, 3 pending, 1 experimental) |
| Semantic tokens | 64 |
| Component tokens | 97 |
| Contrast pairs measured | 226 |

## 4. Brand registry
**The original brand orange has not been received.** The banner screenshot gives sampled values only (#DB8C65 orange, #D88E9A pink, #D98D86 midpoint). They are recorded as reference and used only in marketing gradients (D-08). The interface orange is Fresh Coral #F5835B, approved by Tina on 2026-12-14.

| Role | Token | Constitution v1.0 | Fresh Coral (approved) | Contrast (Fresh Coral) | Prohibited |
|---|---|---|---|---|---|
| Brand action colour: primary fill, selected fill, brand mark on white. | `color.brand.primary` | UNRESOLVED | `coral-500` #F5835B | 6.2:1 on color.brand.primary; 15.73:1 on canvas; 15.06:1 on subtle (cream-50); 14.74:1 on functional (cream-100); 11.77:1 on brand panel (peach-200) | Text on white (2.54:1); status meaning; large decorative areas. |
| Pressed brand fill; brand outline for selection and focus. | `color.brand.strong` | UNRESOLVED | `coral-600` #E07048 | 3.19:1 on canvas; 3.06:1 on subtle (cream-50); 2.99:1 on functional (cream-100) ✗; 2.39:1 on brand panel (peach-200) ✗ | Text. |
| Brand-coloured text and links on canvas or cream. | `color.brand.text` | UNRESOLVED | `coral-700` #BB4E24 | 4.97:1 on canvas; 4.76:1 on subtle (cream-50); 4.65:1 on functional (cream-100); 3.72:1 on brand panel (peach-200) ✗ | Text on peach-200 (3.72:1); headings and body copy. |
| Brand surface: home and outcome header panels, image placeholder. | `color.brand.soft` | UNRESOLVED | `peach-200` #F8D9C4 | — | Behind links or coral text; card backgrounds in lists. |
| Subtle brand-tinted surface: search field, info container, unselected chip. | `color.brand.subtle` | UNRESOLVED | `cream-100` #FFF6EF | — | Large page backgrounds behind dense lists. |
| Label and icon on brand fills. | `color.brand.on-primary` | UNRESOLVED | `warm-900` #3A1A10 | 6.2:1 on color.brand.primary; 15.73:1 on canvas; 15.06:1 on subtle (cream-50); 14.74:1 on functional (cream-100); 11.77:1 on brand panel (peach-200) | White on coral (2.54:1). |
| Decorative arches and illustration only. | `color.brand.accent` | — | `pink-400` #F289A3 | 2.36:1 on canvas | Text, icons, controls, status. |
| Decorative brand outline (illustration frames). | `color.brand.border` | — | `border-brand-supplied` #EEBDB8 | 1.67:1 on canvas | Essential boundaries. |
| Logo colour on white and cream. Must come from the brand files. | `color.logo.primary` | UNRESOLVED | UNRESOLVED | — | Recolouring the logo with interface tokens. |
| Single-colour logo on light grounds. | `color.logo.mono-dark` | `neutral-900` #171717 | `warm-900` #3A1A10 | 15.73:1 on canvas | — |
| Single-colour logo on dark or photo grounds. | `color.logo.mono-light` | `neutral-000` #FFFFFF | `neutral-000` #FFFFFF | 1.0:1 on canvas | — |

## 5. Coral tonal scale (OKLCH, hue 39.8)

The scale is built in OKLCH around the anchor coral-500 #F5835B. The hue is held constant and chroma is set as a share of each lightness step's sRGB maximum (0.869). Steps 600 and 700 are the supplied pressed value and the proposed brand text. **Only 500, 550, 600 and 700 have a role.** The other steps are marked unused and must not be applied until a role needs them.

| Step | HEX | RGB | HSL | OKLCH | Usage | On white | Foreground pairing | Limits | Status |
|---|---|---|---|---|---|---|---|---|---|
| 50 | #FBF5F4 | rgb(251, 245, 244) | hsl(9 47% 97%) | oklch(97.5% 0.007 28.8) | Not consumed. Kept for scale completeness. | 1.08:1 | #3A1A10 (14.58:1) | Fill only; never text or boundary | proposed · unused |
| 100 | #F6EBE7 | rgb(246, 235, 231) | hsl(16 45% 94%) | oklch(94.8% 0.013 41.2) | Not consumed. | 1.17:1 | #3A1A10 (13.45:1) | Fill only; never text or boundary | proposed · unused |
| 200 | #F6D8CE | rgb(246, 216, 206) | hsl(15 69% 89%) | oklch(90.4% 0.036 39.3) | Not consumed (brand panels use peach-200, a supplied warm value). | 1.34:1 | #3A1A10 (11.71:1) | Fill only; never text or boundary | proposed · unused |
| 300 | #F9C0AD | rgb(249, 192, 173) | hsl(15 86% 83%) | oklch(85.4% 0.071 39.2) | Not consumed. | 1.59:1 | #3A1A10 (9.86:1) | Fill only; never text or boundary | proposed · unused |
| 400 | #F7A588 | rgb(247, 165, 136) | hsl(16 87% 75%) | oklch(79.6% 0.106 40.2) | Not consumed. | 1.96:1 | #3A1A10 (8.01:1) | Fill only; never text or boundary | proposed · unused |
| 500 | #F5835B | rgb(245, 131, 91) | hsl(16 89% 66%) | oklch(72.9% 0.150 39.8) | Primary action fill, selected fill, brand mark on white. | 2.54:1 | #3A1A10 (6.20:1) | Fill only; never text or boundary | approved |
| 550 | #EA7A52 | rgb(234, 122, 82) | hsl(16 78% 62%) | oklch(69.9% 0.149 40.0) | Hover fill for primary action (pointer devices only). | 2.84:1 | #3A1A10 (5.55:1) | Fill only; never text or boundary | approved |
| 600 | #E07048 | rgb(224, 112, 72) | hsl(16 71% 58%) | oklch(66.9% 0.150 39.9) | Pressed fill, selected and focus outline (merges the supplied outline #E2724A, ΔE 0.006). | 3.19:1 | #3A1A10 (4.93:1) | Non-text ≥3 on white | approved |
| 700 | #BB4E24 | rgb(187, 78, 36) | hsl(17 68% 44%) | oklch(56.0% 0.151 40.0) | Brand text and links on white/cream (replaces supplied #B03E3B, which sits on the error-red hue, 0.3° apart). | 4.97:1 | #FFFFFF (4.97:1) | Text ≥4.5 on white | approved |
| 800 | #9D3F1B | rgb(157, 63, 27) | hsl(17 71% 36%) | oklch(49.0% 0.134 39.8) | Not consumed. Reserved for brand text on peach if ever required (6.6:1 on white). | 6.64:1 | #FFFFFF (6.64:1) | Text ≥4.5 on white | proposed · unused |
| 900 | #722C11 | rgb(114, 44, 17) | hsl(17 74% 26%) | oklch(39.0% 0.106 39.9) | Not consumed. | 10.08:1 | #FFFFFF (10.08:1) | Text ≥4.5 on white | proposed · unused |
| 950 | #471E0F | rgb(71, 30, 15) | hsl(16 65% 17%) | oklch(29.1% 0.068 40.1) | Not consumed. | 14.38:1 | #FFFFFF (14.38:1) | Text ≥4.5 on white | proposed · unused |

## 6. Warm surfaces, accent and warm neutrals (Fresh Coral, approved 2026-12-14)

| Token | HEX | OKLCH | Purpose | Prohibited | Status |
|---|---|---|---|---|---|
| `cream-50` | #FFF9F4 | oklch(98.5% 0.009 62.6) | Optional warm page ground (surface-canvas in palette). | Behind focusable controls unless the focus ring is coral-700 (coral-600 is 3.05:1, a narrow pass). | approved |
| `cream-100` | #FFF6EF | oklch(97.8% 0.013 60.6) | Subtle surface: search field, info container, unselected chip. | — | approved |
| `peach-200` | #F8D9C4 | oklch(90.6% 0.045 56.2) | Brand surface: home and outcome header panels, image placeholder. | Links or coral text on it (≤3.7:1). | approved |
| `blush-200` | #FFD6D2 | oklch(91.0% 0.046 24.6) | Decorative arch only. | Any text or control surface (hue 25, reads as error tint). | approved |
| `pink-400` | #F289A3 | oklch(75.0% 0.130 4.8) | Secondary brand accent: decorative arches and illustration only. | Text, icons, controls, status (2.36:1 on white). | approved |
| `warm-900` | #3A1A10 | oklch(26.1% 0.054 38.1) | Text and icon ink; label on coral fills. | — | approved |
| `warm-600` | #7A5A4E | oklch(49.8% 0.046 41.5) | Secondary text, inactive navigation. | — | approved |
| `warm-550` | #86685D | oklch(54.4% 0.042 41.1) | Muted text: captions, timestamps, placeholder (adjusted; supplied #8B7A72 fails 4.10:1). | — | approved |
| `warm-500` | #8B7A72 | oklch(59.3% 0.024 46.8) | Disabled text only. | Any essential text (4.10:1). | approved |
| `warm-450` | #9C7F72 | oklch(62.0% 0.041 45.5) | Control borders: inputs, unselected chips/dates/slots (3.69:1). | Text. | approved |
| `warm-200` | #EDE8E5 | oklch(93.4% 0.007 53.4) | Dividers and disabled fills. | Essential boundaries (decorative only). | approved |
| `border-brand-supplied` | #EEBDB8 | oklch(84.1% 0.057 25.1) | Decorative brand outline only. | Essential boundaries (1.6:1). | approved |

## 7. Neutral registry (Ch02 §3.3, approved)

The 13 constitution neutrals are unchanged.

| Token | HEX | OKLCH | On white | Permitted | Prohibited |
|---|---|---|---|---|---|
| `neutral-000` | #FFFFFF | oklch(100.0% 0.000 0.0) | 1.00:1 | Canvas, sheets, dialogs, popovers, text on dark. | Text on light surfaces. |
| `neutral-050` | #FAFAFA | oklch(98.5% 0.000 0.0) | 1.04:1 | Subtle surface (Ch02). | Text. |
| `neutral-100` | #F5F5F5 | oklch(97.0% 0.000 0.0) | 1.09:1 | Functional surface (Ch02). | Text; a background for #737373 body text. |
| `neutral-150` | #EEEEEE | oklch(94.9% 0.000 0.0) | 1.16:1 | Inactive surface, skeleton secondary. | Essential boundaries. |
| `neutral-200` | #E5E5E5 | oklch(92.2% 0.000 0.0) | 1.26:1 | Dividers, skeleton. | Essential boundaries, text. |
| `neutral-300` | #D4D4D4 | oklch(87.0% 0.000 0.0) | 1.48:1 | Subtle border, sheet handle. | Essential boundaries (1.5:1). |
| `neutral-400` | #A3A3A3 | oklch(71.5% 0.000 0.0) | 2.52:1 | Disabled text/icon on inactive controls. | Any meaningful text (2.52:1). |
| `neutral-500` | #737373 | oklch(55.6% 0.000 0.0) | 4.74:1 | Muted text on white only, interactive border, pending icon. | Body text on #F5F5F5 (4.34:1). |
| `neutral-600` | #525252 | oklch(43.9% 0.000 0.0) | 7.81:1 | Secondary text. | — |
| `neutral-700` | #404040 | oklch(37.1% 0.000 0.0) | 10.37:1 | Body text, pressed primary. | — |
| `neutral-800` | #262626 | oklch(26.9% 0.000 0.0) | 15.13:1 | Toast surface, status text. | — |
| `neutral-900` | #171717 | oklch(20.5% 0.000 0.0) | 17.93:1 | Primary text, primary action fill (current approved). | — |
| `neutral-950` | #0A0A0A | oklch(14.5% 0.000 0.0) | 19.80:1 | Reserved. | Not consumed. |
| `scrim-40` | rgba(0, 0, 0, 0.40) | — | composited on white = #999999 | Overlay behind sheets and dialogs | — |

## 8. Surface registry

| Token | Purpose | Constitution v1.0 | Fresh Coral (active) | Contrast (v1.0) | Contrast (Fresh Coral) | Prohibited | Source |
|---|---|---|---|---|---|---|---|
| `color.surface.canvas` | Default page, navigation, sheets, dialogs, popovers. | `neutral-000` #FFFFFF | `neutral-000` #FFFFFF | text.primary 17.93:1 | text.primary 15.73:1 | — | Ch02 §5.2 |
| `color.surface.subtle` | Occasional secondary area. | `neutral-050` #FAFAFA | `cream-50` #FFF9F4 | text.primary 17.18:1 | text.primary 15.06:1 | Coral-600 focus ring passes only narrowly here (3.05:1). | Ch02 §5.2 |
| `color.surface.functional` | Search field, tertiary button, chip default, segmented container, info block. | `neutral-100` #F5F5F5 | `cream-100` #FFF6EF | text.primary 16.44:1 | text.primary 14.74:1 | Muted text in neutral-500 on it (4.35:1). | Ch02 §5.2 |
| `color.surface.inactive` | Unavailable or disabled elements. | `neutral-150` #EEEEEE | `warm-200` #EDE8E5 | text.primary 15.45:1 | text.primary 12.94:1 | — | Ch02 §5.2 |
| `color.surface.inverse` | Dark selected element (approved set only). | `neutral-900` #171717 | `warm-900` #3A1A10 | text.inverse 17.93:1 | text.inverse 15.73:1 | — | Ch02 §5.2 |
| `color.surface.toast` | Toast background. | `neutral-800` #262626 | `neutral-800` #262626 | text.inverse 15.13:1 | text.inverse 15.13:1 | — | Ch05 §8.10 |
| `color.surface.brand-panel` | Header panel on Home and Confirmation only. | — | `peach-200` #F8D9C4 | — | text.primary 11.77:1 | Any other screen; stacked panels. | Fresh Coral palette |
| `color.surface.scrim` | Overlay behind sheets and dialogs. | `scrim-40` rgba(0, 0, 0, 0.40) | `scrim-40` rgba(0, 0, 0, 0.40) | — | — | — | Ch02 §5.7 (initial value) |

## 9. Text registry

| Token | Purpose | Constitution v1.0 | Fresh Coral (active) | Contrast (v1.0) | Contrast (Fresh Coral) | Prohibited | Source |
|---|---|---|---|---|---|---|---|
| `color.text.primary` | Titles, names, prices, date and time. | `neutral-900` #171717 | `warm-900` #3A1A10 | 17.93:1 on color.surface.canvas; 17.18:1 on color.surface.subtle; 16.44:1 on color.surface.functional; 15.45:1 on color.surface.inactive | 11.77:1 on color.brand.soft; 14.74:1 on color.brand.subtle; 15.73:1 on color.surface.canvas; 15.06:1 on color.surface.subtle; 12.94:1 on color.surface.inactive | — | Ch02 §3.4 |
| `color.text.body` | Body copy and form labels. | `neutral-700` #404040 | `warm-900` #3A1A10 | 10.37:1 on canvas; 9.93:1 on subtle; 9.51:1 on functional | 15.73:1 on canvas; 15.06:1 on subtle (cream-50); 14.74:1 on functional (cream-100); 11.77:1 on brand panel (peach-200) | — | Ch02 §3.4 |
| `color.text.secondary` | Supporting text, placeholders. | `neutral-600` #525252 | `warm-600` #7A5A4E | 7.81:1 on color.surface.canvas; 7.49:1 on color.surface.subtle; 7.17:1 on color.surface.functional; 6.73:1 on color.surface.inactive | 4.62:1 on color.brand.soft; 5.79:1 on color.brand.subtle; 6.18:1 on color.surface.canvas; 5.91:1 on color.surface.subtle; 5.08:1 on color.surface.inactive | — | Ch02 §3.4, Ch08 §8.5 |
| `color.text.muted` | Supplementary metadata. | `neutral-500` #737373 | `warm-550` #86685D | 4.74:1 on canvas; 4.54:1 on subtle; 4.35:1 on functional ✗ | 5.06:1 on canvas; 4.84:1 on subtle (cream-50); 4.74:1 on functional (cream-100); 3.78:1 on brand panel (peach-200) ✗ | Approved value on functional surface (4.35:1). | Ch02 §3.4, Ch08 §8.5 |
| `color.text.disabled` | Labels of inactive controls only. | `neutral-400` #A3A3A3 | `warm-500` #8B7A72 | 2.52:1 on canvas | 4.1:1 on canvas | Prices, instructions, conditions. | Ch02 §3.4; WCAG 1.4.3 exception |
| `color.text.inverse` | Text on dark fills and toast. | `neutral-000` #FFFFFF | `neutral-000` #FFFFFF | 17.93:1 on inverse; 15.13:1 on toast; 5.17:1 on destructive | 17.93:1 on inverse; 15.13:1 on toast; 5.17:1 on destructive | — | Ch02 §3.4 |
| `color.text.on-action` | Label on primary and selected fills. | `neutral-000` #FFFFFF | `warm-900` #3A1A10 | 17.93:1 on primary; 10.37:1 on pressed | 6.2:1 on primary; 5.55:1 on hover; 4.93:1 on pressed | White on coral. | Ch02 §4.5 |
| `color.text.link` | Inline links (always underlined or clearly a control). | `neutral-900` #171717 | `coral-700` #BB4E24 | 17.93:1 on canvas; 17.18:1 on subtle; 16.44:1 on functional | 4.97:1 on canvas; 4.76:1 on subtle (cream-50); 4.65:1 on functional (cream-100); 3.72:1 on brand panel (peach-200) ✗ | Colour as the only link cue. | Ch01 QA-21; registry proposal |
| `color.text.status` | Routine status text. | `neutral-800` #262626 | `warm-900` #3A1A10 | 15.13:1 on canvas; 14.5:1 on subtle; 13.88:1 on functional | 15.73:1 on canvas; 15.06:1 on subtle (cream-50); 14.74:1 on functional (cream-100); 11.77:1 on brand panel (peach-200) | — | Ch07 §11.1 |

## 10. Icon registry

| Token | Purpose | Constitution v1.0 | Fresh Coral (active) | Contrast (v1.0) | Contrast (Fresh Coral) | Prohibited | Source |
|---|---|---|---|---|---|---|---|
| `color.icon.primary` | Default icon. | `neutral-900` #171717 | `warm-900` #3A1A10 | 17.93:1 on canvas; 17.18:1 on subtle; 16.44:1 on functional | 15.73:1 on canvas; 15.06:1 on subtle (cream-50); 14.74:1 on functional (cream-100); 11.77:1 on brand panel (peach-200) | — | Ch06 icons; Ch02 §3.4 |
| `color.icon.secondary` | Supporting and inactive navigation icons. | `neutral-600` #525252 | `warm-600` #7A5A4E | 7.81:1 on canvas; 7.49:1 on subtle; 7.17:1 on functional | 6.18:1 on canvas; 5.91:1 on subtle (cream-50); 5.79:1 on functional (cream-100); 4.62:1 on brand panel (peach-200) | — | Ch06 §3.5 |
| `color.icon.muted` | Metadata icons. | `neutral-500` #737373 | `warm-550` #86685D | 4.74:1 on canvas; 4.54:1 on subtle; 4.35:1 on functional | 5.06:1 on canvas; 4.84:1 on subtle (cream-50); 4.74:1 on functional (cream-100); 3.78:1 on brand panel (peach-200) | — | Ch02 §3.4 |
| `color.icon.disabled` | Disabled controls only. | `neutral-400` #A3A3A3 | `warm-500` #8B7A72 | 2.52:1 on canvas | 4.1:1 on canvas | — | Ch02 §3.4 |
| `color.icon.brand` | Brand icon on placeholders and active navigation. | UNRESOLVED | `coral-700` #BB4E24 | — | 4.97:1 on canvas; 4.76:1 on subtle (cream-50); 4.65:1 on functional (cream-100); 3.72:1 on brand panel (peach-200) | Icons that convey status. | U-B1; registry proposal |
| `color.icon.on-action` | Icon on primary and selected fills. | `neutral-000` #FFFFFF | `warm-900` #3A1A10 | 17.93:1 on primary; 10.37:1 on pressed | 6.2:1 on primary; 5.55:1 on hover; 4.93:1 on pressed | — | Ch02 §4.5 |

## 11. Border registry

| Token | Purpose | Constitution v1.0 | Fresh Coral (active) | Contrast (v1.0) | Contrast (Fresh Coral) | Prohibited | Source |
|---|---|---|---|---|---|---|---|
| `color.border.divider` | 1px decorative row divider. | `neutral-200` #E5E5E5 | `warm-200` #EDE8E5 | 1.26:1 on canvas | 1.22:1 on canvas | Interactive boundaries. | Ch02 §7.2 |
| `color.border.subtle` | Structural grouping (non-essential). | `neutral-300` #D4D4D4 | `warm-200` #EDE8E5 | 1.48:1 on canvas | 1.22:1 on canvas | Essential boundaries. | Ch02 §7.2 |
| `color.border.interactive` | 1px boundary of inputs, secondary button, slots, unselected chips. | `neutral-500` #737373 | `warm-450` #9C7F72 | 4.74:1 on canvas; 4.54:1 on subtle; 4.35:1 on functional | 3.69:1 on canvas; 3.53:1 on subtle (cream-50); 3.46:1 on functional (cream-100); 2.76:1 on brand panel (peach-200) ✗ | — | Ch02 §7.2, Ch08 §8.7 |
| `color.border.selected` | 2px selection boundary. | `neutral-900` #171717 | `coral-600` #E07048 | 17.93:1 on canvas; 17.18:1 on subtle; 16.44:1 on functional | 3.19:1 on canvas; 3.06:1 on subtle (cream-50); 2.99:1 on functional (cream-100) ✗; 2.39:1 on brand panel (peach-200) ✗ | — | Ch02 §7.2 |
| `color.border.focus` | 2px focus outline, offset 2. | `neutral-900` #171717 | `coral-600` #E07048 | 17.93:1 on canvas; 17.18:1 on subtle; 16.44:1 on functional | 3.19:1 on canvas; 3.06:1 on subtle (cream-50); 2.99:1 on functional (cream-100) ✗; 2.39:1 on brand panel (peach-200) ✗ | Over cream-50 in the proposed set. | Ch02 §7.2, Ch08 §10.4 |
| `color.border.error` | Input error boundary. | `red-600` #C53B3B | `red-600` #C53B3B | 5.17:1 on canvas; 4.95:1 on subtle; 4.74:1 on functional | 5.17:1 on canvas; 4.95:1 on subtle (cream-50); 4.84:1 on functional (cream-100); 3.87:1 on brand panel (peach-200) | — | Ch02 §7.2 |

## 12. Action registry

This registry changes colour only. Button dimensions, type and geometry stay as set in Ch05 §12. **Loading** keeps the default fill and shows the spinner in the label colour. **Focus** adds `color.border.focus` (2px, offset 2) to any state. **Hover** applies to pointer devices only, because Ch02 defines none.

| Token | Purpose | Constitution v1.0 | Fresh Coral (active) | Contrast (v1.0) | Contrast (Fresh Coral) | Prohibited | Source |
|---|---|---|---|---|---|---|---|
| `color.action.primary.bg` | Primary button fill (one per view). | `neutral-900` #171717 | `coral-500` #F5835B | label #FFFFFF 17.93:1 | label #3A1A10 6.20:1 | Two filled primaries in one view. | Ch02 §4.5, Ch05 BT-01 |
| `color.action.primary.bg-hover` | Hover on pointer devices. | — | `coral-550` #EA7A52 | — | label #3A1A10 5.55:1 | — | Not defined in Ch02 (touch-first); Fresh Coral palette |
| `color.action.primary.bg-pressed` | Pressed fill. | `neutral-700` #404040 | `coral-600` #E07048 | label #FFFFFF 10.37:1 | label #3A1A10 4.93:1 | — | Ch02 §4.5 |
| `color.action.secondary.bg` | Secondary button fill; boundary uses border.interactive. | `neutral-000` #FFFFFF | `neutral-000` #FFFFFF | text.primary 17.93:1 | text.primary 15.73:1 | — | Ch05 BT-02 |
| `color.action.secondary.bg-pressed` | Secondary pressed fill. | `neutral-100` #F5F5F5 | `cream-100` #FFF6EF | text.primary 16.44:1 | text.primary 14.74:1 | — | Ch05 BT-02 |
| `color.action.tertiary.bg` | Tertiary button fill. | `neutral-100` #F5F5F5 | `cream-100` #FFF6EF | text.primary 16.44:1 | text.primary 14.74:1 | — | Ch05 BT-03 |
| `color.action.tertiary.bg-pressed` | Tertiary pressed fill. | `neutral-150` #EEEEEE | `warm-200` #EDE8E5 | text.primary 15.45:1 | text.primary 12.94:1 | — | Ch05 BT-03 |
| `color.action.text.fg` | Text button label. | `neutral-900` #171717 | `coral-700` #BB4E24 | 17.93:1 on canvas; 17.18:1 on subtle; 16.44:1 on functional | 4.97:1 on canvas; 4.76:1 on subtle (cream-50); 4.65:1 on functional (cream-100); 3.72:1 on brand panel (peach-200) ✗ | — | Ch05 BT-04 |
| `color.action.destructive.bg` | Destructive confirm fill with white label (5.17:1). | `red-600` #C53B3B | `red-600` #C53B3B | label #FFFFFF 5.17:1 | label #FFFFFF 5.17:1 | Brand or promotion. | Ch02 §4.2, Ch05 BT-06 |
| `color.action.destructive.bg-pressed` | Destructive pressed fill. Not defined anywhere. | UNRESOLVED | UNRESOLVED | — | — | — | Not defined (D-10) |
| `color.action.disabled.bg` | Disabled fill. | `neutral-150` #EEEEEE | `warm-200` #EDE8E5 | text.primary 15.45:1 | text.primary 12.94:1 | — | Ch02 §4.5 |
| `color.action.disabled.fg` | Disabled label. | `neutral-400` #A3A3A3 | `warm-500` #8B7A72 | 2.52:1 on canvas | 4.1:1 on canvas | — | Ch02 §4.5 |

## 13. Selection registry

| Token | Purpose | Constitution v1.0 | Fresh Coral (active) | Contrast (v1.0) | Contrast (Fresh Coral) | Prohibited | Source |
|---|---|---|---|---|---|---|---|
| `color.selection.bg` | Selected chip, date, time slot, segment. | `neutral-900` #171717 | `coral-500` #F5835B | label #FFFFFF 17.93:1 | label #3A1A10 6.20:1 | — | Ch02 §4.5 |
| `color.selection.fg` | Foreground on selection. | `neutral-000` #FFFFFF | `warm-900` #3A1A10 | 17.93:1 on color.selection.bg; 10.37:1 on pressed | 6.2:1 on color.selection.bg; 5.55:1 on hover; 4.93:1 on pressed | — | Ch02 §4.5 |
| `color.selection.border` | Selected boundary (inset 1px on fills, 2px on cards). | `neutral-900` #171717 | `coral-600` #E07048 | 17.93:1 on canvas; 17.18:1 on subtle; 16.44:1 on functional | 3.19:1 on canvas; 3.06:1 on subtle (cream-50); 2.99:1 on functional (cream-100) ✗; 2.39:1 on brand panel (peach-200) ✗ | — | Ch02 §7.2 |
| `color.selection.unselected-bg` | Unselected chip, date, slot (with border.interactive). | `neutral-000` #FFFFFF | `neutral-000` #FFFFFF | text.primary 17.93:1 | text.primary 15.73:1 | — | Ch05 SL family |

## 14. Navigation registry

| Token | Purpose | Constitution v1.0 | Fresh Coral (active) | Contrast (v1.0) | Contrast (Fresh Coral) | Prohibited | Source |
|---|---|---|---|---|---|---|---|
| `color.nav.active` | Active bottom-nav icon and label (plus weight 600, U-N3). | `neutral-900` #171717 | `coral-700` #BB4E24 | 17.93:1 on canvas; 17.18:1 on subtle; 16.44:1 on functional | 4.97:1 on canvas; 4.76:1 on subtle (cream-50); 4.65:1 on functional (cream-100); 3.72:1 on brand panel (peach-200) ✗ | Colour as the only active cue. | Ch06 §3.5 |
| `color.nav.inactive` | Inactive bottom-nav icon and label. | `neutral-600` #525252 | `warm-600` #7A5A4E | 7.81:1 on canvas; 7.49:1 on subtle; 7.17:1 on functional | 6.18:1 on canvas; 5.91:1 on subtle (cream-50); 5.79:1 on functional (cream-100); 4.62:1 on brand panel (peach-200) | — | Ch06 §3.5 |
| `color.nav.bg` | Bottom navigation and header background. | `neutral-000` #FFFFFF | `neutral-000` #FFFFFF | text.primary 17.93:1 | text.primary 15.73:1 | Brand-coloured bars. | Ch02 §5.2 |

## 15. Semantic feedback registry

Semantic Minimalism (Ch02 §4.2) is kept. There are three feedback colours, info and pending stay neutral, and there is no blue. Colour never carries meaning alone (Ch01 QA-21), so every status shows an icon and a label.

| Token | Purpose | Constitution v1.0 | Fresh Coral (active) | Contrast (v1.0) | Contrast (Fresh Coral) | Prohibited | Source |
|---|---|---|---|---|---|---|---|
| `color.feedback.success` | Verified positive outcome: confirmed icon and text. | `green-600` #21835A | `green-650` #397949 | 4.71:1 on canvas; 4.51:1 on subtle; 4.32:1 on functional ✗ | 5.24:1 on canvas; 5.02:1 on subtle (cream-50); 4.91:1 on functional (cream-100); 3.92:1 on brand panel (peach-200) ✗ | Decoration; brand. | Ch02 §4.2; proposal conflicts with Brand Book (D-05) |
| `color.feedback.warning` | Condition requiring attention: icon plus text. | `amber-600` #A66A16 | `amber-650` #946414 | 4.47:1 on canvas ✗; 4.29:1 on subtle ✗; 4.1:1 on functional ✗ | 5.13:1 on canvas; 4.91:1 on subtle (cream-50); 4.81:1 on functional (cream-100); 3.84:1 on brand panel (peach-200) ✗ | Approved value for body text (4.47:1). | Ch02 §4.2; U-C4 (D-04) |
| `color.feedback.error` | Errors, destructive actions, error boundary. | `red-600` #C53B3B | `red-600` #C53B3B | 5.17:1 on canvas; 4.95:1 on subtle; 4.74:1 on functional | 5.17:1 on canvas; 4.95:1 on subtle (cream-50); 4.84:1 on functional (cream-100); 3.87:1 on brand panel (peach-200) ✗ | Promotion, brand. | Ch02 §4.2 (D-06) |
| `color.feedback.info` | Ordinary information: neutral, no blue. | `neutral-500` #737373 | `warm-550` #86685D | 4.74:1 on canvas; 4.54:1 on subtle; 4.35:1 on functional ✗ | 5.06:1 on canvas; 4.84:1 on subtle (cream-50); 4.74:1 on functional (cream-100); 3.78:1 on brand panel (peach-200) ✗ | Blue. | Ch02 §4.2 |
| `color.feedback.pending` | Routine pending status: neutral, never warning. | `neutral-500` #737373 | `warm-550` #86685D | 4.74:1 on canvas; 4.54:1 on subtle; 4.35:1 on functional ✗ | 5.06:1 on canvas; 4.84:1 on subtle (cream-50); 4.74:1 on functional (cream-100); 3.78:1 on brand panel (peach-200) ✗ | Warning amber (U-T7). | Ch07 §9.5 over Ch02 §4.4 (U-T7) |

## 16. Screen colour specifications

Every screen uses the same tokens. There are no per-screen palettes, so this table only records what each screen may and may not use. All screens use a white canvas, white navigation and header, text tokens for content, and **at most one filled primary action**.

| Screen | Brand panel | Filled primary action | Notes |
|---|---|---|---|
| Registration and authentication | No | Continue (one primary) | Inputs use border.interactive; OTP error uses border.error. Logo in logo.primary on canvas. |
| Onboarding | No | Next / Get started | Illustration may use brand.accent and brand.soft. Progress dots: selection.bg vs border.interactive. |
| Home | Yes (header panel) | None filled; cards are tappable | Brand panel peach-200 behind greeting only. Text on panel uses text.primary, never brand.text. |
| Explore | No | None | Category chips use FilterChip tokens. No pastel category backgrounds (Ch10 AI-03). |
| Search | No | None | SearchField on surface.functional; results on canvas with dividers. |
| Salon profile | No | Book (BookingFooter) | Photos carry the colour. Tabs use SegmentedControl. |
| Specialist profile | No | Book with specialist | Same as salon profile. |
| Service selection | No | Continue (footer) | Selected rows use selection.border plus check icon. |
| Specialist selection | No | Continue (footer) | "Any specialist" option uses the same selection tokens. |
| Appointment (date and time) | No | Continue (footer) | DateSelector and TimeSlots: one selection fill per group. |
| Booking summary | No | Confirm booking | PriceSummary in text tokens; cancellation policy in text.body. |
| Confirmation | Yes (outcome panel) | View booking | Success icon plus text; feedback.success decision D-05 open. |
| My Bookings | No | None | Status via StatusIndicator (icon + label). Pending stays neutral (U-T7). |
| Booking management | No | Reschedule (primary) · Cancel (destructive, confirm in Dialog) | Only one filled action; cancel is a text or destructive button inside the Dialog. |
| Account | No | None | SettingsRow tokens; sign-out row in feedback.error. |
| Settings | No | None | Toggles use selection.bg when on. |
| In-salon | No | Check in / Show code | High-contrast text.primary on canvas; no brand panel. |

## 17. Conflicts found (none resolved silently)

- **D-01** Adopt Fresh Coral as the Salona brand palette (fills U-B1, U-B2, U-B3). Approved constitution has no brand values; Tina selected Fresh Coral 2026-12-14.
- **D-02** Primary action and selection move from neutral-900 to coral-500 with warm-900 labels. Changes Ch02 §4.5 (approved). White on coral fails (2.54:1), so the label must be warm-900 (6.20:1).
- **D-03** Text ink moves from the neutral scale to warm browns (#3A1A10, #7A5A4E). Changes Ch02 §3.4 text roles. Constitution neutrals stay for surfaces either way.
- **D-04** Warning colour. Approved #A66A16 is 4.47:1 (U-C4). Supplied #C28E24 is 2.92:1 (deprecated). Proposed #946414 is 5.13:1.
- **D-05** Success colour. Approved #21835A; supplied #397949. The Brand Book reportedly says no green, but the Brand Book was not received.
- **D-06** Error red sits 14.9° from coral (#C53B3B h 24.9 vs #F5835B h 39.8), inside the 15° same-colour rule. Keep #C53B3B (approved); deprecate supplied #A23B2F (10°). Errors always carry an icon and text; destructive actions confirm in a dialog.
- **D-07** Brand text and links. Supplied #B03E3B (hue 25) is on the error red. Proposed coral-700 #BB4E24: 4.97:1 on white.
- **D-08** Logo colours and the original brand orange. Only a screenshot of the banner was received (sampled #DB8C65, #D88E9A, #D98D86). Values must come from the brand files.
- **D-09** Merge the supplied outline #E2724A into pressed #E07048 (ΔE 0.006, indistinguishable). Two names for one colour.
- **D-10** Destructive pressed colour. Not defined in any chapter or palette.
- **D-11** Muted text. Supplied #8B7A72 is 4.10:1 on white (fails). Proposed warm-550 #86685D: 5.06:1 on white, 4.74:1 on cream. #8B7A72 kept for disabled only.
- **D-12** Focus ring and selected outline on cream-100. coral-600 #E07048 is 2.99:1 on cream-100 (needs 3:1). Proposed: focus ring coral-700 #BB4E24 (4.65:1).
- **D-13** Selected fill alone is not a 3:1 state cue. coral-500 vs white is 2.54:1, vs cream 2.38:1. Approved neutral-900 is 17.9:1.
- **D-14** Pending status: neutral (Ch07 §9.5) or warning (Ch02 §4.4). U-T7. Registry uses neutral.
- **D-15** Scrim rgba(0,0,0,0.40). Ch02 §5.7 calls it an initial value to verify on real screens.

## 18. Exports

- `salona-colour-tokens.json`: DTCG format. Components reference semantic tokens, and semantic tokens reference primitives. Each token's status, source and both palette values are in `$extensions["com.salona.registry"]`.
- `salona-colour-tokens.css`: approved baseline in `:root`, Fresh Coral under `[data-salona-palette="fresh-coral"]`, and component variables.

## 19. Integration recommendations

1. Approve or amend D-01 to D-07 and D-11 to D-13. These cover the colour decisions.
2. Once approved, promote the Fresh Coral values into `:root`, bump the registry to 1.1.0, and amend Ch02 §3.4, §3.5 and §4.5 through Ch10 change management.
3. Supply the brand files so D-08 can be closed (logo colours and the source orange).
4. When the codebase is connected, map these semantic names to the app's existing variables before changing any screen. This registry does not touch the customer app.

## 20. Version history

| Version | Date | Change |
|---|---|---|
| 1.0.0 | 2026-12-14 | First registry. It consolidates Ch02 approved values, the Fresh Coral selection, the Salmon alternative and the sampled banner colours, and records 16 decisions. Subject to owner approval. |
| 1.1.0 | 2026-12-14 | Tina approved Fresh Coral and the corrections. Fresh Coral is now active; the Ch02 v1.0 colour values are kept as superseded. |

## Appendix A. Master records (primitives)

| Token ID | Name | Display name | Category | HEX | RGB | OKLCH | Opacity | Purpose | Prohibited | Status | Source | Version |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P-CORAL-50 | `coral-50` | Coral 50 | Brand · Coral | #FBF5F4 | rgb(251, 245, 244) | oklch(97.5% 0.007 28.8) | 100% | Not consumed. Kept for scale completeness. | — | proposed (unused) | Generated OKLCH tonal step (registry v1.0.0), hue 39.8 anchored on coral-500 | 1.0.0 |
| P-CORAL-100 | `coral-100` | Coral 100 | Brand · Coral | #F6EBE7 | rgb(246, 235, 231) | oklch(94.8% 0.013 41.2) | 100% | Not consumed. | — | proposed (unused) | Generated OKLCH tonal step (registry v1.0.0), hue 39.8 anchored on coral-500 | 1.0.0 |
| P-CORAL-200 | `coral-200` | Coral 200 | Brand · Coral | #F6D8CE | rgb(246, 216, 206) | oklch(90.4% 0.036 39.3) | 100% | Not consumed (brand panels use peach-200, a supplied warm value). | — | proposed (unused) | Generated OKLCH tonal step (registry v1.0.0), hue 39.8 anchored on coral-500 | 1.0.0 |
| P-CORAL-300 | `coral-300` | Coral 300 | Brand · Coral | #F9C0AD | rgb(249, 192, 173) | oklch(85.4% 0.071 39.2) | 100% | Not consumed. | — | proposed (unused) | Generated OKLCH tonal step (registry v1.0.0), hue 39.8 anchored on coral-500 | 1.0.0 |
| P-CORAL-400 | `coral-400` | Coral 400 | Brand · Coral | #F7A588 | rgb(247, 165, 136) | oklch(79.6% 0.106 40.2) | 100% | Not consumed. | — | proposed (unused) | Generated OKLCH tonal step (registry v1.0.0), hue 39.8 anchored on coral-500 | 1.0.0 |
| P-CORAL-500 | `coral-500` | Coral 500 | Brand · Coral | #F5835B | rgb(245, 131, 91) | oklch(72.9% 0.150 39.8) | 100% | Primary action fill, selected fill, brand mark on white. | — | approved | Fresh Coral palette, selected by Tina 2026-12-14; Approved by Tina 2026-12-14 ("ok now approved", after reviewing the registry and labelled screens) | 1.0.0 |
| P-CORAL-600 | `coral-600` | Coral 600 | Brand · Coral | #E07048 | rgb(224, 112, 72) | oklch(66.9% 0.150 39.9) | 100% | Pressed fill, selected and focus outline (merges the supplied outline #E2724A, ΔE 0.006). | — | approved | Fresh Coral palette, selected by Tina 2026-12-14; Approved by Tina 2026-12-14 ("ok now approved", after reviewing the registry and labelled screens) | 1.0.0 |
| P-CORAL-700 | `coral-700` | Coral 700 | Brand · Coral | #BB4E24 | rgb(187, 78, 36) | oklch(56.0% 0.151 40.0) | 100% | Brand text and links on white/cream (replaces supplied #B03E3B, which sits on the error-red hue, 0.3° apart). | — | approved | Generated OKLCH tonal step (registry v1.0.0), hue 39.8 anchored on coral-500; Approved by Tina 2026-12-14 ("ok now approved", after reviewing the registry and labelled screens) | 1.0.0 |
| P-CORAL-800 | `coral-800` | Coral 800 | Brand · Coral | #9D3F1B | rgb(157, 63, 27) | oklch(49.0% 0.134 39.8) | 100% | Not consumed. Reserved for brand text on peach if ever required (6.6:1 on white). | — | proposed (unused) | Generated OKLCH tonal step (registry v1.0.0), hue 39.8 anchored on coral-500 | 1.0.0 |
| P-CORAL-900 | `coral-900` | Coral 900 | Brand · Coral | #722C11 | rgb(114, 44, 17) | oklch(39.0% 0.106 39.9) | 100% | Not consumed. | — | proposed (unused) | Generated OKLCH tonal step (registry v1.0.0), hue 39.8 anchored on coral-500 | 1.0.0 |
| P-CORAL-950 | `coral-950` | Coral 950 | Brand · Coral | #471E0F | rgb(71, 30, 15) | oklch(29.1% 0.068 40.1) | 100% | Not consumed. | — | proposed (unused) | Generated OKLCH tonal step (registry v1.0.0), hue 39.8 anchored on coral-500 | 1.0.0 |
| P-CORAL-550 | `coral-550` | Coral 550 (hover) | Brand · Coral | #EA7A52 | rgb(234, 122, 82) | oklch(69.9% 0.149 40.0) | 100% | Hover fill for primary action (pointer devices only). | — | approved | Fresh Coral palette, selected by Tina 2026-12-14; Approved by Tina 2026-12-14 ("ok now approved", after reviewing the registry and labelled screens) | 1.0.0 |
| P-CREAM-50 | `cream-50` | Cream 50 | Brand · Warm surfaces | #FFF9F4 | rgb(255, 249, 244) | oklch(98.5% 0.009 62.6) | 100% | Optional warm page ground (surface-canvas in palette). | Behind focusable controls unless the focus ring is coral-700 (coral-600 is 3.05:1, a narrow pass). | approved | Fresh Coral palette, selected by Tina 2026-12-14; Approved by Tina 2026-12-14 ("ok now approved", after reviewing the registry and labelled screens) | 1.0.0 |
| P-CREAM-100 | `cream-100` | Cream 100 | Brand · Warm surfaces | #FFF6EF | rgb(255, 246, 239) | oklch(97.8% 0.013 60.6) | 100% | Subtle surface: search field, info container, unselected chip. | — | approved | Fresh Coral palette, selected by Tina 2026-12-14; Approved by Tina 2026-12-14 ("ok now approved", after reviewing the registry and labelled screens) | 1.0.0 |
| P-PEACH-200 | `peach-200` | Peach 200 | Brand · Warm surfaces | #F8D9C4 | rgb(248, 217, 196) | oklch(90.6% 0.045 56.2) | 100% | Brand surface: home and outcome header panels, image placeholder. | Links or coral text on it (≤3.7:1). | approved | Fresh Coral palette, selected by Tina 2026-12-14; Approved by Tina 2026-12-14 ("ok now approved", after reviewing the registry and labelled screens) | 1.0.0 |
| P-BLUSH-200 | `blush-200` | Blush 200 | Brand · Warm surfaces | #FFD6D2 | rgb(255, 214, 210) | oklch(91.0% 0.046 24.6) | 100% | Decorative arch only. | Any text or control surface (hue 25, reads as error tint). | approved | Fresh Coral palette, selected by Tina 2026-12-14 (surface-brand-strong); Approved by Tina 2026-12-14 ("ok now approved", after reviewing the registry and labelled screens) | 1.0.0 |
| P-PINK-400 | `pink-400` | Pink 400 (accent) | Brand · Accent | #F289A3 | rgb(242, 137, 163) | oklch(75.0% 0.130 4.8) | 100% | Secondary brand accent: decorative arches and illustration only. | Text, icons, controls, status (2.36:1 on white). | approved | Fresh Coral palette, selected by Tina 2026-12-14; Approved by Tina 2026-12-14 ("ok now approved", after reviewing the registry and labelled screens) | 1.0.0 |
| P-WARM-900 | `warm-900` | Warm 900 | Warm neutral | #3A1A10 | rgb(58, 26, 16) | oklch(26.1% 0.054 38.1) | 100% | Text and icon ink; label on coral fills. | — | approved | Fresh Coral palette, selected by Tina 2026-12-14; Approved by Tina 2026-12-14 ("ok now approved", after reviewing the registry and labelled screens) | 1.0.0 |
| P-WARM-600 | `warm-600` | Warm 600 | Warm neutral | #7A5A4E | rgb(122, 90, 78) | oklch(49.8% 0.046 41.5) | 100% | Secondary text, inactive navigation. | — | approved | Fresh Coral palette, selected by Tina 2026-12-14; Approved by Tina 2026-12-14 ("ok now approved", after reviewing the registry and labelled screens) | 1.0.0 |
| P-WARM-550 | `warm-550` | Warm 550 | Warm neutral | #86685D | rgb(134, 104, 93) | oklch(54.4% 0.042 41.1) | 100% | Muted text: captions, timestamps, placeholder (adjusted; supplied #8B7A72 fails 4.10:1). | — | approved | Registry correction of supplied #8B7A72 (2026-12-14); Approved by Tina 2026-12-14 ("ok now approved", after reviewing the registry and labelled screens) | 1.0.0 |
| P-WARM-500 | `warm-500` | Warm 500 | Warm neutral | #8B7A72 | rgb(139, 122, 114) | oklch(59.3% 0.024 46.8) | 100% | Disabled text only. | Any essential text (4.10:1). | approved | Fresh Coral palette, selected by Tina 2026-12-14; Approved by Tina 2026-12-14 ("ok now approved", after reviewing the registry and labelled screens) | 1.0.0 |
| P-WARM-450 | `warm-450` | Warm 450 | Warm neutral | #9C7F72 | rgb(156, 127, 114) | oklch(62.0% 0.041 45.5) | 100% | Control borders: inputs, unselected chips/dates/slots (3.69:1). | Text. | approved | Fresh Coral palette, selected by Tina 2026-12-14; Approved by Tina 2026-12-14 ("ok now approved", after reviewing the registry and labelled screens) | 1.0.0 |
| P-WARM-200 | `warm-200` | Warm 200 | Warm neutral | #EDE8E5 | rgb(237, 232, 229) | oklch(93.4% 0.007 53.4) | 100% | Dividers and disabled fills. | Essential boundaries (decorative only). | approved | Fresh Coral palette, selected by Tina 2026-12-14; Approved by Tina 2026-12-14 ("ok now approved", after reviewing the registry and labelled screens) | 1.0.0 |
| P-BORDER-BRAND-SUPPLIED | `border-brand-supplied` | Brand border (supplied) | Brand · Warm surfaces | #EEBDB8 | rgb(238, 189, 184) | oklch(84.1% 0.057 25.1) | 100% | Decorative brand outline only. | Essential boundaries (1.6:1). | approved | Fresh Coral palette, selected by Tina 2026-12-14; Approved by Tina 2026-12-14 ("ok now approved", after reviewing the registry and labelled screens) | 1.0.0 |
| P-NEUTRAL-000 | `neutral-000` | Neutral 000 | Neutral | #FFFFFF | rgb(255, 255, 255) | oklch(100.0% 0.000 0.0) | 100% | Canvas, sheets, dialogs, popovers, text on dark. | Text on light surfaces. | approved | Ch02 §3.3 (VI-01) | 1.0.0 |
| P-NEUTRAL-050 | `neutral-050` | Neutral 050 | Neutral | #FAFAFA | rgb(250, 250, 250) | oklch(98.5% 0.000 0.0) | 100% | Subtle surface (Ch02). | Text. | approved | Ch02 §3.3 (VI-01) | 1.0.0 |
| P-NEUTRAL-100 | `neutral-100` | Neutral 100 | Neutral | #F5F5F5 | rgb(245, 245, 245) | oklch(97.0% 0.000 0.0) | 100% | Functional surface (Ch02). | Text; a background for #737373 body text. | approved | Ch02 §3.3 (VI-01) | 1.0.0 |
| P-NEUTRAL-150 | `neutral-150` | Neutral 150 | Neutral | #EEEEEE | rgb(238, 238, 238) | oklch(94.9% 0.000 0.0) | 100% | Inactive surface, skeleton secondary. | Essential boundaries. | approved | Ch02 §3.3 (VI-01) | 1.0.0 |
| P-NEUTRAL-200 | `neutral-200` | Neutral 200 | Neutral | #E5E5E5 | rgb(229, 229, 229) | oklch(92.2% 0.000 0.0) | 100% | Dividers, skeleton. | Essential boundaries, text. | approved | Ch02 §3.3 (VI-01) | 1.0.0 |
| P-NEUTRAL-300 | `neutral-300` | Neutral 300 | Neutral | #D4D4D4 | rgb(212, 212, 212) | oklch(87.0% 0.000 0.0) | 100% | Subtle border, sheet handle. | Essential boundaries (1.5:1). | approved | Ch02 §3.3 (VI-01) | 1.0.0 |
| P-NEUTRAL-400 | `neutral-400` | Neutral 400 | Neutral | #A3A3A3 | rgb(163, 163, 163) | oklch(71.5% 0.000 0.0) | 100% | Disabled text/icon on inactive controls. | Any meaningful text (2.52:1). | approved | Ch02 §3.3 (VI-01) | 1.0.0 |
| P-NEUTRAL-500 | `neutral-500` | Neutral 500 | Neutral | #737373 | rgb(115, 115, 115) | oklch(55.6% 0.000 0.0) | 100% | Muted text on white only, interactive border, pending icon. | Body text on #F5F5F5 (4.34:1). | approved | Ch02 §3.3 (VI-01) | 1.0.0 |
| P-NEUTRAL-600 | `neutral-600` | Neutral 600 | Neutral | #525252 | rgb(82, 82, 82) | oklch(43.9% 0.000 0.0) | 100% | Secondary text. | — | approved | Ch02 §3.3 (VI-01) | 1.0.0 |
| P-NEUTRAL-700 | `neutral-700` | Neutral 700 | Neutral | #404040 | rgb(64, 64, 64) | oklch(37.1% 0.000 0.0) | 100% | Body text, pressed primary. | — | approved | Ch02 §3.3 (VI-01) | 1.0.0 |
| P-NEUTRAL-800 | `neutral-800` | Neutral 800 | Neutral | #262626 | rgb(38, 38, 38) | oklch(26.9% 0.000 0.0) | 100% | Toast surface, status text. | — | approved | Ch02 §3.3 (VI-01) | 1.0.0 |
| P-NEUTRAL-900 | `neutral-900` | Neutral 900 | Neutral | #171717 | rgb(23, 23, 23) | oklch(20.5% 0.000 0.0) | 100% | Primary text, primary action fill (current approved). | — | approved | Ch02 §3.3 (VI-01) | 1.0.0 |
| P-NEUTRAL-950 | `neutral-950` | Neutral 950 | Neutral | #0A0A0A | rgb(10, 10, 10) | oklch(14.5% 0.000 0.0) | 100% | Reserved. | Not consumed. | approved (unused) | Ch02 §3.3 (VI-01) | 1.0.0 |
| P-GREEN-600 | `green-600` | Green 600 | Semantic | #21835A | rgb(33, 131, 90) | oklch(54.4% 0.110 160.6) | 100% | Success icon and text (current approved). | — | approved | Ch02 §4.2 (VI-01-S) | 1.0.0 |
| P-GREEN-650 | `green-650` | Green 650 (supplied) | Semantic | #397949 | rgb(57, 121, 73) | oklch(52.1% 0.100 149.8) | 100% | Proposed success replacement. | Conflicts with Brand Book "no green" (owner decision D-05). | approved | Fresh Coral palette, selected by Tina 2026-12-14; Approved by Tina 2026-12-14 ("ok now approved", after reviewing the registry and labelled screens) | 1.0.0 |
| P-AMBER-600 | `amber-600` | Amber 600 | Semantic | #A66A16 | rgb(166, 106, 22) | oklch(57.6% 0.119 68.5) | 100% | Warning icons and large text (4.47:1). | Body-size warning text. | approved | Ch02 §4.2; contrast flagged U-C4 | 1.0.0 |
| P-AMBER-650 | `amber-650` | Amber 650 (adjusted) | Semantic | #946414 | rgb(148, 100, 20) | oklch(54.1% 0.108 73.8) | 100% | Warning icon and text (5.13:1). | — | approved | Registry correction 2026-12-14; Approved by Tina 2026-12-14 ("ok now approved", after reviewing the registry and labelled screens) | 1.0.0 |
| P-AMBER-500-SUPPLIED | `amber-500-supplied` | Amber (supplied) | Semantic | #C28E24 | rgb(194, 142, 36) | oklch(68.0% 0.130 80.0) | 100% | Not used: 2.92:1 fails text and non-text. | All uses. | deprecated | Fresh Coral palette, selected by Tina 2026-12-14 | 1.0.0 |
| P-RED-600 | `red-600` | Red 600 | Semantic | #C53B3B | rgb(197, 59, 59) | oklch(55.6% 0.175 24.9) | 100% | Error icon, text, border; destructive fill with white text. | Brand or promotional use. | approved | Ch02 §4.2 | 1.0.0 |
| P-RED-700-SUPPLIED | `red-700-supplied` | Red (supplied) | Semantic | #A23B2F | rgb(162, 59, 47) | oklch(49.5% 0.139 29.5) | 100% | Not used: 10° from coral hue, too close to brand. | All uses. | deprecated | Fresh Coral palette, selected by Tina 2026-12-14 | 1.0.0 |
| P-BRAND-TEXT-SUPPLIED | `brand-text-supplied` | Brand text (supplied) | Semantic | #B03E3B | rgb(176, 62, 59) | oklch(52.4% 0.149 25.2) | 100% | Replaced by coral-700: hue 25° sits on the error red. | All uses. | deprecated | Fresh Coral palette, selected by Tina 2026-12-14 | 1.0.0 |
| P-BANNER-ORANGE | `banner-orange` | Banner orange (sampled) | Reference · Marketing | #DB8C65 | rgb(219, 140, 101) | oklch(71.3% 0.110 46.7) | 100% | Marketing gradient on banner, cover and app icon only. Exact values to be confirmed from the brand files. | App screens (Ch10 AI-01); text with white (≈2.6:1). | pending | Salona company-page banner (sampled from screenshot 2026-12-14; exact source values not received) | 1.0.0 |
| P-BANNER-PINK | `banner-pink` | Banner pink (sampled) | Reference · Marketing | #D88E9A | rgb(216, 142, 154) | oklch(72.5% 0.091 9.0) | 100% | Marketing gradient on banner, cover and app icon only. Exact values to be confirmed from the brand files. | App screens (Ch10 AI-01); text with white (≈2.6:1). | pending | Salona company-page banner (sampled from screenshot 2026-12-14; exact source values not received) | 1.0.0 |
| P-BANNER-CORAL | `banner-coral` | Banner midpoint (sampled) | Reference · Marketing | #D98D86 | rgb(217, 141, 134) | oklch(71.9% 0.094 25.4) | 100% | Marketing gradient on banner, cover and app icon only. Exact values to be confirmed from the brand files. | App screens (Ch10 AI-01); text with white (≈2.6:1). | pending | Salona company-page banner (sampled from screenshot 2026-12-14; exact source values not received) | 1.0.0 |
| P-SALMON-500 | `salmon-500` | Salmon 500 | Experimental | #F8786F | rgb(248, 120, 111) | oklch(72.0% 0.159 25.9) | 100% | Not selected. Kept for the record. | All uses. | experimental (unused) | Salmon alternative (not selected, 2026-12-14) | 1.0.0 |
| P-SCRIM-40 | `scrim-40` | Scrim 40% | Neutral | rgba(0, 0, 0, 0.40) | rgba(0, 0, 0, 0.40) | — | 40% | Overlay behind sheets and dialogs. | — | approved | Ch02 §5.7; Ch05 §8.4 | 1.0.0 |

The semantic master records, including their states, background and foreground compatibility, and consumers, are in the JSON export and in the Design Center's token detail view.
