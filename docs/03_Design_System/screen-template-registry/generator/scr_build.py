import sys, json, collections
sys.path.insert(0, "/home/user/gen/tok"); sys.path.insert(0, "/home/user/gen/cmp"); sys.path.insert(0, "/home/user/gen/scr")
import scr_data as D, cmp_data as CD, tok_build as TB
CMP = {c["id"]: c for c in CD.C}
T = D.TEMPLATES; byn = {t["num"]: t for t in T}
ERR, WARN = [], []
for t in T:
    assert len(t["regions"]) == 12 and set(t["regions"]) <= set("ROCX-"), t["id"]
    assert len(t["states"]) == 14 and set(t["states"]) <= set("A-"), t["id"]
    for k in ("req", "opt", "cond"):
        for c in t[k]:
            if c not in CMP: ERR.append(f"{t['id']} {k}: unknown component {c}")
    allc = t["req"] + t["opt"] + t["cond"]
    if len(allc) != len(set(allc)): ERR.append(f"{t['id']}: component listed twice")
    for r, b, c in D.BLUE[t["num"]]:
        if c != "—" and c not in allc: ERR.append(f"{t['id']} preview block {b} uses {c} not in its component lists")
        if t["regions"][D.RG.index(r)] in "X-": ERR.append(f"{t['id']} preview block {b} sits in region {r} which is {D.USE[t['regions'][D.RG.index(r)]]}")
    w = t["width"].split(";")[0].strip()
    if w.startswith("layout.") and w not in TB.by: ERR.append(f"{t['id']} width token {w} missing")
    for ct in t["content"]: assert ct in [c[0] for c in D.CONTENT], ct
    assert t["action"] in ["—"] + [a[0] for a in D.ACTIONS], t["action"]
    for s in t["scen"]: assert s.startswith("NS-") and 1 <= int(s[3:]) <= 36, s
# anatomy combination rules
R = lambda t, rg: t["regions"][D.RG.index(rg)]
RULES = [
 ("CMB-01", "Every destination has a header region (outcome and temporary interfaces use their own)", lambda t: R(t, "RG-01") in "RO" if t["num"] in (11, 15) else R(t, "RG-01") == "R", "Ch06 §3.7, §3.9"),
 ("CMB-02", "Sticky commercial or confirmation action never stacks with bottom navigation", lambda t: not (t["action"] in ("PA-03", "PA-04", "PA-06") and R(t, "RG-11") == "R"), "Ch06 §3.9; SR-D04"),
 ("CMB-03", "A commercial summary + action or confirmation region needs a commercial region", lambda t: t["action"] not in ("PA-04", "PA-06") or R(t, "RG-07") in "RC", "Ch09 §9.2–9.4"),
 ("CMB-04", "Focused booking tasks, authentication and outcome prohibit bottom navigation", lambda t: R(t, "RG-11") == "X" if t["fam"] in ("Booking task", "Outcome") or t["num"] == 5 else True, "Ch06 §3.9"),
 ("CMB-05", "Configuration appears only together with a selection or commercial region", lambda t: R(t, "RG-06") in "X-" or R(t, "RG-05") != "-" or R(t, "RG-07") != "-", "Ch06 §5.11–5.12"),
 ("CMB-06", "Temporary interfaces are overlays and never carry navigation", lambda t: t["num"] != 15 or (R(t, "RG-12") == "R" and R(t, "RG-11") == "X"), "Ch06 §4.1"),
 ("CMB-07", "Every template has a feedback region for its applicable states", lambda t: R(t, "RG-09") in "RC", "Ch07; Ch10 §8.9"),
 ("CMB-08", "Templates with retrieval failure also define recovery", lambda t: t["states"][7] == "-" or t["states"][13] == "A", "Ch07 ER; Ch06 §6.4"),
]
RULE_RESULTS = []
for rid, text, fn, src in RULES:
    bad = [t["id"] for t in T if not fn(t)]
    RULE_RESULTS.append((rid, text, src, bad))
    if bad: ERR.append(f"{rid} fails for {', '.join(bad)}")
# dependency map
USED = collections.defaultdict(list)
for t in T:
    for k in ("req", "opt", "cond"):
        for c in t[k]: USED[c].append((t["id"], k))
UNUSED = [c for c in CMP if c not in USED and not c.startswith("SH-")]
# mockup evidence: Design Center cards that each mockup screen renders (token-registry/generator/screens.json)
scr = json.load(open("/home/user/gen/tok/_screens.json"))["screens"]
MOCKCARDS = collections.defaultdict(list)
for card, screens in scr.items():
    for s in screens: MOCKCARDS[s].append(card)
for s in D.SCREENS:
    t = byn.get(s["tp"])
    s["template"] = t["id"] if t else "—"
    s["states"] = [D.STATES[i][0] for i, a in enumerate(t["states"]) if a == "A"] if t else []
    s["components"] = (t["req"] + t["cond"]) if t else []
    s["mock_cards"] = sorted(MOCKCARDS[s["mock"]]) if s["mock"] else []
    s["impl"] = "Unknown (no app access)"; s["verify"] = "Not run"
for t in T:
    t["screens"] = [s["id"] for s in D.SCREENS if s["tp"] == t["num"]]
    t["journeys"] = [j for j, ns in D.JOURNEYS if t["num"] in ns]
    t["impl"] = "Unknown (no app access)"; t["verify"] = "Not run"
    t["approval"] = "Proposed in REG-05 v1.0.0 (awaiting owner approval)"
    t["basis_txt"] = "Derived from approved chapters" if t["basis"] == "approved" else "New structure proposed from approved rules"
if __name__ == "__main__":
    print("errors", len(ERR)); [print(" ", e) for e in ERR]
    for r in RULE_RESULTS: print(r[0], "ok" if not r[3] else r[3])
    print("unused REG-04 components:", UNUSED)
