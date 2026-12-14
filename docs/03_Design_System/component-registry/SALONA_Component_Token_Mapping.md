# SALONA Component Token Mapping

Version 1.0.0, 2026-12-14. Subject to final product owner approval.
Registry REG-04. References: Ch05 (51 components), Ch06, Ch07, Ch08, Ch10 · REG-01 Colour v1.1.0 (approved) · REG-02 Typography v1.0.0 (pending) · REG-03 Tokens v1.0.0 (pending).
Application implementation and test evidence: **not available** (CM-D02). Design Center demos are reference renderings only.

## Per component
| ID | Dimensions (REG-03) | Typography (REG-02) | Colour (REG-01) | Motion |
|---|---|---|---|---|
| BT-01 | `button.sm.min-height` 32px, `button.md.min-height` 40px, `button.primary.min-height` 48px, `button.lg.min-height` 52px, `button.*.padding-inline`, `button.*.radius`, `button.*.icon`, `button.icon-gap` 8px, `touch.target` 48px | type.label (13/20 sm), type.body-strong 15/22 md, primary, 16/24 lg | semantic.action.primary.bg, semantic.action.primary.bg-pressed, semantic.text.on-action, semantic.action.disabled.bg/fg, semantic.border.focus | — |
| BT-02 | `button.sm.min-height` 32px, `button.md.min-height` 40px, `button.primary.min-height` 48px, `button.lg.min-height` 52px, `button.*.padding-inline`, `button.*.radius`, `button.*.icon`, `button.icon-gap` 8px, `touch.target` 48px | type.label (13/20 sm), type.body-strong 15/22 md, primary, 16/24 lg | semantic.action.secondary.bg, semantic.border.interactive, semantic.text.primary, semantic.action.secondary.bg-pressed | — |
| BT-03 | `button.sm.min-height` 32px, `button.md.min-height` 40px, `button.primary.min-height` 48px, `button.lg.min-height` 52px, `button.*.padding-inline`, `button.*.radius`, `button.*.icon`, `button.icon-gap` 8px, `touch.target` 48px | type.label (13/20 sm), type.body-strong 15/22 md, primary, 16/24 lg | semantic.action.tertiary.bg, semantic.text.primary | — |
| BT-04 | `button.sm.min-height` 32px, `button.md.min-height` 40px, `button.primary.min-height` 48px, `button.lg.min-height` 52px, `button.*.padding-inline`, `button.*.radius`, `button.*.icon`, `button.icon-gap` 8px, `touch.target` 48px | type.label (13/20 sm), type.body-strong 15/22 md, primary, 16/24 lg | semantic.action.text.fg | — |
| BT-05 | `button.sm.min-height` 32px, `button.md.min-height` 40px, `button.primary.min-height` 48px, `button.lg.min-height` 52px, `button.*.padding-inline`, `button.*.radius`, `button.*.icon`, `button.icon-gap` 8px, `touch.target` 48px | type.label (13/20 sm), type.body-strong 15/22 md, primary, 16/24 lg | semantic.action.destructive.bg, semantic.text.inverse | — |
| BT-06 | `button.sm.min-height` 32px, `button.md.min-height` 40px, `button.primary.min-height` 48px, `button.lg.min-height` 52px, `button.*.padding-inline`, `button.*.radius`, `button.*.icon`, `button.icon-gap` 8px, `touch.target` 48px | type.label (13/20 sm), type.body-strong 15/22 md, primary, 16/24 lg | semantic.feedback.error | — |
| BT-07 | `button.sm.min-height` 32px, `button.md.min-height` 40px, `button.primary.min-height` 48px, `button.lg.min-height` 52px, `button.*.padding-inline`, `button.*.radius`, `button.*.icon`, `button.icon-gap` 8px, `touch.target` 48px | type.label (13/20 sm), type.body-strong 15/22 md, primary, 16/24 lg | semantic.icon.primary, semantic.action.tertiary.bg-pressed | — |
| IN-01 | `input.default.min-height` 48px, `input.sm.min-height` 40px, `input.lg.min-height` 52px, `input.radius` 8px, `input.padding-inline` 12px, `input.label-gap` 8px, `input.helper-gap` 4px, `space.form.field-gap` 16px, `border.interactive` 1px, `border.focus` 2px | type.body 16/400 value, type.label 14/500 label, type.caption 13/400 helper, 14/400 error | semantic.surface.canvas, semantic.border.interactive, semantic.border.focus, semantic.border.error, semantic.text.primary, semantic.text.muted (placeholder) | — |
| IN-02 | `search.min-height` 44px, `search.radius` 10px, `space.12` 12px, `space.icon-label` 8px, `icon.size.md` 20px | type.body 16/400 value, type.label 14/500 label, type.caption 13/400 helper, 14/400 error | semantic.surface.functional, semantic.icon.secondary, semantic.border.focus | — |
| IN-03 | `input.default.min-height` 48px, `input.sm.min-height` 40px, `input.lg.min-height` 52px, `input.radius` 8px, `input.padding-inline` 12px, `input.label-gap` 8px, `input.helper-gap` 4px, `space.form.field-gap` 16px, `border.interactive` 1px, `border.focus` 2px | type.body 16/400 value, type.label 14/500 label, type.caption 13/400 helper, 14/400 error | semantic.surface.canvas, semantic.border.interactive, semantic.border.focus, semantic.border.error, semantic.text.primary, semantic.text.muted (placeholder) | — |
| IN-04 | `input.default.min-height` 48px, `input.sm.min-height` 40px, `input.lg.min-height` 52px, `input.radius` 8px, `input.padding-inline` 12px, `input.label-gap` 8px, `input.helper-gap` 4px, `space.form.field-gap` 16px, `border.interactive` 1px, `border.focus` 2px | type.otp 24/500 | semantic.surface.canvas, semantic.border.interactive, semantic.border.focus, semantic.border.error, semantic.text.primary, semantic.text.muted (placeholder) | — |
| IN-05 | `input.default.min-height` 48px, `input.sm.min-height` 40px, `input.lg.min-height` 52px, `input.radius` 8px, `input.padding-inline` 12px, `input.label-gap` 8px, `input.helper-gap` 4px, `space.form.field-gap` 16px, `border.interactive` 1px, `border.focus` 2px | type.body 16/400 value, type.label 14/500 label, type.caption 13/400 helper, 14/400 error | semantic.surface.canvas, semantic.border.interactive, semantic.border.focus, semantic.border.error, semantic.text.primary, semantic.text.muted (placeholder) | — |
| IN-06 | `input.default.min-height` 48px, `input.sm.min-height` 40px, `input.lg.min-height` 52px, `input.radius` 8px, `input.padding-inline` 12px, `input.label-gap` 8px, `input.helper-gap` 4px, `space.form.field-gap` 16px, `border.interactive` 1px, `border.focus` 2px | type.body 16/400 value, type.label 14/500 label, type.caption 13/400 helper, 14/400 error | semantic.surface.canvas, semantic.border.interactive, semantic.border.focus, semantic.border.error, semantic.text.primary, semantic.text.muted (placeholder) | — |
| IN-07 | `textarea.min-height` 96px, `input.radius` 8px, `space.12` 12px | type.body 16/400 value, type.label 14/500 label, type.caption 13/400 helper, 14/400 error | semantic.surface.canvas, semantic.border.interactive, semantic.border.focus, semantic.border.error, semantic.text.primary, semantic.text.muted (placeholder) | — |
| IN-08 | `input.default.min-height` 48px, `input.sm.min-height` 40px, `input.lg.min-height` 52px, `input.radius` 8px, `input.padding-inline` 12px, `input.label-gap` 8px, `input.helper-gap` 4px, `space.form.field-gap` 16px, `border.interactive` 1px, `border.focus` 2px | type.body 16/400 value, type.label 14/500 label, type.caption 13/400 helper, 14/400 error | semantic.surface.canvas, semantic.border.interactive, semantic.border.focus, semantic.border.error, semantic.text.primary, semantic.text.muted (placeholder) | — |
| IN-09 | `input.default.min-height` 48px, `input.sm.min-height` 40px, `input.lg.min-height` 52px, `input.radius` 8px, `input.padding-inline` 12px, `input.label-gap` 8px, `input.helper-gap` 4px, `space.form.field-gap` 16px, `border.interactive` 1px, `border.focus` 2px | type.body 16/400 value, type.label 14/500 label, type.caption 13/400 helper, 14/400 error | semantic.surface.canvas, semantic.border.interactive, semantic.border.focus, semantic.border.error, semantic.text.primary, semantic.text.muted (placeholder) | — |
| IN-10 | `input.default.min-height` 48px, `input.sm.min-height` 40px, `input.lg.min-height` 52px, `input.radius` 8px, `input.padding-inline` 12px, `input.label-gap` 8px, `input.helper-gap` 4px, `space.form.field-gap` 16px, `border.interactive` 1px, `border.focus` 2px | type.body 16/400 value, type.label 14/500 label, type.caption 13/400 helper, 14/400 error | semantic.surface.canvas, semantic.border.interactive, semantic.border.focus, semantic.border.error, semantic.text.primary, semantic.text.muted (placeholder) | — |
| IN-11 | `input.default.min-height` 48px, `input.sm.min-height` 40px, `input.lg.min-height` 52px, `input.radius` 8px, `input.padding-inline` 12px, `input.label-gap` 8px, `input.helper-gap` 4px, `space.form.field-gap` 16px, `border.interactive` 1px, `border.focus` 2px | type.body 16/400 value, type.label 14/500 label, type.caption 13/400 helper, 14/400 error | semantic.surface.canvas, semantic.border.interactive, semantic.border.focus, semantic.border.error, semantic.text.primary, semantic.text.muted (placeholder) | — |
| IN-12 | `input.default.min-height` 48px, `input.sm.min-height` 40px, `input.lg.min-height` 52px, `input.radius` 8px, `input.padding-inline` 12px, `input.label-gap` 8px, `input.helper-gap` 4px, `space.form.field-gap` 16px, `border.interactive` 1px, `border.focus` 2px | type.body 16/400 value, type.label 14/500 label, type.caption 13/400 helper, 14/400 error | semantic.surface.canvas, semantic.border.interactive, semantic.border.focus, semantic.border.error, semantic.text.primary, semantic.text.muted (placeholder) | — |
| CL-01 | `salon.image-ratio` 4 / 3, `salon.image-radius` 10px, `space.8` 8px, `space.text.related` 4px, `salon.grid-gap` 12px, `layout.discovery.min-column` 160px | type.body-strong 16/500 name, 14/500 rating, 13/400 count, distance, 14/400 location, 14/500 starting price | semantic.surface.canvas, semantic.text.primary, semantic.text.secondary, semantic.border.divider | — |
| CL-02 | `salon.search-image` 100px, `salon.image-radius` 10px, `space.12` 12px, `border.divider` 1px | — | semantic.surface.canvas, semantic.text.primary, semantic.text.secondary, semantic.border.divider | — |
| CL-03 | `service-row.min-height` 64px, `service-row.padding-block` 12px, `service-row.gap` 8px, `service-row.action` 32px, `service-row.action-radius` 6px, `service-row.thumb` 72px, `space.text.related` 4px | 16/500 name, 14/400 description, 13/400 duration, 16/500 price | semantic.surface.canvas, semantic.text.primary, semantic.text.secondary, semantic.border.divider | — |
| CL-04 | `space.text.related` 4px, `border.divider` 1px | — | semantic.surface.canvas, semantic.text.primary, semantic.text.secondary, semantic.border.divider | — |
| CL-05 | `specialist.row-min-height` 64px, `specialist.avatar` 48px, `radius.role.avatar` 50% | — | semantic.surface.canvas, semantic.text.primary, semantic.text.secondary, semantic.border.divider | — |
| CL-06 | `space.text.related` 4px, `border.divider` 1px | — | semantic.surface.canvas, semantic.text.primary, semantic.text.secondary, semantic.border.divider | — |
| CL-07 | `card.radius` 12px, `card.padding` 16px, `border.structural` 1px, `card.elevation` none | — | semantic.surface.canvas, semantic.text.primary, semantic.text.secondary, semantic.border.divider | — |
| CL-08 | `list-row.padding-block` 12px, `border.divider` 1px | — | semantic.surface.canvas, semantic.text.primary, semantic.text.secondary, semantic.border.divider | — |
| CL-09 | `space.text.related` 4px, `border.divider` 1px | — | semantic.surface.canvas, semantic.text.primary, semantic.text.secondary, semantic.border.divider | — |
| CL-10 | `list-row.min-height` 48px, `icon.size.md` 20px, `space.12` 12px | — | semantic.surface.canvas, semantic.text.primary, semantic.text.secondary, semantic.border.divider | — |
| CL-11 | `list-row.min-height` 48px, `list-row.padding-block` 12px, `icon.size.md` 20px, `icon.size.sm` 16px, `space.12` 12px | — | semantic.surface.canvas, semantic.text.primary, semantic.text.secondary, semantic.border.divider | — |
| CL-12 | `space.text.related` 4px, `border.divider` 1px | type.total 20/600 | semantic.surface.canvas, semantic.text.primary, semantic.text.secondary, semantic.border.divider | — |
| CL-13 | `radius.role.image` 10px, `radius.role.container` 12px | — | semantic.surface.canvas, semantic.text.primary, semantic.text.secondary, semantic.border.divider | — |
| CL-14 | `context.radius` 8px, `context.padding` 12px | — | semantic.surface.functional, semantic.text.body, semantic.feedback.warning/error (icon only) | — |
| CL-15 | `radius.role.control` 8px, `space.12` 12px, `border.interactive` 1px, `border.selected` 2px | — | semantic.surface.canvas, semantic.text.primary, semantic.text.secondary, semantic.border.divider | — |
| SL-01 | `chip.height` 32px, `chip.radius` 6px, `chip.padding-inline` 12px, `chip.gap` 8px, `chip.icon` 16px | type.caption-strong 13/500 | semantic.selection.bg, semantic.selection.fg, semantic.border.interactive, semantic.selection.unselected-bg, semantic.border.focus | — |
| SL-02 | `chip.height` 32px, `chip.radius` 6px | — | semantic.selection.bg, semantic.selection.fg, semantic.border.interactive, semantic.selection.unselected-bg, semantic.border.focus | — |
| SL-03 | — | — | semantic.selection.bg, semantic.selection.fg, semantic.border.interactive, semantic.selection.unselected-bg, semantic.border.focus | — |
| SL-04 | — | — | semantic.text.status, semantic.feedback.success, semantic.feedback.pending, semantic.feedback.warning, semantic.feedback.error | — |
| SL-05 | `badge.min-size` 16px | — | semantic.selection.bg, semantic.selection.fg, semantic.border.interactive, semantic.selection.unselected-bg, semantic.border.focus | — |
| SL-06 | `checkbox.size` 20px, `checkbox.radius` 4px, `checkbox.check` 16px, `touch.target` 48px | — | semantic.selection.bg, semantic.selection.fg, semantic.border.interactive, semantic.selection.unselected-bg, semantic.border.focus | — |
| SL-07 | `radio.size` 20px, `radio.indicator` 10px, `touch.target` 48px | — | semantic.selection.bg, semantic.selection.fg, semantic.border.interactive, semantic.selection.unselected-bg, semantic.border.focus | — |
| SL-08 | `toggle.width` 44px, `toggle.height` 26px, `toggle.thumb` 20px, `toggle.radius` 9999px | — | semantic.selection.bg, semantic.selection.fg, semantic.border.interactive, semantic.selection.unselected-bg, semantic.border.focus | `motion.toggle` 150ms |
| SL-09 | `segment.height` 40px, `segment.radius` 8px, `segment.selected-radius` 6px | 14/500–600 | semantic.selection.bg, semantic.selection.fg, semantic.border.interactive, semantic.selection.unselected-bg, semantic.border.focus | — |
| SL-10 | `date-tile.min-height` 56px, `date-tile.radius` 8px, `time-slot.min-height` 40px, `time-slot.radius` 8px, `time-slot.gap` 8px | 12/500 weekday, 16/500 date, 14/500 time | semantic.selection.bg, semantic.selection.fg, semantic.border.interactive, semantic.selection.unselected-bg, semantic.border.focus | — |
| OV-01 | — | — | semantic.surface.canvas, semantic.surface.scrim | `motion.expand` 200ms, `motion.collapse` 200ms |
| OV-02 | `sheet.radius` 24px, `sheet.padding` 16px, `sheet.section-gap` 24px, `sheet.handle-width` 32px, `sheet.handle-height` 4px, `footer.padding-bottom` calc(12px + env(safe-area-inset-bottom, 0px)), `opacity.scrim` 0.4, `layer.modal` 500 | — | semantic.surface.canvas, semantic.surface.scrim | `motion.sheet.enter` 260ms, `motion.sheet.exit` 200ms |
| OV-03 | `dialog.max-width` 360px, `dialog.margin` 24px, `dialog.padding` 24px, `dialog.radius` 16px, `dialog.elevation` 0 8px 24px rgba(0, 0, 0, 0.12), `opacity.scrim` 0.4, `layer.modal` 500 | 20/600 title, 16/400 description | semantic.surface.canvas, semantic.surface.scrim | `motion.dialog.enter` 200ms, `motion.dialog.exit` 150ms |
| OV-04 | `popover.min-width` 180px, `popover.max-width` 260px, `popover.radius` 12px, `popover.padding` 8px, `popover.row-min-height` 44px, `popover.elevation` 0 4px 12px rgba(0, 0, 0, 0.08) | — | semantic.surface.canvas, semantic.surface.scrim | `motion.popover.enter` 150ms, `motion.popover.exit` 100ms |
| OV-05 | `toast.radius` 8px, `toast.padding-inline` 16px, `toast.padding-block` 12px, `toast.duration` 3000ms, `layer.notification` 600 | — | semantic.surface.toast, semantic.text.inverse | `motion.toast.enter` 150ms |
| OV-06 | — | — | semantic.surface.canvas, semantic.surface.scrim | — |
| OV-07 | — | — | semantic.surface.canvas, semantic.surface.scrim | — |
| CR-FD-01 | `icon.size.*`, `icon.stroke` 1.75 | — | semantic.icon.* | — |
| CR-FD-02 | `border.divider` 1px | — | semantic.border.divider | — |
| CR-TX-01 | `footer.margin-inline` 16px, `footer.padding-top` 12px, `footer.padding-bottom` calc(12px + env(safe-area-inset-bottom, 0px)), `button.primary.min-height` 48px, `elevation.sticky` 0 1px 3px rgba(0, 0, 0, 0.06) | type.total 20/600, 13–14 supporting | semantic.surface.canvas, semantic.border.divider | — |
| CR-TX-02 | — | 16/500 in rows, 14/500 in cards | semantic.text.primary | — |
| CR-CT-01 | `icon.size.sm` 16px | 14/500 value, 13/400 count | semantic.text.primary, semantic.text.secondary | — |
| CR-NV-01 | `nav.header.height` 52px, `nav.header.icon` 24px, `layout.margin.standard` 16px | type.nav-title 18/600, type.page-title 24/600 | semantic.surface.canvas, semantic.text.primary | — |
| CR-NV-02 | `nav.bottom.height` 60px, `nav.bottom.icon` 24px, `nav.bottom.icon-label` 4px, `safe-area.footer` env(safe-area-inset-bottom, 0px) | type.compact 12/500, type.compact-selected 12/600 | semantic.nav.bg, semantic.nav.active, semantic.nav.inactive | — |
| CR-NV-03 | `nav.header.icon` 24px, `touch.target` 48px | — | — | — |
| LD-01 | `loading.delay` 150ms, `skeleton.text-radius` 4px, `skeleton.text-height` 12px, `skeleton.heading-height` 20px, `progress.height` 4px | — | skeleton (Ch07 §14.2) | — |
| LD-02 | `loading.delay` 150ms, `skeleton.text-radius` 4px, `skeleton.text-height` 12px, `skeleton.heading-height` 20px, `progress.height` 4px | — | skeleton (Ch07 §14.2) | — |
| LD-03 | `loading.delay` 150ms, `skeleton.text-radius` 4px, `skeleton.text-height` 12px, `skeleton.heading-height` 20px, `progress.height` 4px | — | skeleton (Ch07 §14.2) | — |
| LD-04 | `loading.delay` 150ms, `skeleton.text-radius` 4px, `skeleton.text-height` 12px, `skeleton.heading-height` 20px, `progress.height` 4px | — | skeleton (Ch07 §14.2) | — |
| LD-05 | `loading.delay` 150ms, `skeleton.text-radius` 4px, `skeleton.text-height` 12px, `skeleton.heading-height` 20px, `progress.height` 4px | — | skeleton (Ch07 §14.2) | — |
| LD-06 | `loading.delay` 150ms, `skeleton.text-radius` 4px, `skeleton.text-height` 12px, `skeleton.heading-height` 20px, `progress.height` 4px | — | skeleton (Ch07 §14.2) | — |
| CR-SS-01 | `icon.size.display` 48px, `space.group.compact` 12px | — | — | — |
| CR-SS-02 | — | — | — | — |
| CR-SS-03 | — | — | — | — |
| CR-SS-04 | — | — | — | — |
| SH-01 | `layout.margin`, `space.section` 24px | — | — | — |
| SH-02 | `layout.margin`, `space.section` 24px | — | — | — |
| SH-03 | `layout.margin`, `space.section` 24px | — | — | — |
| SH-04 | `layout.margin`, `space.section` 24px | — | — | — |
| SH-05 | `layout.margin`, `space.section` 24px | — | — | — |
| SH-06 | `layout.margin`, `space.section` 24px | — | — | — |

## Reverse index: token → components (impact of a token change)
| Token | Value | Components | Reference screens |
|---|---|---|---|
| `badge.min-size` | 16px | SL-05 | Bookings, Confirmed, Manage |
| `border.divider` | 1px | CL-02, CL-04, CL-06, CL-08, CL-09, CL-12, CR-FD-02 | Bookings, Confirmed, Main, Manage, Review, Search, Time |
| `border.focus` | 2px | IN-01, IN-03, IN-04, IN-05, IN-06, IN-08, IN-09, IN-10, IN-11, IN-12 | Account, Review, SignIn, Time |
| `border.interactive` | 1px | IN-01, IN-03, IN-04, IN-05, IN-06, IN-08, IN-09, IN-10, IN-11, IN-12, CL-15 | Account, Review, SignIn, Time |
| `border.selected` | 2px | CL-15 | — |
| `border.structural` | 1px | CL-07 | Bookings, Main, Manage |
| `button.*.icon` | pattern | BT-01, BT-02, BT-03, BT-04, BT-05, BT-06, BT-07 | Bookings, Confirmed, Manage, Review, Salon, SignIn, Time |
| `button.*.padding-inline` | pattern | BT-01, BT-02, BT-03, BT-04, BT-05, BT-06, BT-07 | Bookings, Confirmed, Manage, Review, Salon, SignIn, Time |
| `button.*.radius` | pattern | BT-01, BT-02, BT-03, BT-04, BT-05, BT-06, BT-07 | Bookings, Confirmed, Manage, Review, Salon, SignIn, Time |
| `button.icon-gap` | 8px | BT-01, BT-02, BT-03, BT-04, BT-05, BT-06, BT-07 | Bookings, Confirmed, Manage, Review, Salon, SignIn, Time |
| `button.lg.min-height` | 52px | BT-01, BT-02, BT-03, BT-04, BT-05, BT-06, BT-07 | Bookings, Confirmed, Manage, Review, Salon, SignIn, Time |
| `button.md.min-height` | 40px | BT-01, BT-02, BT-03, BT-04, BT-05, BT-06, BT-07 | Bookings, Confirmed, Manage, Review, Salon, SignIn, Time |
| `button.primary.min-height` | 48px | BT-01, BT-02, BT-03, BT-04, BT-05, BT-06, BT-07, CR-TX-01 | Bookings, Confirmed, Manage, Review, Salon, SignIn, Time |
| `button.sm.min-height` | 32px | BT-01, BT-02, BT-03, BT-04, BT-05, BT-06, BT-07 | Bookings, Confirmed, Manage, Review, Salon, SignIn, Time |
| `card.elevation` | none | CL-07 | Bookings, Main, Manage |
| `card.padding` | 16px | CL-07 | Bookings, Main, Manage |
| `card.radius` | 12px | CL-07 | Bookings, Main, Manage |
| `checkbox.check` | 16px | SL-06 | Review |
| `checkbox.radius` | 4px | SL-06 | Review |
| `checkbox.size` | 20px | SL-06 | Review |
| `chip.gap` | 8px | SL-01 | Explore, Search |
| `chip.height` | 32px | SL-01, SL-02 | Explore, Search |
| `chip.icon` | 16px | SL-01 | Explore, Search |
| `chip.padding-inline` | 12px | SL-01 | Explore, Search |
| `chip.radius` | 6px | SL-01, SL-02 | Explore, Search |
| `context.padding` | 12px | CL-14 | Confirmed, Manage, Review |
| `context.radius` | 8px | CL-14 | Confirmed, Manage, Review |
| `date-tile.min-height` | 56px | SL-10 | Time |
| `date-tile.radius` | 8px | SL-10 | Time |
| `dialog.elevation` | 0 8px 24px rgba(0, 0, 0, 0.12) | OV-03 | Manage |
| `dialog.margin` | 24px | OV-03 | Manage |
| `dialog.max-width` | 360px | OV-03 | Manage |
| `dialog.padding` | 24px | OV-03 | Manage |
| `dialog.radius` | 16px | OV-03 | Manage |
| `elevation.sticky` | 0 1px 3px rgba(0, 0, 0, 0.06) | CR-TX-01 | Review, Salon, Time |
| `footer.margin-inline` | 16px | CR-TX-01 | Review, Salon, Time |
| `footer.padding-bottom` | calc(12px + env(safe-area-inset-bottom, 0px)) | OV-02, CR-TX-01 | Review, Salon, Search, Time |
| `footer.padding-top` | 12px | CR-TX-01 | Review, Salon, Time |
| `icon.size.*` | pattern | CR-FD-01 | — |
| `icon.size.display` | 48px | CR-SS-01 | Bookings, Search |
| `icon.size.md` | 20px | IN-02, CL-10, CL-11 | Account, Explore, Main, Search |
| `icon.size.sm` | 16px | CL-11, CR-CT-01 | Account, Explore, Main, Salon, Search |
| `icon.stroke` | 1.75 | CR-FD-01 | — |
| `input.default.min-height` | 48px | IN-01, IN-03, IN-04, IN-05, IN-06, IN-08, IN-09, IN-10, IN-11, IN-12 | Account, Review, SignIn, Time |
| `input.helper-gap` | 4px | IN-01, IN-03, IN-04, IN-05, IN-06, IN-08, IN-09, IN-10, IN-11, IN-12 | Account, Review, SignIn, Time |
| `input.label-gap` | 8px | IN-01, IN-03, IN-04, IN-05, IN-06, IN-08, IN-09, IN-10, IN-11, IN-12 | Account, Review, SignIn, Time |
| `input.lg.min-height` | 52px | IN-01, IN-03, IN-04, IN-05, IN-06, IN-08, IN-09, IN-10, IN-11, IN-12 | Account, Review, SignIn, Time |
| `input.padding-inline` | 12px | IN-01, IN-03, IN-04, IN-05, IN-06, IN-08, IN-09, IN-10, IN-11, IN-12 | Account, Review, SignIn, Time |
| `input.radius` | 8px | IN-01, IN-03, IN-04, IN-05, IN-06, IN-07, IN-08, IN-09, IN-10, IN-11, IN-12 | Account, Review, SignIn, Time |
| `input.sm.min-height` | 40px | IN-01, IN-03, IN-04, IN-05, IN-06, IN-08, IN-09, IN-10, IN-11, IN-12 | Account, Review, SignIn, Time |
| `layer.modal` | 500 | OV-02, OV-03 | Manage, Salon, Search |
| `layer.notification` | 600 | OV-05 | Salon |
| `layout.discovery.min-column` | 160px | CL-01 | Explore, Main |
| `layout.margin` | pattern | SH-01, SH-02, SH-03, SH-04, SH-05, SH-06 | — |
| `layout.margin.standard` | 16px | CR-NV-01 | Account, Bookings, Confirmed, Explore, Main, Manage, Review, Salon, Search, SignIn, Time |
| `list-row.min-height` | 48px | CL-10, CL-11 | Account |
| `list-row.padding-block` | 12px | CL-08, CL-11 | Account, Bookings, Main, Manage |
| `loading.delay` | 150ms | LD-01, LD-02, LD-03, LD-04, LD-05, LD-06 | Bookings, Search |
| `motion.collapse` | 200ms | OV-01 | — |
| `motion.dialog.enter` | 200ms | OV-03 | Manage |
| `motion.dialog.exit` | 150ms | OV-03 | Manage |
| `motion.expand` | 200ms | OV-01 | — |
| `motion.popover.enter` | 150ms | OV-04 | Bookings |
| `motion.popover.exit` | 100ms | OV-04 | Bookings |
| `motion.sheet.enter` | 260ms | OV-02 | Salon, Search |
| `motion.sheet.exit` | 200ms | OV-02 | Salon, Search |
| `motion.toast.enter` | 150ms | OV-05 | Salon |
| `motion.toggle` | 150ms | SL-08 | Account |
| `nav.bottom.height` | 60px | CR-NV-02 | Account, Bookings, Explore, Main, Search |
| `nav.bottom.icon` | 24px | CR-NV-02 | Account, Bookings, Explore, Main, Search |
| `nav.bottom.icon-label` | 4px | CR-NV-02 | Account, Bookings, Explore, Main, Search |
| `nav.header.height` | 52px | CR-NV-01 | Account, Bookings, Confirmed, Explore, Main, Manage, Review, Salon, Search, SignIn, Time |
| `nav.header.icon` | 24px | CR-NV-01, CR-NV-03 | Account, Bookings, Confirmed, Explore, Main, Manage, Review, Salon, Search, SignIn, Time |
| `opacity.scrim` | 0.4 | OV-02, OV-03 | Manage, Salon, Search |
| `popover.elevation` | 0 4px 12px rgba(0, 0, 0, 0.08) | OV-04 | Bookings |
| `popover.max-width` | 260px | OV-04 | Bookings |
| `popover.min-width` | 180px | OV-04 | Bookings |
| `popover.padding` | 8px | OV-04 | Bookings |
| `popover.radius` | 12px | OV-04 | Bookings |
| `popover.row-min-height` | 44px | OV-04 | Bookings |
| `progress.height` | 4px | LD-01, LD-02, LD-03, LD-04, LD-05, LD-06 | Bookings, Search |
| `radio.indicator` | 10px | SL-07 | Salon |
| `radio.size` | 20px | SL-07 | Salon |
| `radius.role.avatar` | 50% | CL-05 | Time |
| `radius.role.container` | 12px | CL-13 | — |
| `radius.role.control` | 8px | CL-15 | — |
| `radius.role.image` | 10px | CL-13 | — |
| `safe-area.footer` | env(safe-area-inset-bottom, 0px) | CR-NV-02 | Account, Bookings, Explore, Main, Search |
| `salon.grid-gap` | 12px | CL-01 | Explore, Main |
| `salon.image-radius` | 10px | CL-01, CL-02 | Explore, Main, Search |
| `salon.image-ratio` | 4 / 3 | CL-01 | Explore, Main |
| `salon.search-image` | 100px | CL-02 | Search |
| `search.min-height` | 44px | IN-02 | Explore, Main, Search |
| `search.radius` | 10px | IN-02 | Explore, Main, Search |
| `segment.height` | 40px | SL-09 | Bookings |
| `segment.radius` | 8px | SL-09 | Bookings |
| `segment.selected-radius` | 6px | SL-09 | Bookings |
| `service-row.action` | 32px | CL-03 | Review, Salon |
| `service-row.action-radius` | 6px | CL-03 | Review, Salon |
| `service-row.gap` | 8px | CL-03 | Review, Salon |
| `service-row.min-height` | 64px | CL-03 | Review, Salon |
| `service-row.padding-block` | 12px | CL-03 | Review, Salon |
| `service-row.thumb` | 72px | CL-03 | Review, Salon |
| `sheet.handle-height` | 4px | OV-02 | Salon, Search |
| `sheet.handle-width` | 32px | OV-02 | Salon, Search |
| `sheet.padding` | 16px | OV-02 | Salon, Search |
| `sheet.radius` | 24px | OV-02 | Salon, Search |
| `sheet.section-gap` | 24px | OV-02 | Salon, Search |
| `skeleton.heading-height` | 20px | LD-01, LD-02, LD-03, LD-04, LD-05, LD-06 | Bookings, Search |
| `skeleton.text-height` | 12px | LD-01, LD-02, LD-03, LD-04, LD-05, LD-06 | Bookings, Search |
| `skeleton.text-radius` | 4px | LD-01, LD-02, LD-03, LD-04, LD-05, LD-06 | Bookings, Search |
| `space.12` | 12px | IN-02, IN-07, CL-02, CL-10, CL-11, CL-15 | Account, Explore, Main, Search, SignIn |
| `space.8` | 8px | CL-01 | Explore, Main |
| `space.form.field-gap` | 16px | IN-01, IN-03, IN-04, IN-05, IN-06, IN-08, IN-09, IN-10, IN-11, IN-12 | Account, Review, SignIn, Time |
| `space.group.compact` | 12px | CR-SS-01 | Bookings, Search |
| `space.icon-label` | 8px | IN-02 | Explore, Main, Search |
| `space.section` | 24px | SH-01, SH-02, SH-03, SH-04, SH-05, SH-06 | — |
| `space.text.related` | 4px | CL-01, CL-03, CL-04, CL-06, CL-09, CL-12 | Confirmed, Explore, Main, Manage, Review, Salon, Time |
| `specialist.avatar` | 48px | CL-05 | Time |
| `specialist.row-min-height` | 64px | CL-05 | Time |
| `textarea.min-height` | 96px | IN-07 | Account, SignIn |
| `time-slot.gap` | 8px | SL-10 | Time |
| `time-slot.min-height` | 40px | SL-10 | Time |
| `time-slot.radius` | 8px | SL-10 | Time |
| `toast.duration` | 3000ms | OV-05 | Salon |
| `toast.padding-block` | 12px | OV-05 | Salon |
| `toast.padding-inline` | 16px | OV-05 | Salon |
| `toast.radius` | 8px | OV-05 | Salon |
| `toggle.height` | 26px | SL-08 | Account |
| `toggle.radius` | 9999px | SL-08 | Account |
| `toggle.thumb` | 20px | SL-08 | Account |
| `toggle.width` | 44px | SL-08 | Account |
| `touch.target` | 48px | BT-01, BT-02, BT-03, BT-04, BT-05, BT-06, BT-07, SL-06, SL-07, CR-NV-03 | Account, Bookings, Confirmed, Explore, Main, Manage, Review, Salon, Search, SignIn, Time |
