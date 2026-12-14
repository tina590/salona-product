from reg_core import *
V='1.0.0'
S_C02='Ch02 §3.3 (VI-01)'; 
FC='Fresh Coral palette, selected by Tina 2026-12-14 (thread msg …3jLYV2P); not yet approved'
BN='Salona company-page banner (sampled from screenshot 2026-12-14; exact source values not received)'
GEN='Generated OKLCH tonal step (registry v1.0.0), hue 39.8 anchored on coral-500'
# ---------- PRIMITIVES ----------
P=[]
def prim(name,hexv,display,family,status,source,purpose,permitted='',prohibited='',used=True,opacity='100%'):
    P.append(dict(id='P-'+name.upper(),name=name,display=display,level='primitive',family=family,hex=hexv.upper() if hexv.startswith('#') else hexv,opacity=opacity,status=status,source=source,purpose=purpose,permitted=permitted,prohibited=prohibited,used=used))
# coral ramp
Ls={'50':0.975,'100':0.948,'200':0.905,'300':0.855,'400':0.795,'500':0.729,'600':0.669,'700':0.56,'800':0.49,'900':0.39,'950':0.29}
R=ramp('#F5835B','500',Ls)
R['600']='#E07048'
R['700']='#BB4E24'
coral_use={'50':(False,'Not consumed. Kept for scale completeness.'),'100':(False,'Not consumed.'),'200':(False,'Not consumed (brand panels use peach-200, a supplied warm value).'),'300':(False,'Not consumed.'),'400':(False,'Not consumed.'),
 '500':(True,'Primary action fill, selected fill, brand mark on white.'),'600':(True,'Pressed fill, selected and focus outline (merges the supplied outline #E2724A, ΔE 0.006).'),'700':(True,'Brand text and links on white/cream (replaces supplied #B03E3B, which sits on the error-red hue, 0.3° apart).'),'800':(False,'Not consumed. Reserved for brand text on peach if ever required (6.6:1 on white).'),'900':(False,'Not consumed.'),'950':(False,'Not consumed.')}
for k,hv in R.items():
    st='pending' if k in ('500','600') else 'proposed'
    src=FC if k in ('500','600') else GEN
    used,purpose=coral_use[k]
    prim(f'coral-{k}',hv,f'Coral {k}','Brand · Coral',st,src,purpose,used=used)
prim('coral-550','#EA7A52','Coral 550 (hover)','Brand · Coral','pending',FC,'Hover fill for primary action (pointer devices only).')
# supplied warm surfaces + accent
prim('cream-50','#FFF9F4','Cream 50','Brand · Warm surfaces','pending',FC,'Optional warm page ground (surface-canvas in palette).','','Behind focusable controls unless the focus ring is coral-700 (coral-600 is 3.05:1, a narrow pass).')
prim('cream-100','#FFF6EF','Cream 100','Brand · Warm surfaces','pending',FC,'Subtle surface: search field, info container, unselected chip.')
prim('peach-200','#F8D9C4','Peach 200','Brand · Warm surfaces','pending',FC,'Brand surface: home and outcome header panels, image placeholder.','', 'Links or coral text on it (≤3.7:1).')
prim('blush-200','#FFD6D2','Blush 200','Brand · Warm surfaces','pending',FC+' (surface-brand-strong)','Decorative arch only.','','Any text or control surface (hue 25, reads as error tint).')
prim('pink-400','#F289A3','Pink 400 (accent)','Brand · Accent','pending',FC,'Secondary brand accent: decorative arches and illustration only.','','Text, icons, controls, status (2.36:1 on white).')
# warm neutrals (supplied)
for n,h,d,pu,pr in [('warm-900','#3A1A10','Warm 900','Text and icon ink; label on coral fills.',''),
 ('warm-600','#7A5A4E','Warm 600','Secondary text, inactive navigation.',''),
 ('warm-550','#86685D','Warm 550','Muted text: captions, timestamps, placeholder (adjusted; supplied #8B7A72 fails 4.10:1).',''),
 ('warm-500','#8B7A72','Warm 500','Disabled text only.','Any essential text (4.10:1).'),
 ('warm-450','#9C7F72','Warm 450','Control borders: inputs, unselected chips/dates/slots (3.69:1).','Text.'),
 ('warm-200','#EDE8E5','Warm 200','Dividers and disabled fills.','Essential boundaries (decorative only).')]:
    stt='proposed' if n=='warm-550' else 'pending'
    prim(n,h,d,'Warm neutral',stt,FC if n!='warm-550' else 'Registry correction of supplied #8B7A72 (2026-12-14)',pu,'',pr)
prim('border-brand-supplied','#EEBDB8','Brand border (supplied)','Brand · Warm surfaces','pending',FC,'Decorative brand outline only.','','Essential boundaries (1.6:1).')
# constitution neutrals
NEU=[('000','#FFFFFF','Canvas, sheets, dialogs, popovers, text on dark.','Text on light surfaces.'),('050','#FAFAFA','Subtle surface (Ch02).','Text.'),('100','#F5F5F5','Functional surface (Ch02).','Text; a background for #737373 body text.'),('150','#EEEEEE','Inactive surface, skeleton secondary.','Essential boundaries.'),('200','#E5E5E5','Dividers, skeleton.','Essential boundaries, text.'),('300','#D4D4D4','Subtle border, sheet handle.','Essential boundaries (1.5:1).'),('400','#A3A3A3','Disabled text/icon on inactive controls.','Any meaningful text (2.52:1).'),('500','#737373','Muted text on white only, interactive border, pending icon.','Body text on #F5F5F5 (4.34:1).'),('600','#525252','Secondary text.',''),('700','#404040','Body text, pressed primary.',''),('800','#262626','Toast surface, status text.',''),('900','#171717','Primary text, primary action fill (current approved).',''),('950','#0A0A0A','Reserved.','Not consumed.')]
for k,h,pu,pr in NEU:
    prim(f'neutral-{k}',h,f'Neutral {k}','Neutral','approved',S_C02,pu,'',pr,used=(k!='950'))
# semantic primitives
for n,h,d,st,src,pu,pr in [
 ('green-600','#21835A','Green 600','approved','Ch02 §4.2 (VI-01-S)','Success icon and text (current approved).',''),
 ('green-650','#397949','Green 650 (supplied)','pending',FC,'Proposed success replacement.','Conflicts with Brand Book "no green" (owner decision D-05).'),
 ('amber-600','#A66A16','Amber 600','approved','Ch02 §4.2; contrast flagged U-C4','Warning icons and large text (4.47:1).','Body-size warning text.'),
 ('amber-650','#946414','Amber 650 (adjusted)','proposed','Registry correction 2026-12-14','Warning icon and text (5.13:1).',''),
 ('amber-500-supplied','#C28E24','Amber (supplied)','deprecated',FC,'Not used: 2.92:1 fails text and non-text.','All uses.'),
 ('red-600','#C53B3B','Red 600','approved','Ch02 §4.2','Error icon, text, border; destructive fill with white text.','Brand or promotional use.'),
 ('red-700-supplied','#A23B2F','Red (supplied)','deprecated',FC,'Not used: 10° from coral hue, too close to brand.','All uses.'),
 ('brand-text-supplied','#B03E3B','Brand text (supplied)','deprecated',FC,'Replaced by coral-700: hue 25° sits on the error red.','All uses.')]:
    prim(n,h,d,'Semantic',st,src,pu,'',pr)
# reference / experimental
for n,h,d in [('banner-orange','#DB8C65','Banner orange (sampled)'),('banner-pink','#D88E9A','Banner pink (sampled)'),('banner-coral','#D98D86','Banner midpoint (sampled)')]:
    prim(n,h,d,'Reference · Marketing','pending',BN,'Marketing gradient on banner, cover and app icon only. Exact values to be confirmed from the brand files.','','App screens (Ch10 AI-01); text with white (≈2.6:1).')
prim('salmon-500','#F8786F','Salmon 500','Experimental','experimental','Salmon alternative (not selected, 2026-12-14)','Not selected. Kept for the record.','','All uses.',used=False)
prim('scrim-40','rgba(0, 0, 0, 0.40)','Scrim 40%','Neutral','approved','Ch02 §5.7; Ch05 §8.4','Overlay behind sheets and dialogs.',opacity='40%')
PH={p['name']:p['hex'] for p in P}
