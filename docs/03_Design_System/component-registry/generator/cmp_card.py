import json, sys
sys.path.insert(0,"/home/user/gen/tok")
import cmp_data as D, cmp_build as B, cmp_write as W, tok_build as TB
col = {k: v["hex"] for k, v in json.load(open("/home/user/gen/cmp/_col.json")).items()}
css = ";".join(f"--{k.replace('.', '-')}:{v}" for k, v in col.items())
tok = {}
for x in B.C:
    for d in x["dims"]:
        k = d.split(" ")[0]
        if k in TB.by: tok[d] = TB.by[k]["resolved"]
keep = ["id","name","ar","cls","fam","spec","src","impl","card","purpose","use","avoid","req","opt","width","dims","type","col","variants","sizes","states","beh","role","keys","props","note","uses","used_by","screens","dc_status","dc_states","impl_status","verify","demo"]
data = dict(c=[{k: x[k] for k in keep} for x in B.C], classes=D.CLASSES, states=D.STATES, stid=D.ST_ID, tok=tok, colhex=col, dec=D.DEC, metrics=[[a, str(b)] for a, b in W.METRICS])
s = open("/home/user/gen/cmp/cmp_card_tpl.html").read().replace("__DATA__", json.dumps(data, ensure_ascii=False).replace("</", "<\\/")).replace("__CSSVARS__", css).replace("__COUNT__", str(len(B.C)))
import os; os.makedirs(f"{TB.DC}/components/ComponentRegistry", exist_ok=True)
open(f"{TB.DC}/components/ComponentRegistry/preview.html", "w").write(s); print(len(s))
