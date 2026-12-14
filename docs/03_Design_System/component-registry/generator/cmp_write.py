import json, os, collections, sys
import cmp_data as D, cmp_build as B
sys.path.insert(0, "/home/user/gen/tok"); import tok_build as TB
OUT = "/mnt/project-files/design-center/component-registry"; os.makedirs(OUT, exist_ok=True)
C = B.C; byid = B.byid; V, DATE = D.VERSION, D.DATE
SUBJ = f"Version {V}, {DATE}. Subject to final product owner approval."
REFS = "Ch05 (51 components), Ch06, Ch07, Ch08, Ch10 · REG-01 Colour v1.1.0 (approved) · REG-02 Typography v1.0.0 (pending) · REG-03 Tokens v1.0.0 (pending)"
HEAD = lambda t: f"# {t}\n\n{SUBJ}\nRegistry REG-04. References: {REFS}.\nApplication implementation and test evidence: **not available** (CM-D02). Design Center demos are reference renderings only.\n"
def w(fn, s): open(f"{OUT}/{fn}", "w").write(s.rstrip() + "\n")
J = lambda l: ", ".join(l) if l else "—"
def tokv(n):
    k = n.split(" ")[0]
    t = TB.by.get(k)
    return f"`{k}` {t['resolved']}" if t else f"`{n}`"
cls_c = collections.Counter(x["cls"] for x in C)
ch05 = [x for x in C if x["ch05"]]; extra = [x for x in C if not x["ch05"]]
demo = [x for x in C if x["dc_status"] == "Demo in Design Center"]
nodemo = [x for x in ch05 if x["dc_status"] == "No demo"]
v1 = sorted({x["card"] for x in C if x["card"] and B.json.load(open("/home/user/gen/cmp/_val.json"))["cards"].get(x["card"], {}).get("v1_neutrals")} - {"ColourRegistry", "TypographyStudio", "AccessibilityLab", "SystemStates"})
spec_states = sum(len(x["states"]) for x in C); dc_states = sum(len(x["dc_states"]) for x in C)
tok_refs = sum(len(x["dims"]) for x in C)
METRICS = [("Approved components (specification)", sum(1 for x in C if x["spec"] == "approved")), ("Proposed components", sum(1 for x in C if x["spec"] == "proposed")),
 ("Ch05 components recovered with original IDs", f"{len(ch05)} of 51"), ("Implemented in the app", "Unknown (no app access)"), ("Verified by tests", 0),
 ("Components with a Design Center demo", len(demo)), ("Ch05 components with no demo", len(nodemo)), ("Duplicate components found", "0 (3 intentional ID overlaps, CM-D08/D09)"),
 ("Deprecated components", 0), ("Specified states", spec_states), ("States selectable in Design Center demos", f"{dc_states} ({round(100*dc_states/spec_states)}%)"),
 ("REG-03 token references", f"{tok_refs}, all resolve"), ("Accessibility tests executed", 0), ("Component defects logged", "None recorded (no defect tracker)"), ("Regression incidents", "None recorded")]
def mtable(): return "| Metric | Value |\n|---|---|\n" + "\n".join(f"| {a} | {b} |" for a, b in METRICS)
# 1 master
idmap = "| ID | Component | Arabic | Class | Ch05 §11.1 name | Design Center card | Spec | Implementation | Verification |\n|---|---|---|---|---|---|---|---|---|\n" + "\n".join(
    f"| {x['id']} | {x['name']} | {x['ar']} | {x['cls']} | {x['impl'] or '—'} | {x['card'] or '—'} | {x['spec']} | {x['impl_status']} | {x['verify']} |" for x in C)
dec = "| ID | State | Item | Finding | Recommendation |\n|---|---|---|---|---|\n" + "\n".join(f"| {a} | {b} | {c} | {d} | {e} |" for a, b, c, d, e in D.DEC)
m = [HEAD("SALONA Master Component Registry v1.0.0"),
 "## 1. Scope",
 f"{len(C)} components: the **51 Ch05 components with their original IDs** (BT-01–07, IN-01–12, CL-01–15, SL-01–10, OV-01–07), plus {len(extra)} from Ch05 §3.9/§6, Ch06 and Ch07 that the product needs and Ch05 does not number. Approved IDs from those chapters are kept (HD-01–05, PN-01–04, LD-01–06, ES-01–07, EP-01–03, SH-01–06). Only components with no approved ID get a CR-* ID (CM-D03). No component was redesigned and no Ch05 ID was renumbered.",
 "\n## 2. Architecture\n| Class | Meaning | Components |\n|---|---|---|\n" + "\n".join(f"| {k} | {v} | {cls_c.get(k,0)} |" for k, v in D.CLASSES.items()),
 "\nClasses group components; they never replace IDs. Every component inherits REG-01 colour, REG-02 typography and REG-03 dimensions; see the Token Mapping file.",
 "\n## 3. Three statuses per component (Ch10 §11.2)\n- **Specification:** approved (chapter value exists) or proposed (registry decision).\n- **Implementation:** unknown for every component until the app is available. A Design Center demo is not an implementation.\n- **Verification:** not verified. No test has been run against an implementation.",
 "\n## 4. Reuse policy (Ch05 §11, Ch10)\nBefore any new component: check this registry, then an existing variant, then composition, then an approved extension. Content, label or screen location never justify a new component. Different interaction semantics or accessibility needs can. Shared primitives (icon, divider, price display, rating summary) are composed, never copied.",
 "\n## 5. Dashboard (actual data only)\n" + mtable(),
 "\n## 6. Component inventory and ID mapping\n" + idmap,
 "\n## 7. Outstanding decisions\n" + dec,
 "\n## 8. Change governance (Ch10)\nA material change records: component ID, current spec, current implementation, proposed change, reason, affected tokens, variants, states, composites and screens (from the Consumer Map), accessibility and functional impact, approvals, regression tests and their actual results, and a version bump. A local screen issue does not justify changing a global component.",
 "\n## 9. Integration readiness (§40)\nSee SALONA_Component_Migration_Plan.md. Nothing is replaced until the app's existing components are inventoried.",
 "\n## 10. Files\n| File | Content |\n|---|---|\n| salona-component-manifest.json | Authoritative manifest; every other file is generated from it |\n| SALONA_Component_Anatomy_Register.md | Required and optional parts, width, structure |\n| SALONA_Component_Variant_Matrix.md | Variants, sizes, permitted and restricted combinations, properties |\n| SALONA_Component_State_Matrix.md | 20 states × 75 components, with Ch07 state IDs |\n| SALONA_Component_Token_Mapping.md | REG-01/02/03 per component and reverse token → component index |\n| SALONA_Component_Accessibility_Register.md | Role, name, keyboard, target, text scaling, motion |\n| SALONA_Component_Consumer_Map.md | Composition and reference screens |\n| SALONA_Component_Test_Register.md | Planned tests and actual results |\n| SALONA_Component_Migration_Plan.md | Controlled app integration |\n| SALONA_Component_Compliance_Report.md | Audit with evidence |\n| SALONA_Component_Changelog.md | Versions |\n| generator/ | cmp_data.py (source), cmp_build.py (audit), cmp_write.py, cmp_card.py |"]
w("SALONA_Master_Component_Registry.md", "\n".join(m))
# 2 manifest
man = dict(registry="REG-04", version=V, date=DATE, approval="pending product owner", classes=D.CLASSES, states=D.STATES, state_ids=D.ST_ID, decisions=[dict(zip(["id","state","item","finding","recommendation"], d)) for d in D.DEC],
 components=[{k: x[k] for k in ["id","name","ar","cls","fam","spec","src","impl","card","purpose","use","avoid","req","opt","width","dims","type","col","variants","sizes","states","beh","role","keys","props","note","uses","used_by","screens","dc_status","dc_states","dc_missing_states","impl_status","verify","ch05"]} | {"version": V, "resolved_dims": {d: TB.by[d]["resolved"] for d in x["dims"] if d in TB.by}} for x in C])
json.dump(man, open(f"{OUT}/salona-component-manifest.json", "w"), indent=1, ensure_ascii=False)
# 3 anatomy
a = [HEAD("SALONA Component Anatomy Register"), "Elements use logical start and end. Dimensions resolve from REG-03.\n"]
for x in C:
    a.append(f"## {x['id']} {x['name']} · {x['ar']}\n- **Purpose:** {x['purpose']}. **Use:** {x['use']}. **Avoid:** {x['avoid']}.\n- **Required:** {J(x['req'])}\n- **Optional:** {J(x['opt'])}\n- **Width:** {x['width'] or 'Content-driven'}\n- **Dimensions:** {J([tokv(d) for d in x['dims']])}\n- **Composed of:** {J(x['uses'])}\n- **Source:** {x['src']}" + (f"\n- **Note:** {x['note']}" if x['note'] else "") + "\n")
w("SALONA_Component_Anatomy_Register.md", "\n".join(a))
# 4 variants
RESTRICT = {"BT-01": "Full width only in focused tasks; never repeated per list item; lg 52 exceptional only", "BT-04": "No fill, no size variants", "BT-06": "Entry point only; confirmation uses BT-05 in OV-03",
 "BT-07": "Icon only with accessible name; 48 interaction area", "IN-02": "No external label required if accessible name exists", "IN-04": "Always LTR; one logical input", "CL-03": "Image variant only where appearance affects choice; never all rows",
 "SL-02": "Must show a check mark (REG-01 rule)", "SL-08": "Never for bookings, charges or legal consent", "SL-09": "2–4 segments; change pattern if labels are long", "SL-10": "Selected ≠ reserved",
 "OV-02": "One sheet at a time; drag handle only if draggable", "OV-03": "Not for submitting a reviewed booking", "OV-05": "Never the only place for essential information", "OV-06": "Undo only for reversible actions", "CL-13": "Verified offers only"}
v = [HEAD("SALONA Component Variant Matrix"), "| ID | Component | Variants | Sizes | Required properties | Optional properties | Restricted combinations |\n|---|---|---|---|---|---|---|"]
for x in C:
    props = x["props"]; req = [p for p in props if p in ("label", "value", "data", "status", "count", "open", "title")]; opt = [p for p in props if p not in req]
    v.append(f"| {x['id']} | {x['name']} | {J(x['variants'])} | {J(x['sizes'])} | {J(req)} | {J(opt)} | {RESTRICT.get(x['id'], '—')} |")
v.append("\nThe button size × variant combinations allowed: BT-01/02/03/05 in sm, md, primary, lg; BT-04/06 content-driven; BT-07 icon 32 visual. Destructive (BT-05) at primary 48 for delete account (Ch05 §3.5).")
w("SALONA_Component_Variant_Matrix.md", "\n".join(v))
# 5 states
S = D.STATES
st = [HEAD("SALONA Component State Matrix"), "● specified for the component · ◐ specified and selectable in the Design Center demo · blank not applicable. Ch07 IDs: " + ", ".join(f"{k} {v}" for k, v in D.ST_ID.items()) + ".\n",
 "Booking and payment lifecycle states (draft, request submitted, rescheduled, cancelled, completed) depend on the Functional Blueprint (CM-D01) and are not invented here.\n",
 "| ID | " + " | ".join(S) + " |\n|---|" + "---|" * len(S)]
for x in C: st.append(f"| {x['id']} | " + " | ".join(("◐" if s in x["dc_states"] else "●") if s in x["states"] else "" for s in S) + " |")
w("SALONA_Component_State_Matrix.md", "\n".join(st))
# 6 tokens
rev = collections.defaultdict(list)
for x in C:
    for d in x["dims"]: rev[d.split(" ")[0]].append(x["id"])
tm = [HEAD("SALONA Component Token Mapping"), "## Per component\n| ID | Dimensions (REG-03) | Typography (REG-02) | Colour (REG-01) | Motion |\n|---|---|---|---|---|"]
for x in C:
    mo = [d for d in x["dims"] if d.startswith("motion")]
    tm.append(f"| {x['id']} | {J([tokv(d) for d in x['dims'] if not d.startswith('motion')])} | {J(x['type'])} | {J(x['col'])} | {J([tokv(d) for d in mo])} |")
tm.append("\n## Reverse index: token → components (impact of a token change)\n| Token | Value | Components | Reference screens |\n|---|---|---|---|")
for k in sorted(rev):
    scr = sorted({s for i in rev[k] for s in byid[i]["screens"]})
    tm.append(f"| `{k}` | {TB.by[k]['resolved'] if k in TB.by else 'pattern'} | {J(rev[k])} | {J(scr)} |")
w("SALONA_Component_Token_Mapping.md", "\n".join(tm))
# 7 a11y
ac = [HEAD("SALONA Component Accessibility Register"), "Baseline: WCAG 2.2 AA (Ch08). Interaction area 48 CSS px web, 44pt iOS, 48dp Android, separate from visible size. Text scales to 200% (heights are minimums). Reduced motion sets transitions to 0ms. Colour is never the only signal; selected states need a check mark. **Status for every row: Not tested against an implementation.**\n",
 "| ID | Role | Accessible name | Keyboard and focus | Interaction area | Notes | Test status |\n|---|---|---|---|---|---|---|"]
for x in C:
    tgt = "48 (visible smaller)" if any(d in x["dims"] for d in ["touch.target", "service-row.action", "checkbox.size", "radio.size", "chip.height", "button.sm.min-height"]) else ("n/a" if "Not focusable" in x["keys"] else "≥48 by height")
    ac.append(f"| {x['id']} | {x['role'] or '—'} | {'Visible label' if x['cls'] in ('C02','C03') else 'Heading or visible text'}{'; icon-only needs aria-label' if x['id'] in ('BT-07','CR-NV-03') else ''} | {x['keys'] or '—'} | {tgt} | {'Modal focus rules (Ch05 §10.3)' if x['fam']=='Temporary interfaces' else ''} | Not tested |")
w("SALONA_Component_Accessibility_Register.md", "\n".join(ac))
# 8 consumers
SCR = ["Main", "Search", "Explore", "Salon", "Time", "Review", "Confirmed", "Bookings", "Manage", "Account", "SignIn"]
cm = [HEAD("SALONA Component Consumer Map"), "Screens are the Design Center reference mockups (Main is Home). This is evidence from the reference set only; **application consumers are unknown** (CM-D02).\n", "## Composition\n| ID | Uses | Used by |\n|---|---|---|"]
cm += [f"| {x['id']} | {J(x['uses'])} | {J(x['used_by'])} |" for x in C]
cm.append("\n## Consistency matrix (reference screens)\n| ID | " + " | ".join(SCR) + " |\n|---|" + "---|" * len(SCR))
for x in C:
    if x["screens"]: cm.append(f"| {x['id']} | " + " | ".join("●" if s in x["screens"] else "" for s in SCR) + " |")
cm.append("\n## Findings\n- The mockups were built before this registry as standalone HTML. They do not import shared components, so every screen re-draws its own rows and buttons. That is expected for mockups and is the main thing the app integration must avoid.\n- No duplicated component types were found in the Design Center: each Ch05 ID maps to one card.\n- Unverified consumer references: all app references.")
w("SALONA_Component_Consumer_Map.md", "\n".join(cm))
# 9 tests
CAT = ["Rendering", "Required properties", "Variants", "States", "Interaction", "Keyboard", "Screen reader", "RTL", "LTR", "Long content", "Text 200%", "Responsive 320–1440", "Token consistency"]
te = [HEAD("SALONA Component Test Register"), "## Executed (Design Center reference only, 2026-12-14)\n| Test | Scope | Result |\n|---|---|---|\n| Manifest validation: unique IDs, 51 Ch05 IDs present, states from master list, composition references | 75 components | Passed (0 errors) |\n| REG-03 token references resolve | " + str(tok_refs) + " references | Passed |\n| Design Center demo controls parsed for states | 34 cards | Recorded in State Matrix |\n| Token Studio and registry card render without script errors in headless Chrome | 2 cards | Passed |\n",
 "## Planned per component (not run: no implementation)\nEach applicable cell is a required test. Status is **Not run** for all of them; none is marked passed.\n", "| ID | " + " | ".join(CAT) + " |\n|---|" + "---|" * len(CAT)]
for x in C:
    app = set(CAT) - ({"Interaction", "Keyboard"} if "Not focusable" in x["keys"] else set()) - ({"Variants"} if len(x["variants"]) < 2 else set())
    te.append(f"| {x['id']} | " + " | ".join("Not run" if k in app else "—" for k in CAT) + " |")
te.append("\nJourney tests (booking end to end, unknown outcome recovery) are separate. Passing component tests does not prove a journey works.")
w("SALONA_Component_Test_Register.md", "\n".join(te))
# 10 migration
mg = [HEAD("SALONA Component Migration Plan"),
 "Nothing below runs without the product owner's approval. The customer app is not modified by this registry.",
 "\n## Phase 0. Discover (blocked on CM-D02)\n1. Get repository access and the stack (web, iOS, Android, cross-platform).\n2. Inventory existing app components and map each to a registry ID: compatible, needs token alignment, needs accessibility fixes, duplicate to consolidate, missing.\n3. Record actual consumers per screen. Replace the reference-screen evidence in the Consumer Map.",
 "\n## Phase 1. Tokens first\nLoad REG-01/02/03 into the app as variables, keeping existing names as aliases (REG-03 already does this for the Design Center). No visual change expected.",
 "\n## Phase 2. Primitives\nIcon, divider, price display, rating summary, status indicator, buttons (BT-01–07). These have the widest reuse and the least behaviour.",
 "\n## Phase 3. Inputs and selection\nIN-01–12 and SL-01–10, with keyboard, autofill and validation tests.",
 "\n## Phase 4. Content and transaction\nCL-01–15, sticky booking action. Composite components must import the primitives, not re-draw them.",
 "\n## Phase 5. Temporary interfaces and system states\nOV-01–07, LD, empty, error, unknown outcome, outcome screen. Needs the Functional Blueprint for lifecycle states (CM-D01).",
 "\n## Rules\n- Replace one component at a time behind the existing API where possible. Keep working functionality.\n- Each swap needs: before/after screenshots at 320, 390 and 768, RTL and LTR, 200% text, keyboard and screen-reader checks, and regression tests for every consumer screen.\n- Do not delete an old component before its consumers are moved. Mark it deprecated, then superseded.\n- The Design Center and the app should end up rendering the same shared code.",
 "\n## Design Center corrections (reference only, can be done now with approval)\n- Re-theme all component cards from v1.0 neutrals to Fresh Coral (CM-D05): point tokens.css at REG-01 and remove the hardcoded v1.0 hex values in " + J(v1) + ".\n- Fix the textarea min-height 72 → 96 (CM-D07) and the bottom sheet motion text (CM-D06).\n- Add demos for " + J([x['id'] for x in nodemo]) + " (CM-D04)."]
w("SALONA_Component_Migration_Plan.md", "\n".join(mg))
# 11 compliance
miss = [x for x in C if x["dc_missing_states"] and x["dc_status"] == "Demo in Design Center"]
cp = [HEAD("SALONA Component Compliance Report"),
 "Audit run 2026-12-14 with generator/cmp_build.py over the manifest, REG-03, the Design Center working copy (38 cards) and the Ch05–Ch07 sources. The app could not be audited.",
 "\n## §41 checklist\n| Check | Result | Evidence |\n|---|---|---|\n" +
 f"| Complete approved coverage | Pass | {len(ch05)} of 51 Ch05 IDs; Ch05 §11 total is 51 |\n| Original IDs preserved | Pass | No Ch05 ID renumbered; HD, PN, LD, ES, EP, SH kept |\n| Correct token references | Pass | {tok_refs} REG-03 references resolve |\n| Anatomy, dimensions, typography, colours | Pass at specification level | Copied from Ch05 tables; colours point to REG-01 |\n| Complete variants and states | Partial | {dc_states} of {spec_states} specified states are selectable in demos |\n| Functional demonstrations | Partial | {len(demo)} components have a Design Center demo; {len(nodemo)} Ch05 components have none |\n| Arabic and English | Pass in demos | All 34 cards have an Arabic/English switch |\n| Accessibility behaviour | Not verified | Roles and keyboard rules specified; no implementation to test |\n| Responsive adaptation | Partial | Registry card previews 320–1440; component cards are fixed-width demos |\n| No unnecessary duplication | Pass | IN-09/10/11 and SL-02 overlaps are intentional (CM-D08/D09) |\n| Traceable implementation references | Not possible | App not available |\n| Test evidence | Not available | All component tests Not run |",
 "\n## Design Center findings\n- Ch05 components with no demo: " + J([f"{x['id']} {x['name']}" for x in nodemo]) + ".\n- All component cards read tokens.css, which still holds the v1.0 neutral colours (black actions), not Fresh Coral. These cards also hardcode v1.0 hex values: " + J(v1) + ".\n- Textarea min-height 72 vs Ch05 96 (REG-03 audit).\n- Bottom sheet card states motion as 220–300 ms; Ch07 sets 260 / 200.\n- Hover is specified for buttons but not selectable in the Button demo (pointer-only state).",
 "\n## Specified states not selectable in demos\n| ID | Card | Missing |\n|---|---|---|\n" + "\n".join(f"| {x['id']} | {x['card']} | {J(x['dc_missing_states'])} |" for x in miss),
 "\n## §42 restriction check\n| Restriction | Result |\n|---|---|\n| Competing library | No. One registry over the existing Design Center. |\n| Redesigned components | No. Specs are Ch05's. |\n| Invented IDs where approved ones exist | No. CR-* only where no ID exists. |\n| Arbitrary colours, dimensions, typography, radii, shadows | None added. Values resolve from REG-01/02/03. |\n| Duplicate components | None. |\n| Arbitrary variants | None. Variants are Ch05/Ch06/Ch07 lists. |\n| Non-functional controls | The registry card exposes only controls that change the rendering. |\n| Smaller interaction areas | No. |\n| Booking, pricing, commercial rules | Not redefined; deferred to the Functional Blueprint. |\n| Navigation architecture | Unchanged (PN-01–04). |\n| Production data or app | Not touched. |\n| Unexecuted tests marked passed | None. |",
 "\n## Outstanding\n" + "\n".join(f"- **{a}** ({b}): {c}" for a, b, c, d, e in D.DEC if b == "open")]
w("SALONA_Component_Compliance_Report.md", "\n".join(cp))
w("SALONA_Component_Changelog.md", "\n".join([HEAD("SALONA Component Changelog"), "| Version | Date | Change | Approval |\n|---|---|---|---|",
 f"| 1.0.0 | {DATE} | First registry: {len(C)} components ({len(ch05)} Ch05 with original IDs, {len(extra)} from Ch05 §3.9/§6, Ch06, Ch07). Manifest, 11 registers, Design Center section 24 and the Component Registry card. | Pending product owner |",
 "\nAll Ch05 components start at specification version 1.0.0. A component's version bumps on any material change (Master Registry §8)."]))
print("ok", len(os.listdir(OUT)))
