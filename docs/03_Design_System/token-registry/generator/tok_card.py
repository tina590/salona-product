import json, tok_build as B, tok_data as D, collections
T = B.T
def chain(n):
    out=[]; x=B.by[n]
    while x["ref"]: out.append(x["ref"]); x=B.by[x["ref"]]
    return out
toks=[dict(id=x["id"],name=x["name"],css=x["css"],level=x["level"],family=x["family"],resolved=x["resolved"],ref=x["ref"],src=x["src"],status=x["status"],note=x.get("note",""),comp=x.get("comp"),consumers=x["consumers_dc"],chain=chain(x["name"])) for x in T]
motion=[(n,e) for n,e in [("motion.press","easing.standard"),("motion.selection","easing.standard"),("motion.toggle","easing.standard"),("motion.expand","easing.standard"),("motion.collapse","easing.standard"),("motion.popover.enter","easing.enter"),("motion.popover.exit","easing.exit"),("motion.dialog.enter","easing.enter"),("motion.dialog.exit","easing.exit"),("motion.sheet.enter","easing.enter"),("motion.sheet.exit","easing.exit"),("motion.screen","easing.standard"),("duration.extended","easing.standard")]]
hc=collections.Counter((h["kind"],h["on_scale"]) for h in B.HC)
audit=f"{len(T)} tokens, {len(B.ERR)} validation errors. Existing Design Center tokens: 71 same value, 17 kept as aliases, 0 conflicts. Hardcoded lengths: {hc[('component card',True)]+hc[('component card',False)]} in component cards ({hc[('component card',False)]} off-scale, mostly preview stage heights), {hc[('shared css',True)]+hc[('shared css',False)]} in bundle.css ({hc[('shared css',False)]} off-scale; textarea 72 vs Ch05 96 is a real mismatch). Mockups are reference images and were not changed."
data=json.dumps(dict(tokens=toks,testw=[320,360,390,430,600,768,1024,1440],motion=motion,dec=D.DEC,audit=audit),ensure_ascii=False).replace("</","<\\/")
tpl=open("/home/user/gen/tok/tok_card_tpl.html").read().replace("__DATA__",data).replace("__COUNT__",str(len(T)))
import os; os.makedirs(f"{B.DC}/components/TokenStudio",exist_ok=True)
open(f"{B.DC}/components/TokenStudio/preview.html","w").write(tpl)
print(len(tpl))
