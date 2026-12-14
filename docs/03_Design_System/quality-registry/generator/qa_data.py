VERSION = "1.0.0"; DATE = "2026-12-14"
BUILD_DC = "Design Center 1.6.0 (artifact version 1797272784-5105)"; BUILD_MOCK = "Mockups canvas (artifact version 1797269561-8db5)"
LEVELS = [("L1", "Component quality", "Reusable component behaviour (Ch10 §21.1 Component audit)"), ("L2", "Screen quality", "Complete functional destination (Screen audit)"), ("L3", "Journey quality", "End-to-end customer experience (Journey audit)")]
# Ch10 §23.1 (names kept from Ch10; brief names as aliases, QC-02)
SQI = [("QA-01", "Functional completeness", "Functional correctness", 15), ("QA-02", "UX and usability", "User experience", 10), ("QA-03", "Visual identity", "Visual quality", 8),
       ("QA-04", "Typography and content", "Typography", 7), ("QA-05", "Layout and spacing", "Layout and spacing", 7), ("QA-06", "Component consistency", "Component consistency", 8),
       ("QA-07", "Navigation and continuity", "Navigation", 8), ("QA-08", "Interaction and system states", "System states", 8), ("QA-09", "Arabic and localization", "Arabic localization", 7),
       ("QA-10", "Accessibility", "Accessibility", 10), ("QA-11", "Commercial and data integrity", "Commercial and data accuracy", 7), ("QA-12", "Product craft", "Product craftsmanship", 5)]
SQI_GROUP = {"QA-01": "FC", "QA-02": "UX", "QA-03": "VI", "QA-04": "TY", "QA-05": "LS", "QA-06": "CC", "QA-07": "NV", "QA-08": "ST", "QA-09": "AR", "QA-10": "AC", "QA-11": "CD", "QA-12": "PC"}
SQI_RATING = [(1, "Major deficiencies"), (2, "Below required quality"), (3, "Acceptable baseline"), (4, "Strong implementation"), (5, "Excellent implementation supported by evidence")]
SQI_BANDS = [(95, "Excellent quality"), (90, "Quality target achieved"), (80, "Refinement required"), (70, "Significant corrections required"), (0, "Substantial revision required")]
PCS = [("PC-D1", "Visual restraint", 15), ("PC-D2", "Information hierarchy", 15), ("PC-D3", "Component consistency", 15), ("PC-D4", "Typography quality", 10), ("PC-D5", "Spacing and alignment", 10),
       ("PC-D6", "Information density", 10), ("PC-D7", "Authentic content", 10), ("PC-D8", "Arabic visual quality", 10), ("PC-D9", "Functional visual details", 5)]
PCS_RATING = [(1, "Poor"), (2, "Weak"), (3, "Acceptable"), (4, "Strong"), (5, "Excellent")]
PCS_BANDS = [(90, "Visual quality target achieved"), (80, "Strong but requires further refinement"), (70, "Targeted improvements required"), (0, "Substantial refinement required")]
STATUS_CH10 = [("Pass", "Requirement verified with appropriate evidence"), ("Fail", "Requirement evaluated and not satisfied"), ("Not tested", "Verification has not been performed"), ("Blocked", "Verification cannot proceed due to dependency"), ("Not applicable", "Exclusion justified and recorded")]
STATUS_MAP = [("Compliant", "Pass", "Evidence required"), ("Partially compliant", "Fail", "Proposed: counts as Fail for gates (QC-01)"), ("Noncompliant", "Fail", ""), ("Missing", "Fail", "Proposed: required item absent (QC-01)"),
              ("Not applicable", "Not applicable", "Reason required; weight redistributed (Ch10 §23.2)"), ("Not verified", "Not tested", "Stays visible; never scored as passed"), ("Blocked", "Blocked", "Name the dependency")]
EVIDENCE = [("EV-01", "Approved specification", "Ch10 §26.4 authorized review records"), ("EV-02", "Design reference", "Design Center card or mockup; never proof of working functionality"),
            ("EV-03", "Rendered screenshot", "Screenshots of actual rendered screens"), ("EV-04", "Source-code inspection", "Component inspection results"), ("EV-05", "Computed style inspection", "Component inspection results"),
            ("EV-06", "Automated test result", "Executed test results"), ("EV-07", "Manual interaction test", "Executed test results / screen recordings"), ("EV-08", "Accessibility test", "Accessibility tool results"),
            ("EV-09", "Assistive technology test", "Screen-reader testing"), ("EV-10", "End-to-end journey test", "Executed test results"), ("EV-11", "Authoritative backend response", "Transaction records from safe test environments / logs"),
            ("EV-12", "Defect reproduction", "Relevant logs, recordings"), ("EV-13", "Regression verification", "Executed regression results"), ("EV-14", "Approved owner decision", "Authorized review records")]
SEVERITY = [("P0", "Critical", "Critical failure affecting security, privacy, commercial authorization or essential transactional correctness", "Block release"),
            ("P1", "Major", "Major functional or accessibility barrier", "Block affected release"), ("P2", "Moderate", "Moderate issue with an effective alternative or limited impact", "Prioritized correction"),
            ("P3", "Minor", "Minor issue without material functional impact", "Scheduled correction")]
CLASSES = [("FUNC", "Functional requirement"), ("UX", "Usability"), ("UI", "Visual design"), ("TOK", "Design token"), ("COMP", "Shared component"), ("NAV", "Navigation"), ("STATE", "System state"),
           ("LOC", "Localization"), ("A11Y", "Accessibility"), ("COMM", "Commercial information"), ("DATA", "Data integrity"), ("SEC", "Security"), ("PRIV", "Privacy"), ("PERF", "Performance"), ("DOC", "Documentation")]
LIFECYCLE = ["Identified", "Triaged", "Assigned", "In progress", "Corrected", "Ready for retest", "Verified", "Closed", "Reopened", "Deferred"]
ROOT = ["Design token", "Shared component", "Screen template", "Individual screen", "Navigation", "Functional specification", "Backend integration", "Localization", "Shared platform", "Documentation / registry"]
WORKFLOW = ["Identify", "Document", "Classify", "Reproduce", "Investigate", "Identify root cause", "Propose correction", "Obtain approval where required", "Implement within authorized scope", "Test", "Conduct regression verification", "Close or reopen"]
READINESS = [("Not assessed", ""), ("Assessment in progress", ""), ("Requires correction", "Ch10 §35.3"), ("Blocked", "Ch10 §35.3"), ("Ready for design approval", "Ch10 §19.4 Designed"),
             ("Design approved", "Ch10 §19.4"), ("Ready for implementation verification", "Ch10 §19.4 Implemented"), ("Implementation verified", "Ch10 §19.4 Verified"), ("Ready for release approval", "Ch10 §35.3 eligible"), ("Release approved", "Ch10 §35.1")]
PILOT = ["Participating salons", "Onboarding", "Branch information", "Service catalogue", "Service pricing", "Specialists", "Availability", "Customer booking", "Salon booking recognition",
         "In-salon operations", "Customer support", "Privacy", "Analytics", "Feedback", "Recovery", "Release scope"]
PILOT_REQ = ["Actual approved businesses", "Applicable process completed", "Verified", "Accurate", "Approved and current", "Eligible and correctly configured", "Reliable", "Tested", "Verified",
             "Staff understand applicable workflow", "Defined assistance process", "Applicable controls and notices", "Defined pilot events", "Accessible collection mechanism", "Appropriate operational fallback", "Clearly defined functionality"]
# AJ journeys -> REG-05 templates and NS scenarios (proposed trace, QC-09)
AJ_MAP = {"AJ-01": ([1], ["NS-01"]), "AJ-02": ([2], ["NS-02"]), "AJ-03": ([2, 15], ["NS-06"]), "AJ-04": ([1, 15], ["NS-17"]), "AJ-05": ([4], ["NS-03", "NS-04", "NS-08"]),
          "AJ-06": ([4, 7], []), "AJ-07": ([7, 8], ["NS-11", "NS-12", "NS-15"]), "AJ-08": ([7], ["NS-13"]), "AJ-09": ([9], ["NS-14", "NS-22"]), "AJ-10": ([5], ["NS-09", "NS-16"]),
          "AJ-11": ([10], ["NS-23"]), "AJ-12": ([10, 11], ["NS-25", "NS-26"]), "AJ-13": ([10, 11], ["NS-25", "NS-26"]), "AJ-14": ([11, 12], ["NS-27"]), "AJ-15": ([12], ["NS-07"]),
          "AJ-16": ([12, 9, 11], []), "AJ-17": ([12, 15, 11], []), "AJ-18": ([11, 16], ["NS-25"]), "AJ-19": ([11, 12], ["NS-26"]), "AJ-20": ([3], []), "AJ-21": ([13], ["NS-35", "NS-36"]),
          "AJ-22": ([6, 13], []), "AJ-23": ([6, 12], []), "AJ-24": ([12, 7, 9, 10, 11], ["NS-30"]), "AJ-25": ([14], [])}
INTERRUPT = [("Application closure", "NS-21"), ("Connectivity loss", "NS-25"), ("Authentication expiration", "NS-16"), ("Account switching", "NS-32"), ("Incoming notification", "NS-19"),
             ("Availability change", "NS-22"), ("Price change", "NS-23"), ("Specialist unavailability", "Ch09 §8.6"), ("Branch change", "Ch06 §5.12"), ("Service configuration change", "NS-15"),
             ("Duplicate submission", "NS-26"), ("Unknown transaction outcome", "NS-26"), ("Application reopening", "NS-21"), ("Deep-link entry", "NS-08")]
REG_BY = {1: "All registries (foundations)", 2: "REG-01 Colour; REG-03 Tokens (geometry, elevation, imagery)", 3: "REG-02 Typography", 4: "REG-03 Tokens; REG-05 Templates", 5: "REG-04 Components",
          6: "REG-05 Templates; REG-04 navigation components", 7: "REG-04 states; REG-05 state matrix", 8: "REG-02, REG-03, REG-04, REG-05 (Arabic, accessibility)", 9: "REG-05; Functional Blueprint", 10: "REG-06 Quality"}
CONFLICTS = [
 ("QC-01", "Assessment statuses", "Brief §05 lists 7 statuses; Ch10 §23.5 approves 5 (Pass, Fail, Not tested, Blocked, Not applicable).", "Ch10 statuses kept as the record; brief statuses shown as a mapping. Partially compliant and Missing count as Fail for gates. Owner to confirm.", "Open"),
 ("QC-02", "Score dimension names", "Brief names (e.g. Functional correctness, Visual quality, Product craftsmanship) differ from Ch10 §18.1 and §23.1. Weights are identical.", "Ch10 names and QA-01–12 IDs kept; brief names listed as aliases.", "Documented"),
 ("QC-03", "Gate G03 meaning", "Brief: 'Access and actions respect approved permissions'. Ch10 §24: 'Customer authorization is preserved' (consent to commitments and charges).", "Ch10 wording kept. Permission checks are covered by G05 and Ch06 §6.3.", "Open"),
 ("QC-04", "Severity definitions", "Brief P0 adds 'inability to complete an essential operation safely'; P1 adds commercial and usability. Ch10 §25.1 definitions are narrower.", "Ch10 definitions kept; Ch10 §25.1 also says mandatory requirements stay gates regardless of severity, which covers the brief's cases.", "Documented"),
 ("QC-05", "Readiness statuses", "Brief §39 lists 10 readiness statuses; Ch10 §19.4 has 8 screen completion statuses and §35.3 a decision matrix.", "Brief statuses adopted as a view, each mapped to its Ch10 source; design, implementation and release statuses kept separate.", "Documented"),
 ("QC-06", "Duplicate IDs across chapters", "25 IDs appear in two chapters, e.g. Ch01 QA-01–27 (acceptance) vs Ch10 QA-01–12 (audit dimensions); Ch10 §22 ST-01–12 vs Ch07 ST-01–22 states; Ch10 VI/CD/NV/UX vs Ch02/05/06 decisions.", "Original IDs kept; every record uses a chapter-qualified key (e.g. Ch10/ST-01).", "Documented"),
 ("QC-07", "Ch04 LS-R IDs", "Ch04 §18.4 rules LS-R01–10 reuse the IDs of §23 research references LS-R01–07.", "Rules kept as LS-R01–10; references are not requirements and are excluded.", "Open"),
 ("QC-08", "Ch02 colour values", "Ch02 §3.4, §3.5, §4.2, §4.5 and §17.1 values (e.g. success #21835A, warning #A66A16, action #171717) are superseded by REG-01 v1.1.0, which the owner approved on 2026-12-14.", "REG-01 is the colour authority for audits. Ch02 still needs a formal amendment through Ch10 change management.", "Open"),
 ("QC-09", "Template IDs", "REG-05 brief named templates ST-01–16, colliding with Ch07 states.", "TP-01–16 proposed (SR-D01, decision card sent).", "Open"),
 ("QC-10", "Evidence types", "Brief §06 lists 14 evidence types; Ch10 §26.4 lists 10.", "Brief list adopted; each type mapped to its Ch10 §26.4 source. Design references never count as proof of function.", "Documented"),
 ("QC-11", "Ch04 status", "Ch04 is 'Proposed for approval', so its 102 requirements are recorded as Proposed.", "Kept as Proposed until the owner approves Ch04 (TK-D01).", "Open"),
 ("QC-13", "Gate to release-blocking links", "Ch10 §24 gates and Ch08 §17.3 RB-01–14 are not linked in either chapter.", "Links proposed by meaning in the gate register; owner to confirm.", "Open"),
 ("QC-14", "Design Center section limit", "The Design Center holds at most 24 sections and all were used.", "Integration notes merged into section 18; the Quality Center uses section 19. DS-01 regrouping will replace this.", "Documented"),
 ("QC-12", "Missing governing sources", "Functional Blueprint, product decision register, master screen register, journey specifications, app and test infrastructure are not available.", "Functional requirements and implementation are recorded as unknown; nothing is inferred from appearance.", "Open"),
]
# Defects found by inspecting Design Center and mockup files (design-reference and documentation level, not the app)
DEFECTS = [
 dict(id="DEF-0001", cls=["COMP", "TOK"], sev="P3", screen="—", comp="IN-07", tp="—", module="Design Center", build=BUILD_DC, platform="Web reference (headless Chrome)", lang="AR/EN",
      desc="Multiline input in the TextField card uses min-height 72.", exp="Ch05 IN-07 textarea minimum height 96 (REG-03 textarea.min-height).", act="72 in the card stylesheet.", rep="Open components/TextField/preview.html; inspect the textarea min-height.",
      ev="REG-03 token audit (token-registry/SALONA_Token_Compliance_Report.md); CM-D07", impact="Reference shows a smaller field than approved; could be copied into code.", root="Shared component (reference card)", fix="Set 96 when cards are re-themed (CM-D07).", owner="Design system", status="Identified", retest="Not run", req="Ch05 IN-07; REG-03"),
 dict(id="DEF-0002", cls=["DOC"], sev="P3", screen="—", comp="OV-02", tp="—", module="Design Center", build=BUILD_DC, platform="Web reference", lang="EN",
      desc="Bottom sheet card text states motion 220–300 ms.", exp="REG-03 motion.sheet.enter 260 ms / exit 200 ms (Ch07).", act="Text range 220–300.", rep="Read components/BottomSheet/README.md.", ev="REG-04 compliance report; CM-D06",
      impact="Conflicting motion guidance.", root="Documentation / registry", fix="Replace with 260/200 (CM-D06).", owner="Design system", status="Identified", retest="Not run", req="Ch07 motion; REG-03"),
 dict(id="DEF-0003", cls=["UI", "TOK"], sev="P2", screen="—", comp="34 component cards", tp="—", module="Design Center", build=BUILD_DC, platform="Web reference", lang="AR/EN",
      desc="Component cards still render the Ch02 v1.0 neutral palette.", exp="REG-01 v1.1.0 Fresh Coral (approved 2026-12-14).", act="Cards read v1 tokens.css; 10 also hardcode v1 hexes.", rep="Open BottomNav, Button, Checkbox… cards; compare action colour with #F5835B.",
      ev="REG-04 compliance report (CM-D05)", impact="Reference library shows unapproved colours; risk of wrong implementation.", root="Design token (reference token file)", fix="Re-theme all cards in one pass (offered; awaiting go-ahead).", owner="Design system", status="Triaged", retest="Not run", req="REG-01; VI-QA01"),
 dict(id="DEF-0004", cls=["COMM", "UX"], sev="P2", screen="SCR-BOOK-REVIEW", comp="CR-TX-01", tp="TP-10", module="Booking (mockup)", build=BUILD_MOCK, platform="Web reference", lang="AR",
      desc="Review mockup shows only the instant-booking label.", exp="Label depends on the booking model: تأكيد الحجز or إرسال طلب الحجز (Ch09 §10.1); model clear before submission.", act="Only تأكيد الحجز drawn.", rep="Open the Review screen in the mockups canvas.",
      ev="Text extracted from mockups/project/Review.dc.html on 2026-12-14", impact="Design reference incomplete for request-based salons.", root="Individual screen (mockup)", fix="Add the request-based variant per TP-10.", owner="Design", status="Identified", retest="Not run", req="Ch09 §10.1; PE-QA; TP-10"),
 dict(id="DEF-0005", cls=["UX"], sev="P3", screen="SCR-BOOK-REVIEW", comp="CL-12", tp="TP-10", module="Booking (mockup)", build=BUILD_MOCK, platform="Web reference", lang="AR",
      desc="Review sections have no edit action.", exp="Each editable section allows modification without resetting the booking (Ch09 §9.4).", act="No تعديل action per section.", rep="Open the Review screen.",
      ev="Text extracted from Review.dc.html", impact="Customer may restart instead of editing.", root="Individual screen (mockup)", fix="Add per-section edit (PA-01) per TP-10.", owner="Design", status="Identified", retest="Not run", req="Ch09 §9.4"),
 dict(id="DEF-0006", cls=["STATE"], sev="P3", screen="SCR-BOOK-OUTCOME", comp="CR-SS-04", tp="TP-11", module="Booking (mockup)", build=BUILD_MOCK, platform="Web reference", lang="AR",
      desc="Outcome mockup shows only the confirmed variant.", exp="Request submitted, pending, confirmed, failure and unknown variants (Ch09 §10.2; Ch06 §7.13).", act="Confirmed only.", rep="Open the Confirmed screen.",
      ev="Text extracted from Confirmed.dc.html", impact="Other outcomes lack a reviewed design.", root="Individual screen (mockup)", fix="Draw variants per TP-11 (the REG-05 card already previews them).", owner="Design", status="Identified", retest="Not run", req="Ch09 §10.2"),
 dict(id="DEF-0007", cls=["DOC"], sev="P3", screen="—", comp="—", tp="—", module="Constitution", build="Module 00 Ch04, Ch01, Ch07, Ch10", platform="Documentation", lang="EN",
      desc="Identifier collisions inside the constitution (QC-06, QC-07).", exp="Stable unique identifiers (Ch10 §11.1).", act="25 IDs used in two chapters; LS-R used twice inside Ch04.", rep="See SALONA_Requirement_Traceability_Matrix.md collisions table.",
      ev="Parser output qa_parse.py over constitution files", impact="Ambiguous references in audits and defects.", root="Documentation / registry", fix="Use chapter-qualified keys; owner may renumber in Module 00.", owner="Product owner", status="Triaged", retest="Not run", req="Ch10 GOV-R; Ch10 §11.1"),
 dict(id="DEF-0008", cls=["A11Y", "TOK"], sev="P2", screen="—", comp="SL-04", tp="—", module="Colour", build="Ch02 v1.0 palette", platform="Computed contrast", lang="—",
      desc="Ch02 warning #A66A16 on white measures 4.47:1, below 4.5:1 for normal text.", exp="4.5:1 (Ch02 §10.1).", act="4.47:1 (U-C4).", rep="Compute contrast #A66A16 / #FFFFFF.",
      ev="Design Center 1.0.0 finding U-C4; REG-01 contrast table", impact="Warning text could fail contrast.", root="Design token", fix="REG-01 v1.1.0 sets warning #946414 (approved 2026-12-14).", owner="Design system", status="Corrected", retest="Registry contrast recomputed; implementation retest Not run", req="Ch02 §10.1; VI-QA06"),
]
# Tests actually executed in this project (Design Center only)
DC_TESTS = [
 ("DCT-001", "REG-05 card renders without script errors (catalogue, compare, states, overlay views)", "Headless Chrome, 1140px, Design Center 1.6.0 working copy", "Pass", "Screenshots reviewed 2026-12-14 (thread session); defects fixed: sheet overlay, checkbox icon, segment labels"),
 ("DCT-002", "REG-05 specification validator (component IDs, width tokens, region rules CMB-01–08)", "scr_build.py over REG-04/REG-03 data", "Pass", "0 errors (screen-template-registry/SALONA_Template_Compliance_Report.md)"),
 ("DCT-003", "REG-04 card renders (overview, playground, state matrix, dashboard)", "Headless Chrome, Design Center 1.5.0", "Pass", "Render check 2026-12-14"),
 ("DCT-004", "REG-03 token validator (0 errors, 71 same-name matches, 17 aliases)", "tok_build.py", "Pass", "token-registry/SALONA_Token_Compliance_Report.md"),
]
