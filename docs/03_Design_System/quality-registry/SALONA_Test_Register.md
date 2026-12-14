# SALONA — Test Register

Version 1.0.0 · 2026-12-14 · REG-06 · Subject to final product owner approval

Executed tests are design-reference checks only. Scenario tests are registered from the approved scenario registers and are Not executed; none is marked passed.

## Executed

| ID | Test | Environment | Build | Result | Evidence |
|---|---|---|---|---|---|
| DCT-001 | REG-05 card renders without script errors (catalogue, compare, states, overlay views) | Headless Chrome, 1140px, Design Center 1.6.0 working copy | Design Center 1.6.0 (artifact version 1797272784-5105) | Pass | Screenshots reviewed 2026-12-14 (thread session); defects fixed: sheet overlay, checkbox icon, segment labels |
| DCT-002 | REG-05 specification validator (component IDs, width tokens, region rules CMB-01–08) | scr_build.py over REG-04/REG-03 data | Design Center 1.6.0 (artifact version 1797272784-5105) | Pass | 0 errors (screen-template-registry/SALONA_Template_Compliance_Report.md) |
| DCT-003 | REG-04 card renders (overview, playground, state matrix, dashboard) | Headless Chrome, Design Center 1.5.0 | Design Center 1.6.0 (artifact version 1797272784-5105) | Pass | Render check 2026-12-14 |
| DCT-004 | REG-03 token validator (0 errors, 71 same-name matches, 17 aliases) | tok_build.py | Design Center 1.6.0 (artifact version 1797272784-5105) | Pass | token-registry/SALONA_Token_Compliance_Report.md |

## Registered, not executed

| ID | Scenario | Level | Environment | Templates | Status |
|---|---|---|---|---|---|
| TST-Ch03-TS-01 | Arabic first launch | L2 | Customer application (not available) | — | Not executed |
| TST-Ch03-TS-02 | English language selection | L2 | Customer application (not available) | — | Not executed |
| TST-Ch03-TS-03 | Font unavailable | L2 | Customer application (not available) | — | Not executed |
| TST-Ch03-TS-04 | Long salon name | L2 | Customer application (not available) | — | Not executed |
| TST-Ch03-TS-05 | Long selected service name | L2 | Customer application (not available) | — | Not executed |
| TST-Ch03-TS-06 | Mixed Arabic and English brand | L2 | Customer application (not available) | — | Not executed |
| TST-Ch03-TS-07 | Large booking amount | L2 | Customer application (not available) | — | Not executed |
| TST-Ch03-TS-08 | Starting-price service | L2 | Customer application (not available) | — | Not executed |
| TST-Ch03-TS-09 | Estimated price range | L2 | Customer application (not available) | — | Not executed |
| TST-Ch03-TS-10 | Consultation-based service | L2 | Customer application (not available) | — | Not executed |
| TST-Ch03-TS-11 | Additional charge | L2 | Customer application (not available) | — | Not executed |
| TST-Ch03-TS-12 | Long cancellation policy | L2 | Customer application (not available) | — | Not executed |
| TST-Ch03-TS-13 | Enlarged system text | L2 | Customer application (not available) | — | Not executed |
| TST-Ch03-TS-14 | Long customer review | L2 | Customer application (not available) | — | Not executed |
| TST-Ch03-TS-15 | Missing required translation | L2 | Customer application (not available) | — | Not executed |
| TST-Ch03-TS-16 | Incorrect verification code | L2 | Customer application (not available) | — | Not executed |
| TST-Ch03-TS-17 | No available appointments | L2 | Customer application (not available) | — | Not executed |
| TST-Ch03-TS-18 | Appointment retrieval fails | L2 | Customer application (not available) | — | Not executed |
| TST-Ch03-TS-19 | Instant booking confirmed | L2 | Customer application (not available) | — | Not executed |
| TST-Ch03-TS-20 | Booking request submitted | L2 | Customer application (not available) | — | Not executed |
| TST-Ch03-TS-21 | Booking outcome unknown | L2 | Customer application (not available) | — | Not executed |
| TST-Ch03-TS-22 | Pay-at-salon booking | L2 | Customer application (not available) | — | Not executed |
| TST-Ch03-TS-23 | Phone number in Arabic | L2 | Customer application (not available) | — | Not executed |
| TST-Ch03-TS-24 | Booking reference | L2 | Customer application (not available) | — | Not executed |
| TST-Ch03-TS-25 | Multiple selected services | L2 | Customer application (not available) | — | Not executed |
| TST-Ch03-TS-26 | Small mobile viewport | L2 | Customer application (not available) | — | Not executed |
| TST-Ch03-TS-27 | Disabled action | L2 | Customer application (not available) | — | Not executed |
| TST-Ch03-TS-28 | Read-only commercial information | L2 | Customer application (not available) | — | Not executed |
| TST-Ch03-TS-29 | Promotional message | L2 | Customer application (not available) | — | Not executed |
| TST-Ch03-TS-30 | Customer declines optional communication | L2 | Customer application (not available) | — | Not executed |
| TST-Ch06-NS-01 | Open application as guest | L3 | Customer application (not available) | TP-01 | Not executed |
| TST-Ch06-NS-02 | Search for service | L3 | Customer application (not available) | TP-02 | Not executed |
| TST-Ch06-NS-03 | Open salon from Home | L3 | Customer application (not available) | TP-01, TP-04 | Not executed |
| TST-Ch06-NS-04 | Open same salon from Explore | L3 | Customer application (not available) | TP-02, TP-04 | Not executed |
| TST-Ch06-NS-05 | Return from salon to search | L3 | Customer application (not available) | TP-02, TP-15 | Not executed |
| TST-Ch06-NS-06 | Compare multiple salons | L3 | Customer application (not available) | TP-02, TP-15 | Not executed |
| TST-Ch06-NS-07 | Switch primary tabs | L3 | Customer application (not available) | TP-01, TP-02, TP-03 | Not executed |
| TST-Ch06-NS-08 | Open shared salon link | L3 | Customer application (not available) | TP-04, TP-16 | Not executed |
| TST-Ch06-NS-09 | Open protected booking link | L3 | Customer application (not available) | TP-05, TP-12, TP-16 | Not executed |
| TST-Ch06-NS-10 | Open expired offer | L3 | Customer application (not available) | TP-04, TP-16 | Not executed |
| TST-Ch06-NS-11 | Book fixed-price service | L3 | Customer application (not available) | TP-07, TP-08 | Not executed |
| TST-Ch06-NS-12 | Book service requiring variant | L3 | Customer application (not available) | TP-08 | Not executed |
| TST-Ch06-NS-13 | Book at single eligible branch | L3 | Customer application (not available) | TP-07 | Not executed |
| TST-Ch06-NS-14 | Return to earlier booking stage | L3 | Customer application (not available) | TP-07, TP-09 | Not executed |
| TST-Ch06-NS-15 | Modify selected service | L3 | Customer application (not available) | TP-07, TP-08 | Not executed |
| TST-Ch06-NS-16 | Authenticate during booking | L3 | Customer application (not available) | TP-05, TP-10 | Not executed |
| TST-Ch06-NS-17 | Refuse optional location permission | L3 | Customer application (not available) | — | Not executed |
| TST-Ch06-NS-18 | Refuse optional notifications | L3 | Customer application (not available) | — | Not executed |
| TST-Ch06-NS-19 | Receive incoming call | L3 | Customer application (not available) | — | Not executed |
| TST-Ch06-NS-20 | Switch to another application | L3 | Customer application (not available) | — | Not executed |
| TST-Ch06-NS-21 | Close and reopen application | L3 | Customer application (not available) | — | Not executed |
| TST-Ch06-NS-22 | Resume unavailable appointment | L3 | Customer application (not available) | TP-09 | Not executed |
| TST-Ch06-NS-23 | Resume changed price | L3 | Customer application (not available) | TP-10 | Not executed |
| TST-Ch06-NS-24 | Resume unavailable service | L3 | Customer application (not available) | — | Not executed |
| TST-Ch06-NS-25 | Lose connection before submission | L3 | Customer application (not available) | TP-10, TP-16 | Not executed |
| TST-Ch06-NS-26 | Lose connection after submission | L3 | Customer application (not available) | TP-10, TP-11 | Not executed |
| TST-Ch06-NS-27 | Return after confirmed booking | L3 | Customer application (not available) | TP-11, TP-12 | Not executed |
| TST-Ch06-NS-28 | Resume unfinished booking | L3 | Customer application (not available) | TP-01 | Not executed |
| TST-Ch06-NS-29 | Discard eligible draft | L3 | Customer application (not available) | TP-01 | Not executed |
| TST-Ch06-NS-30 | Rebook previous service | L3 | Customer application (not available) | TP-12 | Not executed |
| TST-Ch06-NS-31 | Log out | L3 | Customer application (not available) | TP-05, TP-13 | Not executed |
| TST-Ch06-NS-32 | Switch customer account | L3 | Customer application (not available) | TP-05, TP-13 | Not executed |
| TST-Ch06-NS-33 | Use enlarged Arabic text | L3 | Customer application (not available) | TP-06, TP-14 | Not executed |
| TST-Ch06-NS-34 | Use screen reader | L3 | Customer application (not available) | TP-03, TP-06, TP-14 | Not executed |
| TST-Ch06-NS-35 | Use English interface | L3 | Customer application (not available) | TP-13 | Not executed |
| TST-Ch06-NS-36 | Use Arabic interface | L3 | Customer application (not available) | TP-13 | Not executed |
| TST-Ch07-SS-01 | Tap ordinary button | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-02 | Select service | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-03 | Remove service | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-04 | Save favourite | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-05 | Favourite saving fails | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-06 | Change preference repeatedly | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-07 | Open child screen in Arabic | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-08 | Return to previous screen | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-09 | Open bottom sheet | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-10 | Dismiss bottom sheet | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-11 | Expand service description | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-12 | Enable reduced motion | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-13 | Initial homepage loading | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-14 | One homepage section loads first | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-15 | Search for service | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-16 | Rapidly modify search query | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-17 | Apply filter during retrieval | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-18 | Search refresh fails | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-19 | Salon photograph fails | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-20 | Reviews fail independently | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-21 | Load service list | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-22 | Load appointment availability | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-23 | Switch date during retrieval | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-24 | Request returns no appointments | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-25 | Appointment request fails | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-26 | Upload photograph | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-27 | Upload transfer completes | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-28 | Additional search page fails | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-29 | New customer opens favourites | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-30 | No upcoming bookings | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-31 | No unread notifications | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-32 | No matching search results | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-33 | Filters exclude all results | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-34 | Empty optional homepage section | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-35 | Invalid mobile number | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-36 | Incorrect verification code | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-37 | Verification code expires | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-38 | Session expires during booking | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-39 | Connection fails before booking | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-40 | Selected time becomes unavailable | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-41 | Specialist becomes unavailable | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-42 | Service price changes | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-43 | Offer expires | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-44 | Additional charge proposed | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-45 | Profile save fails | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-46 | Review submission fails | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-47 | Customer submits booking twice | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-48 | Booking confirmed | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-49 | Booking request submitted | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-50 | Salon declines request | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-51 | Connection fails after submission | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-52 | Booking result remains unknown | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-53 | Reconciliation finds confirmed booking | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-54 | Reconciliation finds submitted request | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-55 | Booking failure verified | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-56 | Rescheduling succeeds | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-57 | Rescheduling fails | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-58 | Cancellation succeeds | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-59 | Cancellation outcome unknown | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-60 | Pay-at-salon booking confirmed | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-61 | Estimated-price booking confirmed | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-62 | Appointment completed | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-63 | Review eligibility unavailable | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-64 | Rebooking selected | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-65 | Back after confirmation | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-66 | Reopen application after booking | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-67 | Open historical notification | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-68 | Copy booking reference | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-69 | Unauthorized booking link | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-70 | Screen reader encounters error | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-71 | Screen reader receives success | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-72 | Enlarge Arabic text | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-73 | Enable reduced motion during loading | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-74 | Feature under maintenance | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-75 | Optional application update | L2 | Customer application (not available) | — | Not executed |
| TST-Ch07-SS-76 | Mandatory application update | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-AR01 | Arabic launch | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-AR02 | Arabic typography | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-AR03 | English salon name | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-AR04 | Multilingual review | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-AR05 | Saudi mobile number | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-AR06 | Verification code | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-AR07 | Saudi riyal symbol | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-AR08 | Estimated price | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-AR09 | Calendar navigation | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-AR10 | Arabic error | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-AR11 | Arabic plurals | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-AR12 | Enlarged Arabic text | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-AR13 | Language switching | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-AR14 | RTL keyboard interaction | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-V01 | Primary text contrast | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-V02 | Secondary text on grey | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-V03 | Semantic icon | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-V04 | Functional input border | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-V05 | Grayscale | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-V06 | Colour vision simulation | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-V07 | Web text at 200% | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-V08 | Native accessibility text sizes | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-V09 | Narrow viewport | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-V10 | Text-spacing overrides | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-V11 | Text over imagery | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-V12 | Keyboard focus | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-V13 | Disabled action | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-V14 | System contrast preference | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-I01 | Compact service action | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-I02 | Adjacent controls | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-I03 | Icon-only controls | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-I04 | Service selection | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-I05 | Specialist selection | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-I06 | Date and time selection | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-I07 | Keyboard-only navigation | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-I08 | Open modal | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-I09 | Close modal | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-I10 | Gesture alternative | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-I11 | Invalid input | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-I12 | OTP interaction | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-I13 | Software keyboard | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-I14 | Sticky footer | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-I15 | Gallery | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-I16 | Reduced motion | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-T01 | Accessible booking confirmation | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-T02 | Pending booking request | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-T03 | Estimated amount | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-T04 | Additional charge | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-T05 | Changed price | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-T06 | Unavailable appointment | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-T07 | Processing | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-T08 | Unknown result | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-T09 | Confirmed booking | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-T10 | Cancellation | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-T11 | Rescheduling | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-T12 | Copy reference | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-T13 | Pay at salon | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-T14 | Back after confirmation | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-S01 | Slow connection | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-S02 | Interrupted connection | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-S03 | Lower-performance device | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-S04 | Bright viewing environment | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-S05 | One-handed usage | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-S06 | Keyboard open | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-S07 | Application interrupted | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-S08 | Incoming call | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-S09 | Device rotation | L2 | Customer application (not available) | — | Not executed |
| TST-Ch08-AT-S10 | Language changes during booking | L2 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-F01 | First launch | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-F02 | Guest browsing | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-F03 | Location declined | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-F04 | Notification declined | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-F05 | First search | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-F06 | Authentication required | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-F07 | No customer history | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-F08 | Language change | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-D01 | Search salon name | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-D02 | Search service | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-D03 | Search location | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-D04 | Apply price filter | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-D05 | Apply availability filter | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-D06 | Combine filters | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-D07 | Clear filters | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-D08 | No matching results | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-D09 | Return from profile | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-D10 | Rating unavailable | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-D11 | Distance unavailable | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-D12 | Sponsored placement | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-D13 | Estimated price | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-D14 | Reference image | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-B01 | Single eligible branch | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-B02 | No variants | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-B03 | Optional addition | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-B04 | Remove service | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-B05 | Change specialist | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-B06 | Change service | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-B07 | Select appointment | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-B08 | Slot becomes unavailable | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-B09 | Fixed-price booking | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-B10 | Starting-price booking | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-B11 | Estimated booking | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-B12 | Consultation service | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-B13 | Price change | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-B14 | Instant confirmation | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-B15 | Request submission | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-B16 | Unknown transaction | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-B17 | Pay at salon | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-B18 | Return after submission | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-P01 | New customer | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-P02 | Previously viewed salon | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-P03 | Add favourite | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-P04 | Remove favourite | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-P05 | New explicit search | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-P06 | Change city | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-P07 | No eligible recommendation | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-P08 | Personalization unavailable | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-P09 | Clear history | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-P10 | Account switch | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-R01 | Completed previous visit | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-R02 | Rebook unchanged service | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-R03 | Previous price changed | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-R04 | Specialist unavailable | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-R05 | Previous service discontinued | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-R06 | Previous offer expired | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-R07 | Upcoming appointment exists | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-R08 | Customer disables marketing | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-R09 | Review invitation | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-R10 | Negative experience | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-R11 | Several eligible campaigns | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-R12 | Repeat booking measured | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-T01 | Salon verification | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-T02 | Missing business information | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-T03 | Additional service proposed | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-T04 | Additional service rejected | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-T05 | Legitimate negative review | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-T06 | Cancellation eligible | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-T07 | Cancellation fee applies | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-T08 | Account deletion | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-T09 | Salon accesses customer information | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-T10 | Support opened from booking | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-T11 | Old notification opened | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-T12 | Unsupported support SLA | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-T13 | Private account changes | L3 | Customer application (not available) | — | Not executed |
| TST-Ch09-PX-T14 | Customer rights conflict with conversion | L3 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-01 | New screen requested | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-02 | Conflicting specifications | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-03 | Archived design located | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-04 | Missing functional decision | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-05 | Existing approved decision challenged | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-06 | AI proposes new feature | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-07 | New customer screen | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-08 | Minor wording correction | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-09 | New customer journey | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-10 | Mockup approved | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-11 | Existing implementation unavailable | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-12 | Missing exceptional states | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-13 | Existing button available | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-14 | New visual treatment requested | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-15 | Equivalent component duplicated | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-16 | Shared component defect | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-17 | Global token changed | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-18 | Deprecated component encountered | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-19 | Reuse compromises semantics | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-20 | Arabic label expands | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-21 | Excessive rounded cards | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-22 | Oversized ordinary controls | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-23 | Decorative gradient | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-24 | Generic marketing headline | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-25 | Competing primary actions | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-26 | Long Arabic content | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-27 | Missing photography | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-28 | Essential information removed for aesthetics | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-29 | Screen visually attractive but functionality fails | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-30 | Accessibility untested | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-31 | High quality score with P0 defect | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-32 | Defect corrected | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-33 | Shared change | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-34 | Missing test environment | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-35 | Unknown booking outcome | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-36 | Incorrect price qualifier | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-37 | Local spacing correction | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-38 | Shared component enhancement | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-39 | Booking journey modification | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-40 | Commercial policy modification | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-41 | Unrelated functionality modified | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-42 | Essential test not executed | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-43 | Pilot with critical defect | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-44 | Production regression | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-45 | Rollback affects confirmed bookings | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-46 | Urgent production incident | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-47 | Older document version | L2 | Customer application (not available) | — | Not executed |
| TST-Ch10-GS-48 | Successful deployment | L2 | Customer application (not available) | — | Not executed |

