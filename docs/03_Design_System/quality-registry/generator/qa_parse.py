# Parses every ID-led row in the stored constitution chapters into one requirement inventory. Original IDs are kept; the key is chapter-qualified.
import re, collections, json
C = "/mnt/project-files/design-center/constitution"
FILES = {1: "ch01-design-foundations.md", 2: "ch02-registers.md", 3: "ch03-typography-content.md", 4: "ch04-registers.md", 5: "ch05-component-design.md",
         6: "ch06-navigation-ux.md", 7: "ch07-interaction-system-states.md", 8: "ch08-arabic-accessibility.md", 9: "ch09-product-experience.md", 10: "ch10-governance-quality.md"}
TITLE = {1: "Design Foundations", 2: "Visual Identity", 3: "Typography & Content", 4: "Layout & Spacing", 5: "Component Design", 6: "Navigation & UX",
         7: "Interaction & System States", 8: "Arabic & Accessibility", 9: "Product Experience", 10: "Design Governance & Quality"}
STATUS = {n: "Approved" for n in TITLE}; STATUS[4] = "Proposed"
# kind per (chapter, prefix)
K = {"rule": "Rule", "ac": "Acceptance criterion", "sc": "Scenario", "dec": "Decision", "pro": "Prohibited pattern", "jr": "Journey", "rb": "Release-blocking condition",
     "rr": "Release readiness item", "gate": "Release gate", "dim": "Audit dimension", "sys": "Governing system", "met": "Journey metric", "ev": "Evaluation method", "chg": "Change classification"}
MAP = {
 1: {"DF-V": "rule", "DF-D": "rule", "DF-S": "rule", "DF-T": "rule", "DF-I": "rule", "DF-F": "rule", "DF-C": "rule", "QA-": "ac", "DF-": "dec"},
 2: {"VS-": "sys", "VI-C": "rule", "VI-S": "rule", "VI-G": "rule", "VI-E": "rule", "VI-I": "rule", "VI-QA": "ac", "VI-": "dec"},
 3: {"TC-R": "rule", "TC-QA": "ac", "TC-P": "pro", "TS-": "sc", "TC-": "dec"},
 4: {"LS-S": "rule", "LS-G": "rule", "LS-C": "rule", "LS-R": "rule", "LS-A": "rule", "LS-B": "rule", "LS-QA": "ac", "LS-": "dec"},
 5: {"CD-R": "rule", "CD-QA": "ac", "CD-": "dec"},
 6: {"UX-R": "rule", "UX-QA": "ac", "NS-": "sc", "UX-M": "met", "NV-": "dec"},
 7: {"IS-R": "rule", "IS-QA": "ac", "SS-": "sc", "IS-": "dec"},
 8: {"AA-R": "rule", "AA-QA": "ac", "AJ-": "jr", "AT-I": "sc", "AT-V": "sc", "AT-T": "sc", "AT-AR": "sc", "AT-S": "sc", "RB-": "rb", "AA-": "dec", "AE-": "ev"},
 9: {"PE-R": "rule", "PE-QA": "ac", "PX-B": "sc", "PX-D": "sc", "PX-T": "sc", "PX-R": "sc", "PX-P": "sc", "PX-F": "sc", "PE-": "dec"},
 10: {"GOV-R": "rule", "GS-": "sc", "AI-": "pro", "RR-": "rr", "CH-": "chg", "QA-": "dim", "DG-": "dec",
      "FC-": "ac", "UX-": "ac", "VI-": "ac", "TY-": "ac", "LS-": "ac", "CC-": "ac", "NV-": "ac", "ST-": "ac", "AR-": "ac", "AC-": "ac", "CD-": "ac", "PC-": "ac"},
}
PAT = re.compile(r'^\|?\s*([A-Z]{2,4}(?:-[A-Z]{1,3})?-?[A-Z]{0,3}\d{2,3}(?:-[A-Z])?)\s*[\t|]\s*(.+?)\s*\|?\s*$')
def prefix(i): return re.sub(r'\d+(-[A-Z])?$', '', i)
REQ = []; seen = set(); DUP = []
for ch, fn in FILES.items():
    sec = ""
    for ln, line in enumerate(open(f"{C}/{fn}"), 1):
        s = line.strip()
        h = re.match(r'^(?:#+\s*)?(\d{1,2}\.\d{1,2})\s+(.+)$', s)
        if h and len(s) < 90: sec = h.group(1)
        m = PAT.match(s)
        if not m: continue
        rid = m.group(1); p = prefix(rid)
        kind = MAP[ch].get(p)
        if not kind: continue
        cells = [c.strip() for c in re.split(r'\t|\s\|\s', m.group(2)) if c.strip() and c.strip() != "|"]
        text = cells[0] if cells else ""
        extra = cells[1:] if len(cells) > 1 else []
        key = f"Ch{ch:02d}/{rid}"
        if key in seen: DUP.append(key); continue
        seen.add(key)
        basis = extra[-1] if kind == "rule" and extra and re.fullmatch(r'[SEDH](?: \+ [SEDH])*', extra[-1]) else ""
        REQ.append(dict(key=key, id=rid, ch=ch, sec=sec, kind=K[kind], text=text, extra=" · ".join(x for x in extra if x != basis), basis=basis,
                        status=STATUS[ch] if not (kind == "dec" and extra and extra[-1] in ("Proposed", "Approved")) else extra[-1], src=f"Ch{ch:02d} §{sec}" if sec else f"Ch{ch:02d}", line=ln))
# Ch10 §24 gates and §25 are tabular with G01 etc
for line in open(f"{C}/{FILES[10]}"):
    m = re.match(r'^\|\s*(G\d{2})\s*\|\s*(.+?)\s*\|$', line.strip())
    if m and f"Ch10/{m.group(1)}" not in seen:
        seen.add(f"Ch10/{m.group(1)}"); REQ.append(dict(key=f"Ch10/{m.group(1)}", id=m.group(1), ch=10, sec="24", kind=K["gate"], text=m.group(2), extra="", basis="", status="Approved", src="Ch10 §24", line=0))
# ID collisions across chapters
byid = collections.defaultdict(list)
for r in REQ: byid[r["id"]].append(r["key"])
COLL = {i: ks for i, ks in byid.items() if len(ks) > 1}
if __name__ == "__main__":
    c = collections.Counter((r["ch"], r["kind"]) for r in REQ)
    for ch in TITLE: print(ch, {k: v for (c2, k), v in c.items() if c2 == ch})
    print("total", len(REQ), "dups within chapter", DUP[:10], len(DUP)); print("collisions", len(COLL), list(COLL.items())[:8])
    print(collections.Counter(r["kind"] for r in REQ))
