import json,re,sys,math
from reg_sem import *
from reg_comp import C,SCR,MATRIX
OUT='/mnt/project-files/design-center/colour-registry/'
DATE='2026-12-14'
def res(ref):
    if ref in (None,U): return None
    return PH[ref]
for s in S:
    s['ahex']=res(s['a']); s['phex']=res(s['p'])
SEM={s['name']:s for s in S}
def status_of(s,mode):
    ref=s['a'] if mode=='a' else s['p']
    if ref in (None,): return 'not defined'
    if ref==U: return 'unresolved'
    return next(p['status'] for p in P if p['name']==ref)
BG={'a':[('canvas','#FFFFFF'),('subtle','#FAFAFA'),('functional','#F5F5F5')],
    'p':[('canvas','#FFFFFF'),('subtle (cream-50)','#FFF9F4'),('functional (cream-100)','#FFF6EF'),('brand panel (peach-200)','#F8D9C4')]}
FILLS={'a':[('primary','#171717'),('pressed','#404040')],'p':[('primary','#F5835B'),('hover','#EA7A52'),('pressed','#E07048')]}
INV=[('inverse','#171717'),('toast','#262626'),('destructive','#C53B3B')]
CT=[]  # contrast rows
def add(tok,mode,fg,bgname,bg,th,kind):
    if fg is None or bg is None or not fg.startswith('#'): return
    r=wcag(fg,bg); CT.append(dict(token=tok,set='approved' if mode=='a' else 'fresh-coral',fg=fg,bg=bg,bgname=bgname,ratio=round(r,2),exact=r,threshold=th,kind=kind,pass_=(r>=th) if th else None,apca=round(apca(fg,bg),1)))
for s in S:
    for m in 'ap':
        h=s['ahex'] if m=='a' else s['phex']
        if not h: continue
        k=s['kind']
        if k=='text':
            for n,b in BG[m]: add(s['name'],m,h,n,b,4.5,'text')
        elif k=='ui':
            for n,b in BG[m]: add(s['name'],m,h,n,b,3.0,'non-text')
        elif k=='text-exempt':
            for n,b in BG[m][:1]: add(s['name'],m,h,n,b,None,'exempt (inactive)')
        elif k=='text-onfill':
            for n,b in FILLS[m]: add(s['name'],m,h,n,b,4.5,'text')
        elif k=='text-inv':
            for n,b in INV: add(s['name'],m,h,n,b,4.5,'text')
        elif k=='fill' and s['pair']:
            f=SEM[s['pair']]['ahex' if m=='a' else 'phex']
            if f: add(s['pair'],m,f,s['name'],h,4.5,'text on fill')
        elif k=='surface' and h.startswith('#') and s['name'] not in ('color.surface.inverse','color.surface.toast'):
            add('color.text.primary',m,SEM['color.text.primary']['ahex' if m=='a' else 'phex'],s['name'],h,4.5,'text')
            add('color.text.secondary',m,SEM['color.text.secondary']['ahex' if m=='a' else 'phex'],s['name'],h,4.5,'text')
        elif k=='deco':
            add(s['name'],m,h,'canvas','#FFFFFF',None,'decorative (no requirement)')
# extra checks requested by the registry
add('color.brand.text','p','#BB4E24','brand panel (peach-200)','#F8D9C4',4.5,'text')
add('color.text.inverse (white on coral)','p','#FFFFFF','color.brand.primary','#F5835B',4.5,'text')
add('supplied outline #E2724A','p','#E2724A','canvas','#FFFFFF',3.0,'non-text')
add('supplied muted #8B7A72','p','#8B7A72','canvas','#FFFFFF',4.5,'text')
add('supplied warning #C28E24','p','#C28E24','canvas','#FFFFFF',3.0,'non-text')
add('supplied brand text #B03E3B','p','#B03E3B','brand panel (peach-200)','#F8D9C4',4.5,'text')
add('approved warning #A66A16','a','#A66A16','canvas','#FFFFFF',4.5,'text')
add('scrim composited on canvas vs sheet','a','#FFFFFF','scrim over white = #999999','#999999',None,'informational (sheet edge; no WCAG minimum)')
add('selected fill vs canvas (state boundary)','p','#F5835B','canvas','#FFFFFF',3.0,'non-text')
add('selected fill vs functional (state boundary)','p','#F5835B','functional (cream-100)','#FFF6EF',3.0,'non-text')
add('approved selected fill vs canvas','a','#171717','canvas','#FFFFFF',3.0,'non-text')
add('proposed focus ring coral-700','p','#BB4E24','functional (cream-100)','#FFF6EF',3.0,'non-text')
add('proposed focus ring coral-700','p','#BB4E24','subtle (cream-50)','#FFF9F4',3.0,'non-text')
add('proposed focus ring coral-700','p','#BB4E24','brand panel (peach-200)','#F8D9C4',3.0,'non-text')
add('banner orange + white text','p','#FFFFFF','banner-orange','#DB8C65',4.5,'text')
# dedupe
seen=set();CT2=[]
for r in CT:
    k=(r['token'],r['set'],r['fg'],r['bg'])
    if k in seen: continue
    seen.add(k);CT2.append(r)
CT=CT2
INTENT={'color.text.primary','color.text.secondary','color.brand.text (on panel)'}
for r in CT:
    if r['pass_'] is False:
        r['cls']='prohibited pairing' if ('peach' in r['bgname'] and r['token'] not in ('color.text.primary','color.text.secondary')) or r['token'].startswith(('supplied','banner','color.text.inverse (white')) else 'defect'
    else: r['cls']=''
FAIL=[r for r in CT if r['pass_'] is False]
# CVD
PAIRS=[('Brand vs error','#F5835B','#C53B3B'),('Brand text vs error text','#BB4E24','#C53B3B'),('Supplied brand text vs error','#B03E3B','#C53B3B'),('Success vs error (approved)','#21835A','#C53B3B'),('Success vs error (proposed)','#397949','#C53B3B'),('Brand vs warning (proposed)','#F5835B','#946414'),('Warning vs error (approved)','#A66A16','#C53B3B'),('Selected vs unselected fill','#F5835B','#FFFFFF'),('Selected fill vs functional surface','#F5835B','#FFF6EF'),('Selected fill vs selected border','#F5835B','#E07048'),('Approved selected vs unselected','#171717','#FFFFFF')]
CV=[]
for n,a,b in PAIRS:
    row=dict(pair=n,a=a,b=b)
    for k in ('normal','protan','deutan','tritan','grayscale'):
        x,y=(a,b) if k=='normal' else (cvd(a,k),cvd(b,k))
        row[k]=round(de(x,y),3)
    CV.append(row)
# consumers: semantic -> components
CONS={}
for comp,rows in C.items():
    for part,state,tok in rows:
        for t in re.findall(r'color\.[a-z\-\.]+[a-z]',tok):
            CONS.setdefault(t,[]).append(f'{comp} — {part} ({state})')
# component tokens
def slug(x): return re.sub(r'[^a-z0-9]+','-',x.lower()).strip('-')
CTOK=[]
for comp,rows in C.items():
    base=slug(re.sub(r'\(.*?\)','',comp))
    for part,state,tok in rows:
        t=tok.strip()
        if t in SEM:
            st='' if state in ('—',) else '-'+slug(state)
            CTOK.append(dict(name=f'{base}-{slug(part)}{st}',ref=t,comp=comp,part=part,state=state))
json.dump(dict(P=P,S=S,CT=CT,CV=CV,CONS=CONS,CTOK=CTOK),open('/tmp/reg.json','w'),default=str)
print(len(P),len(S),len(CT),len(FAIL),len(CTOK))
for r in FAIL:
  if r['cls']=='defect': print('FAIL',r['set'],r['token'],r['fg'],'on',r['bgname'],r['ratio'])
for r in CV: print(r)
