# Chapter 02 Visual Identity: approved token extract

This is a verbatim extract of the token values only. Each row cites its section and decision. The full chapter is in thread message cmsg_01VQj67whmdYgmi73U3HDSo79SsGs5WcyAWaZtHZmpfLfn.

Decisions: VI-01 Neutral-First Colour · VI-01-S Semantic Minimalism · VI-02 Flat White Canvas · VI-03-G Controlled Geometry · VI-03-E Zero-Elevation Default · VI-04 Authentic Content-First Imagery

## Neutral primitives (§3.3, VI-01)
000 #FFFFFF · 050 #FAFAFA · 100 #F5F5F5 · 150 #EEEEEE · 200 #E5E5E5 · 300 #D4D4D4 · 400 #A3A3A3 · 500 #737373 · 600 #525252 · 700 #404040 · 800 #262626 · 900 #171717 · 950 #0A0A0A

## Text (§3.4, VI-01)
primary 900 · body 700 · secondary 600 · muted 500 · disabled 400 (inactive only) · inverse 000

## Brand (§3.5, VI-01): HEX values unresolved
The tokens are brand.primary, brand.strong, brand.soft, brand.subtle and brand.on-primary. Their values must come from the existing Salona brand palette.

## Semantic (§4.2, VI-01-S)
success #21835A · warning #A66A16 · error #C53B3B · info = neutral.500. Each pairing still needs contrast verification.
Emphasis levels (§4.3): L01 inline indicator (default), L02 neutral surface message, L03 alert, dialog or recovery.
Booking status (§4.4): Confirmed=success · Pending=warning · Cancelled=neutral · Failed=error · Completed=neutral/success · Rescheduled=neutral · Available=neutral · Selected=selection · Unavailable=inactive

## Interaction (§4.5)
action.primary #171717 · pressed #404040 · foreground #FFFFFF · disabled bg #EEEEEE / fg #A3A3A3 · selected bg #171717 / fg #FFFFFF

## Surfaces (§5.2, §5.6, §5.7, VI-02)
canvas #FFFFFF · subtle #FAFAFA · functional #F5F5F5 · inactive #EEEEEE · inverse #171717 · navigation, toolbar, sticky, modal, sheet and popover all = canvas · scrim rgba(0,0,0,0.40), which is an initial value and must be checked · decorative blur: none

## Radius (§6.2–6.3, VI-03-G)
none 0 · xs 4 · sm 6 · md 8 · image 10 · lg 12 · xl 16 · sheet 24 (top corners only) · circle 50% · pill 9999
Component mapping: primary/secondary button 8 · small button 6 · text button 0 · search 10 · input 8 · OTP 8 · filter chip 6 · category selector 8 · date 8 · time slot 8 · salon photo 10 · service photo 8 · gallery 10 · category photo 8 · logo 8 · salon/booking card 12 · checkbox 4 · radio, avatars circular · popover 12 · dialog 16 · sheet 24 top · bottom nav 0 · sticky footer 0. Capsule primary buttons are not allowed by default.

## Borders (§7.2–7.3)
none transparent/0 · divider #E5E5E5/1 · subtle #D4D4D4/1 · interactive #737373/1 · selected #171717/2 · focus #171717/2 · error #C53B3B/1

## Elevation (§8.2–8.3, VI-03-E)
none · low 0 1px 3px rgba(0,0,0,.06) · medium 0 4px 12px rgba(0,0,0,.08) · high 0 8px 24px rgba(0,0,0,.12)
Applied only to: dropdown/popover medium · dialog high when needed · toast medium when necessary · sticky footer low when needed · sheet none (the scrim separates it)

## Imagery (§9.4, VI-04)
salon listing 4:3 r10 1200×900 · profile cover 16:9 r10 1600×900 · gallery 4:3 r10 ≥1600 · service thumb 1:1 r8 800² · result 4:3/original r10 · category 1:1 r8 600² · specialist 1:1 circle 600² · customer 1:1 circle · logo 1:1 r8 512²/vector · promo 16:9 r10 1600×900

## Contrast targets (§10.1)
normal text 4.5:1 · large text 3:1 · graphics and control indicators 3:1 · inactive controls exempt

## Unresolved (§17.1)
- Brand HEX values
- Brand pairings
- Semantic pairings
- Strong alert surfaces
- Full state specs (Ch05/07)
- Component sizes (Ch05)
- Typography (Ch03)
- Spacing (Ch04)
- Image budgets
- Dark mode (not established)
- Native equivalence
