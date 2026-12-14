import re, json, glob, collections, os
import tok_data as D
DC = "/mnt/project-files/design-center/site/project"
MK = "/mnt/project-files/design-center/mockups/project"
PFX = dict(spacing="SP",dimension="DM",radius="RD",border="BD",elevation="EL",opacity="OP",motion="MO",timing="TM",breakpoint="BP",
           **{"test-width":"VW"},image="IM",icon="IC",layer="LY",accessibility="AC",**{"safe-area":"SA"},grid="GR",layout="LO",component="CM")
LV = dict(primitive="P",semantic="S",component="C")
T = D.T; by = {}
cnt = collections.Counter()
for x in T:
    k = (PFX[x["family"]], LV[x["level"]]); cnt[k] += 1
    x["id"] = f"TK-{k[0]}-{k[1]}{cnt[k]:02d}"
    x.setdefault("css", None)
    if not x.get("css"): x["css"] = "--" + x["name"].replace(".", "-")
    by[x["name"]] = x
# legacy Design Center names -> registry token (compatibility aliases)
ALIAS = {"--border-width-default":"border-width.1","--border-width-selected":"border-width.2","--border-width-focus":"border-width.2",
 "--elevation-none":"shadow.none","--elevation-low":"shadow.low","--elevation-medium":"shadow.medium","--elevation-high":"shadow.high",
 "--duration-instant":"duration.instant","--duration-micro":"duration.micro","--duration-selection":"motion.selection","--duration-fast":"duration.fast",
 "--duration-standard":"duration.standard","--duration-medium":"duration.medium","--duration-extended":"duration.extended","--duration-toast":"duration.display.toast",
 "--screen-margin":"layout.margin.standard","--grid-gutter":"layout.gutter.mobile","--touch-target-min":"touch.target","--icon-stroke-default":"icon.stroke",
 "--content-max-auth":"layout.content.auth","--content-max-form":"layout.content.form","--content-max-booking":"layout.content.booking","--content-max-reading":"layout.content.reading","--content-max-wide":"layout.content.wide",
 "--motion-instant":"duration.instant","--motion-micro":"duration.micro","--motion-fast":"duration.fast","--motion-standard":"duration.standard","--motion-medium":"duration.medium","--motion-extended":"duration.extended",
 "--focus-width":"focus.width","--focus-offset":"focus.offset","--surface-scrim-opacity":"opacity.scrim"}
for a, n in ALIAS.items(): by[n].setdefault("aliases", []).append(a)

# ---------- validation ----------
ERR, WARN = [], []
names = collections.Counter(x["name"] for x in T); ERR += [f"duplicate name {n}" for n, c in names.items() if c > 1]
cssn = collections.Counter(x["css"] for x in T); ERR += [f"duplicate css {n}" for n, c in cssn.items() if c > 1]
allcss = set(cssn) | set(ALIAS)
for x in T:
    if x["ref"] and x["ref"] not in by: ERR.append(f"{x['name']}: unknown ref {x['ref']}")
    if not x["ref"] and x["value"] in (None, ""): ERR.append(f"{x['name']}: missing value")
    for d in x.get("deps", []):
        if d not in by: ERR.append(f"{x['name']}: unknown dep {d}")
    if x["status"] != "deprecated" and x["ref"] and by.get(x["ref"], {}).get("status") == "deprecated": ERR.append(f"{x['name']} uses deprecated {x['ref']}")
def resolve(n, seen=()):
    x = by[n]
    if n in seen: ERR.append("cycle " + " > ".join(seen + (n,))); return None
    if x["ref"]: return resolve(x["ref"], seen + (n,))
    v = x["value"]
    return re.sub(r"\{([^}]+)\}", lambda m: str(resolve(m.group(1), seen + (n,))), v)
for x in T: x["resolved"] = resolve(x["name"])
UNIT = {"spacing":r"^(0|\d+px|calc\(.+\))$","dimension":r"^\d+px$","radius":r"^(0|\d+px|50%)$","border":r"^(0|\d+px)$","motion":r"^(\d+ms|linear|cubic-bezier\(.+\))$",
        "timing":r"^\d+ms$","breakpoint":r"^\d+px$","test-width":r"^\d+px$","icon":r"^(\d+px|1\.75|24)$","layer":r"^\d+$","opacity":r"^0?\.\d+$|^0\.\d+$",
        "accessibility":r"^\d+(px|pt|dp)$","safe-area":r"^env\(.+\)$","grid":r"^(\d+|\d+px)$","layout":r"^\d+px$","image":r"^\d+ / \d+$",
        "elevation":r"^(none|0 \d+px \d+px rgba\(.+\))$"}
for x in T:
    if x["resolved"] is None: continue
    if not re.match(UNIT[x["family"]], str(x["resolved"])): ERR.append(f"{x['name']}: unit/type {x['resolved']} invalid for {x['family']}")
for n in by:
    if any(o.startswith(n + ".") for o in by): ERR.append(f"{n} is both a token and a group (DTCG)")
# same-family duplicate primitive values
pv = collections.defaultdict(list)
for x in T:
    if x["level"] == "primitive": pv[(x["family"], x["resolved"])].append(x["name"])
DUPS = [(k, v) for k, v in pv.items() if len(v) > 1]
for k, v in DUPS: WARN.append(f"same value in family {k[0]}: {', '.join(v)} = {k[1]}")

# ---------- consumers & hardcoded audit ----------
DOC_CARDS = {"ColourRegistry","TypographyStudio","Cover","QualityScore","TokenStudio"}
cards = sorted(glob.glob(f"{DC}/components/*/preview.html"))
use = collections.defaultdict(set); cardvars = {}
PROPS = r"(?<![\w-])(padding(?:-[a-z]+)*|margin(?:-[a-z]+)*|gap|row-gap|column-gap|(?:min-|max-)?(?:height|width)|border-radius|inset(?:-[a-z]+)*|top|bottom|left|right|box-shadow|transition(?:-duration)?|z-index)\s*:\s*([^;}\"]+)"
SPACE = {0,2,4,8,12,16,20,24,32,40,48,64}
SIZES = SPACE | set(D.SIZE_SRC) | {1,10,6}
HC = []
bundle = open(f"{DC}/components/bundle.css").read() if os.path.exists(f"{DC}/components/bundle.css") else ""
def scan(src, owner, kind):
    for m in re.finditer(PROPS, src):
        prop, val = m.group(1), m.group(2)
        if "var(" in val and not re.search(r"\d+px", val.replace("var(","")): continue
        for n in re.findall(r"(?<![\w.-])(\d+(?:\.\d+)?)px", val):
            f = float(n)
            if f == 0: continue
            spacing = prop.startswith(("padding","margin","gap","row-gap","column-gap","inset"))
            on = (f in SPACE) if spacing else (f in SIZES or f in {4,6,8,10,12,16,24})
            HC.append(dict(owner=owner, kind=kind, prop=prop, value=f"{n}px", on_scale=on))
        if prop.startswith("border-radius") and re.search(r"\b999px\b", val): HC.append(dict(owner=owner,kind=kind,prop=prop,value="999px",on_scale=False))
for c in cards:
    nm = c.split("/")[-2]; s = open(c).read()
    vs = set(re.findall(r"var\((--[a-z0-9-]+)", s)); cardvars[nm] = vs
    for v in vs: use[v].add(nm)
    if nm not in DOC_CARDS: scan(s, nm, "component card")
for v in set(re.findall(r"var\((--[a-z0-9-]+)", bundle)): use[v].add("bundle.css")
# bundle.css rules grouped by class prefix
for m in re.finditer(r"([^{}]+)\{([^}]*)\}", bundle):
    sel = m.group(1).strip().split(",")[0][:40]; scan("{"+m.group(2)+"}", "bundle.css " + sel, "shared css")
for c in sorted(glob.glob(f"{MK}/*.dc.html")):
    scan(open(c).read(), os.path.basename(c), "mockup")
for x in T:
    cs = set()
    for n in [x["css"]] + x.get("aliases", []): cs |= use.get(n, set())
    x["consumers_dc"] = sorted(cs)
    if x.get("comp"): x["owner_component"] = x["comp"]
# undefined vars used by cards (not colour/type)
KNOWN_PREFIX = ("--color","--text","--surface","--action","--border-","--semantic","--neutral","--font","--type","--brand","--salona","--a11y","--icon-primary","--icon-secondary","--icon-muted","--icon-disabled","--icon-success","--icon-warning","--icon-error","--selection","--button-primary","--button-secondary","--button-tertiary","--button-destructive","--button-disabled","--input-background","--search-background","--input-disabled","--input-border","--toast-background","--toast-foreground","--context-background","--card-border","--sheet-handle-color","--overlay-scrim","--skeleton","--focus-color","--list-row-divider","--line","--lh","--fs","--fw")
UNDEF = sorted(v for v in use if v not in allcss and not v.startswith(KNOWN_PREFIX))
hc_by = collections.Counter((h["kind"], h["on_scale"]) for h in HC)
json.dump(dict(errors=ERR, warnings=WARN, undefined=UNDEF, hc=HC), open("/home/user/gen/tok/_val.json","w"), indent=1)
if __name__ == "__main__":
    print("tokens", len(T), "errors", len(ERR)); print("\n".join(ERR[:30]))
    print("warn", len(WARN)); print("\n".join(WARN[:20]))
    print("undef", UNDEF); print(hc_by)
    print("unused", sum(1 for x in T if not x["consumers_dc"]))
