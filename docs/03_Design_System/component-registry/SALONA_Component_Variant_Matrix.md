# SALONA Component Variant Matrix

Version 1.0.0, 2026-12-14. Subject to final product owner approval.
Registry REG-04. References: Ch05 (51 components), Ch06, Ch07, Ch08, Ch10 · REG-01 Colour v1.1.0 (approved) · REG-02 Typography v1.0.0 (pending) · REG-03 Tokens v1.0.0 (pending).
Application implementation and test evidence: **not available** (CM-D02). Design Center demos are reference renderings only.

| ID | Component | Variants | Sizes | Required properties | Optional properties | Restricted combinations |
|---|---|---|---|---|---|---|
| BT-01 | Primary button | BT-01 | sm 32, md 40, primary 48, lg 52 (exceptional) | label | variant, size, width, leadingIcon, trailingIcon, disabled, loading, accessibleLabel, onPress | Full width only in focused tasks; never repeated per list item; lg 52 exceptional only |
| BT-02 | Secondary button | BT-02 | sm 32, md 40, primary 48, lg 52 (exceptional) | label | variant, size, width, leadingIcon, trailingIcon, disabled, loading, accessibleLabel, onPress | — |
| BT-03 | Tertiary button | BT-03 | sm 32, md 40, primary 48, lg 52 (exceptional) | label | variant, size, width, leadingIcon, trailingIcon, disabled, loading, accessibleLabel, onPress | — |
| BT-04 | Text action | BT-04 | content-driven, 48 interaction area | label | variant, size, width, leadingIcon, trailingIcon, disabled, loading, accessibleLabel, onPress | No fill, no size variants |
| BT-05 | Destructive button | BT-05 | sm 32, md 40, primary 48, lg 52 (exceptional) | label | variant, size, width, leadingIcon, trailingIcon, disabled, loading, accessibleLabel, onPress | — |
| BT-06 | Destructive text action | BT-06 | content-driven, 48 interaction area | label | variant, size, width, leadingIcon, trailingIcon, disabled, loading, accessibleLabel, onPress | Entry point only; confirmation uses BT-05 in OV-03 |
| BT-07 | Icon action | BT-07 | 32 visual (favourite), 32–36 (share), 48 interaction area | label | variant, size, width, leadingIcon, trailingIcon, disabled, loading, accessibleLabel, onPress | Icon only with accessible name; 48 interaction area |
| IN-01 | Standard text input | standard | compact 40, standard 48, comfortable 52 | label, value | placeholder, helper, error, size, state, required, inputMode, autoComplete, onChange, onBlur | — |
| IN-02 | Search input | search | 44 | label, value | placeholder, helper, error, size, state, required, inputMode, autoComplete, onChange, onBlur | No external label required if accessible name exists |
| IN-03 | Phone number input | +966 default | compact 40, standard 48, comfortable 52 | label, value | placeholder, helper, error, size, state, required, inputMode, autoComplete, onChange, onBlur | — |
| IN-04 | OTP input | one logical input with visual segments | compact 40, standard 48, comfortable 52 | label, value | placeholder, helper, error, size, state, required, inputMode, autoComplete, onChange, onBlur | Always LTR; one logical input |
| IN-05 | Email input | email | compact 40, standard 48, comfortable 52 | label, value | placeholder, helper, error, size, state, required, inputMode, autoComplete, onChange, onBlur | — |
| IN-06 | Numeric input | numeric, decimal | compact 40, standard 48, comfortable 52 | label, value | placeholder, helper, error, size, state, required, inputMode, autoComplete, onChange, onBlur | — |
| IN-07 | Multiline text input | multiline | min 96, grows | label, value | placeholder, helper, error, size, state, required, inputMode, autoComplete, onChange, onBlur | — |
| IN-08 | Selection field | opens bottom sheet, searchable | compact 40, standard 48, comfortable 52 | label, value | placeholder, helper, error, size, state, required, inputMode, autoComplete, onChange, onBlur | — |
| IN-09 | Date input | date tiles, calendar view (proposed) | compact 40, standard 48, comfortable 52 | label, value | placeholder, helper, error, size, state, required, inputMode, autoComplete, onChange, onBlur | — |
| IN-10 | Time input | slot grid | compact 40, standard 48, comfortable 52 | label, value | placeholder, helper, error, size, state, required, inputMode, autoComplete, onChange, onBlur | — |
| IN-11 | Checkbox and radio input | — | compact 40, standard 48, comfortable 52 | label, value | placeholder, helper, error, size, state, required, inputMode, autoComplete, onChange, onBlur | — |
| IN-12 | File and image input | image upload | compact 40, standard 48, comfortable 52 | label, value | placeholder, helper, error, size, state, required, inputMode, autoComplete, onChange, onBlur | — |
| CL-01 | Salon discovery card | grid item | — | data | onPress | — |
| CL-02 | Salon search result | row | — | data | onPress | — |
| CL-03 | Service row | text-only, image-supported, fixed price, starting price, estimated range, consultation | — | data | onPress | Image variant only where appearance affects choice; never all rows |
| CL-04 | Service category | open section | — | data | onPress | — |
| CL-05 | Specialist row | selectable, informational | — | data | onPress | — |
| CL-06 | Specialist gallery item | portrait | — | data | onPress | — |
| CL-07 | Upcoming booking card | upcoming | — | data | onPress | — |
| CL-08 | Previous booking row | previous | 64–80 | data | onPress | — |
| CL-09 | Review row | preview, expanded | — | data | onPress | — |
| CL-10 | Notification row | read, unread (non-colour marker) | — | data | onPress | — |
| CL-11 | Settings row | navigation, toggle, value | — | data | onPress | — |
| CL-12 | Pricing summary | fixed, estimated total, with adjustment | — | data | onPress | — |
| CL-13 | Promotional card | image, brand | — | data | onPress | Verified offers only |
| CL-14 | Contextual information container | information, warning, error (critical) | — | data | onPress | — |
| CL-15 | Selection card | single (radio), multiple (check) | — | data | onPress | — |
| SL-01 | Filter chip | filter | 32, 36 comfortable | label | selected, disabled, onChange | — |
| SL-02 | Selected chip | selected | — | label | selected, disabled, onChange | Must show a check mark (REG-01 rule) |
| SL-03 | Removable chip | removable | — | label | selected, disabled, onChange | — |
| SL-04 | Status indicator | confirmed, pending confirmation, completed, cancelled, requires action, failed, unavailable, unknown | — | status, label | — | — |
| SL-05 | Numerical badge | 1–99, 99+ | — | count | — | — |
| SL-06 | Checkbox | single, group | — | label | selected, disabled, onChange | — |
| SL-07 | Radio button | group | — | label | selected, disabled, onChange | — |
| SL-08 | Toggle | with persistent label | — | label | selected, disabled, onChange | Never for bookings, charges or legal consent |
| SL-09 | Segmented control | 2–4 segments | — | label | selected, disabled, onChange | 2–4 segments; change pattern if labels are long |
| SL-10 | Selection tile | date tile, time slot, service selection indicator | — | label | selected, disabled, onChange | Selected ≠ reserved |
| OV-01 | Inline expansion | — | — | open, title | onClose, children | — |
| OV-02 | Bottom sheet | compact 25–40%, medium 40–70%, expanded 70–90%, full height | — | open, title | onClose, children | One sheet at a time; drag handle only if draggable |
| OV-03 | Modal dialog | confirmation, destructive confirmation | — | open, title | onClose, children | Not for submitting a reviewed booking |
| OV-04 | Popover | menu | — | open, title | onClose, children | — |
| OV-05 | Toast | text, with icon 16 | — | open, title | onClose, children | Never the only place for essential information |
| OV-06 | Snackbar | with action | — | open, title | onClose, children | Undo only for reversible actions |
| OV-07 | Full-screen modal | gallery, image preview, map | — | open, title | onClose, children | — |
| CR-FD-01 | Icon | standalone, neutral container, outlined container, selected (filled) | — | — | — | — |
| CR-FD-02 | Divider | full, inset | — | — | — | — |
| CR-TX-01 | Sticky booking action | with total, estimated total (labelled) | — | — | — | — |
| CR-TX-02 | Price display | fixed, starting from, estimated range, consultation, additional charge, discount | — | — | — | — |
| CR-CT-01 | Rating summary | value + count, no reviews | — | — | — | — |
| CR-NV-01 | Header | HD-01 Home, HD-02 Primary destination, HD-03 Child, HD-04 Contextual, HD-05 Focused task | — | — | — | — |
| CR-NV-02 | Bottom navigation | PN-01 الرئيسية, PN-02 استكشاف, PN-03 حجوزاتي, PN-04 حسابي | — | — | — | — |
| CR-NV-03 | Back action | back (mirrors), close (does not mirror) | — | — | — | — |
| LD-01 | Inline loading indicator | Inline loading indicator | — | — | — | — |
| LD-02 | Button loading indicator | Button loading indicator | — | — | — | — |
| LD-03 | Text skeleton | Text skeleton | — | — | — | — |
| LD-04 | Image skeleton | Image skeleton | — | — | — | — |
| LD-05 | List skeleton | List skeleton | — | — | — | — |
| LD-06 | Determinate progress indicator | Determinate progress indicator | — | — | — | — |
| CR-SS-01 | Empty state | ES-01 First use, ES-02 Collection, ES-03 Search, ES-04 Filter, ES-05 Availability, ES-06 Supporting content, ES-07 Completed | — | — | — | — |
| CR-SS-02 | Error and recovery state | EP-01 Inline, EP-02 Section, EP-03 Screen | — | — | — | — |
| CR-SS-03 | Unknown outcome | checking, could not verify | — | — | — | — |
| CR-SS-04 | Dedicated outcome | confirmed, request submitted | — | — | — | — |
| SH-01 | Root screen template | SH-01 | — | — | — | — |
| SH-02 | Collection screen template | SH-02 | — | — | — | — |
| SH-03 | Entity screen template | SH-03 | — | — | — | — |
| SH-04 | Task screen template | SH-04 | — | — | — | — |
| SH-05 | Outcome screen template | SH-05 | — | — | — | — |
| SH-06 | Supporting screen template | SH-06 | — | — | — | — |

The button size × variant combinations allowed: BT-01/02/03/05 in sm, md, primary, lg; BT-04/06 content-driven; BT-07 icon 32 visual. Destructive (BT-05) at primary 48 for delete account (Ch05 §3.5).
