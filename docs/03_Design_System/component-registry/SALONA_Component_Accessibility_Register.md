# SALONA Component Accessibility Register

Version 1.0.0, 2026-12-14. Subject to final product owner approval.
Registry REG-04. References: Ch05 (51 components), Ch06, Ch07, Ch08, Ch10 · REG-01 Colour v1.1.0 (approved) · REG-02 Typography v1.0.0 (pending) · REG-03 Tokens v1.0.0 (pending).
Application implementation and test evidence: **not available** (CM-D02). Design Center demos are reference renderings only.

Baseline: WCAG 2.2 AA (Ch08). Interaction area 48 CSS px web, 44pt iOS, 48dp Android, separate from visible size. Text scales to 200% (heights are minimums). Reduced motion sets transitions to 0ms. Colour is never the only signal; selected states need a check mark. **Status for every row: Not tested against an implementation.**

| ID | Role | Accessible name | Keyboard and focus | Interaction area | Notes | Test status |
|---|---|---|---|---|---|---|
| BT-01 | button | Visible label | Enter and Space activate; Tab focus; focus ring 2px + 2px offset | 48 (visible smaller) |  | Not tested |
| BT-02 | button | Visible label | Enter and Space activate; Tab focus; focus ring 2px + 2px offset | 48 (visible smaller) |  | Not tested |
| BT-03 | button | Visible label | Enter and Space activate; Tab focus; focus ring 2px + 2px offset | 48 (visible smaller) |  | Not tested |
| BT-04 | button | Visible label | Enter and Space activate; Tab focus; focus ring 2px + 2px offset | 48 (visible smaller) |  | Not tested |
| BT-05 | button | Visible label | Enter and Space activate; Tab focus; focus ring 2px + 2px offset | 48 (visible smaller) |  | Not tested |
| BT-06 | button | Visible label | Enter and Space activate; Tab focus; focus ring 2px + 2px offset | 48 (visible smaller) |  | Not tested |
| BT-07 | button | Visible label; icon-only needs aria-label | Enter and Space activate; Tab focus; focus ring 2px + 2px offset | 48 (visible smaller) |  | Not tested |
| IN-01 | textbox | Visible label | Tab focus; native editing; errors linked with aria-describedby; aria-invalid on error | ≥48 by height |  | Not tested |
| IN-02 | searchbox | Visible label | Tab focus; native editing; errors linked with aria-describedby; aria-invalid on error | ≥48 by height |  | Not tested |
| IN-03 | textbox | Heading or visible text | Tab focus; native editing; errors linked with aria-describedby; aria-invalid on error | ≥48 by height |  | Not tested |
| IN-04 | textbox | Heading or visible text | Tab focus; native editing; errors linked with aria-describedby; aria-invalid on error | ≥48 by height |  | Not tested |
| IN-05 | textbox | Visible label | Tab focus; native editing; errors linked with aria-describedby; aria-invalid on error | ≥48 by height |  | Not tested |
| IN-06 | textbox | Visible label | Tab focus; native editing; errors linked with aria-describedby; aria-invalid on error | ≥48 by height |  | Not tested |
| IN-07 | textbox | Visible label | Tab focus; native editing; errors linked with aria-describedby; aria-invalid on error | ≥48 by height |  | Not tested |
| IN-08 | button (opens OV-02 listbox) | Visible label | Tab focus; native editing; errors linked with aria-describedby; aria-invalid on error | ≥48 by height |  | Not tested |
| IN-09 | radiogroup of dates | Visible label | Tab focus; native editing; errors linked with aria-describedby; aria-invalid on error | ≥48 by height |  | Not tested |
| IN-10 | radiogroup of times | Visible label | Tab focus; native editing; errors linked with aria-describedby; aria-invalid on error | ≥48 by height |  | Not tested |
| IN-11 | group / radiogroup | Visible label | Tab focus; native editing; errors linked with aria-describedby; aria-invalid on error | ≥48 by height |  | Not tested |
| IN-12 | textbox | Visible label | Tab focus; native editing; errors linked with aria-describedby; aria-invalid on error | ≥48 by height |  | Not tested |
| CL-01 | article or listitem | Heading or visible text | Whole item is one link or button where it opens a destination; inner actions separately focusable | ≥48 by height |  | Not tested |
| CL-02 | article or listitem | Heading or visible text | Whole item is one link or button where it opens a destination; inner actions separately focusable | ≥48 by height |  | Not tested |
| CL-03 | listitem with toggle button (aria-pressed) | Heading or visible text | Whole item is one link or button where it opens a destination; inner actions separately focusable | 48 (visible smaller) |  | Not tested |
| CL-04 | heading + list | Heading or visible text | Whole item is one link or button where it opens a destination; inner actions separately focusable | ≥48 by height |  | Not tested |
| CL-05 | radio | Visible label | Whole item is one link or button where it opens a destination; inner actions separately focusable | ≥48 by height |  | Not tested |
| CL-06 | article or listitem | Heading or visible text | Whole item is one link or button where it opens a destination; inner actions separately focusable | ≥48 by height |  | Not tested |
| CL-07 | article or listitem | Heading or visible text | Whole item is one link or button where it opens a destination; inner actions separately focusable | ≥48 by height |  | Not tested |
| CL-08 | article or listitem | Heading or visible text | Whole item is one link or button where it opens a destination; inner actions separately focusable | ≥48 by height |  | Not tested |
| CL-09 | article or listitem | Heading or visible text | Whole item is one link or button where it opens a destination; inner actions separately focusable | ≥48 by height |  | Not tested |
| CL-10 | article or listitem | Heading or visible text | Whole item is one link or button where it opens a destination; inner actions separately focusable | ≥48 by height |  | Not tested |
| CL-11 | link or button | Heading or visible text | Whole item is one link or button where it opens a destination; inner actions separately focusable | ≥48 by height |  | Not tested |
| CL-12 | article or listitem | Heading or visible text | Whole item is one link or button where it opens a destination; inner actions separately focusable | ≥48 by height |  | Not tested |
| CL-13 | article or listitem | Heading or visible text | Whole item is one link or button where it opens a destination; inner actions separately focusable | ≥48 by height |  | Not tested |
| CL-14 | note or alert (critical) | Heading or visible text | Whole item is one link or button where it opens a destination; inner actions separately focusable | ≥48 by height |  | Not tested |
| CL-15 | radio or checkbox | Visible label | Whole item is one link or button where it opens a destination; inner actions separately focusable | ≥48 by height |  | Not tested |
| SL-01 | button (aria-pressed) | Visible label | Space toggles; arrows move within radio groups and segmented controls | 48 (visible smaller) |  | Not tested |
| SL-02 | button (aria-pressed=true) | Visible label | Space toggles; arrows move within radio groups and segmented controls | 48 (visible smaller) |  | Not tested |
| SL-03 | button with 'remove' accessible name | Visible label | Space toggles; arrows move within radio groups and segmented controls | ≥48 by height |  | Not tested |
| SL-04 | status text (not interactive) | Heading or visible text | Not focusable | n/a |  | Not tested |
| SL-05 | text with full count in accessible name | Heading or visible text | Not focusable | n/a |  | Not tested |
| SL-06 | checkbox | Visible label | Space toggles; arrows move within radio groups and segmented controls | 48 (visible smaller) |  | Not tested |
| SL-07 | radio in radiogroup | Visible label | Space toggles; arrows move within radio groups and segmented controls | 48 (visible smaller) |  | Not tested |
| SL-08 | switch | Visible label | Space toggles; arrows move within radio groups and segmented controls | ≥48 by height |  | Not tested |
| SL-09 | tablist (views) or radiogroup | Heading or visible text | Space toggles; arrows move within radio groups and segmented controls | ≥48 by height |  | Not tested |
| SL-10 | radio | Visible label | Space toggles; arrows move within radio groups and segmented controls | ≥48 by height |  | Not tested |
| OV-01 | button with aria-expanded + region | Heading or visible text | Focus moves in, is contained and returns on close; Escape closes where dismissal is safe (Ch05 §10.3) | ≥48 by height | Modal focus rules (Ch05 §10.3) | Not tested |
| OV-02 | dialog (aria-modal) | Heading or visible text | Focus moves in, is contained and returns on close; Escape closes where dismissal is safe (Ch05 §10.3) | ≥48 by height | Modal focus rules (Ch05 §10.3) | Not tested |
| OV-03 | alertdialog | Heading or visible text | Focus moves in, is contained and returns on close; Escape closes where dismissal is safe (Ch05 §10.3) | ≥48 by height | Modal focus rules (Ch05 §10.3) | Not tested |
| OV-04 | menu | Heading or visible text | Arrows move, Enter selects, Escape closes, focus returns to trigger | ≥48 by height | Modal focus rules (Ch05 §10.3) | Not tested |
| OV-05 | status (polite live region) | Heading or visible text | Not focused automatically | ≥48 by height | Modal focus rules (Ch05 §10.3) | Not tested |
| OV-06 | status with button | Heading or visible text | Focus moves in, is contained and returns on close; Escape closes where dismissal is safe (Ch05 §10.3) | ≥48 by height | Modal focus rules (Ch05 §10.3) | Not tested |
| OV-07 | dialog | Heading or visible text | Focus moves in, is contained and returns on close; Escape closes where dismissal is safe (Ch05 §10.3) | ≥48 by height | Modal focus rules (Ch05 §10.3) | Not tested |
| CR-FD-01 | img with name, or aria-hidden when decorative | Heading or visible text | Not focusable | n/a |  | Not tested |
| CR-FD-02 | separator or presentation | Heading or visible text | Not focusable | n/a |  | Not tested |
| CR-TX-01 | region with heading | Heading or visible text | In normal tab order after content | ≥48 by height |  | Not tested |
| CR-TX-02 | text | Heading or visible text | Not focusable | n/a |  | Not tested |
| CR-CT-01 | text with full accessible phrase | Heading or visible text | Not focusable | n/a |  | Not tested |
| CR-NV-01 | banner with heading level 1 | Heading or visible text | Back is first in focus order | ≥48 by height |  | Not tested |
| CR-NV-02 | navigation with links; aria-current on selected | Heading or visible text | Tab through items | ≥48 by height |  | Not tested |
| CR-NV-03 | button 'رجوع' | Heading or visible text; icon-only needs aria-label | Enter/Space | 48 (visible smaller) |  | Not tested |
| LD-01 | status / progressbar (LD-06) / aria-busy on region | Heading or visible text | Not focusable | n/a |  | Not tested |
| LD-02 | status / progressbar (LD-06) / aria-busy on region | Heading or visible text | Not focusable | n/a |  | Not tested |
| LD-03 | status / progressbar (LD-06) / aria-busy on region | Heading or visible text | Not focusable | n/a |  | Not tested |
| LD-04 | status / progressbar (LD-06) / aria-busy on region | Heading or visible text | Not focusable | n/a |  | Not tested |
| LD-05 | status / progressbar (LD-06) / aria-busy on region | Heading or visible text | Not focusable | n/a |  | Not tested |
| LD-06 | status / progressbar (LD-06) / aria-busy on region | Heading or visible text | Not focusable | n/a |  | Not tested |
| CR-SS-01 | region with heading | Heading or visible text | Action button focusable | ≥48 by height |  | Not tested |
| CR-SS-02 | alert (blocking) or status | Heading or visible text | Retry focusable | ≥48 by height |  | Not tested |
| CR-SS-03 | status | Heading or visible text | 'عرض حجوزاتي' focusable | ≥48 by height |  | Not tested |
| CR-SS-04 | main with heading | Heading or visible text | Focus on heading | ≥48 by height |  | Not tested |
| SH-01 | main | Heading or visible text | Skip to content; heading order | ≥48 by height |  | Not tested |
| SH-02 | main | Heading or visible text | Skip to content; heading order | ≥48 by height |  | Not tested |
| SH-03 | main | Heading or visible text | Skip to content; heading order | ≥48 by height |  | Not tested |
| SH-04 | main | Heading or visible text | Skip to content; heading order | ≥48 by height |  | Not tested |
| SH-05 | main | Heading or visible text | Skip to content; heading order | ≥48 by height |  | Not tested |
| SH-06 | main | Heading or visible text | Skip to content; heading order | ≥48 by height |  | Not tested |
