# Writes the 14 REG-06 files from qa_build. Run: python3 qa_write.py OUTDIR
import sys, os, json, collections
import qa_build as B, qa_data as D, qa_parse as P
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/qa_out"; os.makedirs(OUT, exist_ok=True)
H = f"Version {D.VERSION} · {D.DATE} · REG-06 · Subject to final product owner approval\n\n"
def tbl(head, rows):
    esc = lambda v: str(v).replace("|", "\\|").replace("\n", " ")
    return "| " + " | ".join(head) + " |\n|" + "---|" * len(head) + "\n" + "".join("| " + " | ".join(esc(c) for c in r) + " |\n" for r in rows) + "\n"
def W(name, text): open(f"{OUT}/{name}", "w").write(text)
J = lambda l: ", ".join(l) if l else "—"
CONF = sorted(D.CONFLICTS, key=lambda q: q[0])
NOTICE = ("> **Evidence notice.** No customer application, build, repository or test environment was available. Every implementation status is Unknown and every "
          "application verification is Not tested. Design Center cards and mockups are design references (EV-02) and never prove working functionality. "
          "No score in this registry was produced by self-assessment.\n\n")

# ---------- 1. Master registry ----------
m = f"# SALONA — Master Quality Standards Registry\n\n{H}{NOTICE}"
m += "## 1. Purpose and authority\n\nREG-06 is the single register for quality requirements, verification, defects and release decisions. It does not create a new quality standard: the methods are Ch10 Design Governance & Quality (§18 Product Craft Score, §21 audits, §22 acceptance, §23 Screen Quality Index, §24 gates, §25 defects, §26 testing, §33 regression, §35 release, §36 pilot). Where the REG-06 brief and Ch10 differ, Ch10 is kept and the difference is logged (Quality conflict register, §20).\n\n"
m += "## 2. Assessment levels\n\n" + tbl(["Level", "Name", "Scope"], D.LEVELS)
m += "## 3. Assessment statuses\n\nCh10 §23.5 approves five statuses. The brief's seven are a view mapped onto them (QC-01). *Not verified* is never *Failed*, and *Not applicable* is never *Missing*.\n\n" + tbl(["Ch10 status", "Meaning"], D.STATUS_CH10) + tbl(["Brief status", "Recorded as (Ch10)", "Rule"], D.STATUS_MAP)
m += "## 4. Evidence types\n\nEvery verification record names environment, build/version, platform, language, date and test conditions. A mockup or Design Center card (EV-02) is never evidence of working functionality.\n\n" + tbl(["ID", "Type", "Ch10 §26.4 source"], D.EVIDENCE)
m += "## 5. Screen Quality Index (Ch10 §23)\n\nContribution = rating ÷ 5 × weight. Ratings 1–5. A dimension is excluded only when genuinely not applicable, with a written reason; its weight is redistributed proportionally across the remaining dimensions (§23.2). An unverified dimension is never counted as passed: the SQI is reported as *Incomplete* until every applicable dimension is rated with evidence. A score never compensates for a failed mandatory gate or an open P0/P1 defect.\n\n"
m += tbl(["ID", "Ch10 dimension", "Brief alias (QC-02)", "Weight", "§22 acceptance group"], [(a, b, c, w, B.D.SQI_GROUP[a]) for a, b, c, w in D.SQI]) + tbl(["Rating", "Meaning"], D.SQI_RATING) + tbl(["Score ≥", "Band"], D.SQI_BANDS) + "Target: 90 (Ch10 §23.4).\n\n"
m += "## 6. Product Craft Score (Ch10 §18)\n\n" + tbl(["ID", "Dimension", "Weight"], D.PCS) + tbl(["Rating", "Meaning"], D.PCS_RATING) + tbl(["Score ≥", "Band"], D.PCS_BANDS) + "Target: 90. The score is produced by an authorized reviewer, never by the designer of the item (Ch10 §20 independent review).\n\n"
m += "## 7. Requirement inventory\n\n" + tbl(["Kind", "Count"], collections.Counter(r["kind"] for r in B.REQ).most_common()) + f"Total {len(B.REQ)} records from Ch01–Ch10 ({sum(1 for r in B.REQ if r['status']=='Approved')} Approved, {sum(1 for r in B.REQ if r['status']!='Approved')} Proposed from Ch04). {len(P.DUP)} repeated rows inside a chapter were skipped; {len(P.COLL)} IDs occur in two chapters and are keyed by chapter (QC-06). Full list: `salona-quality-requirements.json` and `SALONA_Requirement_Traceability_Matrix.md`.\n\n"
m += "## 8. Audits\n\nEach audit runs against its governing registry. Results below are the current state, not a certification.\n\n"
AUD = [("Colour", "REG-01 v1.1.0", "Registry contrast computed; cards still on v1 neutrals (DEF-0003)", "Not tested in app"),
       ("Typography", "REG-02 v1.0.0", "Font files verified (REG-02 evidence)", "Not tested in app"),
       ("Design tokens", "REG-03 v1.0.0", "Static audit of Design Center and mockups (§13)", "Not tested in app"),
       ("Components", "REG-04 v1.0.0", "75 components; 43 interactive cards; 6 Ch05 components without demo", "Not tested in app"),
       ("Templates", "REG-05 v1.0.0", "Validator 0 errors (DCT-002)", "Not tested in app"),
       ("Functional", "Functional Blueprint", "Blueprint not available", "Blocked"),
       ("UX", "Ch06, Ch09", "—", "Not tested"),
       ("Anti-generic design", "Ch03 TC-P01–32, Ch10 AI-01–32", "Prohibited pattern register recovered (§9)", "Not tested"),
       ("Navigation (4 tabs)", "Ch06 §4", "—", "Not tested"),
       ("System states", "Ch07", "REG-05 state matrix: 130 of 224 cells applicable", "Not tested"),
       ("Arabic", "Ch08, REG-02", "—", "Not tested"),
       ("Accessibility WCAG 2.2 AA", "Ch08", "Computed contrast only", "Not tested"),
       ("Commercial", "Ch09", "Mockup defects DEF-0004", "Not tested"),
       ("Booking integrity", "Ch09, Functional Blueprint", "Blueprint not available", "Blocked"),
       ("Journeys", "Ch08 AJ-01–25", "Inventory recovered (§10)", "Not tested"),
       ("Interruptions", "Ch06 NS, Ch09", "14 conditions mapped (§11)", "Not tested"),
       ("Responsive 320–1440", "Ch04, REG-05", "Preview width switching in the REG-05 card is not responsive testing", "Not tested"),
       ("Content stress", "REG-05 FX-01–12", "Fictional fixtures defined", "Not tested"),
       ("Performance", "Ch09, Ch10 §26", "No measurements exist; none are estimated", "Not tested"),
       ("Privacy and security", "Ch08 RB-13, Ch10 G05", "—", "Not tested")]
m += tbl(["Audit", "Governing source", "Current finding", "Application status"], AUD)
m += "## 9. Prohibited-pattern register (anti-generic audit)\n\n" + tbl(["Key", "Pattern", "Source"], [(r["key"], r["text"], r["src"]) for r in B.REQ if r["kind"] == "Prohibited pattern"])
m += "## 10. Approved journey inventory (Ch08 §15)\n\n" + tbl(["ID", "Journey", "Priority", "Templates (proposed)", "NS scenarios"], [(j["id"], j["name"], j["priority"], J(j["templates"]), J(j["ns"])) for j in B.JOURNEYS])
m += "## 11. Interruption conditions\n\n" + tbl(["Condition", "Governing scenario"], D.INTERRUPT)
m += "## 12. Defect classification\n\n" + tbl(["Severity", "Name", "Definition (Ch10 §25.1)", "Release effect"], D.SEVERITY) + tbl(["Class", "Area"], D.CLASSES)
m += "Lifecycle: " + " → ".join(D.LIFECYCLE) + ".\n\nRoot-cause levels: " + "; ".join(D.ROOT) + ". The correction is made at the highest affected level (a token defect is fixed in REG-03, not screen by screen).\n\n"
m += "### Correction workflow\n\n" + "".join(f"{i}. {s}\n" for i, s in enumerate(D.WORKFLOW, 1)) + "\nAudit mode records findings only. Implementation of a correction is a separate, authorized step; an auditor never changes the customer application during an audit.\n\n"
m += "## 13. Token compliance (REG-03 static audit)\n\n" + tbl(["Scope", "Lengths found", "Off-scale", "Source"], B.TOKENS) + "This is a static file audit of design references. Application token compliance is Not tested.\n\n"
m += "## 14. Automated checks and visual regression\n\nAutomated checks (contrast computation, validators, lint) find a subset of defects. They are never accessibility certification and never replace assistive-technology or manual testing (Ch10 §26). Visual regression needs approved baselines captured from a real build; none exist yet (`SALONA_Visual_Regression_Register.md`).\n\n"
m += "## 15. Release gates (Ch10 §24)\n\n" + tbl(["Gate", "Requirement", "Linked RB (proposed, QC-13)", "Status"], [(g["id"], g["text"], J(g["rb"]), g["status"]) for g in B.GATES]) + "A failed or unverified mandatory gate blocks release whatever the SQI or PCS score.\n\n"
m += "## 16. Release readiness statuses\n\nDesign, implementation and release statuses are kept separate (QC-05).\n\n" + tbl(["Status", "Ch10 source"], D.READINESS) + tbl(["Resource", "Status", "Basis"], B.READY)
m += "## 17. Dashboard metrics\n\nEvery metric shows numerator and denominator. No percentage is shown where the numerator has no evidence behind it.\n\n" + tbl(["Metric", "Value", "Of", "Definition"], B.METRICS)
m += "## 18. Quality Center (Design Center)\n\nThe Design Center card *Quality Center* shows every register in this folder, generated from the same data. Its assessment tool lets a reviewer select an item and build, rate each SQI or PCS dimension, mark N/A with a reason or Not verified, attach evidence references, draft defects and record tests. It calculates with the Ch10 weights and redistribution, keeps unverified dimensions visible, blocks on gates and P0/P1 defects, and never approves anything. Entries stay in the browser session and export as JSON; nothing is written back to registers without review.\n\n"
m += "## 19. Pilot readiness\n\nSee `SALONA_Pilot_Readiness_Assessment.md`: 16 areas from Ch10 §36.2, all Not assessed.\n\n"
m += "## 20. Quality conflict register\n\n" + tbl(["ID", "Topic", "Conflict", "Handling", "Status"], CONF)
m += "## 21. Files\n\n" + "".join(f"- {f}\n" for f in FILES) if (FILES := ["SALONA_Master_Quality_Standards_Registry.md", "salona-quality-requirements.json", "SALONA_Requirement_Traceability_Matrix.md", "SALONA_Component_Quality_Register.md",
  "SALONA_Screen_Quality_Register.md", "SALONA_Journey_Quality_Register.md", "SALONA_Product_Craft_Assessment.md", "SALONA_Accessibility_Verification_Register.md", "SALONA_Defect_Register.md",
  "SALONA_Test_Register.md", "SALONA_Release_Gate_Register.md", "SALONA_Visual_Regression_Register.md", "SALONA_Pilot_Readiness_Assessment.md", "SALONA_Quality_Changelog.md"]) else ""
m += "## 22. Audit of the Quality Center (brief §48)\n\nRun on 2026-12-14 against Design Center 1.7.0 (artifact version 1797273593-8ff6), headless Chrome 1140px. This is the author's own check, not an independent review.\n\n" + tbl(["Check", "Result", "Evidence"], [
 ("22 in-page checks of scoring and data rules (weights, all-5 = 100, all-3 = 60, N/A redistribution, unverified stays Incomplete, no rating without evidence, gates block, unique keys)", "22 of 22 pass", "Self-audit view; evidence/q_self.png"),
 ("Generator self-checks", "0 errors", "qa_build.py"),
 ("Worked example: 10 dimensions rated 4, QA-10 Not verified, QA-11 N/A", "Incomplete, 71.4 on 89.2 weight, highest possible 82.2 (hand-checked)", "evidence/q_as.png"),
 ("Views render without script errors (overview, requirements, assess, defects, gates, self-audit)", "Pass", "evidence/*.png"),
 ("No fabricated data: every count derives from records; no screen scored; no scenario test executed", "Confirmed by checks above", "—"),
 ("Not checked", "Keyboard and screen-reader use of the card, narrow widths, the published artifact in a real browser", "Not tested")])
m += "\n## 23. Approval\n\nSALONA MASTER QUALITY STANDARDS REGISTRY v1.0.0, subject to final product owner approval. Not approved by its author.\n"
W(FILES[0], m)

# ---------- 2. JSON ----------
js = dict(registry="REG-06", name="Salona Master Quality Standards Registry", version=D.VERSION, date=D.DATE, status="Ready for design approval", builds=dict(design_center=D.BUILD_DC, mockups=D.BUILD_MOCK),
          levels=D.LEVELS, statuses=dict(ch10=D.STATUS_CH10, brief_map=D.STATUS_MAP), evidence=D.EVIDENCE,
          sqi=dict(dimensions=[dict(id=a, name=b, alias=c, weight=w, group=D.SQI_GROUP[a]) for a, b, c, w in D.SQI], ratings=D.SQI_RATING, bands=D.SQI_BANDS, target=90),
          pcs=dict(dimensions=[dict(id=a, name=b, weight=w) for a, b, w in D.PCS], ratings=D.PCS_RATING, bands=D.PCS_BANDS, target=90),
          severity=D.SEVERITY, classes=D.CLASSES, lifecycle=D.LIFECYCLE, root_causes=D.ROOT, workflow=D.WORKFLOW, readiness=D.READINESS,
          requirements=[{k: t[k] for k in ("key", "id", "ch", "src", "kind", "text", "extra", "status", "registry", "templates", "journeys", "test", "impl", "verif", "evidence", "defects")} for t in B.TRACE],
          collisions=P.COLL, components=B.COMPONENTS, screens=B.SCREENS, journeys=B.JOURNEYS, tests=B.TESTS, defects=D.DEFECTS, gates=B.GATES,
          release_blocking=[{k: r[k] for k in ("id", "text", "src")} for r in B.RB], release_readiness=[{k: r[k] for k in ("id", "text", "src")} for r in B.RR],
          pilot=[dict(area=a, required=q, status="Not assessed") for a, q in zip(D.PILOT, D.PILOT_REQ)], interruptions=D.INTERRUPT, token_audit=B.TOKENS,
          metrics=[dict(metric=a, value=b, of=c, definition=d) for a, b, c, d in B.METRICS], conflicts=[dict(id=a, topic=b, conflict=c, handling=d, status=e) for a, b, c, d, e in CONF], self_check_errors=B.ERR)
W(FILES[1], json.dumps(js, ensure_ascii=False, indent=1))

# ---------- 3. Traceability ----------
t = f"# SALONA — Requirement Traceability Matrix\n\n{H}{NOTICE}Chain: constitution requirement → functional requirement → registry → token → component → template → screen → journey → acceptance criterion → test → evidence → defect. Functional requirements are blank until the Functional Blueprint exists (QC-12). Token and component links are held in REG-03/REG-04/REG-05 and resolved through the template column.\n\n"
t += "## Coverage\n\n" + tbl(["Chapter", "Records", "With template link", "Verified"], [(f"Ch{c:02d} {P.TITLE[c]}", n, sum(1 for x in B.TRACE if x["ch"] == c and x["templates"]), 0) for c, n in sorted(collections.Counter(x["ch"] for x in B.TRACE).items())])
t += "## Cross-chapter ID collisions (QC-06)\n\n" + tbl(["ID", "Keys"], [(k, J(v)) for k, v in P.COLL.items()])
for c in range(1, 11):
    rows = [(x["key"], x["kind"], x["text"][:140], x["src"], x["status"], x["registry"], J(x["templates"]), J(x["journeys"]), x["test"] or "—", x["verif"], J(x["defects"])) for x in B.TRACE if x["ch"] == c]
    t += f"## Ch{c:02d} {P.TITLE[c]}\n\n" + tbl(["Key", "Kind", "Requirement", "Source", "Status", "Registry", "Templates", "Journeys", "Test", "Verification", "Defects"], rows)
W(FILES[2], t)

# ---------- 4. Component register ----------
c = f"# SALONA — Component Quality Register (L1)\n\n{H}{NOTICE}Ch10 §21 component audit. Component IDs from REG-04. A card is a design reference, not an implementation.\n\n"
c += tbl(["ID", "Component", "Source", "Spec", "Design reference", "Used by templates", "States", "Implementation", "Verification", "Defects", "Status"],
         [(x["id"], x["name"], x["src"], x["spec"], x["ref"], J(x["used_by"]), x["states"], x["impl"], x["verif"], J(sorted(set(x["defects"]))), x["status"]) for x in B.COMPONENTS])
W(FILES[3], c)

# ---------- 5. Screen register ----------
s = f"# SALONA — Screen Quality Register (L2)\n\n{H}{NOTICE}SQI is not scored for any screen: there is no application build, and rating my own mockups would be self-approval (Ch10 §20). The Quality Center tool is ready for an authorized reviewer.\n\n"
s += tbl(["Screen", "Name", "Module", "Template", "ID source", "Mockup", "Design", "Functional", "Implementation", "SQI", "Defects", "Status"],
         [(x["id"], f"{x['en']} / {x['ar']}", x["module"], x["tp"], x["id_src"], x["mock"], x["design"], x["func"], x["impl"], x["sqi"], J(x["defects"]), x["status"]) for x in B.SCREENS])
s += "## Screen audit workspace (per screen)\n\nFor each screen the reviewer records: 1 screen ID, 2 build, 3 environment, 4 platform, 5 language, 6 template, 7 governing requirements, 8 functional source, 9 components used, 10 states covered, 11 commercial content, 12 Arabic check, 13 accessibility check, 14 SQI ratings with evidence, 15 N/A reasons, 16 unverified dimensions, 17 defects, 18 gate effects, 19 reviewer, 20 decision. The Quality Center card holds this form.\n\n"
s += "## Before/after verification\n\nA correction is verified by repeating the original reproduction steps on the corrected build, attaching before and after evidence of the same type, running regression on dependants (Ch10 §33), and recording the retest result. A correction to a design reference is not a correction to the app.\n"
W(FILES[4], s)

# ---------- 6. Journeys ----------
j = f"# SALONA — Journey Quality Register (L3)\n\n{H}{NOTICE}Journeys from Ch08 §15.1 (AJ-01–25). Template mapping is proposed from REG-05 and needs owner confirmation.\n\n"
j += tbl(["ID", "Journey", "Priority", "Templates", "Screens", "NS scenarios", "Status", "Evidence"], [(x["id"], x["name"], x["priority"], J(x["templates"]), J(x["screens"]), J(x["ns"]), x["status"], x["evidence"]) for x in B.JOURNEYS])
j += "## Interruptions to test on every Critical journey\n\n" + tbl(["Condition", "Governing scenario"], D.INTERRUPT)
W(FILES[5], j)

# ---------- 7. Product craft ----------
p = f"# SALONA — Product Craft Assessment\n\n{H}{NOTICE}Ch10 §18. No assessment has been recorded. The Quality Center tool calculates the score once an authorized reviewer rates every dimension with evidence.\n\n"
p += tbl(["ID", "Dimension", "Weight", "Rating", "Evidence"], [(a, b, w, "Not rated", "—") for a, b, w in D.PCS]) + tbl(["Rating", "Meaning"], D.PCS_RATING) + tbl(["Score ≥", "Band"], D.PCS_BANDS)
p += "## Anti-generic checks\n\nThe prohibited-pattern register (Ch03 TC-P, Ch10 AI) is the checklist for PC-D1 and PC-D7. Owner preferences recorded 2026-12-14: no peach header panels, no decorative arches, white headers.\n"
W(FILES[6], p)

# ---------- 8. Accessibility ----------
aa = [x for x in B.TRACE if x["ch"] == 8]
a = f"# SALONA — Accessibility Verification Register\n\n{H}{NOTICE}Target WCAG 2.2 AA (Ch08). Automated contrast computation is the only check performed, on registry values. It is not certification.\n\n"
a += "## Release-blocking conditions (Ch08 §17.3)\n\n" + tbl(["ID", "Condition", "Status"], [(r["id"], r["text"], "Not tested") for r in B.RB])
a += "## Computed evidence\n\n" + tbl(["Check", "Result", "Evidence"], [("REG-01 contrast table", "Computed for approved pairs", "colour-registry/SALONA_Colour_Accessibility_Report.md"), ("DEF-0008 warning colour", "Corrected in registry (#946414)", "REG-01 v1.1.0")])
a += "## Ch08 requirements\n\n" + tbl(["Key", "Kind", "Requirement", "Verification"], [(x["key"], x["kind"], x["text"][:160], x["verif"]) for x in aa])
W(FILES[7], a)

# ---------- 9. Defects ----------
F = ["id", "cls", "sev", "screen", "comp", "tp", "module", "build", "platform", "lang", "desc", "exp", "act", "rep", "ev", "impact", "root", "fix", "owner", "status", "retest"]
FN = ["ID", "Class", "Severity", "Screen", "Component", "Template", "Module", "Build", "Platform", "Language", "Description", "Expected", "Actual", "Reproduction", "Evidence", "Impact", "Root cause", "Proposed correction", "Owner", "Status", "Retest"]
d = f"# SALONA — Defect Register\n\n{H}21 fields per defect (Ch10 §25). These defects were found in design references and documentation; none is an application defect, because the application was not available.\n\n"
for x in D.DEFECTS:
    d += f"## {x['id']} · {x['sev']} · {'/'.join(x['cls'])}\n\n" + tbl(["Field", "Value"], [(n, "/".join(x[k]) if isinstance(x[k], list) else x[k]) for n, k in zip(FN, F)]) + f"Governing requirement: {x['req']}\n\n"
W(FILES[8], d)

# ---------- 10. Tests ----------
ts = f"# SALONA — Test Register\n\n{H}Executed tests are design-reference checks only. Scenario tests are registered from the approved scenario registers and are Not executed; none is marked passed.\n\n"
ts += "## Executed\n\n" + tbl(["ID", "Test", "Environment", "Build", "Result", "Evidence"], [(x["id"], x["title"], x["env"], x["build"], x["result"], x["evidence"]) for x in B.TESTS if x["status"] == "Executed"])
ts += "## Registered, not executed\n\n" + tbl(["ID", "Scenario", "Level", "Environment", "Templates", "Status"], [(x["id"], x["title"], x["level"], x["env"], J(x["templates"]), x["status"]) for x in B.TESTS if x["status"] != "Executed"])
W(FILES[9], ts)

# ---------- 11. Gates ----------
g = f"# SALONA — Release Gate Register\n\n{H}{NOTICE}" + tbl(["Gate", "Requirement", "Source", "Linked RB (proposed)", "Status", "Evidence", "Note"], [(x["id"], x["text"], x["src"], J(x["rb"]), x["status"], x["evidence"], x["note"]) for x in B.GATES])
g += "## Release readiness checklist (Ch10 §35.2)\n\n" + tbl(["ID", "Item", "Status"], [(r["id"], r["text"], "Not verified") for r in B.RR])
g += "## Readiness by resource\n\n" + tbl(["Resource", "Status", "Basis"], B.READY) + "Release decision: **not eligible**. All ten gates are Not verified.\n"
W(FILES[10], g)

# ---------- 12. Visual regression ----------
v = f"# SALONA — Visual Regression Register\n\n{H}No baseline exists. Baselines must come from an approved application build per platform, language (AR, EN) and width (320, 375, 390, 430, 768, 1024, 1280, 1440). Design Center screenshots are references for review, not regression baselines.\n\n"
v += tbl(["Scope", "Baseline", "Build", "Status"], [("Customer application screens", "None", "—", "Not started"), ("Design Center cards", "Review screenshots only", D.BUILD_DC, "Reference only"), ("Mockups canvas", "None", D.BUILD_MOCK, "Reference only")])
v += "## Limits\n\nPixel comparison does not catch reading order, focus, announcements, RTL logic or data correctness. A resized preview is not responsive testing.\n"
W(FILES[11], v)

# ---------- 13. Pilot ----------
pl = f"# SALONA — Five-Salon Pilot Readiness Assessment\n\n{H}Ch10 §36.2. No pilot scope, participating salons, environment or data were provided. Every area is Not assessed. No salon or customer data is used here.\n\n"
pl += tbl(["Area", "Requirement", "Status", "Evidence"], [(a, q, "Not assessed", "—") for a, q in zip(D.PILOT, D.PILOT_REQ)]) + "Pilot decision: not eligible to assess.\n"
W(FILES[12], pl)

# ---------- 14. Changelog ----------
W(FILES[13], f"# SALONA — Quality Changelog\n\n{H}" + tbl(["Version", "Date", "Change"], [("1.0.0", D.DATE, f"First registry. {len(B.REQ)} requirement records traced; {len(B.TESTS)} tests registered ({sum(1 for x in B.TESTS if x['status']=='Executed')} executed); {len(D.DEFECTS)} defects; 10 gates Not verified; {len(CONF)} quality conflicts. Quality Center card added to the Design Center.")]))
print("wrote", len(os.listdir(OUT)), "files to", OUT)
