# SALONA Component Colour Mapping
> Master Colour Registry v1.1.0 · 2026-12-14 · **Fresh Coral approved by Tina on 2026-12-14.** Constitution v1.0 colour values are kept for reference as superseded. Nothing here changes the customer app.

Components reference semantic tokens only. The resolved values in the last two columns show each palette.

## Button · Primary (BT-01)

| Part | State | Semantic token | Constitution v1.0 | Fresh Coral (active) |
|---|---|---|---|---|
| fill | default | `color.action.primary.bg` | #171717 | #F5835B |
| fill | hover | `color.action.primary.bg-hover` | — | #EA7A52 |
| fill | pressed | `color.action.primary.bg-pressed` | #404040 | #E07048 |
| label/icon | default · hover · pressed | `color.text.on-action` | #FFFFFF | #3A1A10 |
| focus ring | focus | `color.border.focus` | #171717 | #E07048 |
| fill + spinner | loading | `color.action.primary.bg + color.text.on-action` | #171717 / #FFFFFF | #F5835B / #3A1A10 |
| fill | disabled | `color.action.disabled.bg` | #EEEEEE | #EDE8E5 |
| label | disabled | `color.action.disabled.fg` | #A3A3A3 | #8B7A72 |

## Button · Secondary (BT-02)

| Part | State | Semantic token | Constitution v1.0 | Fresh Coral (active) |
|---|---|---|---|---|
| fill | default | `color.action.secondary.bg` | #FFFFFF | #FFFFFF |
| border | default | `color.border.interactive` | #737373 | #9C7F72 |
| label | default | `color.text.primary` | #171717 | #3A1A10 |
| fill | pressed | `color.action.secondary.bg-pressed` | #F5F5F5 | #FFF6EF |
| focus ring | focus | `color.border.focus` | #171717 | #E07048 |
| spinner | loading | `color.text.primary` | #171717 | #3A1A10 |
| fill / border / label | disabled | `color.action.disabled.bg / color.border.divider / color.action.disabled.fg` | #EEEEEE / #E5E5E5 / #A3A3A3 | #EDE8E5 / #EDE8E5 / #8B7A72 |

## Button · Tertiary (BT-03)

| Part | State | Semantic token | Constitution v1.0 | Fresh Coral (active) |
|---|---|---|---|---|
| fill | default | `color.action.tertiary.bg` | #F5F5F5 | #FFF6EF |
| label | default | `color.text.primary` | #171717 | #3A1A10 |
| fill | pressed | `color.action.tertiary.bg-pressed` | #EEEEEE | #EDE8E5 |
| focus ring | focus | `color.border.focus` | #171717 | #E07048 |
| label | disabled | `color.action.disabled.fg` | #A3A3A3 | #8B7A72 |

## Button · Text (BT-04)

| Part | State | Semantic token | Constitution v1.0 | Fresh Coral (active) |
|---|---|---|---|---|
| label | default | `color.action.text.fg` | #171717 | #BB4E24 |
| label + underline | pressed | `color.action.text.fg` | #171717 | #BB4E24 |
| focus ring | focus | `color.border.focus` | #171717 | #E07048 |
| label | disabled | `color.action.disabled.fg` | #A3A3A3 | #8B7A72 |

## Button · Icon (BT-05)

| Part | State | Semantic token | Constitution v1.0 | Fresh Coral (active) |
|---|---|---|---|---|
| icon | default | `color.icon.primary` | #171717 | #3A1A10 |
| fill | pressed | `color.action.secondary.bg-pressed` | #F5F5F5 | #FFF6EF |
| focus ring | focus | `color.border.focus` | #171717 | #E07048 |
| icon | disabled | `color.icon.disabled` | #A3A3A3 | #8B7A72 |

## Button · Destructive (BT-06)

| Part | State | Semantic token | Constitution v1.0 | Fresh Coral (active) |
|---|---|---|---|---|
| fill | default | `color.action.destructive.bg` | #C53B3B | #C53B3B |
| label | default | `color.text.inverse` | #FFFFFF | #FFFFFF |
| fill | pressed | `color.action.destructive.bg-pressed` | — | — |
| focus ring | focus | `color.border.focus` | #171717 | #E07048 |
| fill / label | disabled | `color.action.disabled.bg / color.action.disabled.fg` | #EEEEEE / #A3A3A3 | #EDE8E5 / #8B7A72 |

## TextField / PhoneField / OTP (IN)

| Part | State | Semantic token | Constitution v1.0 | Fresh Coral (active) |
|---|---|---|---|---|
| fill | default | `color.surface.canvas` | #FFFFFF | #FFFFFF |
| border | default | `color.border.interactive` | #737373 | #9C7F72 |
| border | focus | `color.border.focus` | #171717 | #E07048 |
| border + message | error | `color.border.error / color.feedback.error` | #C53B3B / #C53B3B | #C53B3B / #C53B3B |
| value | filled | `color.text.primary` | #171717 | #3A1A10 |
| placeholder | empty | `color.text.secondary` | #525252 | #7A5A4E |
| label | — | `color.text.body` | #404040 | #3A1A10 |
| fill / value | disabled | `color.surface.inactive / color.text.disabled` | #EEEEEE / #A3A3A3 | #EDE8E5 / #8B7A72 |

## SearchField (IN)

| Part | State | Semantic token | Constitution v1.0 | Fresh Coral (active) |
|---|---|---|---|---|
| fill | default | `color.surface.functional` | #F5F5F5 | #FFF6EF |
| icon | default | `color.icon.secondary` | #525252 | #7A5A4E |
| placeholder | empty | `color.text.secondary` | #525252 | #7A5A4E |
| focus ring | focus | `color.border.focus` | #171717 | #E07048 |

## Checkbox / Radio (SL)

| Part | State | Semantic token | Constitution v1.0 | Fresh Coral (active) |
|---|---|---|---|---|
| box border | unselected | `color.border.interactive` | #737373 | #9C7F72 |
| box fill | selected | `color.selection.bg` | #171717 | #F5835B |
| check mark | selected | `color.selection.fg` | #FFFFFF | #3A1A10 |
| focus ring | focus | `color.border.focus` | #171717 | #E07048 |
| box | disabled | `color.surface.inactive` | #EEEEEE | #EDE8E5 |

## Toggle (SL)

| Part | State | Semantic token | Constitution v1.0 | Fresh Coral (active) |
|---|---|---|---|---|
| track | off | `color.border.subtle (approved neutral-300)` | #D4D4D4 | #EDE8E5 |
| track | on | `color.selection.bg` | #171717 | #F5835B |
| thumb | on · off | `color.surface.canvas` | #FFFFFF | #FFFFFF |
| focus ring | focus | `color.border.focus` | #171717 | #E07048 |

## FilterChip (SL)

| Part | State | Semantic token | Constitution v1.0 | Fresh Coral (active) |
|---|---|---|---|---|
| fill | unselected | `color.surface.functional` | #F5F5F5 | #FFF6EF |
| label | unselected | `color.text.primary` | #171717 | #3A1A10 |
| fill + border | selected | `color.selection.bg + color.selection.border` | #171717 / #171717 | #F5835B / #E07048 |
| label | selected | `color.selection.fg` | #FFFFFF | #3A1A10 |
| focus ring | focus | `color.border.focus` | #171717 | #E07048 |

## SegmentedControl (SL)

| Part | State | Semantic token | Constitution v1.0 | Fresh Coral (active) |
|---|---|---|---|---|
| container | — | `color.surface.functional` | #F5F5F5 | #FFF6EF |
| segment | selected | `color.surface.canvas + color.text.primary (approved) / color.selection.bg + fg (proposed)` | #FFFFFF / #171717 / #171717 | #FFFFFF / #3A1A10 / #F5835B |
| label | unselected | `color.text.secondary` | #525252 | #7A5A4E |

## DateSelector / TimeSlots (SL)

| Part | State | Semantic token | Constitution v1.0 | Fresh Coral (active) |
|---|---|---|---|---|
| cell | available | `color.selection.unselected-bg + color.border.interactive` | #FFFFFF / #737373 | #FFFFFF / #9C7F72 |
| cell | selected | `color.selection.bg + color.selection.border` | #171717 / #171717 | #F5835B / #E07048 |
| label | selected | `color.selection.fg` | #FFFFFF | #3A1A10 |
| cell | unavailable | `color.surface.inactive + color.text.disabled (with strike or label)` | #EEEEEE / #A3A3A3 | #EDE8E5 / #8B7A72 |
| focus ring | focus | `color.border.focus` | #171717 | #E07048 |

## StatusIndicator (CL)

| Part | State | Semantic token | Constitution v1.0 | Fresh Coral (active) |
|---|---|---|---|---|
| icon + text | confirmed | `color.feedback.success` | #21835A | #397949 |
| icon + text | pending | `color.feedback.pending` | #737373 | #86685D |
| icon + text | attention | `color.feedback.warning` | #A66A16 | #946414 |
| icon + text | cancelled / failed | `color.feedback.error` | #C53B3B | #C53B3B |
| text | routine | `color.text.status` | #262626 | #3A1A10 |

## SalonDiscoveryCard / SalonSearchResult (CL)

| Part | State | Semantic token | Constitution v1.0 | Fresh Coral (active) |
|---|---|---|---|---|
| card | — | `color.surface.canvas` | #FFFFFF | #FFFFFF |
| image placeholder | loading | `color.brand.soft (proposed) / color.surface.functional` | — / #F5F5F5 | #F8D9C4 / #FFF6EF |
| name | — | `color.text.primary` | #171717 | #3A1A10 |
| meta | — | `color.text.secondary` | #525252 | #7A5A4E |
| rating | — | `color.text.primary` | #171717 | #3A1A10 |
| divider | — | `color.border.divider` | #E5E5E5 | #EDE8E5 |

## ServiceRow / SpecialistRow (CL)

| Part | State | Semantic token | Constitution v1.0 | Fresh Coral (active) |
|---|---|---|---|---|
| row | — | `color.surface.canvas` | #FFFFFF | #FFFFFF |
| title / price | — | `color.text.primary` | #171717 | #3A1A10 |
| duration | — | `color.text.secondary` | #525252 | #7A5A4E |
| selected | selected | `color.selection.border + check icon color.icon.primary` | #171717 / #171717 | #E07048 / #3A1A10 |
| divider | — | `color.border.divider` | #E5E5E5 | #EDE8E5 |

## BookingCard (CL)

| Part | State | Semantic token | Constitution v1.0 | Fresh Coral (active) |
|---|---|---|---|---|
| card border | — | `color.border.subtle` | #D4D4D4 | #EDE8E5 |
| date/time | — | `color.text.primary` | #171717 | #3A1A10 |
| status | — | `StatusIndicator tokens` | — | — |
| action | — | `Button · Text` | — | — |

## PriceSummary (CL)

| Part | State | Semantic token | Constitution v1.0 | Fresh Coral (active) |
|---|---|---|---|---|
| line items | — | `color.text.body` | #404040 | #3A1A10 |
| total | — | `color.text.primary` | #171717 | #3A1A10 |
| discount | — | `color.text.primary (never success green)` | #171717 | #3A1A10 |
| divider | — | `color.border.divider` | #E5E5E5 | #EDE8E5 |

## ReviewRow / NotificationRow / SettingsRow (CL)

| Part | State | Semantic token | Constitution v1.0 | Fresh Coral (active) |
|---|---|---|---|---|
| title | — | `color.text.primary` | #171717 | #3A1A10 |
| meta | — | `color.text.muted` | #737373 | #86685D |
| unread dot | unread | `color.brand.primary (proposed) / color.text.primary (approved), plus weight (U-N4)` | — / #171717 | #F5835B / #3A1A10 |
| chevron | — | `color.icon.secondary` | #525252 | #7A5A4E |
| destructive row | — | `color.feedback.error` | #C53B3B | #C53B3B |

## Header (NV)

| Part | State | Semantic token | Constitution v1.0 | Fresh Coral (active) |
|---|---|---|---|---|
| background | — | `color.nav.bg` | #FFFFFF | #FFFFFF |
| title | — | `color.text.primary` | #171717 | #3A1A10 |
| icons | — | `color.icon.primary` | #171717 | #3A1A10 |
| divider | scrolled | `color.border.divider` | #E5E5E5 | #EDE8E5 |

## BottomNav (NV)

| Part | State | Semantic token | Constitution v1.0 | Fresh Coral (active) |
|---|---|---|---|---|
| background | — | `color.nav.bg` | #FFFFFF | #FFFFFF |
| item | active | `color.nav.active + weight 600` | #171717 | #BB4E24 |
| item | inactive | `color.nav.inactive` | #525252 | #7A5A4E |
| top divider | — | `color.border.divider` | #E5E5E5 | #EDE8E5 |

## BookingFooter (NV)

| Part | State | Semantic token | Constitution v1.0 | Fresh Coral (active) |
|---|---|---|---|---|
| background | — | `color.surface.canvas` | #FFFFFF | #FFFFFF |
| price | — | `color.text.primary` | #171717 | #3A1A10 |
| action | — | `Button · Primary` | — | — |
| top divider | — | `color.border.divider` | #E5E5E5 | #EDE8E5 |

## BottomSheet / Dialog / Popover (OV)

| Part | State | Semantic token | Constitution v1.0 | Fresh Coral (active) |
|---|---|---|---|---|
| surface | — | `color.surface.canvas` | #FFFFFF | #FFFFFF |
| scrim | — | `color.surface.scrim` | rgba(0, 0, 0, 0.40) | rgba(0, 0, 0, 0.40) |
| handle | — | `color.border.subtle` | #D4D4D4 | #EDE8E5 |
| title | — | `color.text.primary` | #171717 | #3A1A10 |
| body | — | `color.text.body` | #404040 | #3A1A10 |

## Toast (OV)

| Part | State | Semantic token | Constitution v1.0 | Fresh Coral (active) |
|---|---|---|---|---|
| surface | — | `color.surface.toast` | #262626 | #262626 |
| text | — | `color.text.inverse` | #FFFFFF | #FFFFFF |
| action | — | `color.text.inverse (underlined)` | #FFFFFF | #FFFFFF |

## SystemStates (skeleton · empty · error)

| Part | State | Semantic token | Constitution v1.0 | Fresh Coral (active) |
|---|---|---|---|---|
| skeleton | loading | `color.border.divider / color.surface.inactive` | #E5E5E5 / #EEEEEE | #EDE8E5 / #EDE8E5 |
| empty icon | empty | `color.icon.secondary` | #525252 | #7A5A4E |
| error message | error | `color.text.body + error icon color.feedback.error` | #404040 / #C53B3B | #3A1A10 / #C53B3B |
| retry | error | `Button · Secondary` | — | — |

## Component token index (97)

| CSS variable | References |
|---|---|
| `--c-button-primary-fill-default` | `color.action.primary.bg` |
| `--c-button-primary-fill-hover` | `color.action.primary.bg-hover` |
| `--c-button-primary-fill-pressed` | `color.action.primary.bg-pressed` |
| `--c-button-primary-label-icon-default-hover-pressed` | `color.text.on-action` |
| `--c-button-primary-focus-ring-focus` | `color.border.focus` |
| `--c-button-primary-fill-disabled` | `color.action.disabled.bg` |
| `--c-button-primary-label-disabled` | `color.action.disabled.fg` |
| `--c-button-secondary-fill-default` | `color.action.secondary.bg` |
| `--c-button-secondary-border-default` | `color.border.interactive` |
| `--c-button-secondary-label-default` | `color.text.primary` |
| `--c-button-secondary-fill-pressed` | `color.action.secondary.bg-pressed` |
| `--c-button-secondary-focus-ring-focus` | `color.border.focus` |
| `--c-button-secondary-spinner-loading` | `color.text.primary` |
| `--c-button-tertiary-fill-default` | `color.action.tertiary.bg` |
| `--c-button-tertiary-label-default` | `color.text.primary` |
| `--c-button-tertiary-fill-pressed` | `color.action.tertiary.bg-pressed` |
| `--c-button-tertiary-focus-ring-focus` | `color.border.focus` |
| `--c-button-tertiary-label-disabled` | `color.action.disabled.fg` |
| `--c-button-text-label-default` | `color.action.text.fg` |
| `--c-button-text-label-underline-pressed` | `color.action.text.fg` |
| `--c-button-text-focus-ring-focus` | `color.border.focus` |
| `--c-button-text-label-disabled` | `color.action.disabled.fg` |
| `--c-button-icon-icon-default` | `color.icon.primary` |
| `--c-button-icon-fill-pressed` | `color.action.secondary.bg-pressed` |
| `--c-button-icon-focus-ring-focus` | `color.border.focus` |
| `--c-button-icon-icon-disabled` | `color.icon.disabled` |
| `--c-button-destructive-fill-default` | `color.action.destructive.bg` |
| `--c-button-destructive-label-default` | `color.text.inverse` |
| `--c-button-destructive-fill-pressed` | `color.action.destructive.bg-pressed` |
| `--c-button-destructive-focus-ring-focus` | `color.border.focus` |
| `--c-textfield-phonefield-otp-fill-default` | `color.surface.canvas` |
| `--c-textfield-phonefield-otp-border-default` | `color.border.interactive` |
| `--c-textfield-phonefield-otp-border-focus` | `color.border.focus` |
| `--c-textfield-phonefield-otp-value-filled` | `color.text.primary` |
| `--c-textfield-phonefield-otp-placeholder-empty` | `color.text.secondary` |
| `--c-textfield-phonefield-otp-label` | `color.text.body` |
| `--c-searchfield-fill-default` | `color.surface.functional` |
| `--c-searchfield-icon-default` | `color.icon.secondary` |
| `--c-searchfield-placeholder-empty` | `color.text.secondary` |
| `--c-searchfield-focus-ring-focus` | `color.border.focus` |
| `--c-checkbox-radio-box-border-unselected` | `color.border.interactive` |
| `--c-checkbox-radio-box-fill-selected` | `color.selection.bg` |
| `--c-checkbox-radio-check-mark-selected` | `color.selection.fg` |
| `--c-checkbox-radio-focus-ring-focus` | `color.border.focus` |
| `--c-checkbox-radio-box-disabled` | `color.surface.inactive` |
| `--c-toggle-track-on` | `color.selection.bg` |
| `--c-toggle-thumb-on-off` | `color.surface.canvas` |
| `--c-toggle-focus-ring-focus` | `color.border.focus` |
| `--c-filterchip-fill-unselected` | `color.surface.functional` |
| `--c-filterchip-label-unselected` | `color.text.primary` |
| `--c-filterchip-label-selected` | `color.selection.fg` |
| `--c-filterchip-focus-ring-focus` | `color.border.focus` |
| `--c-segmentedcontrol-container` | `color.surface.functional` |
| `--c-segmentedcontrol-label-unselected` | `color.text.secondary` |
| `--c-dateselector-timeslots-label-selected` | `color.selection.fg` |
| `--c-dateselector-timeslots-focus-ring-focus` | `color.border.focus` |
| `--c-statusindicator-icon-text-confirmed` | `color.feedback.success` |
| `--c-statusindicator-icon-text-pending` | `color.feedback.pending` |
| `--c-statusindicator-icon-text-attention` | `color.feedback.warning` |
| `--c-statusindicator-icon-text-cancelled-failed` | `color.feedback.error` |
| `--c-statusindicator-text-routine` | `color.text.status` |
| `--c-salondiscoverycard-salonsearchresult-card` | `color.surface.canvas` |
| `--c-salondiscoverycard-salonsearchresult-name` | `color.text.primary` |
| `--c-salondiscoverycard-salonsearchresult-meta` | `color.text.secondary` |
| `--c-salondiscoverycard-salonsearchresult-rating` | `color.text.primary` |
| `--c-salondiscoverycard-salonsearchresult-divider` | `color.border.divider` |
| `--c-servicerow-specialistrow-row` | `color.surface.canvas` |
| `--c-servicerow-specialistrow-title-price` | `color.text.primary` |
| `--c-servicerow-specialistrow-duration` | `color.text.secondary` |
| `--c-servicerow-specialistrow-divider` | `color.border.divider` |
| `--c-bookingcard-card-border` | `color.border.subtle` |
| `--c-bookingcard-date-time` | `color.text.primary` |
| `--c-pricesummary-line-items` | `color.text.body` |
| `--c-pricesummary-total` | `color.text.primary` |
| `--c-pricesummary-divider` | `color.border.divider` |
| `--c-reviewrow-notificationrow-settingsrow-title` | `color.text.primary` |
| `--c-reviewrow-notificationrow-settingsrow-meta` | `color.text.muted` |
| `--c-reviewrow-notificationrow-settingsrow-chevron` | `color.icon.secondary` |
| `--c-reviewrow-notificationrow-settingsrow-destructive-row` | `color.feedback.error` |
| `--c-header-background` | `color.nav.bg` |
| `--c-header-title` | `color.text.primary` |
| `--c-header-icons` | `color.icon.primary` |
| `--c-header-divider-scrolled` | `color.border.divider` |
| `--c-bottomnav-background` | `color.nav.bg` |
| `--c-bottomnav-item-inactive` | `color.nav.inactive` |
| `--c-bottomnav-top-divider` | `color.border.divider` |
| `--c-bookingfooter-background` | `color.surface.canvas` |
| `--c-bookingfooter-price` | `color.text.primary` |
| `--c-bookingfooter-top-divider` | `color.border.divider` |
| `--c-bottomsheet-dialog-popover-surface` | `color.surface.canvas` |
| `--c-bottomsheet-dialog-popover-scrim` | `color.surface.scrim` |
| `--c-bottomsheet-dialog-popover-handle` | `color.border.subtle` |
| `--c-bottomsheet-dialog-popover-title` | `color.text.primary` |
| `--c-bottomsheet-dialog-popover-body` | `color.text.body` |
| `--c-toast-surface` | `color.surface.toast` |
| `--c-toast-text` | `color.text.inverse` |
| `--c-systemstates-empty-icon-empty` | `color.icon.secondary` |
