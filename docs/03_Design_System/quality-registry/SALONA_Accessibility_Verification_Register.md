# SALONA — Accessibility Verification Register

Version 1.0.0 · 2026-12-14 · REG-06 · Subject to final product owner approval

> **Evidence notice.** No customer application, build, repository or test environment was available. Every implementation status is Unknown and every application verification is Not tested. Design Center cards and mockups are design references (EV-02) and never prove working functionality. No score in this registry was produced by self-assessment.

Target WCAG 2.2 AA (Ch08). Automated contrast computation is the only check performed, on registry values. It is not certification.

## Release-blocking conditions (Ch08 §17.3)

| ID | Condition | Status |
|---|---|---|
| RB-01 | Essential journey cannot be completed using supported assistive interaction. | Not tested |
| RB-02 | Essential pricing cannot be understood. | Not tested |
| RB-03 | Additional charges cannot be explicitly authorized. | Not tested |
| RB-04 | Pending and confirmed bookings cannot be distinguished. | Not tested |
| RB-05 | Authentication creates an inaccessible essential barrier. | Not tested |
| RB-06 | Customer becomes trapped in a component. | Not tested |
| RB-07 | Essential cancellation or rescheduling is inaccessible. | Not tested |
| RB-08 | Overlays or focus obstruction prevent essential interaction. | Not tested |
| RB-09 | Enlarged text conceals essential information or actions. | Not tested |
| RB-10 | Interaction ambiguity creates unsafe accidental activation. | Not tested |
| RB-11 | Unknown transaction outcome is inaccessible or misleading. | Not tested |
| RB-12 | Essential error recovery is inaccessible. | Not tested |
| RB-13 | Private customer information is exposed. | Not tested |
| RB-14 | Essential Arabic functionality fails due to direction or language defects. | Not tested |

## Computed evidence

| Check | Result | Evidence |
|---|---|---|
| REG-01 contrast table | Computed for approved pairs | colour-registry/SALONA_Colour_Accessibility_Report.md |
| DEF-0008 warning colour | Corrected in registry (#946414) | REG-01 v1.1.0 |

## Ch08 requirements

| Key | Kind | Requirement | Verification |
|---|---|---|---|
| Ch08/AA-01 | Decision | Native Arabic Experience System | Not tested |
| Ch08/AA-02 | Decision | Direction-Aware Interface System | Not tested |
| Ch08/AA-03 | Decision | Saudi-Native Localization System | Not tested |
| Ch08/AA-04 | Decision | Accessible Visual Minimalism System | Not tested |
| Ch08/AA-05 | Decision | Accessible Interaction System | Not tested |
| Ch08/AA-06 | Decision | Inclusive Design and Verification System | Not tested |
| Ch08/AE-01 | Evaluation method | Design review | Not tested |
| Ch08/AE-02 | Evaluation method | Automated evaluation | Not tested |
| Ch08/AE-03 | Evaluation method | Manual evaluation | Not tested |
| Ch08/AE-04 | Evaluation method | Assistive technology testing | Not tested |
| Ch08/AE-05 | Evaluation method | Inclusive customer evaluation | Not tested |
| Ch08/AJ-01 | Journey | Launch and discover salons | Not tested |
| Ch08/AJ-02 | Journey | Search for services | Not tested |
| Ch08/AJ-03 | Journey | Apply and remove filters | Not tested |
| Ch08/AJ-04 | Journey | Select city and neighbourhood | Not tested |
| Ch08/AJ-05 | Journey | Open salon profile | Not tested |
| Ch08/AJ-06 | Journey | Review service prices and duration | Not tested |
| Ch08/AJ-07 | Journey | Select services and variants | Not tested |
| Ch08/AJ-08 | Journey | Select applicable specialist | Not tested |
| Ch08/AJ-09 | Journey | Select appointment | Not tested |
| Ch08/AJ-10 | Journey | Authenticate or register | Not tested |
| Ch08/AJ-11 | Journey | Review commercial conditions | Not tested |
| Ch08/AJ-12 | Journey | Confirm instant booking | Not tested |
| Ch08/AJ-13 | Journey | Submit booking request | Not tested |
| Ch08/AJ-14 | Journey | Understand actual booking status | Not tested |
| Ch08/AJ-15 | Journey | Access booking management | Not tested |
| Ch08/AJ-16 | Journey | Reschedule | Not tested |
| Ch08/AJ-17 | Journey | Cancel | Not tested |
| Ch08/AJ-18 | Journey | Recover from booking failure | Not tested |
| Ch08/AJ-19 | Journey | Reconcile unknown transaction | Not tested |
| Ch08/AJ-20 | Journey | Manage favourites | Not tested |
| Ch08/AJ-21 | Journey | Change language | Not tested |
| Ch08/AJ-22 | Journey | Manage personal information | Not tested |
| Ch08/AJ-23 | Journey | Submit eligible review | Not tested |
| Ch08/AJ-24 | Journey | Rebook eligible service | Not tested |
| Ch08/AJ-25 | Journey | Access support | Not tested |
| Ch08/AT-AR01 | Scenario | Arabic launch | Not tested |
| Ch08/AT-AR02 | Scenario | Arabic typography | Not tested |
| Ch08/AT-AR03 | Scenario | English salon name | Not tested |
| Ch08/AT-AR04 | Scenario | Multilingual review | Not tested |
| Ch08/AT-AR05 | Scenario | Saudi mobile number | Not tested |
| Ch08/AT-AR06 | Scenario | Verification code | Not tested |
| Ch08/AT-AR07 | Scenario | Saudi riyal symbol | Not tested |
| Ch08/AT-AR08 | Scenario | Estimated price | Not tested |
| Ch08/AT-AR09 | Scenario | Calendar navigation | Not tested |
| Ch08/AT-AR10 | Scenario | Arabic error | Not tested |
| Ch08/AT-AR11 | Scenario | Arabic plurals | Not tested |
| Ch08/AT-AR12 | Scenario | Enlarged Arabic text | Not tested |
| Ch08/AT-AR13 | Scenario | Language switching | Not tested |
| Ch08/AT-AR14 | Scenario | RTL keyboard interaction | Not tested |
| Ch08/AT-V01 | Scenario | Primary text contrast | Not tested |
| Ch08/AT-V02 | Scenario | Secondary text on grey | Not tested |
| Ch08/AT-V03 | Scenario | Semantic icon | Not tested |
| Ch08/AT-V04 | Scenario | Functional input border | Not tested |
| Ch08/AT-V05 | Scenario | Grayscale | Not tested |
| Ch08/AT-V06 | Scenario | Colour vision simulation | Not tested |
| Ch08/AT-V07 | Scenario | Web text at 200% | Not tested |
| Ch08/AT-V08 | Scenario | Native accessibility text sizes | Not tested |
| Ch08/AT-V09 | Scenario | Narrow viewport | Not tested |
| Ch08/AT-V10 | Scenario | Text-spacing overrides | Not tested |
| Ch08/AT-V11 | Scenario | Text over imagery | Not tested |
| Ch08/AT-V12 | Scenario | Keyboard focus | Not tested |
| Ch08/AT-V13 | Scenario | Disabled action | Not tested |
| Ch08/AT-V14 | Scenario | System contrast preference | Not tested |
| Ch08/AT-I01 | Scenario | Compact service action | Not tested |
| Ch08/AT-I02 | Scenario | Adjacent controls | Not tested |
| Ch08/AT-I03 | Scenario | Icon-only controls | Not tested |
| Ch08/AT-I04 | Scenario | Service selection | Not tested |
| Ch08/AT-I05 | Scenario | Specialist selection | Not tested |
| Ch08/AT-I06 | Scenario | Date and time selection | Not tested |
| Ch08/AT-I07 | Scenario | Keyboard-only navigation | Not tested |
| Ch08/AT-I08 | Scenario | Open modal | Not tested |
| Ch08/AT-I09 | Scenario | Close modal | Not tested |
| Ch08/AT-I10 | Scenario | Gesture alternative | Not tested |
| Ch08/AT-I11 | Scenario | Invalid input | Not tested |
| Ch08/AT-I12 | Scenario | OTP interaction | Not tested |
| Ch08/AT-I13 | Scenario | Software keyboard | Not tested |
| Ch08/AT-I14 | Scenario | Sticky footer | Not tested |
| Ch08/AT-I15 | Scenario | Gallery | Not tested |
| Ch08/AT-I16 | Scenario | Reduced motion | Not tested |
| Ch08/AT-T01 | Scenario | Accessible booking confirmation | Not tested |
| Ch08/AT-T02 | Scenario | Pending booking request | Not tested |
| Ch08/AT-T03 | Scenario | Estimated amount | Not tested |
| Ch08/AT-T04 | Scenario | Additional charge | Not tested |
| Ch08/AT-T05 | Scenario | Changed price | Not tested |
| Ch08/AT-T06 | Scenario | Unavailable appointment | Not tested |
| Ch08/AT-T07 | Scenario | Processing | Not tested |
| Ch08/AT-T08 | Scenario | Unknown result | Not tested |
| Ch08/AT-T09 | Scenario | Confirmed booking | Not tested |
| Ch08/AT-T10 | Scenario | Cancellation | Not tested |
| Ch08/AT-T11 | Scenario | Rescheduling | Not tested |
| Ch08/AT-T12 | Scenario | Copy reference | Not tested |
| Ch08/AT-T13 | Scenario | Pay at salon | Not tested |
| Ch08/AT-T14 | Scenario | Back after confirmation | Not tested |
| Ch08/AT-S01 | Scenario | Slow connection | Not tested |
| Ch08/AT-S02 | Scenario | Interrupted connection | Not tested |
| Ch08/AT-S03 | Scenario | Lower-performance device | Not tested |
| Ch08/AT-S04 | Scenario | Bright viewing environment | Not tested |
| Ch08/AT-S05 | Scenario | One-handed usage | Not tested |
| Ch08/AT-S06 | Scenario | Keyboard open | Not tested |
| Ch08/AT-S07 | Scenario | Application interrupted | Not tested |
| Ch08/AT-S08 | Scenario | Incoming call | Not tested |
| Ch08/AT-S09 | Scenario | Device rotation | Not tested |
| Ch08/AT-S10 | Scenario | Language changes during booking | Not tested |
| Ch08/RB-01 | Release-blocking condition | Essential journey cannot be completed using supported assistive interaction. | Not tested |
| Ch08/RB-02 | Release-blocking condition | Essential pricing cannot be understood. | Not tested |
| Ch08/RB-03 | Release-blocking condition | Additional charges cannot be explicitly authorized. | Not tested |
| Ch08/RB-04 | Release-blocking condition | Pending and confirmed bookings cannot be distinguished. | Not tested |
| Ch08/RB-05 | Release-blocking condition | Authentication creates an inaccessible essential barrier. | Not tested |
| Ch08/RB-06 | Release-blocking condition | Customer becomes trapped in a component. | Not tested |
| Ch08/RB-07 | Release-blocking condition | Essential cancellation or rescheduling is inaccessible. | Not tested |
| Ch08/RB-08 | Release-blocking condition | Overlays or focus obstruction prevent essential interaction. | Not tested |
| Ch08/RB-09 | Release-blocking condition | Enlarged text conceals essential information or actions. | Not tested |
| Ch08/RB-10 | Release-blocking condition | Interaction ambiguity creates unsafe accidental activation. | Not tested |
| Ch08/RB-11 | Release-blocking condition | Unknown transaction outcome is inaccessible or misleading. | Not tested |
| Ch08/RB-12 | Release-blocking condition | Essential error recovery is inaccessible. | Not tested |
| Ch08/RB-13 | Release-blocking condition | Private customer information is exposed. | Not tested |
| Ch08/RB-14 | Release-blocking condition | Essential Arabic functionality fails due to direction or language defects. | Not tested |
| Ch08/AA-R01 | Rule | Arabic is Salona's primary design language. | Not tested |
| Ch08/AA-R02 | Rule | Arabic screens must be designed and evaluated first. | Not tested |
| Ch08/AA-R03 | Rule | English must provide equivalent approved functionality. | Not tested |
| Ch08/AA-R04 | Rule | Both languages must use shared components. | Not tested |
| Ch08/AA-R05 | Rule | Approved language-specific typography must be used. | Not tested |
| Ch08/AA-R06 | Rule | Interface strings must use centralized localization resources. | Not tested |
| Ch08/AA-R07 | Rule | Natural equivalent wording takes precedence over literal translation. | Not tested |
| Ch08/AA-R08 | Rule | Actual brand and personal identities must be preserved. | Not tested |
| Ch08/AA-R09 | Rule | Explicit customer language preferences must be respected. | Not tested |
| Ch08/AA-R10 | Rule | Language changes must preserve eligible customer context. | Not tested |
| Ch08/AA-R11 | Rule | Language changes must not alter business functionality. | Not tested |
| Ch08/AA-R12 | Rule | Missing translations must follow controlled fallback behaviour. | Not tested |
| Ch08/AA-R13 | Rule | Interface direction must follow the selected language. | Not tested |
| Ch08/AA-R14 | Rule | Direction-dependent layout must use logical positioning. | Not tested |
| Ch08/AA-R15 | Rule | Directional navigation icons must mirror appropriately. | Not tested |
| Ch08/AA-R16 | Rule | Nondirectional icons must retain their intended appearance. | Not tested |
| Ch08/AA-R17 | Rule | Photographs and brand assets must preserve orientation. | Not tested |
| Ch08/AA-R18 | Rule | Numbers and identifiers must preserve exact sequences. | Not tested |
| Ch08/AA-R19 | Rule | Mixed-language content must use appropriate bidirectional isolation. | Not tested |
| Ch08/AA-R20 | Rule | Appointment presentation must preserve chronological meaning. | Not tested |
| Ch08/AA-R21 | Rule | Language must not alter search ranking. | Not tested |
| Ch08/AA-R22 | Rule | Maps must preserve geographical meaning. | Not tested |
| Ch08/AA-R23 | Rule | Arabic shaping must remain correct. | Not tested |
| Ch08/AA-R24 | Rule | Visual and assistive reading orders must remain meaningful. | Not tested |
| Ch08/AA-R25 | Rule | Use the approved Saudi regional configuration. | Not tested |
| Ch08/AA-R26 | Rule | Use consistent default numerical formatting. | Not tested |
| Ch08/AA-R27 | Rule | Normalize supported Arabic numeral inputs. | Not tested |
| Ch08/AA-R28 | Rule | Preserve actual monetary amounts and currency. | Not tested |
| Ch08/AA-R29 | Rule | Follow official Saudi riyal symbol guidance. | Not tested |
| Ch08/AA-R30 | Rule | Provide accessible currency fallback. | Not tested |
| Ch08/AA-R31 | Rule | Preserve all applicable price qualifiers. | Not tested |
| Ch08/AA-R32 | Rule | Use the Gregorian primary booking calendar. | Not tested |
| Ch08/AA-R33 | Rule | Supporting Hijri information must remain accurate. | Not tested |
| Ch08/AA-R34 | Rule | Appointment dates and times must remain unambiguous. | Not tested |
| Ch08/AA-R35 | Rule | Display the applicable salon-local appointment time. | Not tested |
| Ch08/AA-R36 | Rule | Normalize supported Saudi mobile formats. | Not tested |
| Ch08/AA-R37 | Rule | Manual location selection must remain available. | Not tested |
| Ch08/AA-R38 | Rule | Display verified branch locations and distances. | Not tested |
| Ch08/AA-R39 | Rule | Use metric measurements. | Not tested |
| Ch08/AA-R40 | Rule | Seasonal operating information must reflect actual schedules. | Not tested |
| Ch08/AA-R41 | Rule | Cultural communication must remain natural and professional. | Not tested |
| Ch08/AA-R42 | Rule | Localization must respect customer privacy. | Not tested |
| Ch08/AA-R43 | Rule | WCAG 2.2 AA is the approved web accessibility target. | Not tested |
| Ch08/AA-R44 | Rule | Apply relevant text contrast requirements. | Not tested |
| Ch08/AA-R45 | Rule | Apply relevant non-text contrast requirements. | Not tested |
| Ch08/AA-R46 | Rule | Validate actual foreground and background combinations. | Not tested |
| Ch08/AA-R47 | Rule | Essential information must remain readable. | Not tested |
| Ch08/AA-R48 | Rule | Very light greys must not represent active essential text. | Not tested |
| Ch08/AA-R49 | Rule | Semantic meaning must not depend on colour alone. | Not tested |
| Ch08/AA-R50 | Rule | Functional boundaries must remain identifiable. | Not tested |
| Ch08/AA-R51 | Rule | Focus indicators must remain visible. | Not tested |
| Ch08/AA-R52 | Rule | Text enlargement must preserve essential functionality. | Not tested |
| Ch08/AA-R53 | Rule | Essential pricing and booking information must remain complete. | Not tested |
| Ch08/AA-R54 | Rule | Arabic text must preserve natural shaping. | Not tested |
| Ch08/AA-R55 | Rule | Applicable reflow and text-spacing requirements must be satisfied. | Not tested |
| Ch08/AA-R56 | Rule | Essential text over imagery requires verified contrast. | Not tested |
| Ch08/AA-R57 | Rule | Disabled styling must represent genuinely inactive controls. | Not tested |
| Ch08/AA-R58 | Rule | Visual and interactive dimensions must remain distinct where necessary. | Not tested |
| Ch08/AA-R59 | Rule | Touch targets must follow approved platform standards. | Not tested |
| Ch08/AA-R60 | Rule | Adjacent interaction areas must not create ambiguity. | Not tested |
| Ch08/AA-R61 | Rule | Controls must expose meaningful accessible names. | Not tested |
| Ch08/AA-R62 | Rule | Semantic roles must reflect actual functionality. | Not tested |
| Ch08/AA-R63 | Rule | Relevant control states must be programmatically available. | Not tested |
| Ch08/AA-R64 | Rule | Essential journeys must support applicable keyboard and assistive interaction. | Not tested |
| Ch08/AA-R65 | Rule | Focus must be managed appropriately. | Not tested |
| Ch08/AA-R66 | Rule | Essential functionality must provide applicable gesture alternatives. | Not tested |
| Ch08/AA-R67 | Rule | Forms must have persistent accessible labels. | Not tested |
| Ch08/AA-R68 | Rule | Validation errors must be associated with affected inputs. | Not tested |
| Ch08/AA-R69 | Rule | Authentication must support applicable accessible mechanisms. | Not tested |
| Ch08/AA-R70 | Rule | Meaningful images require appropriate alternatives. | Not tested |
| Ch08/AA-R71 | Rule | Calendar controls must communicate actual date and availability. | Not tested |
| Ch08/AA-R72 | Rule | System announcements must remain accurate and proportionate. | Not tested |
| Ch08/AA-R73 | Rule | Important transaction information must remain accessible. | Not tested |
| Ch08/AA-R74 | Rule | Accessibility must be integrated throughout development. | Not tested |
| Ch08/AA-R75 | Rule | Essential journeys require end-to-end accessibility testing. | Not tested |
| Ch08/AA-R76 | Rule | Automated testing must be supplemented by manual evaluation. | Not tested |
| Ch08/AA-R77 | Rule | Arabic and English require independent evaluation. | Not tested |
| Ch08/AA-R78 | Rule | Representative supported devices must be tested. | Not tested |
| Ch08/AA-R79 | Rule | Applicable assistive technologies must be evaluated. | Not tested |
| Ch08/AA-R80 | Rule | Inclusive research must respect consent and privacy. | Not tested |
| Ch08/AA-R81 | Rule | Accessibility must take precedence over decorative preferences. | Not tested |
| Ch08/AA-R82 | Rule | Defect severity must reflect actual customer impact. | Not tested |
| Ch08/AA-R83 | Rule | Release-blocking accessibility defects must be resolved. | Not tested |
| Ch08/AA-R84 | Rule | Corrections must be retested. | Not tested |
| Ch08/AA-R85 | Rule | Accessibility evaluation requires traceable evidence. | Not tested |
| Ch08/AA-R86 | Rule | Shared component defects must be corrected centrally. | Not tested |
| Ch08/AA-R87 | Rule | Product updates require appropriate regression testing. | Not tested |
| Ch08/AA-R88 | Rule | AI-generated interfaces require equivalent quality verification. | Not tested |
| Ch08/AA-R89 | Rule | Accessibility compliance must not be claimed without sufficient evidence. | Not tested |
| Ch08/AA-R90 | Rule | Applicable functional and security requirements remain authoritative. | Not tested |
| Ch08/AA-QA01 | Acceptance criterion | Arabic is correctly established as the primary design experience. | Not tested |
| Ch08/AA-QA02 | Acceptance criterion | English provides equivalent approved functionality. | Not tested |
| Ch08/AA-QA03 | Acceptance criterion | Both languages use shared components. | Not tested |
| Ch08/AA-QA04 | Acceptance criterion | Approved IBM Plex typography is implemented. | Not tested |
| Ch08/AA-QA05 | Acceptance criterion | Arabic letter shaping and diacritics are correct. | Not tested |
| Ch08/AA-QA06 | Acceptance criterion | Interface content uses centralized localization resources. | Not tested |
| Ch08/AA-QA07 | Acceptance criterion | Approved terminology is consistent. | Not tested |
| Ch08/AA-QA08 | Acceptance criterion | Language switching preserves eligible context. | Not tested |
| Ch08/AA-QA09 | Acceptance criterion | Actual brand and customer content is preserved. | Not tested |
| Ch08/AA-QA10 | Acceptance criterion | Missing translation behaviour is controlled. | Not tested |
| Ch08/AA-QA11 | Acceptance criterion | Numerical formatting follows approved Saudi configuration. | Not tested |
| Ch08/AA-QA12 | Acceptance criterion | Saudi riyal presentation is verified. | Not tested |
| Ch08/AA-QA13 | Acceptance criterion | Pricing qualifiers remain complete. | Not tested |
| Ch08/AA-QA14 | Acceptance criterion | Date and time formatting is unambiguous. | Not tested |
| Ch08/AA-QA15 | Acceptance criterion | Actual appointment time zone is preserved. | Not tested |
| Ch08/AA-QA16 | Acceptance criterion | Saudi mobile normalization is correct. | Not tested |
| Ch08/AA-QA17 | Acceptance criterion | Manual location selection works. | Not tested |
| Ch08/AA-QA18 | Acceptance criterion | Seasonal operating information is accurate. | Not tested |
| Ch08/AA-QA19 | Acceptance criterion | RTL and LTR direction is correctly established. | Not tested |
| Ch08/AA-QA20 | Acceptance criterion | Logical positioning is used appropriately. | Not tested |
| Ch08/AA-QA21 | Acceptance criterion | Directional icons mirror correctly. | Not tested |
| Ch08/AA-QA22 | Acceptance criterion | Nondirectional assets remain unchanged. | Not tested |
| Ch08/AA-QA23 | Acceptance criterion | Phone numbers and identifiers preserve sequence. | Not tested |
| Ch08/AA-QA24 | Acceptance criterion | Mixed-language text retains correct meaning. | Not tested |
| Ch08/AA-QA25 | Acceptance criterion | Calendars preserve chronological relationships. | Not tested |
| Ch08/AA-QA26 | Acceptance criterion | Appointment ordering remains chronological. | Not tested |
| Ch08/AA-QA27 | Acceptance criterion | Search ranking is preserved. | Not tested |
| Ch08/AA-QA28 | Acceptance criterion | Physical geography is preserved. | Not tested |
| Ch08/AA-QA29 | Acceptance criterion | Normal text meets applicable contrast requirements. | Not tested |
| Ch08/AA-QA30 | Acceptance criterion | Large text meets applicable contrast requirements. | Not tested |
| Ch08/AA-QA31 | Acceptance criterion | Essential non-text elements meet applicable contrast requirements. | Not tested |
| Ch08/AA-QA32 | Acceptance criterion | Neutral palette usage follows approved roles. | Not tested |
| Ch08/AA-QA33 | Acceptance criterion | Information does not depend on colour alone. | Not tested |
| Ch08/AA-QA34 | Acceptance criterion | Active controls remain visually identifiable. | Not tested |
| Ch08/AA-QA35 | Acceptance criterion | Input labels and placeholders remain readable. | Not tested |
| Ch08/AA-QA36 | Acceptance criterion | Focus indicators remain visible. | Not tested |
| Ch08/AA-QA37 | Acceptance criterion | Enlarged text preserves essential content. | Not tested |
| Ch08/AA-QA38 | Acceptance criterion | Applicable web reflow requirements are satisfied. | Not tested |
| Ch08/AA-QA39 | Acceptance criterion | Applicable text-spacing requirements are satisfied. | Not tested |
| Ch08/AA-QA40 | Acceptance criterion | Text over imagery maintains applicable contrast. | Not tested |
| Ch08/AA-QA41 | Acceptance criterion | Disabled styling is correctly applied. | Not tested |
| Ch08/AA-QA42 | Acceptance criterion | Colour vision accessibility is evaluated. | Not tested |
| Ch08/AA-QA43 | Acceptance criterion | Touch targets meet approved platform standards. | Not tested |
| Ch08/AA-QA44 | Acceptance criterion | Compact controls retain accessible interaction areas. | Not tested |
| Ch08/AA-QA45 | Acceptance criterion | Interaction targets do not overlap ambiguously. | Not tested |
| Ch08/AA-QA46 | Acceptance criterion | Controls have meaningful accessible names. | Not tested |
| Ch08/AA-QA47 | Acceptance criterion | Roles and states reflect actual functionality. | Not tested |
| Ch08/AA-QA48 | Acceptance criterion | Assistive navigation follows meaningful order. | Not tested |
| Ch08/AA-QA49 | Acceptance criterion | Keyboard interaction supports essential journeys. | Not tested |
| Ch08/AA-QA50 | Acceptance criterion | Focus remains appropriately visible and accessible. | Not tested |
| Ch08/AA-QA51 | Acceptance criterion | Modals manage and restore focus. | Not tested |
| Ch08/AA-QA52 | Acceptance criterion | Forms provide persistent labels. | Not tested |
| Ch08/AA-QA53 | Acceptance criterion | Validation errors are programmatically associated. | Not tested |
| Ch08/AA-QA54 | Acceptance criterion | Authentication supports applicable accessible input mechanisms. | Not tested |
| Ch08/AA-QA55 | Acceptance criterion | Essential gestures have accessible alternatives. | Not tested |
| Ch08/AA-QA56 | Acceptance criterion | Image galleries support accessible navigation. | Not tested |
| Ch08/AA-QA57 | Acceptance criterion | Calendar controls expose actual date and state. | Not tested |
| Ch08/AA-QA58 | Acceptance criterion | Transactional announcements are accurate. | Not tested |
| Ch08/AA-QA59 | Acceptance criterion | Representative supported devices are tested. | Not tested |
| Ch08/AA-QA60 | Acceptance criterion | Arabic and English are independently evaluated. | Not tested |
| Ch08/AA-QA61 | Acceptance criterion | Relevant assistive technology testing is completed. | Not tested |
| Ch08/AA-QA62 | Acceptance criterion | Automated and manual evidence is recorded. | Not tested |
| Ch08/AA-QA63 | Acceptance criterion | Inclusive customer evaluation is completed as applicable. | Not tested |
| Ch08/AA-QA64 | Acceptance criterion | Critical booking journeys are independently operable. | Not tested |
| Ch08/AA-QA65 | Acceptance criterion | Commercial information is accessible. | Not tested |
| Ch08/AA-QA66 | Acceptance criterion | Unknown transaction outcomes have accessible recovery. | Not tested |
| Ch08/AA-QA67 | Acceptance criterion | Cancellation and rescheduling remain accessible. | Not tested |
| Ch08/AA-QA68 | Acceptance criterion | Release-blocking defects are resolved. | Not tested |
| Ch08/AA-QA69 | Acceptance criterion | Corrections are retested. | Not tested |
| Ch08/AA-QA70 | Acceptance criterion | Outstanding limitations are documented. | Not tested |

