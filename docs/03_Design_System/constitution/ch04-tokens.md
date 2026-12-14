# Chapter 04 Layout & Spacing: token extract
Status: PROPOSED for approval. Every LS-* decision in §24 is marked Proposed. The full text is in thread message cmsg_01VQj67whmdYgmi73U3HDSo7TbysxSWGr6GF1USQ2ijbA4.

## Spacing (§4.2, LS-01-A/B)
0, 2 (optical only), 4, 8, 12, 16, 20, 24, 32, 40, 48, 64. Routine values fall between 4 and 24. Use 32 and above selectively.
Semantic (§4.3): text-related 4 · icon-label 8 · inline 8 · component-compact 12 · component-standard 16 · list-items 12 · form-fields 16 · section 24 · section-major 32 · screen-horizontal 16 · screen-horizontal-wide 24
Proximity (§7.1): name→duration/location/qualifier 4 · heading→desc 4–8 · icon→text 8 · label→field 8 · field→helper 4–8 · photo→info 8–12 · related controls 8–12 · form fields 16 · repeated groups 12–16 · heading→content 12 · sections 24 · major 32

## Margins (§5.1, LS-01-C)
standard 16 · narrow 12–16 · large mobile 16–20 · tablet 24–32 · wide web 32–48. The CSS in §20.4 sets <360 →12, ≥600 →24, ≥1200 →32.

## Padding (§6.2, LS-01-E)
small btn 12/6–8 · std btn 16–20/10–12 · primary booking 20/12 · chip 12/6–8 · category 12/8 · search 12–16/10–12 · input 12–16/12 · service row 0–12/12 · settings row 0–8/12 · listing 0/8 · card 12–16 · status 0–12/4–8 · info group 12–16/12 · dialog 24/24 · sheet 16–24 · sticky footer 16/12

## Grid (§8.1, LS-02-A)
mobile 4 col / 12 gutter · tablet 8 / 16 · wide 12 / 24. The discovery grid uses a minmax(160px) threshold, which is provisional.

## Dimensions (§11.2, LS-03-C, preliminary pending Ch05)
small btn 32–36 · std btn 40–44 · primary 48 · large 52 (exceptional) · search 44–48 · input 48–52 · chip 32–36 · row 48–56 · settings 48–56 · service row 64–80 · portrait compact 40–48 / standard 56–64 · icon 20 · nav icon 24 · small icon 16 · top bar 48–56 · bottom nav 56–64 · divider 1 · sheet handle 32×4
CSS (§20): button-small 36 · button-standard 44 · primary 48 · input-min 48 · search-min 44 · row-min 48 · service-row-min 64 · touch-min 48
Touch (§11.3): iOS 44pt · Android 48dp · web 48px

## Breakpoints (§13.2, LS-04-A)
narrow <360 · standard 360–599 · medium 600–839 · expanded 840–1199 · wide ≥1200
Max widths (§13.4, LS-04-B): auth 480 · form 560 · booking 640 · reading 720 · wide 1200
Test widths (§21.1): 320, 360, 390, 430, 600, 768, 1024, 1440

## Notes for the Design Center
- Ch01 §7.2 gives the standard icon as 20–24. Ch04 sets 20, with 24 for navigation icons. Ch05 must settle it.
- §11.2 and §20 differ: the register gives ranges and the CSS picks single values (button-small 36, search 44). Treat both as provisional until Ch05.
