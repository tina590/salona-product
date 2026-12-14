import json, re, os, collections
import tok_data as D, tok_build as B
OUT = "/mnt/project-files/design-center/token-registry"
os.makedirs(OUT, exist_ok=True)
T, by = B.T, B.by
V, DATE = D.VERSION, D.DATE
SUBJ = f"Version {V}, {DATE}. Subject to final owner approval."
REFS = "REG-01 Master Colour Registry v1.1.0 (approved) · REG-02 Master Typography Registry v1.0.0 (pending approval) · REG-03 this registry"
def w(fn, s): open(f"{OUT}/{fn}", "w").write(s.rstrip() + "\n")
def val(x): return f"`{{{x['ref']}}}` → `{x['resolved']}`" if x["ref"] else f"`{x['resolved']}`"
def row(x, cols): return "| " + " | ".join(cols) + " |"
def table(xs, extra=False):
    h = "| ID | Token | Level | Value | Source | Status | Design Center use |\n|---|---|---|---|---|---|---|\n"
    return h + "\n".join(f"| {x['id']} | `{x['name']}`<br>`{x['css']}` | {x['level']} | {val(x)} | {x['src']} | {x['status']} | {', '.join(x['consumers_dc'][:4]) + (' …' if len(x['consumers_dc'])>4 else '') or '—'} |" for x in xs)
fam = collections.defaultdict(list)
for x in T: fam[x["family"]].append(x)
sc = collections.Counter(x["status"] for x in T); lc = collections.Counter(x["level"] for x in T)
DEC = D.DEC
open_dec = [d for d in DEC if d[1] == "open"]

# ---------------- JSON (DTCG) ----------------
TYPE = dict(spacing="dimension",dimension="dimension",radius="dimension",border="dimension",elevation="shadow",opacity="number",motion="duration",timing="duration",
            breakpoint="dimension",**{"test-width":"dimension"},image="string",icon="dimension",layer="number",accessibility="dimension",**{"safe-area":"string"},grid="dimension",layout="dimension")
def dtcg_value(x):
    if x["ref"]: return "{" + x["ref"] + "}"
    v = x["value"]
    if x["family"] == "elevation" and v != "none":
        m = re.match(r"0 (\d+)px (\d+)px rgba\(0, 0, 0, ([\d.]+)\)", v)
        return dict(color=f"rgba(0, 0, 0, {m.group(3)})", offsetX={"value":0,"unit":"px"}, offsetY={"value":int(m.group(1)),"unit":"px"}, blur={"value":int(m.group(2)),"unit":"px"}, spread={"value":0,"unit":"px"})
    if x["family"] == "motion" and x["name"].startswith("easing"):
        m = re.findall(r"[\d.]+", v); return [float(a) for a in m] if len(m) == 4 else [0, 0, 1, 1]
    m = re.match(r"^(\d+(?:\.\d+)?)(px|ms)$", v)
    if m: return {"value": float(m.group(1)) if "." in m.group(1) else int(m.group(1)), "unit": m.group(2)}
    if v == "0": return {"value": 0, "unit": "px"} if TYPE[x["family"]] == "dimension" else 0
    try: return float(v) if "." in v else int(v)
    except: return v
root = {"$description": f"SALONA Master Design Token Registry (REG-03). {SUBJ} Colour: REG-01. Typography: REG-02.",
        "$extensions": {"salona": {"registry": "REG-03", "version": V, "date": DATE, "approval": "pending owner approval",
                        "statuses": D.ST, "references": REFS, "decisions": [dict(id=a, state=b, title=c, finding=d, recommendation=e) for a,b,c,d,e in DEC]}}}
for x in T:
    node = root
    parts = x["name"].split(".")
    for p in parts[:-1]: node = node.setdefault(p, {})
    typ = "cubicBezier" if x["name"].startswith("easing") and x["value"] != "linear" else TYPE[x["family"]]
    if x["name"] == "easing.linear": typ = "cubicBezier"
    e = {k: x[k] for k in ("id","level","family","status","src","css","purpose","note","range","reduced","prohibited","owner_component","aliases","replaced_by","deps","max","colour") if x.get(k)}
    e["consumers_design_center"] = x["consumers_dc"]; e["version"] = V
    if x["value"] and "{" in str(x["value"]): e["formula"] = x["value"]
    n = {"$type": typ, "$value": dtcg_value(x) if not (x["value"] and "{" in str(x["value"])) else x["resolved"], "$description": x.get("purpose") or x["src"], "$extensions": {"salona": e}}
    if x["name"] == "easing.linear": n["$value"] = [0, 0, 1, 1]
    if x["status"] == "deprecated": n["$deprecated"] = x.get("note", True)
    node[parts[-1]] = n
json.dump(root, open(f"{OUT}/salona-design-tokens.json", "w"), indent=2, ensure_ascii=False)

# ---------------- CSS ----------------
def cssv(x):
    if x["ref"]: return f"var({by[x['ref']]['css']})"
    v = x["value"]
    return re.sub(r"\{([^}]+)\}", lambda m: f"var({by[m.group(1)]['css']})", v)
L = [f"/* SALONA Master Design Token Registry (REG-03) v{V}, {DATE}. Subject to final owner approval.",
     "   Generated from generator/tok_data.py. Do not edit by hand.",
     "   Colour tokens: salona-colour-tokens.css (REG-01). Typography: salona-typography-tokens.css (REG-02).",
     "   Status in comments: provisional = Ch04 still 'Proposed for approval' (TK-D01); open = owner decision needed.",
     "   Use logical properties (padding-inline, margin-block, inset-inline-start) with these tokens. */", ":root {"]
for lvl in ["primitive", "semantic", "component"]:
    L.append(f"\n  /* ---------- {lvl} ---------- */")
    for x in T:
        if x["level"] != lvl or x["status"] == "deprecated": continue
        tag = "" if x["status"] == "approved" else f" /* {x['status']}{' ' + x['note'] if x.get('note') and x['status']=='open' else ''} */"
        L.append(f"  {x['css']}: {cssv(x)};{tag}")
L.append("\n  /* ---------- compatibility aliases for existing Design Center names ---------- */")
for a, n in B.ALIAS.items(): L.append(f"  {a}: var({by[n]['css']});")
L.append("}")
L += ["", "/* Responsive screen margin (Ch04 §20.4, provisional). Media queries cannot read custom properties, so breakpoint values are literal here. */",
      ":root { --layout-margin: var(--layout-margin-standard); --layout-gutter: var(--layout-gutter-mobile); }",
      "@media (max-width: 359.98px) { :root { --layout-margin: var(--layout-margin-narrow); } }",
      "@media (min-width: 600px) { :root { --layout-margin: var(--layout-margin-tablet); --layout-gutter: var(--layout-gutter-tablet); } }",
      "@media (min-width: 1200px) { :root { --layout-margin: var(--layout-margin-desktop); --layout-gutter: var(--layout-gutter-wide); } }",
      "", "/* Reduced motion (Ch07 §14.5): every transition duration becomes 0ms. Display timings (toast, spinner) are not transitions. */",
      "@media (prefers-reduced-motion: reduce) {", "  :root {"]
for x in T:
    if x["name"].startswith("duration.") and not x["name"].startswith("duration.display") and x["name"] != "duration.instant": L.append(f"    {x['css']}: 0ms;")
L += ["    --motion-selection: 0ms;", "  }", "}"]
w("salona-design-tokens.css", "\n".join(L))

# ---------------- helpers for md ----------------
def dec_table(ids=None):
    ds = [d for d in DEC if not ids or d[0] in ids]
    return "| ID | State | Item | Finding | Recommendation |\n|---|---|---|---|---|\n" + "\n".join(f"| {a} | {b} | {c} | {d} | {e} |" for a,b,c,d,e in ds)
HEAD = lambda title: f"# {title}\n\n{SUBJ}\nRegistry REG-03. References: {REFS}.\n"

# ---------------- 1 Master ----------------
fams = sorted(fam)
m = [HEAD("SALONA Master Design Token Registry v1.0.0"),
 "## 1. What this is",
 "One source for every reusable non-colour, non-typography design property: spacing, layout, dimensions, radius, borders, elevation, layers, icons, image ratios, motion, breakpoints, accessibility targets and safe areas. It consolidates what Ch02, Ch04, Ch05, Ch06, Ch07 and Ch08 already set. It adds no new visual system.",
 "Colour is owned by REG-01 and typography by REG-02. This registry only points to them (for example a border token names its colour token).",
 "\n## 2. Architecture",
 "```\nConstitution chapter (Ch02/04/05/06/07/08)\n  → primitive  (raw value, one per approved number: space.16, size.48, radius.md, duration.fast)\n    → semantic (role: space.section, radius.role.dialog, motion.sheet.enter, touch.target)\n      → component (Ch05 §12 names kept: --button-height-primary, --sheet-radius)\n        → Design Center component card (components/<Name>/preview.html, bundle.css)\n          → reference screens (mockups canvas). The customer app is not connected yet.\n```",
 "Components may only reference semantic or primitive tokens. Screens may only reference component or semantic tokens. No screen-local values (Ch05 §12.1).",
 "\n## 3. Counts",
 f"Tokens: **{len(T)}** (primitive {lc['primitive']}, semantic {lc['semantic']}, component {lc['component']}).",
 "\n| Status | Count | Meaning |\n|---|---|---|\n" + "\n".join(f"| {k} | {sc.get(k,0)} | {v} |" for k, v in D.ST.items()),
 f"\nValidation: {len(B.ERR)} errors, {len(B.WARN)} warnings (see Compliance Report). Families: {', '.join(fams)}.",
 "\n## 4. Record format",
 "Every record in salona-design-tokens.json carries: id, technical name (DTCG path), CSS name, level, family, value or reference, resolved value, unit (in $value), source chapter and decision, purpose, permitted or prohibited use where stated, range, reduced-motion value, owner component, Design Center consumers, status and version. Responsive, accessibility and direction rules are in the family registers.",
 "\n## 5. Files",
 "| File | Content |\n|---|---|\n| salona-design-tokens.json | Authoritative DTCG export with all fields |\n| salona-design-tokens.css | CSS custom properties, aliases, responsive margin, reduced motion |\n| SALONA_Spacing_and_Layout_Registry.md | Spacing, margins, padding, grid, breakpoints, widths |\n| SALONA_Component_Dimension_Registry.md | Heights, action specs, controls, overlays, navigation, icons, touch |\n| SALONA_Geometry_and_Elevation_Registry.md | Radius, borders, elevation, layers, scrim, image ratios |\n| SALONA_Motion_Registry.md | Durations, easing, semantic motion, reduced motion |\n| SALONA_Token_Dependency_Map.md | Constitution → primitive → semantic → component → card → screen |\n| SALONA_Token_Compliance_Report.md | Validation, hardcoded audit, reconciliation, §39 checks |\n| SALONA_Token_Changelog.md | Version history and change governance |\n| generator/ | tok_data.py (single source), tok_build.py (validate + audit), tok_write.py, tok_card.py |",
 "\n## 6. Decisions\n" + dec_table(),
 "\n## 7. Change governance (Ch10)",
 "A token change needs: token ID, current and proposed value, reason, chapter reference, affected semantic and component tokens and cards (from the Dependency Map), accessibility impact, owner approval and a version bump. Patch = documentation or alias. Minor = new token or promoted status. Major = changed value or removed token. Deprecated tokens stay with a replaced_by pointer for one minor version before removal. Experimental values from the playground never enter this file without that process.",
 "\n## 8. Full inventory\n"]
for f in fams: m.append(f"### {f}\n\n" + table(fam[f]) + "\n")
w("SALONA_Master_Design_Token_Registry.md", "\n".join(m))

# ---------------- 4 Spacing & layout ----------------
sl = [HEAD("SALONA Spacing and Layout Registry"),
 "All values in this file come from Ch04, whose header still reads 'Proposed for approval'. They are provisional until TK-D01 is closed, even where approved Ch05 uses them.",
 "\n## Spacing scale\n" + table([x for x in fam["spacing"] if x["level"] == "primitive"]),
 "\nRoutine spacing stays between 4 and 24. 2 is for optical correction only. 32 and above are used selectively (Ch04 §4.2).",
 "\n## Semantic spacing\n" + table([x for x in fam["spacing"] if x["level"] == "semantic"]),
 "\n## Margins\n" + table([x for x in fam["layout"] if "margin" in x["name"]]),
 "\nResponsive rule (Ch04 §20.4): below 360 → 12 · 360–599 → 16 · 600–1199 → 24 · 1200 and up → 32. The CSS exposes this as `--layout-margin`.",
 "\nEdge-to-edge exceptions (no screen margin): salon cover and gallery photography, full-width dividers between list sections, bottom navigation and sticky footer surfaces (their content keeps the margin), full-screen gallery (Ch04 §5, Ch05 §8). Use `padding-inline` and `margin-inline` so the same values work in RTL and LTR.",
 "\n## Component padding (from Ch05; Ch04 §6.2 ranges in brackets)\n" + table([x for x in T if x["level"] == "component" and x["family"] == "spacing"]),
 "\n## Grid\n" + table(fam["grid"]),
 "\nOne grid system only. Mobile 4 columns / 12 gutter, tablet 8 / 16, wide 12 / 24. The discovery grid uses `minmax(var(--layout-discovery-min-column), 1fr)`.",
 "\n## Breakpoints and test widths\n" + table(fam["breakpoint"]) + "\n\nNarrow is any width below 360.\n\n" + table(fam["test-width"]),
 "\nTest widths are for checking only. Do not write media queries at test widths.",
 "\n## Content widths\n" + table([x for x in fam["layout"] if "content" in x["name"]]),
]
w("SALONA_Spacing_and_Layout_Registry.md", "\n".join(sl))

# ---------------- 5 Dimension ----------------
def fit(sz, lh, border=0):
    h = int(by[f"button.{sz}.min-height"]["resolved"][:-2]); pb = int(by[f"button.{sz}.padding-block"]["resolved"][:-2])
    need = pb * 2 + lh + border * 2
    return h, pb, need
act = "| Size | Height | Padding inline / block | Radius | Icon | Line height (REG-02) | Content box | Filled fit | Bordered fit |\n|---|---|---|---|---|---|---|---|---|\n"
for sz, lh in [("sm",20),("md",22),("primary",22),("lg",24)]:
    h, pb, need = fit(sz, lh); hb = need + 2
    act += f"| {sz} | {h} | {by[f'button.{sz}.padding-inline']['resolved']} / {pb}px | {by[f'button.{sz}.radius']['resolved']} | {by[f'button.{sz}.icon']['resolved']} | {lh} | {need} | {'exact' if need == h else f'{h-need}px spare'} | {'overflow by ' + str(hb-h) + 'px' if hb > h else ('exact' if hb == h else f'{h-hb}px spare')} |\n"
dm = [HEAD("SALONA Component Dimension Registry"),
 "Ch05 is approved and its §3.3 button register (CD-01) supersedes the Ch04 preliminary values. Heights are minimum heights: components grow with content, borders and text enlargement (Ch05 §3.3).",
 "\n## Action specifications\n" + act,
 "\n**Text-metric check.** Only the small button adds up exactly (6 + 20 + 6 = 32). With a 1px border drawn outside the content box, a small secondary button needs 34. Medium, primary and large have 2–4px spare, so their vertical padding is a floor, not the thing that sets height. Recommendation (TK-D03): build buttons with `min-height`, centred content and inset borders; at 200% text the height grows instead of clipping.",
 "\n## All component dimensions\n" + table([x for x in T if x["family"] == "dimension"]),
 "\n## Brief ranges compared with chapter baselines\n| Item | Brief range | Chapter baseline used | Source |\n|---|---|---|---|\n| Standard action | 40–44 | 40 | Ch05 CD-01 (44 deprecated) |\n| Compact action | 32–36 | 32 | Ch05 CD-01 (36 deprecated) |\n| Search | 44–48 | 44 | Ch05 §12 |\n| Input | 48–52 | 48 default, 52 large | Ch05 §4.4 |\n| Chip | 32–36 | 32, comfortable 36 | Ch05 §7.3, §12 |\n| List row | 48–56 | min 48 | Ch05 §12 |\n| Service row | 64–80 | min 64, grows to 80+ with content | Ch05 §5.5 |\n| Top nav | 48–56 | 52 | Ch06 baseline |\n| Bottom nav | 56–64 + safe area | 60 + safe area | Ch06 baseline |\n| Date selector | 56–64 | min 56 | Ch05 §7.11 |\n| Segmented | 40–44 | 40 | Ch05 §12 |\n| Popover width | 180–260 | min 180, max 260 | Ch05 §8.9 |\n| Popover row | 44–48 | 44 (platform-dependent) | Ch05 §8.9 |",
 "\n## Icons\n" + table(fam["icon"]),
 "\nLucide outline icons on a 24 viewBox, stroke 1.75, rounded caps and joins (Ch05 §6.2). The stroke scales with the icon; do not set `vector-effect: non-scaling-stroke`.",
 "\n## Accessibility interaction areas\n" + table(fam["accessibility"]),
 "\nThree separate layers, never merged:\n- **Platform rules:** iOS 44 × 44 pt, Android 48 × 48 dp.\n- **External standard:** WCAG 2.2 SC 2.5.8 (AA) requires at least 24 × 24 CSS px or enough spacing. It is a floor, not the target.\n- **Salona decision:** web interaction area 48 × 48 CSS px (Ch08 §11.3). A 32px visible control (small button, add control, chip) keeps a 48px hit area through padding or a pseudo-element, without growing visually (Ch08 §11.4).",
 "\nText scaling: support 200% (Ch08). Reflow: content works at 320 CSS px (Ch08 §8.11). Safe areas: `env(safe-area-inset-*)` only, never device-specific numbers (CD-R65). Keyboard insets: footers and sheets move above the keyboard.",
]
w("SALONA_Component_Dimension_Registry.md", "\n".join(dm))

# ---------------- 6 Geometry ----------------
ge = [HEAD("SALONA Geometry and Elevation Registry"),
 "Ch02 VI-03-G Controlled Geometry and VI-03-E Zero-Elevation Default. All approved.",
 "\n## Radius\n" + table(fam["radius"]),
 "\nNo radius above 16 except the sheet top corners (24). `circle` is for avatars and radios, `pill` for the toggle track only. There is no separate 'full' token (TK-D07).",
 "\n## Borders\n" + table(fam["border"]),
 "\nDivider, structural, interactive and error borders are 1px. Selected and focus are 2px. Focus ring: 2px with a 2px offset in the REG-01 focus colour.",
 "\n## Elevation\n" + table(fam["elevation"]),
 "\nDefault is no shadow. Shadows appear only on popovers (medium), toasts (medium, when necessary), dialogs (high, only when needed) and the sticky footer (low, only when content scrolls under it). Cards, rows, sheets, headers and navigation have none.",
 "\n## Layers\n" + table(fam["layer"]),
 "\nOrder: base < content < sticky < navigation < floating < overlay (scrim) < modal (sheet, dialog) < notification (toast). Only one modal or sheet at a time (Ch05 §8.14). The numbers are proposed (TK-D06).",
 "\n## Scrim\n" + table(fam["opacity"]) + "\n\nProvisional: black at 40%, not approved (TK-D05, colour D-15).",
 "\n## Image ratios\n" + table(fam["image"]),
 "\nSalon listing 4:3 radius 10 · cover 16:9 radius 10 · gallery 4:3 radius 10 · service and category 1:1 radius 8 · specialist and customer avatars circular. Do not mirror photos, logos or numbers in RTL.",
]
w("SALONA_Geometry_and_Elevation_Registry.md", "\n".join(ge))

# ---------------- 7 Motion ----------------
mo = [HEAD("SALONA Motion Registry"),
 "Ch07 §5.3–5.8 and §14.1. Approved.",
 "\n## Duration scale\n" + table([x for x in fam["motion"] if x["name"].startswith("duration")]),
 "\n## Easing\n" + table([x for x in fam["motion"] if x["name"].startswith("easing")]),
 "\n## Semantic motion\n" + table([x for x in fam["motion"] if x["level"] != "primitive"]),
 "\n| Brief value | Treatment |\n|---|---|\n| Selection 100–120 | `motion.selection` = 120ms, an explicit Ch07 §14.1 override outside the master scale. Not rounded. |\n| Toggle 150–200 | 150ms per Ch07 §14.1 (`var(--motion-fast)`). |\n| Expand 150–220 | 200ms per Ch07 §14.1. 220 is a range bound in §5.5 and is not tokenised. |\n| Collapse 150–200 | 200ms per Ch07 §14.1. |\n| Sheet 260 in / 200 out | Ch07 §5.7 |\n| Dialog 200 in / 150 out | Ch07 §5.8 |\n| Popover 150 in / 100 out | Ch07 §5.8 |\n| Ch05 §8.15 ranges | Indicative only; Ch07 governs (TK-D09). |",
 "\n## Display timings (not transitions)\n" + table(fam["timing"]),
 "\n## Reduced motion",
 "`prefers-reduced-motion: reduce` sets every transition duration, including `motion.selection`, to 0ms (Ch07 §14.5). State changes still happen and stay visible. Skeleton shimmer and decorative motion stop. Spinners may keep rotating only where they are the sole progress signal. No bounce, overshoot or spring by default.",
]
w("SALONA_Motion_Registry.md", "\n".join(mo))

# ---------------- 8 Dependency map ----------------
SCREENS = {"Button":["SignIn","Salon","Time","Review","Confirmed","Bookings","Manage"],"BookingFooter":["Salon","Time","Review"],"TextField":["SignIn","Account"],
 "SearchField":["Main","Search","Explore"],"FilterChip":["Search","Explore"],"Checkbox":["Review"],"Radio":["Salon"],"Toggle":["Account"],"SegmentedControl":["Bookings"],
 "DateSelector":["Time"],"TimeSlots":["Time"],"StatusIndicator":["Bookings","Confirmed","Manage"],"BookingCard":["Main","Bookings","Manage"],"SettingsRow":["Account"],
 "ServiceRow":["Salon","Review"],"SalonDiscoveryCard":["Main","Explore"],"SalonSearchResult":["Search"],"SpecialistRow":["Time"],"BottomSheet":["Search","Salon"],
 "Dialog":["Manage"],"Popover":["Bookings"],"Toast":["Salon"],"BottomNav":["Main","Search","Explore","Bookings","Account"],"Header":["Main","Search","Salon","Time","Review","Confirmed","Bookings","Explore","Manage","Account","SignIn"],
 "SystemStates":["Search","Bookings"],"PriceSummary":["Review","Confirmed","Manage"]}
dp = [HEAD("SALONA Token Dependency Map"),
 "Generated from tok_data.py. Screens are the Design Center reference mockups (Main = Home, Search, Salon, Time, Review, Confirmed, Bookings, SignIn, Explore, Manage, Account). The customer app is not connected, so app consumers are unknown.",
 "\n## Component token chains\n| Component token | → semantic | → primitive | Value | Chapter | Card | Reference screens |\n|---|---|---|---|---|---|---|"]
def chain(n):
    out = []; x = by[n]
    while x["ref"]: out.append(x["ref"]); x = by[x["ref"]]
    return out
for x in T:
    if x["level"] != "component": continue
    c = chain(x["name"]); sem = [a for a in c if by[a]["level"] == "semantic"]; pri = [a for a in c if by[a]["level"] == "primitive"]
    dp.append(f"| `{x['name']}` | {', '.join(sem) or '—'} | {', '.join(pri) or (', '.join(x.get('deps', [])) or 'literal')} | `{x['resolved']}` | {x['src']} | {x.get('comp') or '—'} | {', '.join(SCREENS.get(x.get('comp') or '', [])) or '—'} |")
dp.append("\n## Impact of a primitive change\n| Primitive | Status | Semantic dependants | Component dependants | Cards affected |\n|---|---|---|---|---|")
rev = collections.defaultdict(set)
for x in T:
    for a in chain(x["name"]) + x.get("deps", []): rev[a].add(x["name"])
for x in T:
    if x["level"] != "primitive" or not rev.get(x["name"]): continue
    ds = rev[x["name"]]; sem = sorted(a for a in ds if by[a]["level"] == "semantic"); comp = sorted(a for a in ds if by[a]["level"] == "component")
    cards = sorted({by[a].get("comp") for a in comp if by[a].get("comp")} | set(x["consumers_dc"]))
    dp.append(f"| `{x['name']}` | {x['status']} | {len(sem)}: {', '.join(sem[:6])}{' …' if len(sem)>6 else ''} | {len(comp)}: {', '.join(comp[:6])}{' …' if len(comp)>6 else ''} | {', '.join(cards[:8])}{' …' if len(cards)>8 else ''} |")
w("SALONA_Token_Dependency_Map.md", "\n".join(dp))
json.dump(dict(screens=SCREENS), open("/home/user/gen/tok/_screens.json","w"))

# ---------------- 9 Compliance ----------------
import glob
existing = {}
for line in open(f"{B.DC}/tokens.css"):
    mm = re.match(r"\s*(--[a-z0-9-]+):\s*([^;]+);", line)
    if mm: existing[mm.group(1)] = mm.group(2).strip()
NONCT = {k: v for k, v in existing.items() if not k.startswith(("--neutral","--text","--semantic","--surface","--action","--border-divider","--border-subtle","--border-interactive","--border-selected","--border-focus","--border-error","--font"))}
reg_css = {x["css"]: x for x in T}
rec = []
for k, v in NONCT.items():
    if k in reg_css: x = reg_css[k]; rec.append((k, v, x["name"], x["resolved"], "same" if x["resolved"] == v else "VALUE DIFFERS"))
    elif k in B.ALIAS: x = by[B.ALIAS[k]]; rec.append((k, v, x["name"], x["resolved"], "alias kept" if x["resolved"] == v else "VALUE DIFFERS"))
    else: rec.append((k, v, "—", "—", "not in registry"))
rc = collections.Counter(r[4] for r in rec)
hc = B.HC
def hc_rows(kind):
    c = collections.Counter((h["owner"], h["prop"], h["value"]) for h in hc if h["kind"] == kind and not h["on_scale"])
    return "\n".join(f"| {o} | {p} | {v} | {n} |" for (o, p, v), n in sorted(c.items()))
EXPL = {"72px": "Textarea min-height is 72 but Ch05 §12 sets 96 → fix", "14px": "Check mark and meta icons at 14: inside the Ch05 14–16 check range, but 14 is not an icon size → use 16 (TK-D10)",
        "3px": "Optical alignment offsets (toggle thumb (26−20)/2, icon nudge) derived from tokens → acceptable, compute with calc()",
        "21px": "Toggle thumb travel 44−20−3 → derive with calc()", "6px": "Small button vertical padding (TK-D03)", "10px": "Design Center chrome control, not a Salona component",
        "28px": "Design Center chrome control", "240px": "Design Center spec table", "300px": "Empty-state text measure; no chapter value → use layout.content.auth or remove", "110px": "Preview stage height, not a component value",
        "120px": "Preview stage height", "460px": "Preview stage height", "500px": "Preview stage height", "340px": "Preview stage height", "280px": "Preview stage height", "76px": "Toast offset above demo nav (60 + 16) → calc(nav + space.16)"}
hc_ct = collections.Counter((h["kind"], h["on_scale"]) for h in hc)
mock_off = collections.Counter(h["value"] for h in hc if h["kind"] == "mockup" and not h["on_scale"])
phys = sum(1 for h in hc if h["kind"] == "mockup" and re.search(r"(padding|margin)-(left|right)|^(left|right)$", h["prop"]))
cp = [HEAD("SALONA Token Compliance Report"),
 "Audit run 2026-12-14 with generator/tok_build.py over the Design Center working copy (site/project: tokens.css, 38 card previews, components/bundle.css) and the 11 mockup screens. No customer-app code was available or touched.",
 "\n## 1. Validation",
 f"| Check | Result |\n|---|---|\n| Duplicate token names | {sum(1 for e in B.ERR if e.startswith('duplicate name'))} |\n| Duplicate CSS names | {sum(1 for e in B.ERR if e.startswith('duplicate css'))} |\n| Invalid references | {sum(1 for e in B.ERR if 'unknown' in e)} |\n| Reference cycles | {sum(1 for e in B.ERR if e.startswith('cycle'))} |\n| Missing values | {sum(1 for e in B.ERR if 'missing value' in e)} |\n| Wrong type or unit | {sum(1 for e in B.ERR if 'unit/type' in e)} |\n| Token that is also a group | {sum(1 for e in B.ERR if 'group' in e)} |\n| Active token referencing a deprecated one | {sum(1 for e in B.ERR if 'deprecated' in e)} |\n| Total errors | **{len(B.ERR)}** |",
 "\nWarnings (same value in one family, kept on purpose because the roles differ):\n" + "\n".join(f"- {x}" for x in B.WARN),
 "\nUnitless values, all documented: `icon.stroke` 1.75 and `icon.viewbox` 24 (SVG user units), `layer.*` (z-index), `grid.columns.*` (counts), `opacity.scrim`. Every length has px; every duration has ms.",
 f"\nCSS variables used by Design Center cards and not defined anywhere: {', '.join('`'+u+'`' for u in B.UNDEF) or 'none'} (local helpers inside the TypographyStudio card).",
 "\n## 2. Reconciliation with existing Design Center tokens",
 f"Existing non-colour, non-typography variables in tokens.css: {len(NONCT)}. Same value under the same name: {rc['same']}. Kept as compatibility alias: {rc['alias kept']}. Value differs: {rc['VALUE DIFFERS']}. Not in registry: {rc['not in registry']}.",
 "\n| Existing variable | Existing value | Registry token | Registry value | Result |\n|---|---|---|---|---|\n" + "\n".join(f"| `{a}` | `{b}` | `{c}` | `{d}` | {e} |" for a,b,c,d,e in rec),
 "\nNew in the registry (not in the Design Center yet): semantic spacing roles, margins per class, layers, scrim opacity, safe-area tokens, test widths, aspect ratios, per-size button padding and icon tokens, popover, toast, sheet motion, skeleton and loading tokens, focus offset. Deprecated: Ch04 button heights 36 and 44.",
 "\n## 3. Hardcoded values",
 f"Raw px lengths in spacing, size, radius and position properties: component cards {hc_ct[('component card', True)] + hc_ct[('component card', False)]} ({hc_ct[('component card', False)]} off-scale), shared bundle.css {hc_ct[('shared css', True)] + hc_ct[('shared css', False)]} ({hc_ct[('shared css', False)]} off-scale), mockups {hc_ct[('mockup', True)] + hc_ct[('mockup', False)]} ({hc_ct[('mockup', False)]} off-scale). On-scale literals are correct values that should still become var() references when the cards are re-themed.",
 "\n### Off-scale values in component cards\n| Card | Property | Value | Count |\n|---|---|---|---|\n" + hc_rows("component card"),
 "\n### Off-scale values in shared bundle.css\n| Rule | Property | Value | Count |\n|---|---|---|---|\n" + hc_rows("shared css"),
 "\n### Explanation\n| Value | Finding |\n|---|---|\n" + "\n".join(f"| {k} | {v} |" for k, v in EXPL.items()),
 "\n### Mockups\nTop off-scale values: " + ", ".join(f"{v} ×{n}" for v, n in mock_off.most_common(12)) + f". Most are colour-board legend chips (28×28 swatches, gap 10, padding 5, label width 110) and frame sizes (390×844, 740). Physical left/right properties in mockups: {phys}. The mockups are visual references, not implementation, and were not changed.",
 "\n## 4. §39 restriction check\n| Restriction | Result |\n|---|---|\n| New spacing values | None. 6 (small button) is flagged, not added (TK-D03). |\n| Arbitrary dimensions | None. Each size primitive cites its chapter. |\n| Larger components for decoration | None. |\n| Oversized radii | None above 16 except the sheet top (24). |\n| Unnecessary shadows | Shadows only where Ch02 §8.3 lists them. |\n| Competing grids | One grid. |\n| Colour tokens redefined | No. Borders reference REG-01 names. |\n| Typography redefined | No. Line heights in the action check are read from REG-02. |\n| Arbitrary durations | None. 120 is Ch07's own token; 220 not added. |\n| Smaller interaction areas | No. 48 web target kept separate from visible size. |\n| Hardcoded safe areas | No. env() only. |\n| Screen-specific systems | None. |\n| Automatic approval of experiments | The playground cannot write tokens. |\n| Production app modified | No. |",
 "\n## 5. Outstanding decisions\n" + dec_table([d[0] for d in open_dec]),
 "\n## 6. Integration recommendations",
 "1. Approve Ch04 (TK-D01) so 59 provisional tokens can be promoted together.\n2. Decide TK-D03 (small button padding) before buttons are coded in the app.\n3. When the app repository is available, scan it with tok_build.py's audit (point DC at the app source), map its existing variables to these names, and keep its names as aliases where they differ.\n4. Re-theme the 34 Design Center cards to use var() for the 134 on-scale literals and fix the textarea 72 → 96 mismatch.\n5. Map px to pt and dp once the platform is known (TK-D08).",
]
w("SALONA_Token_Compliance_Report.md", "\n".join(cp))

# ---------------- 10 Changelog ----------------
cl = [HEAD("SALONA Token Changelog"),
 "| Version | Date | Change | Approval |\n|---|---|---|---|",
 f"| 1.0.0 | {DATE} | First registry. {len(T)} tokens consolidated from Ch02, Ch04, Ch05, Ch06, Ch07, Ch08 and the Design Center tokens.json. Added layers (proposed), scrim opacity (open), safe-area, test-width, image-ratio, per-size button and overlay tokens. Ch04 button 36/44 deprecated. Existing Design Center names kept as aliases. | Pending owner |",
 "\n## Earlier token states in the Design Center",
 "| Design Center version | Token change |\n|---|---|\n| 1.0.0 | tokens.json created from Ch02–Ch08 extracts; spacing marked proposed |\n| 1.2.0 | Colour registry REG-01 linked |\n| 1.3.0 | Typography registry REG-02 linked |\n| 1.4.0 | This registry (REG-03) added as section 23 with the Token Studio card |",
 "\n## How to change a token",
 "Edit generator/tok_data.py only, run tok_build.py (must report 0 errors), run tok_write.py, add a row here with the decision ID and approval, bump the version (patch, minor or major as in the Master Registry §7).",
]
w("SALONA_Token_Changelog.md", "\n".join(cl))
print("written", sorted(os.listdir(OUT)), "rec", rc)
