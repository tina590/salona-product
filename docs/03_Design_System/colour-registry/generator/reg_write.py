import json,re
exec(open('reg_build.py').read().split("json.dump(")[0])
from reg_core import info
H='> Master Colour Registry v1.0.0 · '+DATE+' · **Subject to final owner approval.** Nothing here changes the customer app.\n\n'
STATUS='''| Status | Meaning |
|---|---|
| approved | Set in an approved constitution chapter (Module 00). Active. |
| pending | Supplied or selected by Tina (Fresh Coral, 2026-12-14) but not yet approved. |
| proposed | Registry correction or generated step, needs owner approval. |
| experimental | Explored and not selected. Kept for the record. |
| deprecated | Supplied value that fails a check or conflicts with a rule. Not to be used. |
| unresolved | No value exists yet. Must not be invented. |
'''
def sw(h): return h if h else '—'
def pref(ref): return '—' if ref is None else ('UNRESOLVED' if ref==U else f'`{ref}` {PH[ref]}')
def cts(tok,mode):
    rs=[r for r in CT if r['token']==tok and r['set']==('approved' if mode=='a' else 'fresh-coral')]
    return '; '.join(f"{r['ratio']}:1 on {r['bgname']}{'' if r['pass_'] is not False else ' ✗'}" for r in rs) or '—'
DEC=[
('D-01','Adopt Fresh Coral as the Salona brand palette (fills U-B1, U-B2, U-B3).','Approved constitution has no brand values; Tina selected Fresh Coral 2026-12-14.','Approve · amend · reject','Open'),
('D-02','Primary action and selection move from neutral-900 to coral-500 with warm-900 labels.','Changes Ch02 §4.5 (approved). White on coral fails (2.54:1), so the label must be warm-900 (6.20:1).','Approve and amend Ch02 §4.5 · keep neutral-900','Open'),
('D-03','Text ink moves from the neutral scale to warm browns (#3A1A10, #7A5A4E).','Changes Ch02 §3.4 text roles. Constitution neutrals stay for surfaces either way.','Approve · keep neutrals','Open'),
('D-04','Warning colour.','Approved #A66A16 is 4.47:1 (U-C4). Supplied #C28E24 is 2.92:1 (deprecated). Proposed #946414 is 5.13:1.','Adopt #946414 · keep #A66A16 for icons and large text only','Open'),
('D-05','Success colour.','Approved #21835A; supplied #397949. The Brand Book reportedly says no green, but the Brand Book was not received.','Keep #21835A · adopt #397949 · no success colour (neutral + icon)','Open'),
('D-06','Error red sits 14.9° from coral (#C53B3B h 24.9 vs #F5835B h 39.8), inside the 15° same-colour rule.','Keep #C53B3B (approved); deprecate supplied #A23B2F (10°). Errors always carry an icon and text; destructive actions confirm in a dialog.','Accept with the icon and text rule · move error hue further','Open'),
('D-07','Brand text and links.','Supplied #B03E3B (hue 25) is on the error red. Proposed coral-700 #BB4E24: 4.97:1 on white.','Adopt #BB4E24 · keep #B03E3B','Open'),
('D-08','Logo colours and the original brand orange.','Only a screenshot of the banner was received (sampled #DB8C65, #D88E9A, #D98D86). Values must come from the brand files.','Supply brand files','Open'),
('D-09','Merge the supplied outline #E2724A into pressed #E07048 (ΔE 0.006, indistinguishable).','Two names for one colour.','Merge into coral-600 · keep both','Open'),
('D-10','Destructive pressed colour.','Not defined in any chapter or palette.','Define a value · use the default fill with a pressed overlay','Open'),
('D-11','Muted text.','Supplied #8B7A72 is 4.10:1 on white (fails). Proposed warm-550 #86685D: 5.06:1 on white, 4.74:1 on cream. #8B7A72 kept for disabled only.','Adopt #86685D · other','Open'),
('D-12','Focus ring and selected outline on cream-100.','coral-600 #E07048 is 2.99:1 on cream-100 (needs 3:1). Proposed: focus ring coral-700 #BB4E24 (4.65:1).','Use coral-700 for focus · avoid cream behind focusable controls','Open'),
('D-13','Selected fill alone is not a 3:1 state cue.','coral-500 vs white is 2.54:1, vs cream 2.38:1. Approved neutral-900 is 17.9:1.','Add check icon or weight change to every selected state · darker fill','Open'),
('D-14','Pending status: neutral (Ch07 §9.5) or warning (Ch02 §4.4).','U-T7. Registry uses neutral.','Confirm neutral · warning','Open'),
('D-15','Scrim rgba(0,0,0,0.40).','Ch02 §5.7 calls it an initial value to verify on real screens.','Verify on device','Open'),
('D-16','Dark mode.','Not established (Ch02 §17.1, U-C3). No dark tokens in this registry.','Out of scope for v1.0.0','Deferred'),
]
# ---------- 1. Master registry ----------
md=['# SALONA Master Colour Registry v1.0.0\n',H,'## 1. What this registry is\n',
'It is the single list of every colour Salona uses or has considered. It covers three token levels. **Primitives** are named by hue, **semantic tokens** are named by role and point at primitives, and **component tokens** point at semantic tokens only.\n',
'Each semantic token has two values:\n- **Approved baseline.** This is the value set in the constitution (Module 00, Ch02). It stays active until the owner decides otherwise.\n- **Fresh Coral proposal.** This is the palette Tina selected on 2026-12-14. It is pending, so it is not approved yet.\n\nIn the CSS export, the baseline sits in `:root` and the proposal sits under `[data-salona-palette="fresh-coral"]`. Switching the palette changes no component code.\n',
'## 2. Status vocabulary\n',STATUS,
'## 3. Inventory summary\n']
from collections import Counter
c=Counter(p['status'] for p in P)
md.append('| Level | Count |\n|---|---|\n'+f'| Primitives | {len(P)} ('+', '.join(f'{v} {k}' for k,v in c.items())+') |\n'+f'| Semantic tokens | {len(S)} |\n| Component tokens | {len(CTOK)} |\n| Contrast pairs measured | {len(CT)} |\n')
md.append('\n## 4. Brand registry\n')
md.append('**The original brand orange has not been received.** The banner screenshot gives sampled values only (#DB8C65 orange, #D88E9A pink, #D98D86 midpoint). They are recorded as reference and used only in marketing gradients (D-08). The interface orange is Fresh Coral #F5835B, which was selected but is not approved.\n\n')
md.append('| Role | Token | Approved | Fresh Coral (pending) | Contrast (Fresh Coral) | Prohibited |\n|---|---|---|---|---|---|\n')
for s in S:
    if s['cat']=='Brand': md.append(f"| {s['purpose']} | `{s['name']}` | {pref(s['a'])} | {pref(s['p'])} | {cts(s['name'],'p') if s['kind']!='fill' else cts(s['pair'],'p')} | {s['prohibited'] or '—'} |\n")
md.append('\n## 5. Coral tonal scale (OKLCH, hue 39.8)\n\nThe scale is built in OKLCH around the anchor coral-500 #F5835B. The hue is held constant and chroma is set as a share of each lightness step\'s sRGB maximum (0.869). Steps 600 and 700 are the supplied pressed value and the proposed brand text. **Only 500, 550, 600 and 700 have a role.** The other steps are marked unused and must not be applied until a role needs them.\n\n')
md.append('| Step | HEX | RGB | HSL | OKLCH | Usage | On white | Foreground pairing | Limits | Status |\n|---|---|---|---|---|---|---|---|---|---|\n')
for p in sorted([q for q in P if q['family']=='Brand · Coral'],key=lambda q:int(q['name'].split('-')[1])):
    if True:
        i=info(p['hex']); w=wcag(p['hex'],'#FFFFFF')
        pair='#3A1A10 ('+f"{wcag('#3A1A10',p['hex']):.2f}"+':1)' if lum(p['hex'])>0.18 else '#FFFFFF ('+f"{w:.2f}"+':1)'
        lim='Text ≥4.5 on white' if w>=4.5 else ('Non-text ≥3 on white' if w>=3 else 'Fill only; never text or boundary')
        md.append(f"| {p['name'].split('-')[1]} | {p['hex']} | {i['rgb']} | {i['hsl']} | {i['oklch']} | {p['purpose']} | {w:.2f}:1 | {pair} | {lim} | {p['status']}{'' if p['used'] else ' · unused'} |\n")
md.append('\n## 6. Warm surfaces, accent and warm neutrals (Fresh Coral, pending)\n\n| Token | HEX | OKLCH | Purpose | Prohibited | Status |\n|---|---|---|---|---|---|\n')
for p in P:
    if p['family'] in ('Brand · Warm surfaces','Brand · Accent','Warm neutral'):
        md.append(f"| `{p['name']}` | {p['hex']} | {info(p['hex'])['oklch']} | {p['purpose']} | {p['prohibited'] or '—'} | {p['status']} |\n")
md.append('\n## 7. Neutral registry (Ch02 §3.3, approved)\n\nThe 13 constitution neutrals are unchanged.\n\n| Token | HEX | OKLCH | On white | Permitted | Prohibited |\n|---|---|---|---|---|---|\n')
for p in P:
    if p['family']=='Neutral' and p['hex'].startswith('#'):
        md.append(f"| `{p['name']}` | {p['hex']} | {info(p['hex'])['oklch']} | {wcag(p['hex'],'#FFFFFF'):.2f}:1 | {p['purpose']} | {p['prohibited'] or '—'} |\n")
md.append('| `scrim-40` | rgba(0, 0, 0, 0.40) | — | composited on white = #999999 | Overlay behind sheets and dialogs | — |\n')
for cat,title in [('Surface','8. Surface registry'),('Text','9. Text registry'),('Icon','10. Icon registry'),('Border','11. Border registry'),('Action','12. Action registry'),('Selection','13. Selection registry'),('Navigation','14. Navigation registry'),('Feedback','15. Semantic feedback registry')]:
    md.append(f'\n## {title}\n\n')
    if cat=='Action': md.append('This registry changes colour only. Button dimensions, type and geometry stay as set in Ch05 §12. **Loading** keeps the default fill and shows the spinner in the label colour. **Focus** adds `color.border.focus` (2px, offset 2) to any state. **Hover** applies to pointer devices only, because Ch02 defines none.\n\n')
    if cat=='Feedback': md.append('Semantic Minimalism (Ch02 §4.2) is kept. There are three feedback colours, info and pending stay neutral, and there is no blue. Colour never carries meaning alone (Ch01 QA-21), so every status shows an icon and a label.\n\n')
    md.append('| Token | Purpose | Approved | Fresh Coral | Contrast (approved) | Contrast (Fresh Coral) | Prohibited | Source |\n|---|---|---|---|---|---|---|---|\n')
    for s in S:
        if s['cat']==cat:
            def fc(m):
                f=SEM[s['pair']]['ahex' if m=='a' else 'phex'] if s['pair'] else None; b=s['ahex' if m=='a' else 'phex']
                if not (f and b): return '—'
                r=wcag(f,b); return f"label {f} {r:.2f}:1{'' if r>=4.5 else ' ✗'}"
            if s['kind']=='fill': ca,cp=fc('a'),fc('p')
            elif s['kind']=='surface':
                def sc(m):
                    b=s['ahex' if m=='a' else 'phex']
                    if not b or not b.startswith('#') or s['name'] in ('color.surface.inverse','color.surface.toast'): return '—'
                    f=SEM['color.text.primary']['ahex' if m=='a' else 'phex']; return f"text.primary {wcag(f,b):.2f}:1"
                ca,cp=sc('a'),sc('p')
                if s['name']=='color.surface.inverse': ca=f"text.inverse {wcag('#FFFFFF',s['ahex']):.2f}:1"; cp=f"text.inverse {wcag('#FFFFFF',s['phex']):.2f}:1"
                if s['name']=='color.surface.toast': ca=cp=f"text.inverse {wcag('#FFFFFF','#262626'):.2f}:1"
            else: ca,cp=cts(s['name'],'a'),cts(s['name'],'p')
            md.append(f"| `{s['name']}` | {s['purpose']} | {pref(s['a'])} | {pref(s['p'])} | {ca or '—'} | {cp or '—'} | {s['prohibited'] or '—'} | {s['src']} |\n")
md.append('\n## 16. Screen colour specifications\n\nEvery screen uses the same tokens. There are no per-screen palettes, so this table only records what each screen may and may not use. All screens use a white canvas, white navigation and header, text tokens for content, and **at most one filled primary action**.\n\n| Screen | Brand panel | Filled primary action | Notes |\n|---|---|---|---|\n')
for r in SCR: md.append('| '+' | '.join(r)+' |\n')
md.append('\n## 17. Conflicts found (none resolved silently)\n\n')
for d in DEC[:15]: md.append(f"- **{d[0]}** {d[1]} {d[2]}\n")
md.append('\n## 18. Exports\n\n- `salona-colour-tokens.json`: DTCG format. Components reference semantic tokens, and semantic tokens reference primitives. Each token\'s status, source and both palette values are in `$extensions["com.salona.registry"]`.\n- `salona-colour-tokens.css`: approved baseline in `:root`, Fresh Coral under `[data-salona-palette="fresh-coral"]`, and component variables.\n\n')
md.append('## 19. Integration recommendations\n\n1. Approve or amend D-01 to D-07 and D-11 to D-13. These cover the colour decisions.\n2. Once approved, promote the Fresh Coral values into `:root`, bump the registry to 1.1.0, and amend Ch02 §3.4, §3.5 and §4.5 through Ch10 change management.\n3. Supply the brand files so D-08 can be closed (logo colours and the source orange).\n4. When the codebase is connected, map these semantic names to the app\'s existing variables before changing any screen. This registry does not touch the customer app.\n\n')
md.append('## 20. Version history\n\n| Version | Date | Change |\n|---|---|---|\n| 1.0.0 | 2026-12-14 | First registry. It consolidates Ch02 approved values, the Fresh Coral selection, the Salmon alternative and the sampled banner colours, and records 16 decisions. Subject to owner approval. |\n')
md.append('\n## Appendix A. Master records (primitives)\n\n| Token ID | Name | Display name | Category | HEX | RGB | OKLCH | Opacity | Purpose | Prohibited | Status | Source | Version |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|\n')
for p in P:
    i=info(p['hex']) if p['hex'].startswith('#') else {'rgb':p['hex'],'oklch':'—'}
    md.append(f"| {p['id']} | `{p['name']}` | {p['display']} | {p['family']} | {p['hex']} | {i['rgb']} | {i['oklch']} | {p['opacity']} | {p['purpose']} | {p['prohibited'] or '—'} | {p['status']}{'' if p['used'] else ' (unused)'} | {p['source']} | {V} |\n")
md.append('\nThe semantic master records, including their states, background and foreground compatibility, and consumers, are in the JSON export and in the Design Center\'s token detail view.\n')
open(OUT+'SALONA_Master_Colour_Registry.md','w').write(''.join(md))
# ---------- DTCG JSON ----------
def col(h):
    if h.startswith('rgba'):
        r,g,b,a=[float(x) for x in re.findall(r'[\d.]+',h)]; return {'colorSpace':'srgb','components':[r/255,g/255,b/255],'alpha':a,'hex':'#000000'}
    r,g,b=[int(h[i:i+2],16)/255 for i in (1,3,5)]; return {'colorSpace':'srgb','components':[round(r,4),round(g,4),round(b,4)],'hex':h}
J={'$description':'SALONA Master Colour Registry v1.0.0 (2026-12-14), subject to final owner approval. Semantic $value = approved baseline when one exists; Fresh Coral values are in $extensions modes.','primitive':{},'semantic':{},'component':{}}
for p in P:
    J['primitive'][p['name']]={'$type':'color','$value':col(p['hex']),'$description':p['purpose'],'$extensions':{'com.salona.registry':{'id':p['id'],'status':p['status'],'source':p['source'],'permitted':p['permitted'] or p['purpose'],'prohibited':p['prohibited'],'used':p['used'],'version':V}}}
def setp(d,path,v):
    ks=path.split('.')
    for k in ks[:-1]: d=d.setdefault(k,{})
    d[ks[-1]]=v
for s in S:
    a=None if s['a'] in (None,U) else '{primitive.'+s['a']+'}'
    p=None if s['p'] in (None,U) else '{primitive.'+s['p']+'}'
    ext={'status':{'approved':status_of(s,'a'),'fresh-coral':status_of(s,'p')},'modes':{'approved':a or (s['a'] or 'not defined'),'fresh-coral':p or (s['p'] or 'not defined')},'purpose':s['purpose'],'prohibited':s['prohibited'],'source':s['src'],'designCenterAlias':s['alias'],'consumers':CONS.get(s['name'],[]),'contrast':[{k:r[k] for k in ('set','fg','bg','bgname','ratio','threshold','apca')} for r in CT if r['token']==s['name'] or r['bgname']==s['name']],'version':V}
    v=a or p
    node={'$type':'color','$description':s['purpose'],'$extensions':{'com.salona.registry':ext}}
    if v: node['$value']=v
    else: node['$extensions']['com.salona.registry']['note']='No value: unresolved. Not to be invented.'; node['$value']='{primitive.neutral-900}' if False else None
    if node['$value'] is None: del node['$value']
    setp(J['semantic'],s['name'].replace('color.',''),node)
for t in CTOK:
    J['component'][t['name']]={'$type':'color','$value':'{semantic.'+t['ref'].replace('color.','')+'}','$description':f"{t['comp']} · {t['part']} · {t['state']}"}
json.dump(J,open(OUT+'salona-colour-tokens.json','w'),indent=1,ensure_ascii=False)
# ---------- CSS ----------
def var(n): return '--'+n.replace('.','-')
css=['/* SALONA Master Colour Registry v1.0.0 — 2026-12-14 — subject to final owner approval.\n   :root = approved constitution baseline. [data-salona-palette="fresh-coral"] = pending proposal.\n   Components use --c-* and --color-* only, never primitives. */\n:root {\n  /* primitives */\n']
for p in P: css.append(f"  --p-{p['name']}: {p['hex']};{' /* '+p['status']+(' · unused' if not p['used'] else '')+' */'}\n")
css.append('\n  /* semantic — approved baseline */\n')
for s in S:
    if s['a'] in (None,U): css.append(f"  /* {var(s['name'])}: {'UNRESOLVED' if s['a']==U else 'not defined'} in approved set */\n")
    else: css.append(f"  {var(s['name'])}: var(--p-{s['a']});\n")
css.append('\n  /* component */\n')
for t in CTOK: css.append(f"  --c-{t['name']}: var({var(t['ref'])});\n")
css.append('}\n\n[data-salona-palette="fresh-coral"] {\n')
for s in S:
    if s['p'] in (None,U): css.append(f"  /* {var(s['name'])}: {'UNRESOLVED' if s['p']==U else 'not defined'} */\n")
    elif s['p']!=s['a']: css.append(f"  {var(s['name'])}: var(--p-{s['p']}); /* {status_of(s,'p')} */\n")
css.append('}\n')
open(OUT+'salona-colour-tokens.css','w').write(''.join(css))
# ---------- usage matrix ----------
u=['# SALONA Colour Usage Matrix\n',H,'**Required** means the element must use this family. **Permitted** means it may. **Restricted** means it may, but only under the stated condition. **Prohibited** means it must not.\n\n| Element | Brand colours | Neutrals | Semantic feedback |\n|---|---|---|---|\n']
for r in MATRIX: u.append('| '+' | '.join(r)+' |\n')
u.append('\n## Rules behind the matrix\n- Brand colour is for action, selection and identity, and never for feedback. Error, success and warning never reuse brand tokens (§22).\n- There are no coloured cards, no pastel category backgrounds and no per-screen palettes (Ch10 AI-01, AI-03).\n- Gradients appear only in the banner, cover and app icon. They never appear in app screens.\n- Each view has one filled primary action. Peer actions stay neutral.\n- Text on `peach-200` uses `color.text.primary` or `color.text.secondary` only. Links, coral text, muted text and status colours fail there (§ accessibility report).\n')
open(OUT+'SALONA_Colour_Usage_Matrix.md','w').write(''.join(u))
# ---------- component mapping ----------
cm=['# SALONA Component Colour Mapping\n',H,'Components reference semantic tokens only. The resolved values in the last two columns show each palette.\n\n']
for comp,rows in C.items():
    cm.append(f'## {comp}\n\n| Part | State | Semantic token | Approved | Fresh Coral |\n|---|---|---|---|---|\n')
    for part,state,tok in rows:
        ts=re.findall(r'color\.[a-z\-\.]+[a-z]',tok)
        a=' / '.join(sw(SEM[t]['ahex']) if t in SEM else '?' for t in ts) or '—'
        p=' / '.join(sw(SEM[t]['phex']) if t in SEM else '?' for t in ts) or '—'
        cm.append(f'| {part} | {state} | `{tok}` | {a} | {p} |\n')
    cm.append('\n')
cm.append(f'## Component token index ({len(CTOK)})\n\n| CSS variable | References |\n|---|---|\n'+''.join(f"| `--c-{t['name']}` | `{t['ref']}` |\n" for t in CTOK))
open(OUT+'SALONA_Component_Colour_Mapping.md','w').write(''.join(cm))
# ---------- accessibility ----------
a=['# SALONA Colour Accessibility Report\n',H,'## Method\n- **WCAG 2.2 AA** is the pass/fail standard. Text needs 4.5:1, and non-text boundaries and state cues need 3:1. Ratios are computed from exact sRGB relative luminance, and unrounded values decide pass or fail (Ch08 §8.4). Translucent colours are composited onto the surface first.\n- **APCA (Lc)** is reported as a supplement only. It never overrides a WCAG result.\n- **Colour-vision simulation** uses Brettel/Viénot (protan, deutan, tritan) and an OKLab grayscale. It reports OKLab ΔE between pairs that must be told apart. This is supplementary review, not a pass/fail test, and it is **not verified on real users or devices**.\n- Measured from token values only. Rendered screens on devices have not been measured.\n\n']
d=[r for r in FAIL if r['cls']=='defect']; pp=[r for r in FAIL if r['cls']!='defect']
a.append(f'## Results summary\n{len(CT)} pairs measured. {len(CT)-len(FAIL)-sum(1 for r in CT if r["pass_"] is None)} pass. {len(d)} fail as defects that need a decision or a rule. {len(pp)} fail as prohibited pairings, which the usage rules already forbid. {sum(1 for r in CT if r["pass_"] is None)} are informational or exempt.\n\n')
FIX={'color.text.muted':'Use text.secondary on functional surfaces (existing Ch08 §8.5 rule).','color.feedback.info':'Same rule as muted.','color.feedback.pending':'Same rule as muted.','color.feedback.success':'Success text on canvas only; on functional surfaces use text.status with the success icon.','color.feedback.warning':'D-04: adopt #946414 (5.13:1), or keep #A66A16 for icons and large text only.','approved warning #A66A16':'D-04.','color.brand.strong':'D-12: focus ring coral-700 #BB4E24 (4.65:1 on cream-100).','color.border.selected':'D-12 / D-13.','color.border.focus':'D-12: coral-700 #BB4E24.','color.selection.border':'D-12 / D-13.','selected fill vs canvas (state boundary)':'D-13: add a check icon or weight change; the label alone does not change.','selected fill vs functional (state boundary)':'D-13.'}
a.append('## Defects and proposed fixes (no colour has been changed)\n\n| Token / pair | Set | Foreground | Background | Ratio | Needs | Proposed fix |\n|---|---|---|---|---|---|---|\n')
for r in d: a.append(f"| `{r['token']}` | {r['set']} | {r['fg']} | {r['bgname']} {r['bg']} | {r['ratio']}:1 | {r['threshold']}:1 | {FIX.get(r['token'],'Decision needed')} |\n")
a.append('\n## Prohibited pairings (fail, already forbidden by the usage rules)\n\n| Token / pair | Foreground | Background | Ratio |\n|---|---|---|---|\n')
for r in pp: a.append(f"| `{r['token']}` | {r['fg']} | {r['bgname']} {r['bg']} | {r['ratio']}:1 |\n")
a.append('\n## Colour-vision and grayscale separation (OKLab ΔE, supplementary)\n\nA ΔE below about 0.05 means the pair is hard to tell apart, so the pair must also differ by icon, label or weight.\n\n| Pair | A | B | Normal | Protan | Deutan | Tritan | Grayscale |\n|---|---|---|---|---|---|---|---|\n')
for r in CV: a.append(f"| {r['pair']} | {r['a']} | {r['b']} | "+' | '.join(('**%.3f**' if r[k]<0.05 else '%.3f')%r[k] for k in ('normal','protan','deutan','tritan','grayscale'))+' |\n')
a.append('\nFindings:\n- Coral-700 brand text and error red are close in every view (ΔE 0.003 to 0.049). Links and error messages must stay distinct by underline and icon (D-06, D-07).\n- Success and error separate under normal vision but nearly merge in grayscale (0.010 approved, 0.035 proposed) and drop for deutan (0.067). Every status keeps its icon and label.\n- Warning and error nearly merge for deutan and in grayscale.\n- The selected fill and the selected border are one colour family (ΔE 0.06). The border adds definition, not a separate cue.\n')
a.append('\n## Full contrast table\n\n| Token | Set | Foreground | Background | WCAG | Needs | Result | APCA Lc |\n|---|---|---|---|---|---|---|---|\n')
for r in CT: a.append(f"| `{r['token']}` | {r['set']} | {r['fg']} | {r['bgname']} {r['bg']} | {r['ratio']}:1 | {str(r['threshold'])+':1' if r['threshold'] else '—'} | {'pass' if r['pass_'] else ('—' if r['pass_'] is None else 'fail')} | {r['apca']} |\n")
a.append('\n## Not verified\n- Rendered contrast on devices, including photo backgrounds behind text.\n- Real-user colour-vision testing.\n- Dark mode, which does not exist.\n')
open(OUT+'SALONA_Colour_Accessibility_Report.md','w').write(''.join(a))
# ---------- decisions ----------
dr=['# SALONA Colour Decision Register\n',H,'No decision below has been taken by this registry. Each one needs the owner.\n\n| ID | Decision | Evidence | Options | Status |\n|---|---|---|---|---|\n']
for x in DEC: dr.append('| '+' | '.join(x)+' |\n')
dr.append('\n## Closed or recorded\n| Item | Outcome | Source |\n|---|---|---|\n| Palette direction | Fresh Coral selected over Salmon (Salmon kept as experimental) | Tina, 2026-12-14 |\n| Gradient | Banner, cover and app icon only | Fresh Coral palette notes, 2026-12-14 |\n| Constitution neutrals | Kept unchanged (13 steps) | Ch02 §3.3 |\n')
open(OUT+'SALONA_Colour_Decision_Register.md','w').write(''.join(dr))
ch=['# SALONA Colour Changelog\n\n## 1.0.0 (2026-12-14), subject to owner approval\n### Added\n- 50 primitives, 64 semantic tokens and '+str(len(CTOK))+' component tokens, each with a status.\n- OKLCH coral scale 50–950 around #F5835B (hue 39.8). Only four steps have a role.\n- Warm-550 #86685D (proposed muted text) and amber-650 #946414 (proposed warning).\n- Coral-700 #BB4E24 (proposed brand text and focus ring).\n- DTCG JSON and CSS exports. CSS has the approved baseline plus a Fresh Coral override.\n- Accessibility report: '+str(len(CT))+' WCAG pairs, APCA and colour-vision separation.\n### Deprecated (supplied, not used)\n- #C28E24 warning (2.92:1), #A23B2F error (10° from coral), #B03E3B brand text (on the error hue).\n### Experimental\n- Salmon #F8786F (not selected).\n### Unchanged\n- All approved Ch02 values, typography, spacing and component geometry.\n']
open(OUT+'SALONA_Colour_Changelog.md','w').write(''.join(ch))
print('written')
