# SALONA Colour Usage Matrix
> Master Colour Registry v1.1.0 · 2026-12-14 · **Fresh Coral approved by Tina on 2026-12-14.** Constitution v1.0 colour values are kept for reference as superseded. Nothing here changes the customer app.

**Required** means the element must use this family. **Permitted** means it may. **Restricted** means it may, but only under the stated condition. **Prohibited** means it must not.

| Element | Brand colours | Neutrals | Semantic feedback |
|---|---|---|---|
| Logo | Required (logo.primary, or mono variants) | Permitted (mono-dark / mono-light) | Prohibited |
| Primary button | Required (brand.primary, proposed) · approved set: neutral-900 | Permitted (approved set) | Prohibited except destructive |
| Secondary / tertiary buttons | Prohibited as fill | Required | Prohibited |
| Selected states | Required (selection.bg) | Permitted (approved set) | Prohibited |
| Navigation active item | Permitted (brand.text + weight) | Permitted | Prohibited |
| Links | Permitted (brand.text, underlined) | Permitted | Prohibited |
| Prices | Prohibited | Required (text.primary) | Prohibited (no green discounts) |
| Headings | Prohibited | Required | Prohibited |
| Body text | Prohibited | Required | Restricted (error messages only) |
| Page backgrounds | Restricted (brand-panel on Home and Confirmation only) | Required (canvas) | Prohibited |
| Cards | Prohibited (no coloured cards) | Required | Prohibited |
| Icons | Restricted (icon.brand: placeholder, nav active) | Required | Restricted (status icons only) |
| Dividers | Prohibited | Required (border.divider) | Prohibited |
| Status indicators | Prohibited | Permitted (pending, info) | Required (success, warning, error) with icon and label |
| Errors | Prohibited | Restricted (body text of message) | Required (feedback.error) |
| Promotional content | Restricted (brand.soft panel, one per screen; gradient only in marketing) | Permitted | Prohibited |
| Illustration | Permitted (brand.accent, brand.soft) | Permitted | Prohibited |
| Gradients | Restricted (banner, cover, app icon only) | Prohibited | Prohibited |

## Rules behind the matrix
- Brand colour is for action, selection and identity, and never for feedback. Error, success and warning never reuse brand tokens (§22).
- There are no coloured cards, no pastel category backgrounds and no per-screen palettes (Ch10 AI-01, AI-03).
- Gradients appear only in the banner, cover and app icon. They never appear in app screens.
- Each view has one filled primary action. Peer actions stay neutral.
- Text on `peach-200` uses `color.text.primary` or `color.text.secondary` only. Links, coral text, muted text and status colours fail there (§ accessibility report).
