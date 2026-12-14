# SALONA Colour Accessibility Report
> Master Colour Registry v1.1.0 · 2026-12-14 · **Fresh Coral approved by Tina on 2026-12-14.** Constitution v1.0 colour values are kept for reference as superseded. Nothing here changes the customer app.

## Method
- **WCAG 2.2 AA** is the pass/fail standard. Text needs 4.5:1, and non-text boundaries and state cues need 3:1. Ratios are computed from exact sRGB relative luminance, and unrounded values decide pass or fail (Ch08 §8.4). Translucent colours are composited onto the surface first.
- **APCA (Lc)** is reported as a supplement only. It never overrides a WCAG result.
- **Colour-vision simulation** uses Brettel/Viénot (protan, deutan, tritan) and an OKLab grayscale. It reports OKLab ΔE between pairs that must be told apart. This is supplementary review, not a pass/fail test, and it is **not verified on real users or devices**.
- Measured from token values only. Rendered screens on devices have not been measured.

## Results summary
226 pairs measured. 175 pass. 14 fail as defects that need a decision or a rule. 20 fail as prohibited pairings, which the usage rules already forbid. 17 are informational or exempt.

## Defects and proposed fixes (no colour has been changed)

| Token / pair | Set | Foreground | Background | Ratio | Needs | Proposed fix |
|---|---|---|---|---|---|---|
| `color.brand.strong` | fresh-coral | #E07048 | functional (cream-100) #FFF6EF | 2.99:1 | 3.0:1 | D-12: focus ring coral-700 #BB4E24 (4.65:1 on cream-100). |
| `color.text.muted` | approved | #737373 | functional #F5F5F5 | 4.35:1 | 4.5:1 | Use text.secondary on functional surfaces (existing Ch08 §8.5 rule). |
| `color.border.selected` | fresh-coral | #E07048 | functional (cream-100) #FFF6EF | 2.99:1 | 3.0:1 | D-12 / D-13. |
| `color.border.focus` | fresh-coral | #E07048 | functional (cream-100) #FFF6EF | 2.99:1 | 3.0:1 | D-12: coral-700 #BB4E24. |
| `color.selection.border` | fresh-coral | #E07048 | functional (cream-100) #FFF6EF | 2.99:1 | 3.0:1 | D-12 / D-13. |
| `color.feedback.success` | approved | #21835A | functional #F5F5F5 | 4.32:1 | 4.5:1 | Success text on canvas only; on functional surfaces use text.status with the success icon. |
| `color.feedback.warning` | approved | #A66A16 | canvas #FFFFFF | 4.47:1 | 4.5:1 | D-04: adopt #946414 (5.13:1), or keep #A66A16 for icons and large text only. |
| `color.feedback.warning` | approved | #A66A16 | subtle #FAFAFA | 4.29:1 | 4.5:1 | D-04: adopt #946414 (5.13:1), or keep #A66A16 for icons and large text only. |
| `color.feedback.warning` | approved | #A66A16 | functional #F5F5F5 | 4.1:1 | 4.5:1 | D-04: adopt #946414 (5.13:1), or keep #A66A16 for icons and large text only. |
| `color.feedback.info` | approved | #737373 | functional #F5F5F5 | 4.35:1 | 4.5:1 | Same rule as muted. |
| `color.feedback.pending` | approved | #737373 | functional #F5F5F5 | 4.35:1 | 4.5:1 | Same rule as muted. |
| `approved warning #A66A16` | approved | #A66A16 | canvas #FFFFFF | 4.47:1 | 4.5:1 | D-04. |
| `selected fill vs canvas (state boundary)` | fresh-coral | #F5835B | canvas #FFFFFF | 2.54:1 | 3.0:1 | D-13: add a check icon or weight change; the label alone does not change. |
| `selected fill vs functional (state boundary)` | fresh-coral | #F5835B | functional (cream-100) #FFF6EF | 2.38:1 | 3.0:1 | D-13. |

## Prohibited pairings (fail, already forbidden by the usage rules)

| Token / pair | Foreground | Background | Ratio |
|---|---|---|---|
| `color.brand.strong` | #E07048 | brand panel (peach-200) #F8D9C4 | 2.39:1 |
| `color.brand.text` | #BB4E24 | brand panel (peach-200) #F8D9C4 | 3.72:1 |
| `color.text.muted` | #86685D | brand panel (peach-200) #F8D9C4 | 3.78:1 |
| `color.text.link` | #BB4E24 | brand panel (peach-200) #F8D9C4 | 3.72:1 |
| `color.border.interactive` | #9C7F72 | brand panel (peach-200) #F8D9C4 | 2.76:1 |
| `color.border.selected` | #E07048 | brand panel (peach-200) #F8D9C4 | 2.39:1 |
| `color.border.focus` | #E07048 | brand panel (peach-200) #F8D9C4 | 2.39:1 |
| `color.action.text.fg` | #BB4E24 | brand panel (peach-200) #F8D9C4 | 3.72:1 |
| `color.selection.border` | #E07048 | brand panel (peach-200) #F8D9C4 | 2.39:1 |
| `color.nav.active` | #BB4E24 | brand panel (peach-200) #F8D9C4 | 3.72:1 |
| `color.feedback.success` | #397949 | brand panel (peach-200) #F8D9C4 | 3.92:1 |
| `color.feedback.warning` | #946414 | brand panel (peach-200) #F8D9C4 | 3.84:1 |
| `color.feedback.error` | #C53B3B | brand panel (peach-200) #F8D9C4 | 3.87:1 |
| `color.feedback.info` | #86685D | brand panel (peach-200) #F8D9C4 | 3.78:1 |
| `color.feedback.pending` | #86685D | brand panel (peach-200) #F8D9C4 | 3.78:1 |
| `color.text.inverse (white on coral)` | #FFFFFF | color.brand.primary #F5835B | 2.54:1 |
| `supplied muted #8B7A72` | #8B7A72 | canvas #FFFFFF | 4.1:1 |
| `supplied warning #C28E24` | #C28E24 | canvas #FFFFFF | 2.92:1 |
| `supplied brand text #B03E3B` | #B03E3B | brand panel (peach-200) #F8D9C4 | 4.37:1 |
| `banner orange + white text` | #FFFFFF | banner-orange #DB8C65 | 2.64:1 |

## Colour-vision and grayscale separation (OKLab ΔE, supplementary)

A ΔE below about 0.05 means the pair is hard to tell apart, so the pair must also differ by icon, label or weight.

| Pair | A | B | Normal | Protan | Deutan | Tritan | Grayscale |
|---|---|---|---|---|---|---|---|
| Brand vs error | #F5835B | #C53B3B | 0.180 | 0.203 | 0.172 | 0.178 | 0.173 |
| Brand text vs error text | #BB4E24 | #C53B3B | **0.049** | **0.046** | **0.021** | **0.029** | **0.003** |
| Supplied brand text vs error | #B03E3B | #C53B3B | **0.041** | **0.018** | **0.035** | **0.041** | **0.031** |
| Success vs error (approved) | #21835A | #C53B3B | 0.265 | 0.118 | 0.067 | 0.247 | **0.010** |
| Success vs error (proposed) | #397949 | #C53B3B | 0.249 | 0.090 | 0.065 | 0.228 | **0.035** |
| Brand vs warning (proposed) | #F5835B | #946414 | 0.206 | 0.149 | 0.190 | 0.202 | 0.187 |
| Warning vs error (approved) | #A66A16 | #C53B3B | 0.123 | 0.101 | **0.032** | 0.089 | **0.021** |
| Selected vs unselected fill | #F5835B | #FFFFFF | 0.310 | 0.350 | 0.289 | 0.308 | 0.272 |
| Selected fill vs functional surface | #F5835B | #FFF6EF | 0.284 | 0.322 | 0.265 | 0.284 | 0.251 |
| Selected fill vs selected border | #F5835B | #E07048 | 0.060 | 0.063 | 0.061 | 0.060 | 0.059 |
| Approved selected vs unselected | #171717 | #FFFFFF | 0.795 | 0.795 | 0.795 | 0.795 | 0.795 |

Findings:
- Coral-700 brand text and error red are close in every view (ΔE 0.003 to 0.049). Links and error messages must stay distinct by underline and icon (D-06, D-07).
- Success and error separate under normal vision but nearly merge in grayscale (0.010 approved, 0.035 proposed) and drop for deutan (0.067). Every status keeps its icon and label.
- Warning and error nearly merge for deutan and in grayscale.
- The selected fill and the selected border are one colour family (ΔE 0.06). The border adds definition, not a separate cue.

## Full contrast table

| Token | Set | Foreground | Background | WCAG | Needs | Result | APCA Lc |
|---|---|---|---|---|---|---|---|
| `color.brand.on-primary` | fresh-coral | #3A1A10 | color.brand.primary #F5835B | 6.2:1 | 4.5:1 | pass | 51.2 |
| `color.brand.strong` | fresh-coral | #E07048 | canvas #FFFFFF | 3.19:1 | 3.0:1 | pass | 58.6 |
| `color.brand.strong` | fresh-coral | #E07048 | subtle (cream-50) #FFF9F4 | 3.06:1 | 3.0:1 | pass | 55.5 |
| `color.brand.strong` | fresh-coral | #E07048 | functional (cream-100) #FFF6EF | 2.99:1 | 3.0:1 | fail | 54.1 |
| `color.brand.strong` | fresh-coral | #E07048 | brand panel (peach-200) #F8D9C4 | 2.39:1 | 3.0:1 | fail | 39.6 |
| `color.brand.text` | fresh-coral | #BB4E24 | canvas #FFFFFF | 4.97:1 | 4.5:1 | pass | 73.6 |
| `color.brand.text` | fresh-coral | #BB4E24 | subtle (cream-50) #FFF9F4 | 4.76:1 | 4.5:1 | pass | 70.6 |
| `color.brand.text` | fresh-coral | #BB4E24 | functional (cream-100) #FFF6EF | 4.65:1 | 4.5:1 | pass | 69.1 |
| `color.brand.text` | fresh-coral | #BB4E24 | brand panel (peach-200) #F8D9C4 | 3.72:1 | 4.5:1 | fail | 54.7 |
| `color.text.primary` | fresh-coral | #3A1A10 | color.brand.soft #F8D9C4 | 11.77:1 | 4.5:1 | pass | 83.5 |
| `color.text.secondary` | fresh-coral | #7A5A4E | color.brand.soft #F8D9C4 | 4.62:1 | 4.5:1 | pass | 61.8 |
| `color.text.primary` | fresh-coral | #3A1A10 | color.brand.subtle #FFF6EF | 14.74:1 | 4.5:1 | pass | 97.9 |
| `color.text.secondary` | fresh-coral | #7A5A4E | color.brand.subtle #FFF6EF | 5.79:1 | 4.5:1 | pass | 76.3 |
| `color.brand.on-primary` | fresh-coral | #3A1A10 | canvas #FFFFFF | 15.73:1 | 4.5:1 | pass | 102.5 |
| `color.brand.on-primary` | fresh-coral | #3A1A10 | subtle (cream-50) #FFF9F4 | 15.06:1 | 4.5:1 | pass | 99.4 |
| `color.brand.on-primary` | fresh-coral | #3A1A10 | functional (cream-100) #FFF6EF | 14.74:1 | 4.5:1 | pass | 97.9 |
| `color.brand.on-primary` | fresh-coral | #3A1A10 | brand panel (peach-200) #F8D9C4 | 11.77:1 | 4.5:1 | pass | 83.5 |
| `color.brand.accent` | fresh-coral | #F289A3 | canvas #FFFFFF | 2.36:1 | — | — | 46.3 |
| `color.brand.border` | fresh-coral | #EEBDB8 | canvas #FFFFFF | 1.67:1 | — | — | 29.2 |
| `color.logo.mono-dark` | approved | #171717 | canvas #FFFFFF | 17.93:1 | — | — | 104.7 |
| `color.logo.mono-dark` | fresh-coral | #3A1A10 | canvas #FFFFFF | 15.73:1 | — | — | 102.5 |
| `color.logo.mono-light` | approved | #FFFFFF | canvas #FFFFFF | 1.0:1 | — | — | 0 |
| `color.logo.mono-light` | fresh-coral | #FFFFFF | canvas #FFFFFF | 1.0:1 | — | — | 0 |
| `color.text.primary` | approved | #171717 | color.surface.canvas #FFFFFF | 17.93:1 | 4.5:1 | pass | 104.7 |
| `color.text.secondary` | approved | #525252 | color.surface.canvas #FFFFFF | 7.81:1 | 4.5:1 | pass | 87.2 |
| `color.text.primary` | fresh-coral | #3A1A10 | color.surface.canvas #FFFFFF | 15.73:1 | 4.5:1 | pass | 102.5 |
| `color.text.secondary` | fresh-coral | #7A5A4E | color.surface.canvas #FFFFFF | 6.18:1 | 4.5:1 | pass | 80.8 |
| `color.text.primary` | approved | #171717 | color.surface.subtle #FAFAFA | 17.18:1 | 4.5:1 | pass | 101.7 |
| `color.text.secondary` | approved | #525252 | color.surface.subtle #FAFAFA | 7.49:1 | 4.5:1 | pass | 84.2 |
| `color.text.primary` | fresh-coral | #3A1A10 | color.surface.subtle #FFF9F4 | 15.06:1 | 4.5:1 | pass | 99.4 |
| `color.text.secondary` | fresh-coral | #7A5A4E | color.surface.subtle #FFF9F4 | 5.91:1 | 4.5:1 | pass | 77.7 |
| `color.text.primary` | approved | #171717 | color.surface.functional #F5F5F5 | 16.44:1 | 4.5:1 | pass | 98.7 |
| `color.text.secondary` | approved | #525252 | color.surface.functional #F5F5F5 | 7.17:1 | 4.5:1 | pass | 81.2 |
| `color.text.primary` | approved | #171717 | color.surface.inactive #EEEEEE | 15.45:1 | 4.5:1 | pass | 94.6 |
| `color.text.secondary` | approved | #525252 | color.surface.inactive #EEEEEE | 6.73:1 | 4.5:1 | pass | 77.1 |
| `color.text.primary` | fresh-coral | #3A1A10 | color.surface.inactive #EDE8E5 | 12.94:1 | 4.5:1 | pass | 89.4 |
| `color.text.secondary` | fresh-coral | #7A5A4E | color.surface.inactive #EDE8E5 | 5.08:1 | 4.5:1 | pass | 67.7 |
| `color.text.body` | approved | #404040 | canvas #FFFFFF | 10.37:1 | 4.5:1 | pass | 94.1 |
| `color.text.body` | approved | #404040 | subtle #FAFAFA | 9.93:1 | 4.5:1 | pass | 91.1 |
| `color.text.body` | approved | #404040 | functional #F5F5F5 | 9.51:1 | 4.5:1 | pass | 88.1 |
| `color.text.body` | fresh-coral | #3A1A10 | canvas #FFFFFF | 15.73:1 | 4.5:1 | pass | 102.5 |
| `color.text.body` | fresh-coral | #3A1A10 | subtle (cream-50) #FFF9F4 | 15.06:1 | 4.5:1 | pass | 99.4 |
| `color.text.body` | fresh-coral | #3A1A10 | functional (cream-100) #FFF6EF | 14.74:1 | 4.5:1 | pass | 97.9 |
| `color.text.body` | fresh-coral | #3A1A10 | brand panel (peach-200) #F8D9C4 | 11.77:1 | 4.5:1 | pass | 83.5 |
| `color.text.muted` | approved | #737373 | canvas #FFFFFF | 4.74:1 | 4.5:1 | pass | 72.9 |
| `color.text.muted` | approved | #737373 | subtle #FAFAFA | 4.54:1 | 4.5:1 | pass | 70.0 |
| `color.text.muted` | approved | #737373 | functional #F5F5F5 | 4.35:1 | 4.5:1 | fail | 67.0 |
| `color.text.muted` | fresh-coral | #86685D | canvas #FFFFFF | 5.06:1 | 4.5:1 | pass | 74.9 |
| `color.text.muted` | fresh-coral | #86685D | subtle (cream-50) #FFF9F4 | 4.84:1 | 4.5:1 | pass | 71.9 |
| `color.text.muted` | fresh-coral | #86685D | functional (cream-100) #FFF6EF | 4.74:1 | 4.5:1 | pass | 70.4 |
| `color.text.muted` | fresh-coral | #86685D | brand panel (peach-200) #F8D9C4 | 3.78:1 | 4.5:1 | fail | 56.0 |
| `color.text.disabled` | approved | #A3A3A3 | canvas #FFFFFF | 2.52:1 | — | — | 49.5 |
| `color.text.disabled` | fresh-coral | #8B7A72 | canvas #FFFFFF | 4.1:1 | — | — | 68.1 |
| `color.text.inverse` | approved | #FFFFFF | inverse #171717 | 17.93:1 | 4.5:1 | pass | -106.9 |
| `color.text.inverse` | approved | #FFFFFF | toast #262626 | 15.13:1 | 4.5:1 | pass | -104.8 |
| `color.text.inverse` | approved | #FFFFFF | destructive #C53B3B | 5.17:1 | 4.5:1 | pass | -79.8 |
| `color.text.inverse` | fresh-coral | #FFFFFF | inverse #171717 | 17.93:1 | 4.5:1 | pass | -106.9 |
| `color.text.inverse` | fresh-coral | #FFFFFF | toast #262626 | 15.13:1 | 4.5:1 | pass | -104.8 |
| `color.text.inverse` | fresh-coral | #FFFFFF | destructive #C53B3B | 5.17:1 | 4.5:1 | pass | -79.8 |
| `color.text.on-action` | approved | #FFFFFF | primary #171717 | 17.93:1 | 4.5:1 | pass | -106.9 |
| `color.text.on-action` | approved | #FFFFFF | pressed #404040 | 10.37:1 | 4.5:1 | pass | -98.1 |
| `color.text.on-action` | fresh-coral | #3A1A10 | primary #F5835B | 6.2:1 | 4.5:1 | pass | 51.2 |
| `color.text.on-action` | fresh-coral | #3A1A10 | hover #EA7A52 | 5.55:1 | 4.5:1 | pass | 46.5 |
| `color.text.on-action` | fresh-coral | #3A1A10 | pressed #E07048 | 4.93:1 | 4.5:1 | pass | 41.9 |
| `color.text.link` | approved | #171717 | canvas #FFFFFF | 17.93:1 | 4.5:1 | pass | 104.7 |
| `color.text.link` | approved | #171717 | subtle #FAFAFA | 17.18:1 | 4.5:1 | pass | 101.7 |
| `color.text.link` | approved | #171717 | functional #F5F5F5 | 16.44:1 | 4.5:1 | pass | 98.7 |
| `color.text.link` | fresh-coral | #BB4E24 | canvas #FFFFFF | 4.97:1 | 4.5:1 | pass | 73.6 |
| `color.text.link` | fresh-coral | #BB4E24 | subtle (cream-50) #FFF9F4 | 4.76:1 | 4.5:1 | pass | 70.6 |
| `color.text.link` | fresh-coral | #BB4E24 | functional (cream-100) #FFF6EF | 4.65:1 | 4.5:1 | pass | 69.1 |
| `color.text.link` | fresh-coral | #BB4E24 | brand panel (peach-200) #F8D9C4 | 3.72:1 | 4.5:1 | fail | 54.7 |
| `color.text.status` | approved | #262626 | canvas #FFFFFF | 15.13:1 | 4.5:1 | pass | 102.0 |
| `color.text.status` | approved | #262626 | subtle #FAFAFA | 14.5:1 | 4.5:1 | pass | 99.1 |
| `color.text.status` | approved | #262626 | functional #F5F5F5 | 13.88:1 | 4.5:1 | pass | 96.1 |
| `color.text.status` | fresh-coral | #3A1A10 | canvas #FFFFFF | 15.73:1 | 4.5:1 | pass | 102.5 |
| `color.text.status` | fresh-coral | #3A1A10 | subtle (cream-50) #FFF9F4 | 15.06:1 | 4.5:1 | pass | 99.4 |
| `color.text.status` | fresh-coral | #3A1A10 | functional (cream-100) #FFF6EF | 14.74:1 | 4.5:1 | pass | 97.9 |
| `color.text.status` | fresh-coral | #3A1A10 | brand panel (peach-200) #F8D9C4 | 11.77:1 | 4.5:1 | pass | 83.5 |
| `color.icon.primary` | approved | #171717 | canvas #FFFFFF | 17.93:1 | 3.0:1 | pass | 104.7 |
| `color.icon.primary` | approved | #171717 | subtle #FAFAFA | 17.18:1 | 3.0:1 | pass | 101.7 |
| `color.icon.primary` | approved | #171717 | functional #F5F5F5 | 16.44:1 | 3.0:1 | pass | 98.7 |
| `color.icon.primary` | fresh-coral | #3A1A10 | canvas #FFFFFF | 15.73:1 | 3.0:1 | pass | 102.5 |
| `color.icon.primary` | fresh-coral | #3A1A10 | subtle (cream-50) #FFF9F4 | 15.06:1 | 3.0:1 | pass | 99.4 |
| `color.icon.primary` | fresh-coral | #3A1A10 | functional (cream-100) #FFF6EF | 14.74:1 | 3.0:1 | pass | 97.9 |
| `color.icon.primary` | fresh-coral | #3A1A10 | brand panel (peach-200) #F8D9C4 | 11.77:1 | 3.0:1 | pass | 83.5 |
| `color.icon.secondary` | approved | #525252 | canvas #FFFFFF | 7.81:1 | 3.0:1 | pass | 87.2 |
| `color.icon.secondary` | approved | #525252 | subtle #FAFAFA | 7.49:1 | 3.0:1 | pass | 84.2 |
| `color.icon.secondary` | approved | #525252 | functional #F5F5F5 | 7.17:1 | 3.0:1 | pass | 81.2 |
| `color.icon.secondary` | fresh-coral | #7A5A4E | canvas #FFFFFF | 6.18:1 | 3.0:1 | pass | 80.8 |
| `color.icon.secondary` | fresh-coral | #7A5A4E | subtle (cream-50) #FFF9F4 | 5.91:1 | 3.0:1 | pass | 77.7 |
| `color.icon.secondary` | fresh-coral | #7A5A4E | functional (cream-100) #FFF6EF | 5.79:1 | 3.0:1 | pass | 76.3 |
| `color.icon.secondary` | fresh-coral | #7A5A4E | brand panel (peach-200) #F8D9C4 | 4.62:1 | 3.0:1 | pass | 61.8 |
| `color.icon.muted` | approved | #737373 | canvas #FFFFFF | 4.74:1 | 3.0:1 | pass | 72.9 |
| `color.icon.muted` | approved | #737373 | subtle #FAFAFA | 4.54:1 | 3.0:1 | pass | 70.0 |
| `color.icon.muted` | approved | #737373 | functional #F5F5F5 | 4.35:1 | 3.0:1 | pass | 67.0 |
| `color.icon.muted` | fresh-coral | #86685D | canvas #FFFFFF | 5.06:1 | 3.0:1 | pass | 74.9 |
| `color.icon.muted` | fresh-coral | #86685D | subtle (cream-50) #FFF9F4 | 4.84:1 | 3.0:1 | pass | 71.9 |
| `color.icon.muted` | fresh-coral | #86685D | functional (cream-100) #FFF6EF | 4.74:1 | 3.0:1 | pass | 70.4 |
| `color.icon.muted` | fresh-coral | #86685D | brand panel (peach-200) #F8D9C4 | 3.78:1 | 3.0:1 | pass | 56.0 |
| `color.icon.disabled` | approved | #A3A3A3 | canvas #FFFFFF | 2.52:1 | — | — | 49.5 |
| `color.icon.disabled` | fresh-coral | #8B7A72 | canvas #FFFFFF | 4.1:1 | — | — | 68.1 |
| `color.icon.brand` | fresh-coral | #BB4E24 | canvas #FFFFFF | 4.97:1 | 3.0:1 | pass | 73.6 |
| `color.icon.brand` | fresh-coral | #BB4E24 | subtle (cream-50) #FFF9F4 | 4.76:1 | 3.0:1 | pass | 70.6 |
| `color.icon.brand` | fresh-coral | #BB4E24 | functional (cream-100) #FFF6EF | 4.65:1 | 3.0:1 | pass | 69.1 |
| `color.icon.brand` | fresh-coral | #BB4E24 | brand panel (peach-200) #F8D9C4 | 3.72:1 | 3.0:1 | pass | 54.7 |
| `color.icon.on-action` | approved | #FFFFFF | primary #171717 | 17.93:1 | 4.5:1 | pass | -106.9 |
| `color.icon.on-action` | approved | #FFFFFF | pressed #404040 | 10.37:1 | 4.5:1 | pass | -98.1 |
| `color.icon.on-action` | fresh-coral | #3A1A10 | primary #F5835B | 6.2:1 | 4.5:1 | pass | 51.2 |
| `color.icon.on-action` | fresh-coral | #3A1A10 | hover #EA7A52 | 5.55:1 | 4.5:1 | pass | 46.5 |
| `color.icon.on-action` | fresh-coral | #3A1A10 | pressed #E07048 | 4.93:1 | 4.5:1 | pass | 41.9 |
| `color.border.divider` | approved | #E5E5E5 | canvas #FFFFFF | 1.26:1 | — | — | 12.9 |
| `color.border.divider` | fresh-coral | #EDE8E5 | canvas #FFFFFF | 1.22:1 | — | — | 10.6 |
| `color.border.subtle` | approved | #D4D4D4 | canvas #FFFFFF | 1.48:1 | — | — | 22.8 |
| `color.border.subtle` | fresh-coral | #EDE8E5 | canvas #FFFFFF | 1.22:1 | — | — | 10.6 |
| `color.border.interactive` | approved | #737373 | canvas #FFFFFF | 4.74:1 | 3.0:1 | pass | 72.9 |
| `color.border.interactive` | approved | #737373 | subtle #FAFAFA | 4.54:1 | 3.0:1 | pass | 70.0 |
| `color.border.interactive` | approved | #737373 | functional #F5F5F5 | 4.35:1 | 3.0:1 | pass | 67.0 |
| `color.border.interactive` | fresh-coral | #9C7F72 | canvas #FFFFFF | 3.69:1 | 3.0:1 | pass | 64.5 |
| `color.border.interactive` | fresh-coral | #9C7F72 | subtle (cream-50) #FFF9F4 | 3.53:1 | 3.0:1 | pass | 61.4 |
| `color.border.interactive` | fresh-coral | #9C7F72 | functional (cream-100) #FFF6EF | 3.46:1 | 3.0:1 | pass | 60.0 |
| `color.border.interactive` | fresh-coral | #9C7F72 | brand panel (peach-200) #F8D9C4 | 2.76:1 | 3.0:1 | fail | 45.5 |
| `color.border.selected` | approved | #171717 | canvas #FFFFFF | 17.93:1 | 3.0:1 | pass | 104.7 |
| `color.border.selected` | approved | #171717 | subtle #FAFAFA | 17.18:1 | 3.0:1 | pass | 101.7 |
| `color.border.selected` | approved | #171717 | functional #F5F5F5 | 16.44:1 | 3.0:1 | pass | 98.7 |
| `color.border.selected` | fresh-coral | #E07048 | canvas #FFFFFF | 3.19:1 | 3.0:1 | pass | 58.6 |
| `color.border.selected` | fresh-coral | #E07048 | subtle (cream-50) #FFF9F4 | 3.06:1 | 3.0:1 | pass | 55.5 |
| `color.border.selected` | fresh-coral | #E07048 | functional (cream-100) #FFF6EF | 2.99:1 | 3.0:1 | fail | 54.1 |
| `color.border.selected` | fresh-coral | #E07048 | brand panel (peach-200) #F8D9C4 | 2.39:1 | 3.0:1 | fail | 39.6 |
| `color.border.focus` | approved | #171717 | canvas #FFFFFF | 17.93:1 | 3.0:1 | pass | 104.7 |
| `color.border.focus` | approved | #171717 | subtle #FAFAFA | 17.18:1 | 3.0:1 | pass | 101.7 |
| `color.border.focus` | approved | #171717 | functional #F5F5F5 | 16.44:1 | 3.0:1 | pass | 98.7 |
| `color.border.focus` | fresh-coral | #E07048 | canvas #FFFFFF | 3.19:1 | 3.0:1 | pass | 58.6 |
| `color.border.focus` | fresh-coral | #E07048 | subtle (cream-50) #FFF9F4 | 3.06:1 | 3.0:1 | pass | 55.5 |
| `color.border.focus` | fresh-coral | #E07048 | functional (cream-100) #FFF6EF | 2.99:1 | 3.0:1 | fail | 54.1 |
| `color.border.focus` | fresh-coral | #E07048 | brand panel (peach-200) #F8D9C4 | 2.39:1 | 3.0:1 | fail | 39.6 |
| `color.border.error` | approved | #C53B3B | canvas #FFFFFF | 5.17:1 | 3.0:1 | pass | 74.4 |
| `color.border.error` | approved | #C53B3B | subtle #FAFAFA | 4.95:1 | 3.0:1 | pass | 71.4 |
| `color.border.error` | approved | #C53B3B | functional #F5F5F5 | 4.74:1 | 3.0:1 | pass | 68.5 |
| `color.border.error` | fresh-coral | #C53B3B | canvas #FFFFFF | 5.17:1 | 3.0:1 | pass | 74.4 |
| `color.border.error` | fresh-coral | #C53B3B | subtle (cream-50) #FFF9F4 | 4.95:1 | 3.0:1 | pass | 71.4 |
| `color.border.error` | fresh-coral | #C53B3B | functional (cream-100) #FFF6EF | 4.84:1 | 3.0:1 | pass | 69.9 |
| `color.border.error` | fresh-coral | #C53B3B | brand panel (peach-200) #F8D9C4 | 3.87:1 | 3.0:1 | pass | 55.5 |
| `color.action.text.fg` | approved | #171717 | canvas #FFFFFF | 17.93:1 | 4.5:1 | pass | 104.7 |
| `color.action.text.fg` | approved | #171717 | subtle #FAFAFA | 17.18:1 | 4.5:1 | pass | 101.7 |
| `color.action.text.fg` | approved | #171717 | functional #F5F5F5 | 16.44:1 | 4.5:1 | pass | 98.7 |
| `color.action.text.fg` | fresh-coral | #BB4E24 | canvas #FFFFFF | 4.97:1 | 4.5:1 | pass | 73.6 |
| `color.action.text.fg` | fresh-coral | #BB4E24 | subtle (cream-50) #FFF9F4 | 4.76:1 | 4.5:1 | pass | 70.6 |
| `color.action.text.fg` | fresh-coral | #BB4E24 | functional (cream-100) #FFF6EF | 4.65:1 | 4.5:1 | pass | 69.1 |
| `color.action.text.fg` | fresh-coral | #BB4E24 | brand panel (peach-200) #F8D9C4 | 3.72:1 | 4.5:1 | fail | 54.7 |
| `color.action.disabled.fg` | approved | #A3A3A3 | canvas #FFFFFF | 2.52:1 | — | — | 49.5 |
| `color.action.disabled.fg` | fresh-coral | #8B7A72 | canvas #FFFFFF | 4.1:1 | — | — | 68.1 |
| `color.selection.fg` | approved | #FFFFFF | color.selection.bg #171717 | 17.93:1 | 4.5:1 | pass | -106.9 |
| `color.selection.fg` | fresh-coral | #3A1A10 | color.selection.bg #F5835B | 6.2:1 | 4.5:1 | pass | 51.2 |
| `color.selection.fg` | approved | #FFFFFF | pressed #404040 | 10.37:1 | 4.5:1 | pass | -98.1 |
| `color.selection.fg` | fresh-coral | #3A1A10 | hover #EA7A52 | 5.55:1 | 4.5:1 | pass | 46.5 |
| `color.selection.fg` | fresh-coral | #3A1A10 | pressed #E07048 | 4.93:1 | 4.5:1 | pass | 41.9 |
| `color.selection.border` | approved | #171717 | canvas #FFFFFF | 17.93:1 | 3.0:1 | pass | 104.7 |
| `color.selection.border` | approved | #171717 | subtle #FAFAFA | 17.18:1 | 3.0:1 | pass | 101.7 |
| `color.selection.border` | approved | #171717 | functional #F5F5F5 | 16.44:1 | 3.0:1 | pass | 98.7 |
| `color.selection.border` | fresh-coral | #E07048 | canvas #FFFFFF | 3.19:1 | 3.0:1 | pass | 58.6 |
| `color.selection.border` | fresh-coral | #E07048 | subtle (cream-50) #FFF9F4 | 3.06:1 | 3.0:1 | pass | 55.5 |
| `color.selection.border` | fresh-coral | #E07048 | functional (cream-100) #FFF6EF | 2.99:1 | 3.0:1 | fail | 54.1 |
| `color.selection.border` | fresh-coral | #E07048 | brand panel (peach-200) #F8D9C4 | 2.39:1 | 3.0:1 | fail | 39.6 |
| `color.nav.active` | approved | #171717 | canvas #FFFFFF | 17.93:1 | 4.5:1 | pass | 104.7 |
| `color.nav.active` | approved | #171717 | subtle #FAFAFA | 17.18:1 | 4.5:1 | pass | 101.7 |
| `color.nav.active` | approved | #171717 | functional #F5F5F5 | 16.44:1 | 4.5:1 | pass | 98.7 |
| `color.nav.active` | fresh-coral | #BB4E24 | canvas #FFFFFF | 4.97:1 | 4.5:1 | pass | 73.6 |
| `color.nav.active` | fresh-coral | #BB4E24 | subtle (cream-50) #FFF9F4 | 4.76:1 | 4.5:1 | pass | 70.6 |
| `color.nav.active` | fresh-coral | #BB4E24 | functional (cream-100) #FFF6EF | 4.65:1 | 4.5:1 | pass | 69.1 |
| `color.nav.active` | fresh-coral | #BB4E24 | brand panel (peach-200) #F8D9C4 | 3.72:1 | 4.5:1 | fail | 54.7 |
| `color.nav.inactive` | approved | #525252 | canvas #FFFFFF | 7.81:1 | 4.5:1 | pass | 87.2 |
| `color.nav.inactive` | approved | #525252 | subtle #FAFAFA | 7.49:1 | 4.5:1 | pass | 84.2 |
| `color.nav.inactive` | approved | #525252 | functional #F5F5F5 | 7.17:1 | 4.5:1 | pass | 81.2 |
| `color.nav.inactive` | fresh-coral | #7A5A4E | canvas #FFFFFF | 6.18:1 | 4.5:1 | pass | 80.8 |
| `color.nav.inactive` | fresh-coral | #7A5A4E | subtle (cream-50) #FFF9F4 | 5.91:1 | 4.5:1 | pass | 77.7 |
| `color.nav.inactive` | fresh-coral | #7A5A4E | functional (cream-100) #FFF6EF | 5.79:1 | 4.5:1 | pass | 76.3 |
| `color.nav.inactive` | fresh-coral | #7A5A4E | brand panel (peach-200) #F8D9C4 | 4.62:1 | 4.5:1 | pass | 61.8 |
| `color.feedback.success` | approved | #21835A | canvas #FFFFFF | 4.71:1 | 4.5:1 | pass | 72.3 |
| `color.feedback.success` | approved | #21835A | subtle #FAFAFA | 4.51:1 | 4.5:1 | pass | 69.3 |
| `color.feedback.success` | approved | #21835A | functional #F5F5F5 | 4.32:1 | 4.5:1 | fail | 66.4 |
| `color.feedback.success` | fresh-coral | #397949 | canvas #FFFFFF | 5.24:1 | 4.5:1 | pass | 75.8 |
| `color.feedback.success` | fresh-coral | #397949 | subtle (cream-50) #FFF9F4 | 5.02:1 | 4.5:1 | pass | 72.8 |
| `color.feedback.success` | fresh-coral | #397949 | functional (cream-100) #FFF6EF | 4.91:1 | 4.5:1 | pass | 71.3 |
| `color.feedback.success` | fresh-coral | #397949 | brand panel (peach-200) #F8D9C4 | 3.92:1 | 4.5:1 | fail | 56.9 |
| `color.feedback.warning` | approved | #A66A16 | canvas #FFFFFF | 4.47:1 | 4.5:1 | fail | 70.8 |
| `color.feedback.warning` | approved | #A66A16 | subtle #FAFAFA | 4.29:1 | 4.5:1 | fail | 67.8 |
| `color.feedback.warning` | approved | #A66A16 | functional #F5F5F5 | 4.1:1 | 4.5:1 | fail | 64.8 |
| `color.feedback.warning` | fresh-coral | #946414 | canvas #FFFFFF | 5.13:1 | 4.5:1 | pass | 75.1 |
| `color.feedback.warning` | fresh-coral | #946414 | subtle (cream-50) #FFF9F4 | 4.91:1 | 4.5:1 | pass | 72.1 |
| `color.feedback.warning` | fresh-coral | #946414 | functional (cream-100) #FFF6EF | 4.81:1 | 4.5:1 | pass | 70.6 |
| `color.feedback.warning` | fresh-coral | #946414 | brand panel (peach-200) #F8D9C4 | 3.84:1 | 4.5:1 | fail | 56.2 |
| `color.feedback.error` | approved | #C53B3B | canvas #FFFFFF | 5.17:1 | 4.5:1 | pass | 74.4 |
| `color.feedback.error` | approved | #C53B3B | subtle #FAFAFA | 4.95:1 | 4.5:1 | pass | 71.4 |
| `color.feedback.error` | approved | #C53B3B | functional #F5F5F5 | 4.74:1 | 4.5:1 | pass | 68.5 |
| `color.feedback.error` | fresh-coral | #C53B3B | canvas #FFFFFF | 5.17:1 | 4.5:1 | pass | 74.4 |
| `color.feedback.error` | fresh-coral | #C53B3B | subtle (cream-50) #FFF9F4 | 4.95:1 | 4.5:1 | pass | 71.4 |
| `color.feedback.error` | fresh-coral | #C53B3B | functional (cream-100) #FFF6EF | 4.84:1 | 4.5:1 | pass | 69.9 |
| `color.feedback.error` | fresh-coral | #C53B3B | brand panel (peach-200) #F8D9C4 | 3.87:1 | 4.5:1 | fail | 55.5 |
| `color.feedback.info` | approved | #737373 | canvas #FFFFFF | 4.74:1 | 4.5:1 | pass | 72.9 |
| `color.feedback.info` | approved | #737373 | subtle #FAFAFA | 4.54:1 | 4.5:1 | pass | 70.0 |
| `color.feedback.info` | approved | #737373 | functional #F5F5F5 | 4.35:1 | 4.5:1 | fail | 67.0 |
| `color.feedback.info` | fresh-coral | #86685D | canvas #FFFFFF | 5.06:1 | 4.5:1 | pass | 74.9 |
| `color.feedback.info` | fresh-coral | #86685D | subtle (cream-50) #FFF9F4 | 4.84:1 | 4.5:1 | pass | 71.9 |
| `color.feedback.info` | fresh-coral | #86685D | functional (cream-100) #FFF6EF | 4.74:1 | 4.5:1 | pass | 70.4 |
| `color.feedback.info` | fresh-coral | #86685D | brand panel (peach-200) #F8D9C4 | 3.78:1 | 4.5:1 | fail | 56.0 |
| `color.feedback.pending` | approved | #737373 | canvas #FFFFFF | 4.74:1 | 4.5:1 | pass | 72.9 |
| `color.feedback.pending` | approved | #737373 | subtle #FAFAFA | 4.54:1 | 4.5:1 | pass | 70.0 |
| `color.feedback.pending` | approved | #737373 | functional #F5F5F5 | 4.35:1 | 4.5:1 | fail | 67.0 |
| `color.feedback.pending` | fresh-coral | #86685D | canvas #FFFFFF | 5.06:1 | 4.5:1 | pass | 74.9 |
| `color.feedback.pending` | fresh-coral | #86685D | subtle (cream-50) #FFF9F4 | 4.84:1 | 4.5:1 | pass | 71.9 |
| `color.feedback.pending` | fresh-coral | #86685D | functional (cream-100) #FFF6EF | 4.74:1 | 4.5:1 | pass | 70.4 |
| `color.feedback.pending` | fresh-coral | #86685D | brand panel (peach-200) #F8D9C4 | 3.78:1 | 4.5:1 | fail | 56.0 |
| `color.text.inverse (white on coral)` | fresh-coral | #FFFFFF | color.brand.primary #F5835B | 2.54:1 | 4.5:1 | fail | -54.3 |
| `supplied outline #E2724A` | fresh-coral | #E2724A | canvas #FFFFFF | 3.12:1 | 3.0:1 | pass | 57.7 |
| `supplied muted #8B7A72` | fresh-coral | #8B7A72 | canvas #FFFFFF | 4.1:1 | 4.5:1 | fail | 68.1 |
| `supplied warning #C28E24` | fresh-coral | #C28E24 | canvas #FFFFFF | 2.92:1 | 3.0:1 | fail | 55.4 |
| `supplied brand text #B03E3B` | fresh-coral | #B03E3B | brand panel (peach-200) #F8D9C4 | 4.37:1 | 4.5:1 | fail | 59.4 |
| `approved warning #A66A16` | approved | #A66A16 | canvas #FFFFFF | 4.47:1 | 4.5:1 | fail | 70.8 |
| `scrim composited on canvas vs sheet` | approved | #FFFFFF | scrim over white = #999999 #999999 | 2.85:1 | — | — | -59.9 |
| `selected fill vs canvas (state boundary)` | fresh-coral | #F5835B | canvas #FFFFFF | 2.54:1 | 3.0:1 | fail | 49.3 |
| `selected fill vs functional (state boundary)` | fresh-coral | #F5835B | functional (cream-100) #FFF6EF | 2.38:1 | 3.0:1 | fail | 44.8 |
| `approved selected fill vs canvas` | approved | #171717 | canvas #FFFFFF | 17.93:1 | 3.0:1 | pass | 104.7 |
| `proposed focus ring coral-700` | fresh-coral | #BB4E24 | functional (cream-100) #FFF6EF | 4.65:1 | 3.0:1 | pass | 69.1 |
| `proposed focus ring coral-700` | fresh-coral | #BB4E24 | subtle (cream-50) #FFF9F4 | 4.76:1 | 3.0:1 | pass | 70.6 |
| `proposed focus ring coral-700` | fresh-coral | #BB4E24 | brand panel (peach-200) #F8D9C4 | 3.72:1 | 3.0:1 | pass | 54.7 |
| `banner orange + white text` | fresh-coral | #FFFFFF | banner-orange #DB8C65 | 2.64:1 | 4.5:1 | fail | -56.4 |

## Not verified
- Rendered contrast on devices, including photo backgrounds behind text.
- Real-user colour-vision testing.
- Dark mode, which does not exist.
