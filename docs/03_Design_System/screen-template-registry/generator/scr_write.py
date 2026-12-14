import json, os, sys, collections
sys.path.insert(0, "/home/user/gen/scr")
import scr_build as B
D, T, CMP, TB = B.D, B.T, B.CMP, B.TB
OUT = "/mnt/project-files/design-center/screen-template-registry"; os.makedirs(OUT, exist_ok=True)
V, DATE = D.VERSION, D.DATE
REFS = "Ch01 §6, Ch04 (Proposed), Ch05, Ch06, Ch07, Ch08, Ch09, Ch10 §8–10, §23 · REG-01 Colour v1.1.0 (approved) · REG-02 Typography v1.0.0 · REG-03 Tokens v1.0.0 · REG-04 Components v1.0.0 (pending approval)"
def HEAD(t): return (f"# {t}\n\nVersion {V}, {DATE}. Registry REG-05. Subject to final product owner approval.\nReferences: {REFS}.\n"
    f"Template IDs use the prefix **{D.PFX}** with the brief's numbers (brief ST-01–ST-16 kept as aliases; decision SR-D01).\n"
    "Application implementation and test evidence: **not available** (SR-D11). Nothing in this registry is marked passed.\n")
def w(fn, s): open(f"{OUT}/{fn}", "w").write(s.rstrip() + "\n")
J = lambda l: ", ".join(l) if l else "—"
cn = lambda c: f"{c} {CMP[c]['name']}" if c in CMP else c
def tok(n):
    t = TB.by.get(n); return f"`{n}` {t['resolved']}" if t else n
U = D.USE
# ---------- 1 master ----------
m = [HEAD("SALONA Master Screen Template Registry")]
m.append("""## 1. What this registry is
Three levels stay separate:

| Level | Registry | Example |
|---|---|---|
| Component | REG-04 | CL-03 Service row |
| Screen template | REG-05 (this file) | TP-07 Focused selection |
| Functional screen | Functional Blueprint (not yet available) | SCR-BOOK-SERVICES, the actual service selection screen |

A template fixes regions, layout, component slots, hierarchy and state coverage. It does not set business rules, booking steps, prices or policies. Templates govern structure without forcing unrelated content into identical compositions (Ch10 §10.8).

## 2. Reconciliation with approved structures
REG-05 does not replace anything approved. It extends:
- **Ch06 §4.1 screen classes SH-01–06** (kept as each template's classification, and as REG-04 C09 components).
- **Ch10 §10.8 shared templates** (9 named templates; each maps to one TP template below).
- **The 12 Design Center templates** already published in the ScreenTemplates card (all kept; see SALONA_Existing_Screen_Reconciliation.md).
- **Ch06 §4.8 screen IDs** (all 12 kept unchanged).
""")
m.append("| ID | Brief ID | Template | Arabic | Family | Ch06 class | Ch10 §10.8 | Existing DC template | Header | Nav | Density | Action | Basis |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for t in T: m.append(f"| {t['id']} | {t['brief_id']} | {t['name']} | {t['ar']} | {t['fam']} | {t['cls']} | {t['ch10']} | {t['dc']} | {t['header'].split(' (')[0]} | {t['nav'].split(';')[0]} | {t['density']} | {t['action']} | {t['basis_txt']} |")
m.append("""
## 3. Universal screen shell
Every destination is built from one shell. Regions stack in this order; a template switches each region on, off or conditional (SALONA_Screen_Anatomy_Registry.md).

| Layer | Region | Rule | Tokens |
|---|---|---|---|
| 1 | Safe area top | Respect device inset, never hardcode | """ + tok("safe-area.top") + """ |
| 2 | RG-01 Header | Fixed; no elevation; title not duplicated in content | """ + tok("nav.header.height") + """ |
| 3 | RG-02 Context | Under the header; may pin | """ + tok("context.padding") + """ |
| 4 | Scroll body: RG-03…RG-09 | One vertical scroll; horizontal scroll only inside collections | """ + tok("layout.margin.standard") + ", " + tok("space.section") + """ |
| 5 | RG-10 Action | Inline, end-of-content or sticky footer | """ + tok("footer.padding-top") + ", " + tok("footer.padding-bottom") + """ |
| 6 | RG-11 Navigation | Bottom nav where Ch06 §3.9 allows; replaced by a sticky action in focused tasks | """ + tok("nav.bottom.height") + """ |
| 7 | Safe area bottom | Included in footer or nav padding | """ + tok("safe-area.bottom") + """ |
| 8 | RG-12 Overlay | Above everything; keeps the underlying context | """ + tok("layer.overlay") + ", " + tok("layer.modal") + """ |

Content width: the scroll body is centred and capped at the template's max width token from 600 wide (REG-03 layout.content.*).
Keyboard: focused fields scroll into view with """ + tok("focus.scroll-clearance") + """; sticky actions sit above the keyboard; the keyboard is not restored automatically (Ch06 §7.4).

## 4. Header variants (Ch06 §3.7–3.8, REG-04 CR-NV-01)
| Variant | Name | Content | Used by |
|---|---|---|---|
""" + "\n".join(f"| {a} | {b} | {c} | {d} |" for a, b, c, d in D.HEADERS) + """

Height 52 (48–56), compact title 18/600, page title 24/600, nav icon 24, actions 8–12 apart, no elevation. Back رجوع and close إغلاق have distinct behaviours (Ch06 §4.6). White headers only; no decorative panels (owner preference, 2026-12-14).

## 5. Content region types
| ID | Type | Use | Components | Tokens |
|---|---|---|---|---|
""" + "\n".join(f"| {a} | {b} | {c} | {d} | {e} |" for a, b, c, d, e in D.CONTENT) + """

## 6. Primary action regions
| ID | Region | Rule | Components | Source |
|---|---|---|---|---|
""" + "\n".join(f"| {a} | {b} | {c} | {d} | {e} |" for a, b, c, d, e in D.ACTIONS) + """

Booking labels (Ch09 §10.1): **تأكيد الحجز** for instant booking, **إرسال طلب الحجز** for request-based booking. Payment: **الدفع في الصالون**; no card entry or deposit unless separately approved (Ch09 §9.5).

## 7. Density (Ch01 §6.1–6.2)
| ID | Level | Character | Examples |
|---|---|---|---|
""" + "\n".join(f"| {a} | {b} | {c} | {d} |" for a, b, c, d in D.DENSITY) + "\n")
m.append("## 8. Template specifications\n")
for t in T:
    rg = "; ".join(f"{D.REGIONS[i][1]} {U[c]}" for i, c in enumerate(t["regions"]) if c != "-")
    stn = ", ".join(D.STATES[i][0] for i, a in enumerate(t["states"]) if a == "A")
    m.append(f"""### {t['id']} {t['name']} · {t['ar']}
*Brief ID {t['brief_id']} · {t['fam']} · {t['cls']} · {t['basis_txt']} · {t['approval']}*

**Purpose.** {t['purpose']}

| Field | Specification |
|---|---|
| Modules | {J(t['modules'])} |
| Presentation mode (Ch06 §3.10) | {t['mode']} |
| Ch10 §10.8 template | {t['ch10']} |
| Existing Design Center template | {t['dc']} |
| Header | {t['header']} |
| Bottom navigation | {t['nav']} |
| Density | {t['density']} |
| Max content width | {tok(t['width'].split(';')[0].strip()) if t['width'].startswith('layout.') else t['width']} |
| Margins / grid | `--layout-margin` (12 below 360, 16, 24 from 600, 32 from 1200) · grid 4/8/12 · gutters 12/16/24 |
| Section spacing | {tok('space.section')} · major {tok('space.section-major')} |
| Scroll | {t['scroll']} |
| Safe area / keyboard | Insets from env(); action above keyboard; focused field clearance {tok('focus.scroll-clearance')} |
| Regions | {rg} |
| Content types | {J(t['content'])} |
| Action region | {t['action']} |
| Required components | {J([cn(c) for c in t['req']])} |
| Optional components | {J([cn(c) for c in t['opt']])} |
| Conditional components | {J([cn(c) for c in t['cond']])} |
| Applicable states | {stn} |
| Screens | {J(t['screens'])} |
| Journeys (Ch06 §5.15) | {J(t['journeys'])} |
| Sources | {t['src']} |
| Implementation | {t['impl']} |
| Verification | {t['verify']} |

**Information hierarchy.** """ + " → ".join(t["hier"]) + f". {t['hier_note']}\n\n**Interaction.**\n" + "\n".join(f"- {x}" for x in t["inter"]) +
 "\n\n**Localisation.**\n" + "\n".join(f"- {x}" for x in t["loc"]) + "\n\n**Accessibility.**\n" + "\n".join(f"- {x}" for x in t["a11y"]) +
 "\n\n**Acceptance criteria** (status: Not run).\n" + "\n".join(f"- [ ] {x}" for x in t["accept"]) + f"\n\n**Scenarios.** {J(t['scen'])} (Ch06 §14).\n")
m.append("""## 9. Ch10 §08 integration
Every functional screen specification (Ch10 §8.1–8.13) names its template. The template supplies §8.6 layout, the slot list for §8.7 component inventory, the state list for §8.9 and the baseline for §8.10. The screen specification still owns §8.2 objective, §8.4 functional requirements, §8.8 data, §8.11 analytics and §8.13 approvals. A screen that departs from its template records an exception (SALONA_Template_Integration_Plan.md §3).

## 10. Decisions
| ID | Subject | Status | Detail |
|---|---|---|---|
""" + "\n".join(f"| {a} | {b} | {c} | {d} |" for a, b, c, d in D.DEC))
w("SALONA_Master_Screen_Template_Registry.md", "\n".join(m))
# ---------- 2 manifest ----------
man = dict(registry="REG-05", name="SALONA Master Screen Template Registry", version=V, date=DATE, status="Subject to final product owner approval",
  id_prefix=D.PFX, id_note="Brief IDs ST-01..ST-16 collide with Ch07 state IDs ST-01..ST-22 (SR-D01); kept as brief_id aliases.",
  references=REFS, regions=[dict(id=a, name=b, responsibility=c, components=d, source=e) for a, b, c, d, e in D.REGIONS],
  headers=[dict(id=a, name=b, content=c, used_by=d) for a, b, c, d in D.HEADERS], content_types=[dict(id=a, name=b, use=c, components=d, tokens=e) for a, b, c, d, e in D.CONTENT],
  action_regions=[dict(id=a, name=b, rule=c, components=d, source=e) for a, b, c, d, e in D.ACTIONS], density=[dict(id=a, name=b, character=c, examples=d) for a, b, c, d in D.DENSITY],
  states=[dict(state=a, ch07=b) for a, b in D.STATES], anatomy_rules=[dict(id=a, rule=b, source=c, failures=d) for a, b, c, d in B.RULE_RESULTS],
  templates=[{**{k: t[k] for k in ("id","brief_id","name","ar","fam","modules","cls","mode","ch10","dc","basis","src","purpose","header","nav","density","width","scroll","content","action","req","opt","cond","hier","hier_note","inter","loc","a11y","accept","scen","screens","journeys","impl","verify","approval")},
              "regions": {D.RG[i]: U[c] for i, c in enumerate(t["regions"])}, "states": {D.STATES[i][0]: ("applicable" if a == "A" else "not applicable") for i, a in enumerate(t["states"])}} for t in T],
  screens=[{k: s[k] for k in ("id","en","ar","module","role","template","id_src","mock","mock_cards","nav","commercial","components","states","exc","impl","verify")} for s in D.SCREENS],
  journeys=[dict(journey=j, templates=[f"{D.PFX}-{n:02d}" for n in ns]) for j, ns in D.JOURNEYS],
  fixtures=dict(label=D.FIX_LABEL, items=[dict(id=a, name=b, ar=c, en=d, tests=e) for a, b, c, d, e in D.FIXTURES]),
  decisions=[dict(id=a, subject=b, status=c, detail=d) for a, b, c, d in D.DEC])
json.dump(man, open(f"{OUT}/salona-screen-template-manifest.json", "w"), ensure_ascii=False, indent=1)
# ---------- 3 anatomy ----------
a = [HEAD("SALONA Screen Anatomy Registry"), "## Regions\n| ID | Region | Responsibility | Typical components | Source |\n|---|---|---|---|---|"]
a += [f"| {x[0]} | {x[1]} | {x[2]} | {x[3]} | {x[4]} |" for x in D.REGIONS]
a.append("\nCh10 §9.3 names five regions (Header, Primary content, Supporting content, Flexible content, Action). The 12 regions refine those: Context, Discovery, Content, Selection, Configuration and Commercial split Ch10's primary and flexible content; Feedback, Navigation and Overlay are added from Ch06 and Ch07.\n\n## Region use per template\nR required · O optional · C conditional · X prohibited · – not used\n")
a.append("| Template | " + " | ".join(r[1] for r in D.REGIONS) + " |\n|---|" + "---|" * 12)
a += [f"| {t['id']} {t['name']} | " + " | ".join(c if c != "-" else "–" for c in t["regions"]) + " |" for t in T]
a.append("\n## Combination rules\n| ID | Rule | Source | Result |\n|---|---|---|---|")
a += [f"| {r[0]} | {r[1]} | {r[2]} | {'Holds for all 16 templates (specification check, not a test of an app)' if not r[3] else 'Fails: ' + J(r[3])} |" for r in B.RULE_RESULTS]
a.append("""
## Prohibited combinations (summary)
- Bottom navigation together with a sticky commercial or confirmation action (CMB-02, CMB-04).
- Bottom navigation inside authentication, focused booking, outcome or temporary interfaces (Ch06 §3.9).
- A commercial action without the commercial information it commits to (CMB-03; Ch06 §5.8).
- Decorative header panels, arches or extra cards around ordinary content (Ch10 §10.9, brief §47, owner preference).
- A second filled primary action in the same view (REG-01 one-fill rule).
""")
w("SALONA_Screen_Anatomy_Registry.md", "\n".join(a))
# ---------- 4 screen to template ----------
s = [HEAD("SALONA Screen to Template Mapping"), f"{len(D.SCREENS)} screens. {sum(1 for x in D.SCREENS if x['id_src']=='Ch06 §4.8')} IDs come from Ch06 §4.8 and are kept unchanged; {sum(1 for x in D.SCREENS if x['id_src'].startswith('REG-05'))} are proposed here because no approved ID exists (SR-D02). All IDs still need reconciling with the codebase routes (Ch06 §16.2).\n",
     "| Screen ID | English | Arabic | Module | Role | Template | Components (template set) | States | Commercial information | Navigation | Exceptions | ID source | Mockup | Implementation | Verification |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
s += [f"| {x['id']} | {x['en']} | {x['ar']} | {x['module']} | {x['role']} | {x['template']} | {J(x['components'])} | {len(x['states'])} | {x['commercial']} | {x['nav']} | {x['exc'] or '—'} | {x['id_src']} | {x['mock'] or '—'} | {x['impl']} | {x['verify']} |" for x in D.SCREENS]
s.append("\n## Journeys (Ch06 §5.15)\n| Journey | Templates in order |\n|---|---|")
s += [f"| {j} | {' → '.join(f'{D.PFX}-{n:02d}' for n in ns)} |" for j, ns in D.JOURNEYS]
s.append("\nThe booking stages are not necessarily separate screens; the booking engine decides (Ch06 §5.4). Templates do not add booking steps.\n\n## Primary navigation (Ch06 §3.2, unchanged)\n| Tab | Arabic | Root screen | Template |\n|---|---|---|---|\n| PN-01 Home | الرئيسية | SCR-HOME | TP-01 |\n| PN-02 Explore | استكشاف | SCR-EXPLORE | TP-02 |\n| PN-03 Bookings | حجوزاتي | SCR-BOOKINGS | TP-12 |\n| PN-04 Account | حسابي | SCR-ACCOUNT | TP-13 |")
w("SALONA_Screen_to_Template_Mapping.md", "\n".join(s))
# ---------- 5 dependency ----------
d = [HEAD("SALONA Template Component Dependency Map"), "Every component ID resolves in REG-04 (validated by scr_build.py, 0 errors).\n\n## Template → components\n| Template | Required | Optional | Conditional |\n|---|---|---|---|"]
d += [f"| {t['id']} {t['name']} | {J(t['req'])} | {J(t['opt'])} | {J(t['cond'])} |" for t in T]
d.append("\n## Component → templates\nr required · o optional · c conditional\n\n| Component | Name | Templates |\n|---|---|---|")
for c in CMP:
    if c.startswith("SH-"): continue
    u = B.USED.get(c, [])
    d.append(f"| {c} | {CMP[c]['name']} | {J([f'{a} ({k[0]})' for a, k in u]) if u else 'Used inside other components only'} |")
d.append("\n## Screen classes (REG-04 C09) → templates\n| Class | Templates |\n|---|---|")
for sh in ["SH-01", "SH-02", "SH-03", "SH-04", "SH-05", "SH-06"]:
    d.append(f"| {sh} {CMP[sh]['name']} | {J([t['id'] for t in T if sh in t['cls']])} |")
d.append("| Not a destination | TP-15, TP-16 |")
w("SALONA_Template_Component_Dependency_Map.md", "\n".join(d))
# ---------- 6 states ----------
st = [HEAD("SALONA Template State Matrix"), "Ch10 §8.9 lists 14 state groups and says: do not invent irrelevant states merely to complete a template. ● applicable · – not applicable.\n",
      "| State | Ch07 ID | " + " | ".join(t["id"] for t in T) + " |\n|---|---|" + "---|" * 16]
for i, (n, cid) in enumerate(D.STATES):
    st.append(f"| {n} | {cid} | " + " | ".join("●" if t["states"][i] == "A" else "–" for t in T) + " |")
st.append("""
## How states change a template
| State | Region affected | Component | Rule |
|---|---|---|---|
| loading | Content, Selection | LD-03, LD-04, LD-05 (after """ + tok("loading.delay") + """) | Skeleton matches final layout; header and nav stay usable |
| partial | Content | Section-level CR-SS-01/02 | Show what loaded; mark what did not |
| empty | Content | CR-SS-01 (ES-01–07) | Explain and offer the next useful action |
| selected | Selection | SL-*, CL-15 | Check mark plus colour (REG-01) |
| disabled | Action, Selection | BT-01 disabled, SL-10 unavailable | Explain why when not obvious |
| validation error | Content (forms) | IN-* error, CR-SS-02 EP-01 | Inline, focus to first error |
| retrieval failure | Content or whole screen | CR-SS-02 EP-02/EP-03 → TP-16 | Retry; keep cached data marked |
| processing | Action | LD-02 | Disable repeat submission |
| pending | Feedback | SL-04, CR-SS-04 | Request is not a confirmed booking |
| verified success / failure | Feedback | CR-SS-04, SL-04 | Only after authoritative verification |
| unknown | Feedback | CR-SS-03 | Ch06 §7.13 copy; verify before retry |
| recovery | Feedback, Action | CR-SS-02, BT-01 | Never a dead end (Ch06 §6.4) |

## Booking outcome variants (TP-11, Ch09 §10.2)
| Variant | Arabic | Status meaning |
|---|---|---|
| Request submitted | تم إرسال طلب الحجز | Request exists, awaiting salon |
| Pending acceptance | بانتظار تأكيد الصالون | Pending |
| Confirmed | تم تأكيد حجزك | Appointment established |
| Rescheduled | Copy not in Ch09 §10.2 (SR-D07) | Verified amendment |
| Cancelled | تم إلغاء الحجز | Cancelled |
| Completed | تم إكمال الموعد | Visit completed |
| Verified failure | تعذر إكمال الحجز | Failure established |
| Unknown | لم نتمكن من التحقق من حالة الحجز | Unresolved; عرض حجوزاتي |
""")
w("SALONA_Template_State_Matrix.md", "\n".join(st))
# ---------- 7 responsive ----------
widths = [320, 360, 390, 430, 600, 768, 1024, 1440]
def margin(wd): return 12 if wd < 360 else 16 if wd < 600 else 24 if wd < 1200 else 32
def cols(wd): return 4 if wd < 600 else 8 if wd < 1200 else 12
r = [HEAD("SALONA Responsive Template Registry"), "Values come from REG-03, which takes them from Ch04 (still Proposed, SR-D09). Breakpoints: narrow <360, standard 360–599, medium 600–839, expanded 840–1199, wide ≥1200.\n\n## Test widths (Ch04 §21.1)\n| Width | Margin | Grid columns | Gutter |\n|---|---|---|---|"]
r += [f"| {wd} | {margin(wd)} | {cols(wd)} | {12 if wd < 600 else 16 if wd < 1200 else 24} |" for wd in widths]
r.append("\n## Content width per template\nThe content column is min(viewport − 2 × margin, max width).\n\n| Template | Max width token | " + " | ".join(str(x) for x in widths) + " |\n|---|---|" + "---|" * 8)
for t in T:
    k = t["width"].split(";")[0].strip()
    mx = int(TB.by[k]["resolved"][:-2]) if k in TB.by else None
    r.append(f"| {t['id']} {t['name']} | {k} | " + " | ".join(str(min(wd - 2 * margin(wd), mx)) if mx else "sheet" for wd in widths) + " |")
r.append("""
## Behaviour by width
| Rule | Detail |
|---|---|
| Narrow (320) | Margin 12; long Arabic names wrap to two lines then truncate with full name in the accessible label; footer total may stack above the button |
| Standard (360–430) | Reference design width; one column |
| Medium (600–839) | Margin 24; discovery grids use 8 columns at min 160 per card; forms and booking stay at their max width, centred |
| Expanded and wide (840+) | Margin 24/32; content capped at template max width; navigation pattern not specified in Ch06 (SR-D13) — previews keep bottom nav within the content column |
| Enlarged text | Rows grow in height; no fixed-height text containers; horizontal scroll never needed for text (Ch08) |
| Safe areas | env() insets, never device constants (REG-03 TK-SA) |
| Keyboard | Sticky actions ride above the keyboard; focused field gets 16 clearance |

## Arabic and English
| Aspect | RTL (Arabic, default) | LTR (English) |
|---|---|---|
| Direction | dir="rtl"; logical properties only | dir="ltr" |
| Back icon | Points right | Points left |
| Horizontal collections | Start at the right | Start at the left |
| Phone, OTP, booking reference, Latin brand names | LTR isolated inside RTL | — |
| Numerals and currency | Ch08 policy; ر.س after the amount; riyal sign pending (T-D06) | SAR before the amount |
| Fonts | IBM Plex Sans Arabic (REG-02) | IBM Plex Sans |
""")
w("SALONA_Responsive_Template_Registry.md", "\n".join(r))
# ---------- 8 accessibility ----------
ac = [HEAD("SALONA Template Accessibility Register"), """## Shared rules (Ch08; Ch06 §10)
| ID | Rule | Applies to |
|---|---|---|
| TA-01 | One h1 per screen; the header title or outcome headline | All destinations |
| TA-02 | Landmarks: header, main, nav; overlays are dialogs with an accessible name | Shell |
| TA-03 | Screen-reader order follows visual order in both directions | All |
| TA-04 | Targets at least """ + tok("touch.target") + """ (iOS 44pt, Android 48dp) | All interactive |
| TA-05 | Focus visible: """ + tok("focus.width") + """ ring at """ + tok("focus.offset") + """ in """ + "border.focus" + """ | All interactive |
| TA-06 | On navigation, focus moves to the new screen's h1; on overlay close it returns to the trigger | Shell, TP-15 |
| TA-07 | Selected, pending, error and status never by colour alone (check mark, icon, text) | TP-02, TP-07–TP-12 |
| TA-08 | Live announcements for result counts, totals, processing and outcomes | TP-02, TP-07, TP-10, TP-11 |
| TA-09 | Every gesture has a button alternative (swipe, drag sheet) | TP-01, TP-04, TP-15 |
| TA-10 | Enlarged text supported to 200% without loss of content or function | All |
| TA-11 | Reduced motion respected (REG-03 motion tokens) | All |
| TA-12 | Sticky regions never cover focused content (focus.scroll-clearance) | TP-04, TP-07–TP-10 |

## Per template
| Template | Template-specific requirements | Tests |
|---|---|---|"""]
ac += [f"| {t['id']} {t['name']} | {'; '.join(t['a11y'])} | Not run |" for t in T]
ac.append("\nNS-33 (enlarged Arabic text), NS-34 (screen reader), NS-35 (English LTR) and NS-36 (Arabic RTL) apply to every template. Status: Not run (no implementation).")
w("SALONA_Template_Accessibility_Register.md", "\n".join(ac))
# ---------- 9 reconciliation ----------
rc = [HEAD("SALONA Existing Screen Reconciliation"), "The customer application was not available, so no app screen could be reconciled (SR-D11). This file reconciles what does exist: the 12 Design Center templates and the 11 Design Center mockup screens. Neither is the production app.\n\n## Reconciliation classes\n| Class | Meaning |\n|---|---|"]
rc += [f"| {a} | {b} |" for a, b in D.RECON_CLASSES]
rc.append("\n## Design Center templates (ScreenTemplates card, 12)\n| Existing template | Class (Ch06) | REG-05 template | Result |\n|---|---|---|---|")
rc += [f"| {a} | {b} | {D.PFX}-{n:02d} | {r_} |" for a, b, n, r_ in D.EXISTING]
rc.append("\nAll 12 are kept. Four brief templates had no existing counterpart: TP-08 Configuration, TP-12 Booking management, TP-15 Temporary interface, TP-16 System recovery.\n\n## Mockup screens (Design Center canvas, 11)\nEvidence: text and card usage extracted from the mockup files on 2026-12-14.\n\n| Mockup | Screen ID | Template | Classes | Findings | Cards rendered |\n|---|---|---|---|---|---|")
for mk, sid, n, cl, f in D.MOCK_RECON:
    rc.append(f"| {mk} | {sid} | {D.PFX}-{n:02d} | {J(cl)} | {f} | {J(B.MOCKCARDS[mk])} |")
rc.append("\n## Application screens\n| Screen | Status |\n|---|---|\n| All app screens | Needs app access. Location of the app and Functional Blueprint unknown (CM-D01, CM-D02). |")
w("SALONA_Existing_Screen_Reconciliation.md", "\n".join(rc))
# ---------- 10 integration ----------
w("SALONA_Template_Integration_Plan.md", HEAD("SALONA Template Integration Plan") + """
## 1. Order of work
| Step | Work | Depends on | Status |
|---|---|---|---|
| 1 | Owner approves REG-05 and decides SR-D01 (ID prefix) and SR-D02 (screen IDs) | Owner | Waiting |
| 2 | Locate the app and Functional Blueprint; map real routes to SCR IDs | App access | Blocked (SR-D11) |
| 3 | Classify each app screen with the eight reconciliation classes | Step 2 | Not started |
| 4 | Build shared shells in code (see §2) behind the existing screens, no visual change first | Approval to edit code | Not started |
| 5 | Adopt templates screen by screen, booking flow first (TP-07 → TP-11) | Steps 3–4 | Not started |
| 6 | Run NS-01–36 and template acceptance criteria; record actual results | Implementation | Not run |
| 7 | Score SQI per screen (Ch10 §23); target 90 | Step 6 | Not scored |

No code, configuration or customer screen is changed by this registry. Each step that edits the app needs explicit approval.

## 2. Technical architecture
| Layer | Responsibility | Must not contain |
|---|---|---|
| ScreenShell | Safe areas, region order, scroll container, max width, keyboard avoidance | Business logic, data fetching |
| HeaderSlot (CR-NV-01) | HD-01–05 variants, back/close semantics | Routing decisions beyond the passed target |
| ContextSlot | Context region layout | Draft or booking state logic |
| ActionRegion | PA-01–06 layout, sticky behaviour, safe-area padding | Price calculation (passed in from authoritative data) |
| NavRegion (CR-NV-02) | PN-01–04, visibility flag from the route | Tab state persistence logic (navigation layer owns it) |
| OverlayHost | OV-02/03/04/05/06/07 stacking, focus trap, return focus | Content decisions |
| StateBoundary | Renders loading/empty/error/unknown with CR-SS-* | Retry policy (service layer owns it) |

Layout components receive data and callbacks; they never call services or compute prices, availability or booking state (Ch10 §2, §10.5).

## 3. Exception policy
A screen may depart from its template only when an approved functional requirement needs it. The exception records: screen ID, template, region or rule departed from, reason, governing requirement, accessibility impact, approver, expiry or review date. Exceptions are listed in the screen specification (Ch10 §8.13) and in this registry's changelog. Visual preference is not a valid reason (Ch10 §1 priority 8).

## 4. Validation scenarios
| ID | Scenario | Templates | Expected | Result |
|---|---|---|---|---|
| TV-01 | Guest opens Home, searches, opens a salon | TP-01, TP-02, TP-04 | Same canonical profile; context restored on back (NS-03–05) | Not run |
| TV-02 | Fixed-price single-service instant booking | TP-07, TP-09, TP-10, TP-11 | No configuration stage; label تأكيد الحجز; outcome confirmed | Not run |
| TV-03 | Request-based booking | TP-10, TP-11 | Label إرسال طلب الحجز; outcome request submitted, not confirmed | Not run |
| TV-04 | Service with required variant and optional add-on | TP-08 | Variant required; add-on unselected by default | Not run |
| TV-05 | Session expires on review (FX-11) | TP-05, TP-10 | Returns to review; no auto-submit | Not run |
| TV-06 | Network lost after submission (FX-12) | TP-11 | Unknown outcome; عرض حجوزاتي; no duplicate | Not run |
| TV-07 | No appointments (FX-08) | TP-12 | Empty state leads to discovery | Not run |
| TV-08 | 320 width with FX-01 long name | All | No overlap or clipped text | Not run |
| TV-09 | English LTR and Arabic RTL | All | Mirrored correctly; LTR isolates in RTL | Not run |
| TV-10 | Invalid or expired link | TP-16 | Explanation plus next action; no dead end | Not run |
""")
# ---------- 11 compliance ----------
nreq = sum(len(t["req"]) + len(t["opt"]) + len(t["cond"]) for t in T)
appl = sum(t["states"].count("A") for t in T)
cp = [HEAD("SALONA Template Compliance Report"), f"""## Summary
| Metric | Value |
|---|---|
| Templates | 16 ({sum(1 for t in T if t['basis']=='approved')} derived from approved chapters, {sum(1 for t in T if t['basis']=='proposed')} new structures from approved rules) |
| Templates approved by owner | 0 (registry awaiting approval) |
| Component references | {nreq}, all resolve in REG-04 |
| REG-04 components not referenced directly | {J(B.UNUSED)} (used inside other components) |
| Anatomy combination rules | {len(B.RULE_RESULTS)}, all hold in the specification |
| Applicable template states | {appl} of {16*14} cells (the rest are not applicable, Ch10 §8.9) |
| Screens mapped | {len(D.SCREENS)} ({sum(1 for s in D.SCREENS if s['tp'])} to a template, 1 without: splash) |
| Screen IDs kept from Ch06 §4.8 | 12 of 12 |
| Screen IDs proposed | {sum(1 for s in D.SCREENS if s['id_src'].startswith('REG-05'))} (SR-D02) |
| Existing Design Center templates kept | 12 of 12 |
| Mockup screens reconciled | 11 (2 need template adoption: Review, Confirmed) |
| App screens reconciled | 0 (no app access) |
| Implemented | Unknown |
| Tests executed | 0. Acceptance criteria and scenarios are all Not run |
| Open decisions | {sum(1 for x in D.DEC if x[2]=='Open')} |

## Checks run on the specification
| Check | Result |
|---|---|
| Every component ID exists in REG-04 | Pass (scr_build.py) |
| Every width token exists in REG-03 | Pass |
| Every preview block sits in a region the template allows | Pass |
| Every NS scenario exists in Ch06 §14 | Pass |
| Booking labels match Ch09 §10.1 | Pass (text check) |
| Payment arrangement is الدفع في الصالون; no card or deposit region | Pass |
| No template adds a booking step | Pass: TP-08 and TP-12 compose existing stages only |
| Bottom navigation tabs unchanged | Pass: الرئيسية / استكشاف / حجوزاتي / حسابي |

These checks test the registry's own data. They are not tests of the application.

## Quality scores (Ch10 §18, §23)
| Score | Target | Result |
|---|---|---|
| Product Craft Score | 90 | Not scored: needs rendered app screens |
| Screen Quality Index | 90 | Not scored: needs rendered app screens and test evidence |

Design Center previews are reference renderings and are not scored as product screens, so no number is reported.

## Restrictions (brief §47)
No competing app or design system was created; no approved screen was redesigned; no screen ID was replaced; no functional requirement, booking step, payment arrangement, pricing logic, cancellation policy or navigation change was introduced; no component variant, colour or typography was invented; fixtures are labelled fictional; no customer data or app code was touched; no test is marked passed.
"""]
w("SALONA_Template_Compliance_Report.md", "\n".join(cp))
# ---------- 12 changelog ----------
w("SALONA_Template_Changelog.md", HEAD("SALONA Template Changelog") + f"""
| Version | Date | Change | Approval |
|---|---|---|---|
| 1.0.0 | {DATE} | First registry: 16 templates (TP-01–TP-16, brief ST-01–ST-16), universal shell, 12 anatomy regions, 6 header variants (HD-01–05 + outcome layout), 11 content types, 6 action regions, 3 density levels, 14-state matrix, {len(D.SCREENS)} screen mappings, 14 journeys, 12 fictional fixtures, 8 anatomy rules. Design Center 1.6.0: section 24 Screen templates and the ScreenTemplateRegistry card; version history merged into section 17 (SR-D03). | Awaiting owner approval |

## Fixtures
Label shown everywhere they appear: **{D.FIX_LABEL}**.

| ID | Fixture | Arabic | English | Tests |
|---|---|---|---|---|
""" + "\n".join(f"| {a} | {b} | {c} | {d} | {e} |" for a, b, c, d, e in D.FIXTURES))
print(sorted(os.listdir(OUT)))
