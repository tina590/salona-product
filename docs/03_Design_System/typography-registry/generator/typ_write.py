import json,re,sys
sys.path.insert(0,'/home/user/gen')
from typ_data import *
from reg_core import wcag
OUT='/mnt/project-files/design-center/typography-registry/'
H='> Master Typography Registry v1.0.0 · '+DATE+' · **Subject to final owner approval.** It consolidates approved Ch03 values and changes nothing in the customer app.\n\n'
COL={'color.text.primary':'#3A1A10','color.text.body':'#3A1A10','color.text.secondary':'#7A5A4E','color.text.muted':'#86685D','color.nav.inactive':'#7A5A4E','color.nav.active':'#BB4E24','color.text.on-action / color.text.primary':'#3A1A10'}
SURF=[('canvas','#FFFFFF'),('cream-100','#FFF6EF'),('peach-200','#F8D9C4')]
def rem(px): return f'{px/16:g}rem'
OVER={}
for sid,tid,name,s,l,w,*_ in S:
    hl=(l-1.5*s)/2; OVER[sid]=round(max(0,-hl+(0.45-0.415)*s),1)
# ---------- tokens json (DTCG) ----------
J={'$description':'SALONA Master Typography Registry v1.0.0 ('+DATE+'), subject to final owner approval. Sizes are logical units; $value dimensions use rem with 1rem = 16 units.','primitive':{'font':{'family':{},'weight':{},'size':{},'line-height':{},'letter-spacing':{},'word-spacing':{},'feature':{}}},'semantic':{},'component':{}}
pf=J['primitive']['font']
pf['family']['arabic']={'$type':'fontFamily','$value':['IBM Plex Sans Arabic','Noto Sans Arabic','sans-serif'],'$description':'Ch03 §3.1, §3.3'}
pf['family']['english']={'$type':'fontFamily','$value':['IBM Plex Sans','sans-serif'],'$description':'Ch03 §3.1, §3.3'}
for n,v,u in W: pf['weight'][n]={'$type':'fontWeight','$value':v,'$description':u+' (Ch03 §4.1)'}
for n,v in SIZES: pf['size'][n]={'$type':'dimension','$value':{'value':v/16,'unit':'rem'},'$description':f'{v} logical units (Ch03 §5.1, §25.2)'}
for v in LH: pf['line-height'][str(v)]={'$type':'dimension','$value':{'value':v/16,'unit':'rem'},'$description':f'{v} logical units (Ch03 §5.1)'}
pf['letter-spacing']['none']={'$type':'dimension','$value':{'value':0,'unit':'rem'},'$description':'Always 0. Artificial Arabic spacing is prohibited (Ch03 §3.4, §9.3; TC-R14).'}
pf['word-spacing']['normal']={'$type':'string','$value':'normal','$description':'Natural word spacing (Ch03 §9.3).'}
pf['feature']['arabic']={'$type':'string','$value':'ccmp, init, medi, fina, rlig, calt (font defaults; never disable)','$description':'Verified in the font GSUB table 2026-12-14.'}
pf['feature']['numerals']={'$type':'string','$value':'default (digits already tabular, 600 units)','$description':'No tnum feature in the font; not needed (T-D11).'}
sizemap={v:n for n,v in SIZES}; wmap={v:n for n,v,_ in W}
for sid,tid,name,s,l,w,use,pro,col,src in S:
    J['semantic'][sid.replace('type.','')]={'$type':'typography','$value':{'fontFamily':'{primitive.font.family.arabic}','fontSize':'{primitive.font.size.'+sizemap[s]+'}','fontWeight':'{primitive.font.weight.'+wmap[w]+'}','lineHeight':'{primitive.font.line-height.'+str(l)+'}','letterSpacing':'{primitive.font.letter-spacing.none}'},'$description':use,'$extensions':{'com.salona.registry':{'id':tid,'englishFamily':'{primitive.font.family.english}','colour':col,'prohibited':pro,'source':src,'status':'approved' if '·' not in tid or True else '','version':V}}}
def ckey(g,c): return re.sub(r'[^a-z0-9]+','-',(g+' '+c).lower()).strip('-')
for g,c,s,l,w,sem,col,wrap,tr,src,note in CP:
    first=sem.split(' / ')[0]
    J['component'][ckey(g,c)]={'$type':'typography','$value':'{semantic.'+first.replace('type.','')+'}','$description':f'{g} · {c}','$extensions':{'com.salona.registry':{'logical':f'{s}/{l or "—"}/{w}','colour':col,'wrap':wrap,'truncation':tr,'source':'Ch03 '+src if src.startswith('§') else src,'status':'proposed default' if 'T-D04' in note else 'approved','note':note,'version':V}}}
json.dump(J,open(OUT+'salona-typography-tokens.json','w'),indent=1,ensure_ascii=False)
# ---------- css ----------
css=['/* SALONA Master Typography Registry v1.0.0 — '+DATE+' — subject to final owner approval.\n   Generated from typ_data.py (single source). 1rem = 16 logical units, so text follows the user\'s font-size setting.\n   Colours come from salona-colour-tokens.css (color.text.*); none are duplicated here. */\n:root {\n',
 '  --font-arabic: "IBM Plex Sans Arabic", "Noto Sans Arabic", sans-serif;\n  --font-english: "IBM Plex Sans", sans-serif;\n']
for n,v,_ in W: css.append(f'  --font-weight-{n}: {v};\n')
for n,v in SIZES: css.append(f'  --font-size-{n}: {rem(v)}; /* {v} */\n')
css.append('  /* aliases used by Ch05–07 (U-T1, T-D01) */\n  --font-size-small-label: var(--font-size-small);\n  --font-size-content-heading: var(--font-size-content-title);\n')
for v in LH: css.append(f'  --line-height-{v}: {rem(v)};\n')
css.append('}\n\n:lang(ar), [dir="rtl"] { font-family: var(--font-arabic); letter-spacing: 0; word-spacing: normal; }\n:lang(en) { font-family: var(--font-english); }\n\n/* semantic text styles */\n')
for sid,tid,name,s,l,w,use,pro,col,src in S:
    css.append(f'.{sid.replace(".","-")} {{ font-size: var(--font-size-{sizemap[s]}); line-height: var(--line-height-{l}); font-weight: var(--font-weight-{wmap[w]}); letter-spacing: 0; }} /* {tid} {name}; colour {col} */\n')
css.append('\n/* Never clip text: containers grow with enlarged text (Ch03 §9.4, §26.3). */\n')
open(OUT+'salona-typography-tokens.css','w').write(''.join(css))
# ---------- master registry md ----------
m=['# SALONA Master Typography Registry v1.0.0\n',H,'## 1. What this registry is\n','It is the single reference for every text style in Salona. It has three token levels. **Primitives** are families, sizes, weights and line heights. **Semantic styles** are the nine Ch03 TYPE levels plus the weight variants that Ch03 §7 approves. **Component tokens** point at semantic styles only. Nothing in it is new. Every value comes from Ch03, and the places where Ch03 gives a range are listed as decisions.\n\n',
'## 2. Typeface registry (verified against the font files, 2026-12-14)\n\n| | '+' | '.join(f['name'] for f in FAM)+' |\n|---|---|---|---|\n']
for k,lab in [('lang','Language'),('scripts','Scripts'),('weights','Weights'),('resources','Resources'),('licence','Licence'),('fallback','Fallback sequence'),('formats','Formats'),('impl','Implementation reference'),('loading','Loading'),('limits','Rendering limits')]:
    m.append(f'| {lab} | '+' | '.join(f[k] for f in FAM)+' |\n')
m.append('\n## 3. Weight registry (Ch03 §4)\n\n| Token | Weight | Use |\n|---|---|---|\n'+''.join(f'| `--font-weight-{n}` | {v} | {u} |\n' for n,v,u in W)+'\nBoth families ship real files for every approved weight. Plex Sans Arabic has one static file per weight, and Plex Sans is a variable font from 100 to 700. Browsers therefore never need synthetic bold. No weight other than these four is used.\n')
m.append('\n## 4. Primitive scale\n\n| Token | Logical | CSS |\n|---|---|---|\n'+''.join(f'| `--font-size-{n}` | {v} | {rem(v)} |\n' for n,v in SIZES)+''.join(f'| `--line-height-{v}` | {v} | {rem(v)} |\n' for v in LH)+'| `letter-spacing` | 0 always | Arabic spacing prohibited |\n| `word-spacing` | normal | — |\n')
m.append('\n## 5. Semantic styles\n\nThese apply to both languages. Arabic uses IBM Plex Sans Arabic and English uses IBM Plex Sans. Both use logical start alignment. Letter spacing is 0.\n\n| ID | Token | Size / line | Weight | Use | Prohibited | Colour token | Arabic line-box overflow* | Source |\n|---|---|---|---|---|---|---|---|---|\n')
for sid,tid,name,s,l,w,use,pro,col,src in S:
    m.append(f'| {tid} | `{sid}` | {s}/{l} | {w} | {use} | {pro or "—"} | `{col}` | {OVER[sid]}px | {src} |\n')
m.append('\n*This is how far the deepest Arabic glyph reaches below the line box, measured from the font metrics. It does not matter unless a container clips its text (T-D05).\n\n**Responsive behaviour.** Sizes are fixed logical values that scale only with the user\'s text setting, never with the viewport. Text wraps and containers grow. Font size is never reduced to fit (Ch03 §11.4).\n\n**Accessibility.** Under WCAG 2.2, only TYPE-01 and TYPE-02 (24px and above) count as large text. 20/600 is not bold enough to qualify, so every other style needs 4.5:1.\n')
m.append('\n## 6. Heading hierarchy\n\n| Heading | Style |\n|---|---|\n| Exceptional display | type.display 32/44/600, at most once, on an outcome or brand moment |\n| Main page title | type.page-title 24/34/600 |\n| Compact navigation title | type.nav-title 18/26/600 |\n| Section title | type.section-title 20/28/600 |\n| Content heading | type.content-heading 18/26/500 |\n| Dialog and bottom-sheet title | type.section-title 20/28/600 |\n| Empty-state heading | type.content-heading 18/26/500 (600 allowed, T-D04) |\n| Confirmation heading | type.page-title 24/34/600, not display |\n\nAn ordinary screen uses at most three heading levels: page title, section title and content heading.\n')
m.append('\n## 7. Text colour mapping (Colour Registry 1.1.0)\n\n| Role | Token | Value | On canvas | On cream-100 | On peach-200 |\n|---|---|---|---|---|---|\n')
for role,tok,h in [('Primary','color.text.primary','#3A1A10'),('Body','color.text.body','#3A1A10'),('Secondary','color.text.secondary','#7A5A4E'),('Muted','color.text.muted','#86685D'),('Disabled (inactive controls only)','color.text.disabled','#8B7A72'),('Inverse','color.text.inverse','#FFFFFF'),('Brand and link','color.brand.text','#BB4E24'),('Error message','color.feedback.error','#C53B3B'),('Warning message','color.feedback.warning','#946414'),('Success message','color.feedback.success','#397949')]:
    rs=[wcag(h,b) for _,b in SURF]
    m.append(f'| {role} | `{tok}` | {h} | '+' | '.join((f'{r:.2f}:1' if r>=4.5 else f'**{r:.2f}:1 ✗**') if h!='#FFFFFF' else 'on dark fills only' for r in rs)+' |\n')
m.append('\nThe Ch03 §6 values (#171717, #404040, #525252, #737373, #A3A3A3) are superseded by Colour Registry 1.1.0 (T-D02). Typography tokens hold no hex values. Body text uses #3A1A10 in the approved palette.\n')
m.append('\n## 8. Commercial patterns (Ch03 §13)\n\n| Pattern | Arabic | Style |\n|---|---|---|\n| Fixed | 120 ر.س | type.body-strong |\n| Starting | تبدأ من 120 ر.س | Qualifier in the same style and line as the amount |\n| Estimated range | 120–180 ر.س تقريبًا | Same; never shortened to "120 ر.س" |\n| Consultation | يُحدد السعر بعد الاستشارة | type.secondary, not a caption |\n| Final total | الإجمالي 300 ر.س | type.total 20/28/600 |\n| Estimated total | الإجمالي التقديري 300–400 ر.س | type.total, keeps "التقديري" |\n\nAmounts, qualifiers, dates, times, material durations and payment arrangements are never truncated (§11.2).\n')
m.append('\n## 9. Discrepancies and decisions\n\n'+''.join(f'- **{d[0]}** {d[1]} {d[2]} *Status: {d[4]}.*\n' for d in DEC))
m.append('\n## 10. Integration recommendations\n1. Approve this registry and decide T-D03, T-D04 and T-D05.\n2. When the codebase is connected, map `type.*` to the app\'s shared Text component. Native apps map logical units to iOS Dynamic Type and Android sp (T-D09).\n3. Load Plex Sans Arabic 400/500/600 and Plex Sans (variable) as WOFF2 with `font-display: swap`. Test the Noto fallback.\n4. Re-theme the Design Center component cards to the approved colours and these text styles in one pass.\n')
m.append('\n## 11. Version history\n| Version | Date | Change |\n|---|---|---|\n| 1.0.0 | '+DATE+' | First registry, built from Ch03 and verified against the font files. Subject to owner approval. |\n')
m.append('\n## Appendix A. Master records (components)\n\n| Group | Component | Size | Line | Weight | Semantic | Colour | Wrapping | Truncation | Source | Status |\n|---|---|---|---|---|---|---|---|---|---|---|\n')
for g,c,s,l,w,sem,col,wrap,tr,src,note in CP:
    m.append(f'| {g} | {c} | {s} | {l or "per step"} | {w} | `{sem}` | `{col}` | {wrap} | {tr} | {"Ch03 "+src if src.startswith("§") else src} | {"proposed default ("+note+")" if "T-D04" in note else "approved"} |\n')
open(OUT+'SALONA_Master_Typography_Registry.md','w').write(''.join(m))
# ---------- component mapping ----------
cm=['# SALONA Component Typography Mapping\n',H,'Every component text element points at a semantic style. Logical values are shown for review only, and nothing here defines a new size.\n\n']
grp=None
for g,c,s,l,w,sem,col,wrap,tr,src,note in CP:
    if g!=grp: cm.append(f'\n## {g}\n\n| Element | Size / line / weight | Semantic style | Colour | Wrap | Truncate | Note |\n|---|---|---|---|---|---|---|\n'); grp=g
    cm.append(f'| {c} | {s}/{l or "—"}/{w} | `{sem}` | `{col}` | {wrap} | {tr} | {note or "—"} |\n')
open(OUT+'SALONA_Component_Typography_Mapping.md','w').write(''.join(cm))
# ---------- arabic standards ----------
ar=['# SALONA Arabic Typography Standards\n',H,'''## Shaping
- IBM Plex Sans Arabic provides `ccmp`, `init`, `medi`, `fina`, `rlig` and `calt` (verified in the font). These must never be disabled.
- Letter spacing is always 0, and there is no tracking on headings or buttons (Ch03 §3.4, TC-R14). Word spacing stays normal.
- Do not use disconnected letters or synthetic bold or italic.

## Line height
- The approved line heights are kept. The font's natural line height is 1.5em, and Arabic glyphs reach 0.925em above and 0.45em below the baseline.
- Measured overflow of the deepest glyph below the line box is 3.1px at TYPE-01, 1.8px at TYPE-02, 1.7px at TYPE-03 and 1.1px at TYPE-04. From TYPE-05 down it is under 1px. So text containers must never use fixed heights with `overflow: hidden` (T-D05).

## Alignment and direction
- Use logical start alignment (`text-align: start`). Centring is allowed only on outcome screens.
- Wrap phone numbers, booking references and Latin brand names in `<bdi>` or `dir="ltr"` isolates. Never reverse digits by hand.

| Case | Example | Treatment |
|---|---|---|
| Mixed name | صالون Lavender | Natural bidi; brand name untranslated |
| Product | علاج Olaplex للشعر | Natural bidi |
| Reference | الحجز رقم <bdi>SLN-10284</bdi> | LTR isolate |
| Phone | <bdi>+966 50 123 4567</bdi> | LTR isolate |
| Rating | 4.8 ★ · 128 تقييمًا | Western digits |
| Duration | ساعة و30 دقيقة | Locale-aware plural rules, no string concatenation |
| Price | 1,250 ر.س · 120.50 ر.س | Exact precision; ر.س until U+20C1 is supported (T-D06) |

## Amounts and currency
Join an amount and its currency with a no-break space (U+00A0), for example 120\u00a0ر.س. The rendering test split them across lines without it (T-D13).

## Numerals
Use Western digits 0–9 in both languages (Ch03 §12.1). Accept Arabic-Indic digits typed into inputs and normalise them. Plex digits are already fixed-width, so totals do not jitter.

## Plurals
Use CLDR Arabic plural categories (zero, one, two, few, many, other) from the localisation layer, for example تقييم واحد · تقييمان · 3 تقييمات · 11 تقييمًا · 128 تقييمًا.

## Long content
Long Arabic salon names wrap to two lines in listings, and the full name stays accessible. They are never shrunk. Profiles show the full name.
''']
open(OUT+'SALONA_Arabic_Typography_Standards.md','w').write(''.join(ar))
# ---------- accessibility ----------
ac=['# SALONA Typography Accessibility Report\n',H,'''## Method
- Contrast uses WCAG 2.2 AA relative luminance, measured on token values against the surfaces each style sits on. Large text is 24px and above (18.66px bold needs weight 700, which no ordinary style uses).
- Text enlargement was checked by rendering the scale with the root font size at 100% and 200% in headless Chrome with the real web fonts. Evidence screenshots are `evidence/scale-100.png` and `evidence/scale-200.png`.
- Font weights were verified from the font files (usWeightClass, variable axis), not from appearance.
- Not verified: native Dynamic Type and Android scaling (no app yet), screen readers, and real devices.

## Contrast by text role
''']
ac.append('| Role | Colour | Canvas | Cream-100 | Peach-200 | Rule |\n|---|---|---|---|---|---|\n')
for role,h,rule in [('Primary / body','#3A1A10','Any surface'),('Secondary','#7A5A4E','Any surface except peach (4.62, passes narrowly)'),('Muted','#86685D','Canvas and cream only'),('Brand / link','#BB4E24','Canvas and cream only'),('Error','#C53B3B','Canvas and cream'),('Warning','#946414','Canvas and cream'),('Success','#397949','Canvas and cream'),('Disabled','#8B7A72','Inactive controls only (exempt)')]:
    ac.append(f'| {role} | {h} | '+' | '.join(f'{wcag(h,b):.2f}:1' for _,b in SURF)+f' | {rule} |\n')
ac.append('\n## Size rules\n- Essential information is 14 or larger. TYPE-08 (13) is limited to non-critical metadata, and ordinary duration uses the secondary colour. TYPE-09 (12) is limited to navigation labels, weekdays and badges (Ch03 §5.10, §26.1).\n- Inputs use 16, which also stops iOS Safari from zooming on focus.\n\n## Text enlargement (200%)\n- Every style keeps its line height in rem, so the lines scale with the text and nothing overlaps.\n- Components must grow in height. Fixed heights on buttons, chips and slots become minimum heights.\n- The bottom navigation label (12) reaches 24px at 200%. Labels must wrap or the bar must grow; they must not be truncated.\n\n## Findings\n'+''.join(f'- **{d[0]}** {d[1]}\n' for d in DEC if d[0] in ('T-D13','T-D05','T-D06','T-D07','T-D08','T-D11')))
open(OUT+'SALONA_Typography_Accessibility_Report.md','w').write(''.join(ac))
dr=['# SALONA Typography Decision Register\n',H,'| ID | Issue | Registry handling | Options | Status |\n|---|---|---|---|---|\n']+['| '+' | '.join(d)+' |\n' for d in DEC]
open(OUT+'SALONA_Typography_Decision_Register.md','w').write(''.join(dr))
open(OUT+'SALONA_Typography_Changelog.md','w').write('# SALONA Typography Changelog\n\n## 1.0.0 ('+DATE+'), subject to owner approval\n### Added\n- 3 font families, 4 weights, 9 sizes, 8 line heights, '+str(len(S))+' semantic styles and '+str(len(CP))+' component mappings, all from Ch03.\n- DTCG JSON and CSS (rem) exports generated from one source file, `generator/typ_data.py`.\n- Typography Studio card and section 22 in the Design Center.\n### Corrected (reference material only)\n- Mockups: four headings at weight 700 set to 600. Titles at 28/38 and 22/32 set to 24/34. The 15/24 and 13/22 lines set to 15/22 and 13/20. Annotation text at 11px and 12/16 set to 12/18.\n- Master Colour Registry card: IBM Plex Mono removed, and 10–11px text raised to 12px.\n### Unchanged\n- Every Ch03 value. No new fonts, sizes or weights.\n')
json.dump(dict(S=S,CP=CP,DEC=DEC,FAM=FAM,W=W,SIZES=SIZES,OVER=OVER),open('/tmp/typ.json','w'),ensure_ascii=False)
print('ok')
