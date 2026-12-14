import json, sys
sys.path.insert(0, "/home/user/gen/scr")
import scr_build as B
D, T, CMP, TB = B.D, B.T, B.CMP, B.TB
col = {k: v["hex"] for k, v in json.load(open("/home/user/gen/cmp/_col.json")).items()}
css = ";".join(f"--{k.replace('.', '-')}:{v}" for k, v in col.items())
NS = {}
for line in open("/mnt/project-files/design-center/constitution/ch06-navigation-ux.md"):
    if line.startswith("NS-"):
        p = line.rstrip("\n").split("\t"); NS[p[0]] = f"{p[1]} → {p[2]}" if len(p) > 2 else ""
keep = ["id","num","brief_id","name","ar","fam","modules","cls","mode","ch10","dc","basis_txt","src","purpose","header","nav","density","width","scroll","content","action","req","opt","cond","hier","hier_note","inter","loc","a11y","accept","scen","screens","journeys","impl","verify","approval","regions"]
t = []
for x in T:
    y = {k: x[k] for k in keep}; y["statesRaw"] = x["states"]; y["states"] = [D.STATES[i][0] for i, a in enumerate(x["states"]) if a == "A"]; t.append(y)
used = {}
for c, l in B.USED.items(): used[c] = sorted({a for a, _ in l})
tok = {k: TB.by[k]["resolved"] for k in TB.by if k.startswith("layout.")}
import scr_write as W  # noqa: rebuild files too
mets = [["Templates", "16 (13 derived from approved chapters, 3 new structures)"], ["Templates approved by owner", "0 — registry awaiting approval"],
        ["Component references", f"{sum(len(x['req'])+len(x['opt'])+len(x['cond']) for x in T)}, all resolve in REG-04"], ["Anatomy rules", f"{len(B.RULE_RESULTS)}, all hold in the specification"],
        ["Applicable template states", f"{sum(x['states'].count('A') for x in T)} of 224 cells"], ["Screens mapped", f"{len(D.SCREENS)} (12 Ch06 IDs kept, {sum(1 for s in D.SCREENS if s['id_src'].startswith('REG-05'))} proposed)"],
        ["Existing DC templates kept", "12 of 12"], ["Mockup screens reconciled", "11 (Review and Confirmed need template adoption)"], ["App screens reconciled", "0 — no app access"],
        ["Implemented", "Unknown"], ["Tests executed", "0 (all Not run)"], ["Product Craft Score / SQI", "Not scored — needs rendered app screens"], ["Open decisions", str(sum(1 for d in D.DEC if d[2] == 'Open'))]]
data = dict(t=t, regions=D.REGIONS, rgname={r[0]: r[1] for r in D.REGIONS}, use=D.USE, states=D.STATES, headers=D.HEADERS, content=D.CONTENT, ctname={c[0]: c[1] for c in D.CONTENT},
            actions=D.ACTIONS, paname={a[0]: a[1] for a in D.ACTIONS}, density=D.DENSITY, fix=D.FIXTURES, fixlabel=D.FIX_LABEL, blue={str(k): v for k, v in D.BLUE.items()},
            cname={k: v["name"] for k, v in CMP.items()}, used=used, s=[{k: s[k] for k in ("id","en","ar","module","role","template","id_src","mock","nav","commercial","exc")} for s in D.SCREENS],
            journeys=[[j, [f"{D.PFX}-{n:02d}" for n in ns]] for j, ns in D.JOURNEYS], mock=D.MOCK_RECON, rules=[[a, b, c, d] for a, b, c, d in B.RULE_RESULTS], dec=D.DEC,
            tok=tok, widths=[320, 360, 390, 430, 600, 768, 1024, 1440], ns=NS, metrics=mets)
s = open("/home/user/gen/scr/scr_card_tpl.html").read().replace("__DATA__", json.dumps(data, ensure_ascii=False).replace("</", "<\\/")).replace("__CSSVARS__", css)
import os; os.makedirs(f"{TB.DC}/components/ScreenTemplateRegistry", exist_ok=True)
open(f"{TB.DC}/components/ScreenTemplateRegistry/preview.html", "w").write(s); print(len(s))
