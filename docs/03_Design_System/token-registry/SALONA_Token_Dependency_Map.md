# SALONA Token Dependency Map

Version 1.0.0, 2026-12-14. Subject to final owner approval.
Registry REG-03. References: REG-01 Master Colour Registry v1.1.0 (approved) · REG-02 Master Typography Registry v1.0.0 (pending approval) · REG-03 this registry.

Generated from tok_data.py. Screens are the Design Center reference mockups (Main = Home, Search, Salon, Time, Review, Confirmed, Bookings, SignIn, Explore, Manage, Account). The customer app is not connected, so app consumers are unknown.

## Component token chains
| Component token | → semantic | → primitive | Value | Chapter | Card | Reference screens |
|---|---|---|---|---|---|---|
| `button.sm.min-height` | — | size.32 | `32px` | Ch05 §3.3 CD-01 | Button | SignIn, Salon, Time, Review, Confirmed, Bookings, Manage |
| `button.sm.padding-inline` | — | space.12 | `12px` | Ch05 §3.3 | Button | SignIn, Salon, Time, Review, Confirmed, Bookings, Manage |
| `button.sm.padding-block` | — | literal | `6px` | Ch05 §3.3 (6); Ch04 §6.2 (6–8) | Button | SignIn, Salon, Time, Review, Confirmed, Bookings, Manage |
| `button.sm.radius` | radius.role.control-sm | radius.sm | `6px` | Ch05 §3.3 | Button | SignIn, Salon, Time, Review, Confirmed, Bookings, Manage |
| `button.sm.icon` | — | size.16 | `16px` | Ch05 §3.3 | Button | SignIn, Salon, Time, Review, Confirmed, Bookings, Manage |
| `button.md.min-height` | — | size.40 | `40px` | Ch05 §3.3 CD-01 | Button | SignIn, Salon, Time, Review, Confirmed, Bookings, Manage |
| `button.md.padding-inline` | — | space.16 | `16px` | Ch05 §3.3 | Button | SignIn, Salon, Time, Review, Confirmed, Bookings, Manage |
| `button.md.padding-block` | — | space.8 | `8px` | Ch05 §3.3 | Button | SignIn, Salon, Time, Review, Confirmed, Bookings, Manage |
| `button.md.radius` | radius.role.control | radius.md | `8px` | Ch05 §3.3 | Button | SignIn, Salon, Time, Review, Confirmed, Bookings, Manage |
| `button.md.icon` | — | size.20 | `20px` | Ch05 §3.3 | Button | SignIn, Salon, Time, Review, Confirmed, Bookings, Manage |
| `button.primary.min-height` | — | size.48 | `48px` | Ch05 §3.3 CD-01 | Button | SignIn, Salon, Time, Review, Confirmed, Bookings, Manage |
| `button.primary.padding-inline` | — | space.20 | `20px` | Ch05 §3.3 | Button | SignIn, Salon, Time, Review, Confirmed, Bookings, Manage |
| `button.primary.padding-block` | — | space.12 | `12px` | Ch05 §3.3 | Button | SignIn, Salon, Time, Review, Confirmed, Bookings, Manage |
| `button.primary.radius` | radius.role.control | radius.md | `8px` | Ch05 §3.3 | Button | SignIn, Salon, Time, Review, Confirmed, Bookings, Manage |
| `button.primary.icon` | — | size.20 | `20px` | Ch05 §3.3 | Button | SignIn, Salon, Time, Review, Confirmed, Bookings, Manage |
| `button.lg.min-height` | — | size.52 | `52px` | Ch05 §3.3 CD-01 | Button | SignIn, Salon, Time, Review, Confirmed, Bookings, Manage |
| `button.lg.padding-inline` | — | space.24 | `24px` | Ch05 §3.3 | Button | SignIn, Salon, Time, Review, Confirmed, Bookings, Manage |
| `button.lg.padding-block` | — | space.12 | `12px` | Ch05 §3.3 | Button | SignIn, Salon, Time, Review, Confirmed, Bookings, Manage |
| `button.lg.radius` | radius.role.control | radius.md | `8px` | Ch05 §3.3 | Button | SignIn, Salon, Time, Review, Confirmed, Bookings, Manage |
| `button.lg.icon` | — | size.20 | `20px` | Ch05 §3.3 | Button | SignIn, Salon, Time, Review, Confirmed, Bookings, Manage |
| `button.icon-gap` | space.icon-label | space.8 | `8px` | Ch05 §3.3 | Button | SignIn, Salon, Time, Review, Confirmed, Bookings, Manage |
| `button.height-sm.ch04` | — | literal | `36px` | Ch04 §20 | Button | SignIn, Salon, Time, Review, Confirmed, Bookings, Manage |
| `button.height-md.ch04` | — | literal | `44px` | Ch04 §20 | Button | SignIn, Salon, Time, Review, Confirmed, Bookings, Manage |
| `footer.margin-inline` | layout.margin.standard | space.16 | `16px` | Ch05 §3.9 | BookingFooter | Salon, Time, Review |
| `footer.padding-top` | — | space.12 | `12px` | Ch05 §3.9 | BookingFooter | Salon, Time, Review |
| `footer.padding-bottom` | — | space.12, safe-area.bottom | `calc(12px + env(safe-area-inset-bottom, 0px))` | Ch05 §3.9 (12 plus safe area) | BookingFooter | Salon, Time, Review |
| `footer.elevation` | elevation.sticky | shadow.low | `0 1px 3px rgba(0, 0, 0, 0.06)` | Ch02 §8.3 | BookingFooter | Salon, Time, Review |
| `input.sm.min-height` | — | size.40 | `40px` | Ch05 §4.4 | TextField | SignIn, Account |
| `input.default.min-height` | — | size.48 | `48px` | Ch05 §4.4 | TextField | SignIn, Account |
| `input.lg.min-height` | — | size.52 | `52px` | Ch05 §4.4 | TextField | SignIn, Account |
| `input.radius` | radius.role.control | radius.md | `8px` | Ch05 §4.2 | TextField | SignIn, Account |
| `input.padding-inline` | — | space.12 | `12px` | Ch05 §12 (12–16) | TextField | SignIn, Account |
| `input.label-gap` | space.label-field | space.8 | `8px` | Ch05 §4.2 | TextField | SignIn, Account |
| `input.helper-gap` | space.field-helper | space.4 | `4px` | Ch05 §12 | TextField | SignIn, Account |
| `input.border` | border.interactive | border-width.1 | `1px` | Ch05 §4.2 | TextField | SignIn, Account |
| `input.border-focus` | border.focus | border-width.2 | `2px` | Ch05 §4.2 | TextField | SignIn, Account |
| `textarea.min-height` | — | size.96 | `96px` | Ch05 §12 | TextField | SignIn, Account |
| `search.min-height` | — | size.44 | `44px` | Ch05 §12 (Ch04 44–48) | SearchField | Main, Search, Explore |
| `search.radius` | radius.role.image | radius.image | `10px` | Ch05 §4 | SearchField | Main, Search, Explore |
| `chip.height` | — | size.32 | `32px` | Ch05 §7.3 (32–36) | FilterChip | Search, Explore |
| `chip.height-comfortable` | — | size.36 | `36px` | Ch05 §12 | FilterChip | Search, Explore |
| `chip.radius` | radius.role.control-sm | radius.sm | `6px` | Ch05 §7.3 | FilterChip | Search, Explore |
| `chip.padding-inline` | — | space.12 | `12px` | Ch05 §7.3 | FilterChip | Search, Explore |
| `chip.gap` | space.inline | space.8 | `8px` | Ch05 §7.3 | FilterChip | Search, Explore |
| `chip.icon` | — | size.16 | `16px` | Ch05 §7.3 | FilterChip | Search, Explore |
| `checkbox.size` | — | size.20 | `20px` | Ch05 §7.7 | Checkbox | Review |
| `checkbox.radius` | radius.role.checkbox | radius.xs | `4px` | Ch05 §7.7 | Checkbox | Review |
| `checkbox.check` | — | size.16 | `16px` | Ch05 §7.7 (14–16) | Checkbox | Review |
| `radio.size` | — | size.20 | `20px` | Ch05 §7.8 | Radio | Salon |
| `radio.indicator` | — | size.10 | `10px` | Ch05 §7.8 | Radio | Salon |
| `toggle.width` | — | size.44 | `44px` | Ch05 §7.9 | Toggle | Account |
| `toggle.height` | — | size.26 | `26px` | Ch05 §7.9 | Toggle | Account |
| `toggle.thumb` | — | size.20 | `20px` | Ch05 §7.9 | Toggle | Account |
| `toggle.radius` | radius.role.toggle | radius.pill | `9999px` | Ch05 §7.9 | Toggle | Account |
| `segment.height` | — | size.40 | `40px` | Ch05 §7.10 (40–44) | SegmentedControl | Bookings |
| `segment.radius` | radius.role.control | radius.md | `8px` | Ch05 §7.10 | SegmentedControl | Bookings |
| `segment.selected-radius` | radius.role.control-sm | radius.sm | `6px` | Ch05 §7.10 | SegmentedControl | Bookings |
| `date-tile.min-height` | — | size.56 | `56px` | Ch05 §7.11 (56–64) | DateSelector | Time |
| `date-tile.radius` | radius.role.control | radius.md | `8px` | Ch05 §7.11 | DateSelector | Time |
| `time-slot.min-height` | — | size.40 | `40px` | Ch05 §7.12 | TimeSlots | Time |
| `time-slot.radius` | radius.role.control | radius.md | `8px` | Ch05 §7.12 | TimeSlots | Time |
| `time-slot.gap` | space.inline | space.8 | `8px` | Ch05 §7.12 | TimeSlots | Time |
| `badge.min-size` | — | size.16 | `16px` | Ch05 §12 | StatusIndicator | Bookings, Confirmed, Manage |
| `card.radius` | radius.role.container | radius.lg | `12px` | Ch05 §12 | BookingCard | Main, Bookings, Manage |
| `card.padding` | — | space.16 | `16px` | Ch05 §12 | BookingCard | Main, Bookings, Manage |
| `card.elevation` | elevation.flat | shadow.none | `none` | Ch05 §12 | BookingCard | Main, Bookings, Manage |
| `list-row.min-height` | — | size.48 | `48px` | Ch05 §12 (Ch04 48–56) | SettingsRow | Account |
| `list-row.padding-block` | — | space.12 | `12px` | Ch05 §12 | SettingsRow | Account |
| `service-row.min-height` | — | size.64 | `64px` | Ch05 §5.5 (64–80) | ServiceRow | Salon, Review |
| `service-row.padding-block` | — | space.12 | `12px` | Ch05 §5.5 | ServiceRow | Salon, Review |
| `service-row.thumb` | — | size.72 | `72px` | Ch05 §5.6 (72–80, radius 8) | ServiceRow | Salon, Review |
| `service-row.gap` | space.inline | space.8 | `8px` | Ch05 §12 | ServiceRow | Salon, Review |
| `service-row.action` | — | size.32 | `32px` | Ch05 §7.13 | ServiceRow | Salon, Review |
| `service-row.action-radius` | radius.role.control-sm | radius.sm | `6px` | Ch05 §7.13 | ServiceRow | Salon, Review |
| `salon.image-radius` | radius.role.image | radius.image | `10px` | Ch05 §12 | SalonDiscoveryCard | Main, Explore |
| `salon.image-ratio` | — | aspect.listing | `4 / 3` | Ch02 §9.4 | SalonDiscoveryCard | Main, Explore |
| `salon.grid-gap` | — | space.12 | `12px` | Ch05 §12 | SalonDiscoveryCard | Main, Explore |
| `salon.search-image` | — | size.100 | `100px` | Ch05 §12 (96–112) | SalonSearchResult | Search |
| `specialist.row-min-height` | — | size.64 | `64px` | Ch05 §12 | SpecialistRow | Time |
| `specialist.avatar` | — | size.48 | `48px` | Ch05 §12 | SpecialistRow | Time |
| `icon.size.xs` | — | size.12 | `12px` | Ch05 §6.3 | — | — |
| `icon.size.sm` | — | size.16 | `16px` | Ch05 §6.3 | — | — |
| `icon.size.md` | — | size.20 | `20px` | Ch05 §6.3 | — | — |
| `icon.size.lg` | — | size.24 | `24px` | Ch05 §6.3 | — | — |
| `icon.size.xl` | — | size.32 | `32px` | Ch05 §6.3 | — | — |
| `icon.size.display` | — | size.48 | `48px` | Ch05 §6.3 | — | — |
| `sheet.radius` | radius.role.sheet | radius.sheet | `24px` | Ch05 §8.4 (top corners) | BottomSheet | Search, Salon |
| `sheet.padding` | — | space.16 | `16px` | Ch05 §8.4 | BottomSheet | Search, Salon |
| `sheet.section-gap` | space.section | space.24 | `24px` | Ch05 §12 | BottomSheet | Search, Salon |
| `sheet.handle-width` | — | size.32 | `32px` | Ch05 §8.4 | BottomSheet | Search, Salon |
| `sheet.handle-height` | — | size.4 | `4px` | Ch05 §8.4 | BottomSheet | Search, Salon |
| `sheet.elevation` | elevation.flat | shadow.none | `none` | Ch02 §8.3 (scrim separates) | BottomSheet | Search, Salon |
| `sheet.motion.enter` | motion.sheet.enter | duration.medium | `260ms` | Ch07 §5.7 | BottomSheet | Search, Salon |
| `sheet.motion.exit` | motion.sheet.exit | duration.standard | `200ms` | Ch07 §5.7 | BottomSheet | Search, Salon |
| `dialog.max-width` | — | size.360 | `360px` | Ch05 §8.7 | Dialog | Manage |
| `dialog.margin` | — | space.24 | `24px` | Ch05 §8.7 | Dialog | Manage |
| `dialog.padding` | — | space.24 | `24px` | Ch05 §8.7 | Dialog | Manage |
| `dialog.radius` | radius.role.dialog | radius.xl | `16px` | Ch05 §8.7 | Dialog | Manage |
| `dialog.elevation` | elevation.dialog | shadow.high | `0 8px 24px rgba(0, 0, 0, 0.12)` | Ch05 §8.7 | Dialog | Manage |
| `dialog.motion.enter` | motion.dialog.enter | duration.standard | `200ms` | Ch07 §5.8 | Dialog | Manage |
| `dialog.motion.exit` | motion.dialog.exit | duration.fast | `150ms` | Ch07 §5.8 | Dialog | Manage |
| `popover.min-width` | — | size.180 | `180px` | Ch05 §8.9 | Popover | Bookings |
| `popover.max-width` | — | size.260 | `260px` | Ch05 §8.9 | Popover | Bookings |
| `popover.radius` | radius.role.container | radius.lg | `12px` | Ch05 §8.9 | Popover | Bookings |
| `popover.padding` | — | space.8 | `8px` | Ch05 §12 (8–12) | Popover | Bookings |
| `popover.row-min-height` | — | size.44 | `44px` | Ch05 §8.9 (44–48) | Popover | Bookings |
| `popover.elevation` | elevation.popover | shadow.medium | `0 4px 12px rgba(0, 0, 0, 0.08)` | Ch05 §12 | Popover | Bookings |
| `toast.radius` | radius.role.control | radius.md | `8px` | Ch05 §8.10 | Toast | Salon |
| `toast.padding-inline` | — | space.16 | `16px` | Ch05 §8.10 | Toast | Salon |
| `toast.padding-block` | — | space.12 | `12px` | Ch05 §8.10 (10–12) | Toast | Salon |
| `toast.duration` | — | duration.display.toast | `3000ms` | Ch05 §8.10 | Toast | Salon |
| `nav.bottom.height` | — | size.60 | `60px` | Ch06 §8 baseline (56–64), plus safe area | BottomNav | Main, Search, Explore, Bookings, Account |
| `nav.bottom.icon` | — | size.24 | `24px` | Ch05 §6.6 | BottomNav | Main, Search, Explore, Bookings, Account |
| `nav.bottom.icon-label` | space.nav.icon-label | space.4 | `4px` | Ch05 §6.6 | BottomNav | Main, Search, Explore, Bookings, Account |
| `nav.header.height` | — | size.52 | `52px` | Ch06 baseline (48–56) | Header | Main, Search, Salon, Time, Review, Confirmed, Bookings, Explore, Manage, Account, SignIn |
| `nav.header.icon` | — | size.24 | `24px` | Ch06 | Header | Main, Search, Salon, Time, Review, Confirmed, Bookings, Explore, Manage, Account, SignIn |
| `skeleton.text-radius` | — | radius.xs | `4px` | Ch07 §14.2 | SystemStates | Search, Bookings |
| `skeleton.text-height` | — | size.12 | `12px` | Ch07 §14.2 | SystemStates | Search, Bookings |
| `skeleton.heading-height` | — | size.20 | `20px` | Ch07 §14.2 | SystemStates | Search, Bookings |
| `progress.height` | — | size.4 | `4px` | Ch07 §14.2 | SystemStates | Search, Bookings |
| `loading.delay` | — | duration.display.loading-delay | `150ms` | Ch07 §14.2 | SystemStates | Search, Bookings |
| `context.radius` | radius.role.control | radius.md | `8px` | Ch05 §12 | PriceSummary | Review, Confirmed, Manage |
| `context.padding` | — | space.12 | `12px` | Ch05 §12 | PriceSummary | Review, Confirmed, Manage |

## Impact of a primitive change
| Primitive | Status | Semantic dependants | Component dependants | Cards affected |
|---|---|---|---|---|
| `space.4` | provisional | 3: space.field-helper, space.nav.icon-label, space.text.related | 2: input.helper-gap, nav.bottom.icon-label | BottomNav, TextField, bundle.css |
| `space.8` | provisional | 3: space.icon-label, space.inline, space.label-field | 7: button.icon-gap, button.md.padding-block, chip.gap, input.label-gap, popover.padding, service-row.gap … | Button, FilterChip, Popover, ServiceRow, TextField, TimeSlots, bundle.css |
| `space.12` | provisional | 3: layout.gutter.mobile, layout.margin.narrow, space.group.compact | 12: button.lg.padding-block, button.primary.padding-block, button.sm.padding-inline, chip.padding-inline, context.padding, footer.padding-bottom … | BookingFooter, Button, FilterChip, PriceSummary, SalonDiscoveryCard, ServiceRow, SettingsRow, TextField … |
| `space.16` | provisional | 5: layout.gutter.tablet, layout.margin.large, layout.margin.standard, space.form.field-gap, space.group.standard | 5: button.md.padding-inline, card.padding, footer.margin-inline, sheet.padding, toast.padding-inline | BookingCard, BookingFooter, BottomSheet, Button, Toast, bundle.css |
| `space.20` | provisional | 0:  | 1: button.primary.padding-inline | Button, bundle.css |
| `space.24` | provisional | 3: layout.gutter.wide, layout.margin.tablet, space.section | 4: button.lg.padding-inline, dialog.margin, dialog.padding, sheet.section-gap | BottomSheet, Button, Dialog, bundle.css |
| `space.32` | provisional | 2: layout.margin.desktop, space.section-major | 0:  |  |
| `size.4` | approved | 0:  | 2: progress.height, sheet.handle-height | BottomSheet, SystemStates |
| `size.10` | approved | 0:  | 1: radio.indicator | Radio |
| `size.12` | approved | 0:  | 2: icon.size.xs, skeleton.text-height | SystemStates |
| `size.16` | approved | 0:  | 5: badge.min-size, button.sm.icon, checkbox.check, chip.icon, icon.size.sm | Button, Checkbox, FilterChip, StatusIndicator |
| `size.20` | approved | 0:  | 8: button.lg.icon, button.md.icon, button.primary.icon, checkbox.size, icon.size.md, radio.size … | Button, Checkbox, Radio, SystemStates, Toggle |
| `size.24` | approved | 0:  | 3: icon.size.lg, nav.bottom.icon, nav.header.icon | BottomNav, Header |
| `size.26` | approved | 0:  | 1: toggle.height | Toggle |
| `size.32` | approved | 0:  | 5: button.sm.min-height, chip.height, icon.size.xl, service-row.action, sheet.handle-width | BottomSheet, Button, FilterChip, ServiceRow |
| `size.36` | approved | 0:  | 1: chip.height-comfortable | FilterChip |
| `size.40` | approved | 0:  | 4: button.md.min-height, input.sm.min-height, segment.height, time-slot.min-height | Button, SegmentedControl, TextField, TimeSlots |
| `size.44` | approved | 0:  | 3: popover.row-min-height, search.min-height, toggle.width | Popover, SearchField, Toggle |
| `size.48` | approved | 1: touch.target | 5: button.primary.min-height, icon.size.display, input.default.min-height, list-row.min-height, specialist.avatar | Button, SettingsRow, SpecialistRow, TextField |
| `size.52` | approved | 0:  | 3: button.lg.min-height, input.lg.min-height, nav.header.height | Button, Header, TextField |
| `size.56` | approved | 0:  | 1: date-tile.min-height | DateSelector |
| `size.60` | approved | 0:  | 1: nav.bottom.height | BottomNav |
| `size.64` | approved | 0:  | 2: service-row.min-height, specialist.row-min-height | ServiceRow, SpecialistRow |
| `size.72` | approved | 0:  | 1: service-row.thumb | ServiceRow |
| `size.96` | approved | 0:  | 1: textarea.min-height | TextField |
| `size.100` | approved | 0:  | 1: salon.search-image | SalonSearchResult |
| `size.160` | provisional | 1: layout.discovery.min-column | 0:  |  |
| `size.180` | approved | 0:  | 1: popover.min-width | Popover |
| `size.260` | approved | 0:  | 1: popover.max-width | Popover |
| `size.360` | approved | 0:  | 1: dialog.max-width | Dialog |
| `size.480` | provisional | 1: layout.content.auth | 0:  |  |
| `size.560` | provisional | 1: layout.content.form | 0:  |  |
| `size.640` | provisional | 1: layout.content.booking | 0:  |  |
| `size.720` | provisional | 1: layout.content.reading | 0:  |  |
| `size.1200` | provisional | 1: layout.content.wide | 0:  |  |
| `radius.xs` | approved | 1: radius.role.checkbox | 2: checkbox.radius, skeleton.text-radius | Checkbox, SystemStates, bundle.css |
| `radius.sm` | approved | 1: radius.role.control-sm | 4: button.sm.radius, chip.radius, segment.selected-radius, service-row.action-radius | Button, FilterChip, SegmentedControl, ServiceRow, bundle.css |
| `radius.md` | approved | 1: radius.role.control | 9: button.lg.radius, button.md.radius, button.primary.radius, context.radius, date-tile.radius, input.radius … | Button, Cover, DateSelector, PriceSummary, SegmentedControl, TextField, TimeSlots, Toast … |
| `radius.image` | approved | 1: radius.role.image | 2: salon.image-radius, search.radius | Cover, SalonDiscoveryCard, SearchField, SystemStates, bundle.css |
| `radius.lg` | approved | 1: radius.role.container | 2: card.radius, popover.radius | BookingCard, Popover, bundle.css |
| `radius.xl` | approved | 1: radius.role.dialog | 1: dialog.radius | Dialog, bundle.css |
| `radius.sheet` | approved | 1: radius.role.sheet | 1: sheet.radius | BottomSheet, bundle.css |
| `radius.circle` | approved | 1: radius.role.avatar | 0:  | bundle.css |
| `radius.pill` | approved | 1: radius.role.toggle | 1: toggle.radius | Toggle, bundle.css |
| `border-width.1` | approved | 4: border.divider, border.error, border.interactive, border.structural | 1: input.border | Cover, TextField, bundle.css |
| `border-width.2` | approved | 3: border.focus, border.selected, focus.width | 1: input.border-focus | TextField, bundle.css |
| `shadow.none` | approved | 1: elevation.flat | 2: card.elevation, sheet.elevation | BookingCard, BottomSheet |
| `shadow.low` | approved | 1: elevation.sticky | 1: footer.elevation | BookingFooter |
| `shadow.medium` | approved | 2: elevation.popover, elevation.toast | 1: popover.elevation | Popover, bundle.css |
| `shadow.high` | approved | 1: elevation.dialog | 1: dialog.elevation | Dialog, bundle.css |
| `duration.micro` | approved | 3: motion.focus, motion.popover.exit, motion.press | 0:  | bundle.css |
| `duration.fast` | approved | 6: motion.dialog.exit, motion.feedback.inline, motion.icon, motion.popover.enter, motion.toast.enter, motion.toggle | 1: dialog.motion.exit | Dialog, bundle.css |
| `duration.standard` | approved | 4: motion.collapse, motion.dialog.enter, motion.expand, motion.sheet.exit | 2: dialog.motion.enter, sheet.motion.exit | BottomSheet, Dialog |
| `duration.medium` | approved | 2: motion.screen, motion.sheet.enter | 1: sheet.motion.enter | BottomSheet |
| `duration.display.toast` | approved | 0:  | 1: toast.duration | Toast |
| `duration.display.loading-delay` | approved | 0:  | 1: loading.delay | SystemStates |
| `aspect.listing` | approved | 0:  | 1: salon.image-ratio | SalonDiscoveryCard |
| `focus.offset` | approved | 1: focus.ring-offset | 0:  |  |
| `safe-area.bottom` | approved | 1: safe-area.footer | 1: footer.padding-bottom | BookingFooter |
