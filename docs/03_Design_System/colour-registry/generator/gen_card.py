import json,math
exec(open('reg_build.py').read().split("json.dump(")[0])
from reg_core import info,cvd
prims=[]
def _k(p):
    return (p['family']!='Brand · Coral', int(p['name'].split('-')[1]) if p['family']=='Brand · Coral' else 0)
for p in sorted(P,key=_k):
    i=info(p['hex']) if p['hex'].startswith('#') else {'hex':p['hex'],'rgb':p['hex'],'hsl':'—','oklch':'—'}
    prims.append(dict(n=p['name'],d=p['display'],f=p['family'],h=p['hex'],rgb=i['rgb'],hsl=i['hsl'],ok=i['oklch'],st=p['status'],pu=p['purpose'],pr=p['prohibited'],u=p['used'],src=p['source'],op=p['opacity'],w=(round(wcag(p['hex'],'#FFFFFF'),2) if p['hex'].startswith('#') else None)))
sems=[]
for s in S:
    sems.append(dict(n=s['name'],c=s['cat'],a=s['a'],p=s['p'],ah=s['ahex'],ph=s['phex'],pu=s['purpose'],pr=s['prohibited'],src=s['src'],sa=status_of(s,'a'),sp=status_of(s,'p'),cons=CONS.get(s['name'],[]),al=s['alias']))
ct=[dict(t=r['token'],s=r['set'],fg=r['fg'],bg=r['bg'],bn=r['bgname'],r=r['ratio'],th=r['threshold'],ok=r['pass_'],ap=r['apca'],cl=r['cls'],k=r['kind']) for r in CT]
cv=[]
for r in CV:
    row=dict(r); row['sim']={k:[cvd(r['a'],k),cvd(r['b'],k)] for k in ('protan','deutan','tritan','grayscale')}; cv.append(row)
DATA=json.dumps(dict(P=prims,S=sems,CT=ct,CV=cv),ensure_ascii=False,separators=(',',':'))
html=open('card_tpl.html').read().replace('__DATA__',DATA)
open('/mnt/project-files/design-center/site/project/components/ColourRegistry/preview.html','w').write(html)
print(len(html))
