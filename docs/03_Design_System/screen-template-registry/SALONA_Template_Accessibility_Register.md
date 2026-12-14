# SALONA Template Accessibility Register

Version 1.0.0, 2026-12-14. Registry REG-05. Subject to final product owner approval.
References: Ch01 §6, Ch04 (Proposed), Ch05, Ch06, Ch07, Ch08, Ch09, Ch10 §8–10, §23 · REG-01 Colour v1.1.0 (approved) · REG-02 Typography v1.0.0 · REG-03 Tokens v1.0.0 · REG-04 Components v1.0.0 (pending approval).
Template IDs use the prefix **TP** with the brief's numbers (brief ST-01–ST-16 kept as aliases; decision SR-D01).
Application implementation and test evidence: **not available** (SR-D11). Nothing in this registry is marked passed.

## Shared rules (Ch08; Ch06 §10)
| ID | Rule | Applies to |
|---|---|---|
| TA-01 | One h1 per screen; the header title or outcome headline | All destinations |
| TA-02 | Landmarks: header, main, nav; overlays are dialogs with an accessible name | Shell |
| TA-03 | Screen-reader order follows visual order in both directions | All |
| TA-04 | Targets at least `touch.target` 48px (iOS 44pt, Android 48dp) | All interactive |
| TA-05 | Focus visible: `focus.width` 2px ring at `focus.offset` 2px in border.focus | All interactive |
| TA-06 | On navigation, focus moves to the new screen's h1; on overlay close it returns to the trigger | Shell, TP-15 |
| TA-07 | Selected, pending, error and status never by colour alone (check mark, icon, text) | TP-02, TP-07–TP-12 |
| TA-08 | Live announcements for result counts, totals, processing and outcomes | TP-02, TP-07, TP-10, TP-11 |
| TA-09 | Every gesture has a button alternative (swipe, drag sheet) | TP-01, TP-04, TP-15 |
| TA-10 | Enlarged text supported to 200% without loss of content or function | All |
| TA-11 | Reduced motion respected (REG-03 motion tokens) | All |
| TA-12 | Sticky regions never cover focused content (focus.scroll-clearance) | TP-04, TP-07–TP-10 |

## Per template
| Template | Template-specific requirements | Tests |
|---|---|---|
| TP-01 Root discovery | One h1 (screen name, can be visually hidden when HD-01 shows location); Sections are landmarks with headings; Carousels are lists with visible scroll affordance; not auto-advancing | Not run |
| TP-02 Search and exploration | Result count announced politely after changes; Filter chips expose selected state and check mark; Sort and filter reachable without gestures | Not run |
| TP-03 Collection | List semantics with item count; Undo reachable by keyboard and screen reader before it times out | Not run |
| TP-04 Entity profile | Each section has a heading for rotor navigation; Images have meaningful alt text or are decorative; Sticky action never covers the last item (focus.scroll-clearance) | Not run |
| TP-05 Authentication | Field labels persist (not placeholder-only); Errors announced and tied to the field; OTP is one accessible group, not six unlabeled boxes | Not run |
| TP-06 Standard form | Focus moves to the first error on submit; Required fields marked in text, not colour alone | Not run |
| TP-07 Focused selection | Selected state announced; not colour alone; Footer total announced politely on change | Not run |
| TP-08 Configuration | Variant group is a radio group with a group label; Add-ons are checkboxes with price in the accessible name | Not run |
| TP-09 Scheduling | Each slot has full date and time in its accessible name; Unavailable slots are disabled and announced as unavailable | Not run |
| TP-10 Transaction review | Summary uses headings and description lists; Processing and outcome announced | Not run |
| TP-11 Transaction outcome | Status headline is the h1 and is announced on arrival; Status uses icon and text, not colour alone | Not run |
| TP-12 Booking management | Segmented control exposes selected tab; Destructive action is distinct and confirmed proportionately | Not run |
| TP-13 Account and settings | Toggles are switches with state; Groups have headings | Not run |
| TP-14 Supporting content | Real headings, not bold paragraphs; Supports enlarged text without horizontal scroll | Not run |
| TP-15 Temporary interface | Dialog role and accessible name; Scrim not the only way to close | Not run |
| TP-16 System recovery | Message announced on arrival; Retry keeps focus on the action | Not run |

NS-33 (enlarged Arabic text), NS-34 (screen reader), NS-35 (English LTR) and NS-36 (Arabic RTL) apply to every template. Status: Not run (no implementation).
