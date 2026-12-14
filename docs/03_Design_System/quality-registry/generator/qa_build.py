# REG-06 build: joins the parsed constitution requirements with REG-03/04/05 data and the quality data into every register.
# Nothing here invents a result: implementation is Unknown and verification Not tested unless a record in qa_data.DC_TESTS says otherwise.
import sys, collections, re
sys.path[:0] = ["/home/user/gen/qa", "/home/user/gen/cmp", "/home/user/gen/scr", "/home/user/gen/tok"]
import qa_parse as P, qa_data as D, cmp_data as CD, scr_data as SD
import scr_build as SB  # validated REG-05 (component use, template screens)

REQ = P.REQ
TP = {t["num"]: t for t in SD.TEMPLATES}
TPID = lambda n: TP[n]["id"]
CMP = {c["id"]: c for c in CD.C}

# --- template and journey links per scenario ---
NS_TP = collections.defaultdict(set)
for t in SD.TEMPLATES:
    for ns in t["scen"]: NS_TP[ns].add(t["id"])
AJ_TP = {aj: [TPID(n) for n in tps] for aj, (tps, ns) in D.AJ_MAP.items()}
AJ_NS = {aj: ns for aj, (tps, ns) in D.AJ_MAP.items()}
NS_AJ = collections.defaultdict(set)
for aj, ns in AJ_NS.items():
    for n in ns: NS_AJ[n].add(aj)

# --- registry per requirement (chapter default, refined for Ch10 §22 groups and Ch02 sub-areas) ---
G22 = {"FC": "Functional Blueprint (not available)", "UX": "REG-05", "VI": "REG-01; REG-03", "TY": "REG-02", "LS": "REG-03; REG-05", "CC": "REG-02 (content)", "NV": "REG-05; REG-04 navigation",
       "ST": "REG-04 states; REG-05 state matrix", "AR": "REG-02; REG-05 (Arabic)", "AC": "REG-06 accessibility register", "CD": "REG-04", "PC": "REG-06 Product Craft"}
def registry(r):
    i, ch = r["id"], r["ch"]
    if ch == 10 and r["kind"] == "Acceptance criterion": return G22.get(i.split("-")[0], D.REG_BY[10])
    if ch == 2:
        if i.startswith("VI-C") or i.startswith("VI-QA0"): return "REG-01 Colour"
        return "REG-03 Tokens (geometry, elevation, imagery)"
    if ch == 9 and r["kind"] == "Scenario": return "Functional Blueprint (not available); REG-05"
    return D.REG_BY[ch]

def defects_for(r):
    out = []
    for d in D.DEFECTS:
        refs = d["req"]
        if f"Ch{r['ch']:02d} {r['id']}" in refs or (r["id"] in refs and f"Ch{r['ch']:02d}" in refs): out.append(d["id"])
    return out

TRACE = []
for r in REQ:
    tps = sorted(NS_TP.get(r["id"], set())) if r["ch"] == 6 else (AJ_TP.get(r["id"], []) if r["ch"] == 8 else [])
    ajs = sorted(NS_AJ.get(r["id"], set())) if r["ch"] == 6 else ([r["id"]] if r["id"].startswith("AJ-") else [])
    test = ""
    if r["kind"] == "Scenario": test = "TST-" + r["key"].replace("/", "-")
    TRACE.append(dict(r, registry=registry(r), templates=tps, journeys=ajs, test=test, impl="Unknown", verif="Not tested", evidence="None", defects=defects_for(r),
                      func="Functional Blueprint not available" if r["ch"] in (6, 9) else "—"))

# --- tests: one per approved scenario, plus the Design Center checks that were actually run ---
TESTS = []
for r in REQ:
    if r["kind"] == "Scenario":
        TESTS.append(dict(id="TST-" + r["key"].replace("/", "-"), src=r["key"], title=r["text"][:160], level="L3" if r["ch"] in (6, 9) else "L2", env="Customer application (not available)",
                          build="—", status="Not executed", result="—", evidence="—", templates=sorted(NS_TP.get(r["id"], []))))
for t in D.DC_TESTS:
    TESTS.append(dict(id=t[0], src="Design Center", title=t[1], level="Design reference", env=t[2], build=D.BUILD_DC, status="Executed", result=t[3], evidence=t[4], templates=[]))

# --- component register (75 REG-04 components) ---
COMPDEF = collections.defaultdict(list)
for d in D.DEFECTS:
    for cid in re.findall(r"[A-Z]{2}(?:-[A-Z]{2})?-\d{2}", d["comp"]): COMPDEF[cid].append(d["id"])
COMPONENTS = []
for c in CD.C:
    ref = "Interactive card" if c.get("demo") else ("Static card" if c.get("card") else "No Design Center card")
    COMPONENTS.append(dict(id=c["id"], name=c["name"], ar=c["ar"], src=c["src"], spec="Approved" if c["spec"] == "approved" else "Proposed",
                           ref=ref, used_by=sorted({u[0] for u in SB.USED.get(c["id"], [])}), impl="Unknown (no app access)", verif="Not tested",
                           states=len(c.get("states") or []), defects=COMPDEF.get(c["id"], []) + (["DEF-0003"] if c.get("card") else []), status="Not assessed"))

# --- screen register (32 REG-05 screens) ---
SCRDEF = collections.defaultdict(list)
for d in D.DEFECTS:
    if d["screen"].startswith("SCR-"): SCRDEF[d["screen"]].append(d["id"])
SCREENS = []
for s in SD.SCREENS:
    tp = TPID(s["tp"]) if s["tp"] else "—"
    SCREENS.append(dict(id=s["id"], en=s["en"], ar=s["ar"], module=s["module"], tp=tp, id_src=s["id_src"], mock=s["mock"] or "—",
                        design="Design reference (mockup) — not assessed" if s["mock"] else "No design reference", func="Unknown (Functional Blueprint not available)",
                        impl="Unknown", sqi="Not scored", verif="Not tested", defects=SCRDEF.get(s["id"], []), status="Not assessed", commercial=s["commercial"]))

# --- journey register (Ch08 AJ-01–25) ---
JOURNEYS = []
for r in REQ:
    if r["id"].startswith("AJ-"):
        tps = AJ_TP[r["id"]]
        scr = sorted({s["id"] for s in SD.SCREENS if s["tp"] and TPID(s["tp"]) in tps})
        JOURNEYS.append(dict(id=r["id"], name=r["text"], priority=r["extra"], src=r["src"], templates=tps, ns=AJ_NS[r["id"]], screens=scr,
                             status="Not tested", evidence="None", trace="Proposed (QC-09 style: AJ→template mapping needs owner confirmation)"))

# --- release gates (Ch10 §24) ---
# Proposed links (by meaning) from Ch08 §17.3 RB conditions to Ch10 §24 gates; Ch10 does not state them (QC-13)
GATE_LINKS = {"G01": [], "G02": ["RB-02"], "G03": ["RB-03"], "G04": ["RB-04", "RB-11"], "G05": ["RB-13"],
              "G06": ["RB-01", "RB-05", "RB-06", "RB-07", "RB-08", "RB-09", "RB-10", "RB-11", "RB-12"], "G07": ["RB-14"], "G08": ["RB-01", "RB-07"], "G09": [f"RB-{i:02d}" for i in range(1, 15)], "G10": []}
GATES = [dict(id=r["id"], text=r["text"], src=r["src"], rb=GATE_LINKS.get(r["id"], []), status="Not verified", evidence="None", note="No application build, test environment or evidence available")
         for r in REQ if r["kind"] == "Release gate"]
RB = [r for r in REQ if r["kind"] == "Release-blocking condition"]
RR = [r for r in REQ if r["kind"] == "Release readiness item"]

# --- readiness per resource ---
READY = [("REG-01 Colour Registry v1.1.0", "Design approved", "Owner approval 2026-12-14"), ("REG-02 Typography Registry v1.0.0", "Ready for design approval", "Awaiting owner approval"),
         ("REG-03 Token Registry v1.0.0", "Ready for design approval", "Awaiting owner approval; Ch04 Proposed"), ("REG-04 Component Registry v1.0.0", "Ready for design approval", "Awaiting owner approval"),
         ("REG-05 Screen Template Registry v1.0.0", "Ready for design approval", "Awaiting owner approval; SR-D01 card open"), ("REG-06 Quality Standards Registry v1.0.0", "Ready for design approval", "This build; awaiting owner approval"),
         ("Customer application", "Not assessed", "Repository and builds not available"), ("Five-salon pilot", "Not assessed", "No pilot scope, salons or environment provided")]

# --- token compliance (REG-03 audit numbers) ---
TOKENS = [("Design Center component cards", 144, 10, "REG-03 audit"), ("Design Center bundle.css", 35, 19, "REG-03 audit"), ("Mockups canvas", 973, 273, "REG-03 audit")]

# --- metrics: every value has its numerator and denominator ---
cnt = collections.Counter(r["kind"] for r in REQ)
appr = sum(1 for r in REQ if r["status"] == "Approved")
ac = cnt["Acceptance criterion"]; sc = cnt["Scenario"]
ex = [t for t in TESTS if t["status"] == "Executed"]
METRICS = [
 ("Requirements recorded", len(REQ), len(REQ), "All ID-led rows parsed from Ch01–Ch10 plus G01–G10"),
 ("Requirements approved", appr, len(REQ), "Ch04 is Proposed (QC-11)"),
 ("Requirements verified", 0, len(REQ), "No application evidence"),
 ("Requirements with a registry", sum(1 for t in TRACE if t["registry"]), len(REQ), "Chapter default or §22 group"),
 ("Requirements with a template link", sum(1 for t in TRACE if t["templates"]), len(REQ), "Through Ch06 NS and Ch08 AJ only"),
 ("Acceptance criteria verified", 0, ac, "Ch01–Ch10 acceptance criteria"),
 ("Scenario tests executed", 0, sc, "Scenarios need the application"),
 ("Design Center checks passed", sum(1 for t in ex if t["result"] == "Pass"), len(ex), "Executed design-reference checks only"),
 ("Components verified", 0, len(COMPONENTS), "REG-04 components"),
 ("Components with interactive card", sum(1 for c in COMPONENTS if c["ref"] == "Interactive card"), len(COMPONENTS), "Design reference only, not implementation"),
 ("Screens with SQI score", 0, len(SCREENS), "Not scored: no app; self-scoring own mockups would be self-approval"),
 ("Screens with a design reference", sum(1 for s in SCREENS if s["mock"] != "—"), len(SCREENS), "Mockups canvas"),
 ("Journeys verified", 0, len(JOURNEYS), "Ch08 AJ-01–25"),
 ("Release gates verified", 0, len(GATES), "Ch10 §24"),
 ("Open defects", sum(1 for d in D.DEFECTS if d["status"] not in ("Closed", "Verified")), len(D.DEFECTS), "Design-reference and documentation defects"),
 ("Open P0/P1 defects", sum(1 for d in D.DEFECTS if d["sev"] in ("P0", "P1") and d["status"] not in ("Closed", "Verified")), len(D.DEFECTS), ""),
 ("Pilot areas assessed", 0, len(D.PILOT), "No pilot scope"),
 ("Open quality conflicts", sum(1 for q in D.CONFLICTS if q[4] == "Open"), len(D.CONFLICTS), "QC register"),
]

# --- self checks (run in build; card repeats calculation checks in JS) ---
ERR = []
if abs(sum(w for *_, w in D.SQI) - 100) > 0.01: ERR.append("SQI weights do not sum to 100")
if abs(sum(w for *_, w in D.PCS) - 100) > 0.01: ERR.append("PCS weights do not sum to 100")
if len(GATES) != 10: ERR.append("Expected 10 gates")
if len(JOURNEYS) != 25: ERR.append("Expected 25 journeys")
for t in TESTS:
    if t["status"] != "Executed" and t["result"] not in ("—",): ERR.append(f"{t['id']} has a result without execution")
for t in TRACE:
    if t["verif"] != "Not tested": ERR.append(f"{t['key']} verification set without evidence")
ids = [t["id"] for t in TESTS]
if len(ids) != len(set(ids)): ERR.append("duplicate test ids")
for aj, tps in AJ_TP.items():
    for tp in tps:
        if tp not in {t["id"] for t in SD.TEMPLATES}: ERR.append(f"{aj} unknown template {tp}")

if __name__ == "__main__":
    print(len(TRACE), len(TESTS), len(COMPONENTS), len(SCREENS), len(JOURNEYS), len(GATES), "errors", ERR[:5])
    for m in METRICS: print(m)
