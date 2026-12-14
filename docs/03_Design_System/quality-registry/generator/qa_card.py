# Builds the Quality Center card from qa_build. Run: python3 qa_card.py OUT_preview.html
import sys, json
import qa_build as B, qa_data as D, qa_parse as P
col = {k: v["hex"] for k, v in json.load(open("/home/user/gen/cmp/_col.json")).items()}
css = ";".join(f"--{k.replace('.', '-')}:{v}" for k, v in col.items())
req = [[t["key"], t["kind"], t["text"][:220], t["src"], t["status"], t["registry"], t["templates"], t["journeys"], t["test"], t["verif"], t["ch"], t["extra"][:40], t["defects"]] for t in B.TRACE]
CONF = sorted(D.CONFLICTS, key=lambda q: q[0])
data = dict(req=req, chapters=[P.TITLE[i] for i in range(1, 11)], cmp=B.COMPONENTS, scr=B.SCREENS, jr=B.JOURNEYS,
            tests=[{k: t[k] for k in ("id", "src", "title", "level", "env", "status", "result", "evidence", "templates")} for t in B.TESTS],
            defects=D.DEFECTS, gates=B.GATES, rb=[{k: r[k] for k in ("id", "text")} for r in B.RB], rr=[{k: r[k] for k in ("id", "text")} for r in B.RR],
            pilot=[dict(area=a, required=q, status="Not assessed") for a, q in zip(D.PILOT, D.PILOT_REQ)], interrupt=D.INTERRUPT, tok=B.TOKENS, ready=B.READY, levels=D.LEVELS,
            sqi=dict(dims=[dict(id=a, name=b, alias=c, weight=w) for a, b, c, w in D.SQI], ratings=D.SQI_RATING, bands=D.SQI_BANDS),
            pcs=dict(dims=[dict(id=a, name=b, weight=w) for a, b, w in D.PCS], ratings=D.PCS_RATING, bands=D.PCS_BANDS),
            sev=D.SEVERITY, classes=D.CLASSES, workflow=D.WORKFLOW, readiness=D.READINESS, smap=D.STATUS_MAP, evidence=D.EVIDENCE,
            conf=[dict(id=a, topic=b, conflict=c, handling=d, status=e) for a, b, c, d, e in CONF], tpids=[t["id"] for t in B.SD.TEMPLATES],
            hist=[["1.0.0", D.DATE, f"First registry: {len(B.REQ)} requirement records, {len(B.TESTS)} tests registered, {len(D.DEFECTS)} defects, 10 gates Not verified."]],
            buildchecks=[["Generator self-checks (weights, gates, journeys, no unexecuted results, unique test IDs)", "Pass" if not B.ERR else "Fail"]])
s = open("/home/user/gen/qa/qa_card_tpl.html").read().replace("__DATA__", json.dumps(data, ensure_ascii=False).replace("</", "<\\/")).replace("__CSSVARS__", css)
open(sys.argv[1], "w").write(s); print(len(s))
