# Unresolved requirements and internal inconsistencies

This lists what the Design Center must show as **unresolved** and must not fill in. Built 2026-12-14 from Module 00, Chapters 01–10.

## A. Design values the constitution leaves open
| ID | Item | Source | Needed from |
|---|---|---|---|
| U-B1 | Brand HEX values (brand.primary / strong / soft / subtle / on-primary) | Ch02 §3.5, §17.1; Ch08 §23.2 "existing approved palette retained" | The existing Salona brand palette |
| U-B2 | Brand foreground/background pairings | Ch02 §17.1 | Contrast check once U-B1 is known |
| U-B3 | Brand-coloured primary button variant | Ch02 §4.5; Ch05 §19.1 | Approved brand tokens |
| U-C1 | Semantic colour pairings (success/warning/error on actual surfaces) | Ch02 §4.2, §17.1 | Contrast verification |
| U-C2 | Strong semantic alert surface tokens (Level 03) | Ch02 §17.1 "define when required" | Product decision |
| U-C3 | Dark mode | Ch02 §17.1 "not established"; VI-S10 | Product decision |
| U-I1 | Image file-size budgets | Ch02 §9.11 | Performance testing |
| U-L1 | All Ch04 layout tokens (spacing, margins, grid, breakpoints, max widths) | Ch04 header + §24, status **Proposed** | Tina: approve or amend Ch04 |
| U-M1 | Haptic feedback values | Ch07 §20.3 | Device validation |
| U-S1 | Official Saudi riyal symbol asset/glyph | Ch03 §13.1; Ch08 §23.3 | Official asset (fallback ر.س / SAR approved) |
| U-A1 | OTP length, expiry and resend policy | Ch05 §19.1; Ch07 §20.3 | Authentication specification |
| U-N1 | Final screen IDs and routes (SCR-*) | Ch06 §4.8, §16.2 | Existing codebase |
| U-N2 | Component implementation names (Salona*) and APIs | Ch05 §11.1, §19.1 | Existing codebase |
| U-N3 | Bottom-nav selected indicator beyond colour + weight 600 (bar, pill or none) | Ch06 §3.5 | Product decision; reference shows colour + weight only |
| U-N4 | Unread notification indicator form (dot size, placement) | Ch05 §5.10 "not colour alone" | Product decision; reference shows weight + 8px dot as illustrative |

## B. Inconsistencies between chapters (documented, not silently resolved)
| ID | Issue | Resolution used in the reference |
|---|---|---|
| U-T1 | Ch05 and Ch06 reference `--font-size-small-label`, and Ch07 references `--font-size-content-heading`. Ch03 §25.2 defines these as `--font-size-small` and `--font-size-content-title`. | Both names are aliased to the Ch03 tokens. The final name needs a decision. |
| U-T2 | Button heights: Ch04 §20 gives small 36 and standard 44. Ch05 §12 gives sm 32 and md 40. | Ch05 §12.1 says its values supersede Ch04, so Ch05 is used. No decision is needed, only noted. |
| U-T3 | Standard icon: Ch01 §7.2 gives 20–24, Ch04 §11.2 gives 20 (24 for navigation), and Ch05 gives md 20 and lg 24. | Ch05 tokens are used. |
| U-T4 | Search field: 44–48 in Ch01 and Ch04, fixed at 44 in Ch05 §12. | Ch05 is used. |
| U-T5 | Ch03 header reads "Consolidated design reference" instead of "Approved". | Treated as approved unless Tina says otherwise. |
| U-C4 | Ch08 §8.4 lists #A66A16 (warning) at 4.50:1 on white, but the exact WCAG value is **4.47:1**, just under the 4.5:1 text minimum. Ch08 §8.4 says exact unrounded values decide pass/fail. (#21835A is 4.71, not 4.66; it still passes.) | Warning colour is used for icons and large text only. Body-size warning text uses #262626 with a warning icon. Needs a decision: keep, or darken the warning HEX. |
| U-T7 | Ch02 §4.4 maps booking status Pending to warning; Ch07 §9.5 says routine pending stays neutral and must not look like a warning. | Ch07 is used (later, more specific chapter). Needs confirmation. |
| U-T6 | Ch07 skeleton tokens use literal HEX values. | They are mapped to the identical neutral primitives (#E5E5E5 = neutral-200, #EEEEEE = neutral-150). |

## C. Implementation validation (no design decision needed, but the Design Center must not claim these are verified)
- IBM Plex rendering and fallback, and Arabic shaping (Ch03 §33)
- RTL on native platforms (Ch08 §23.3)
- Contrast of all production combinations (Ch02, Ch05, Ch08)
- Touch target implementation (Ch05 §19.1)
- Icon stroke legibility at 1.75 (Ch05)
- Motion durations and reduced motion (Ch07 §20.3)
- Booking lifecycle mapping, transaction reconciliation and duplicate protection (Ch06 §16.2, Ch07 §20.3)
- Search and ranking, filters, pricing calculations, cancellation deadlines (Ch09 §27.3)
- Accessibility audit (Ch08, Ch10 §46)

## D. Conflicts with the existing app
Not assessed yet. The location of the app hasn't been provided.

## E. Colour decisions (Master Colour Registry v1.0.0, 2026-12-14)
D-01 to D-16 are in `../colour-registry/SALONA_Colour_Decision_Register.md`. None has been taken.
