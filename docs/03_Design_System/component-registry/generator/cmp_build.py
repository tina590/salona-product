import re, json, glob, os, sys, collections
sys.path.insert(0, "/home/user/gen/tok")
import cmp_data as D
import tok_build as TB
DC = TB.DC
TOK = TB.by
C = D.C; byid = {x["id"]: x for x in C}
ERR, WARN = [], []
# defaults
for x in C:
    for k, v in dict(fam="", card=None, impl=None, dims=[], type=[], col=[], variants=[], sizes=[], states=[], role="", keys="", beh="", width="", props=[], req=[], opt=[], note="", demo=None, purpose="", use="", avoid="").items():
        x.setdefault(k, v)
# token reference check
def tok_ok(n):
    n = n.split(" ")[0]
    if n in TOK: return True
    if "*" in n: return any(re.fullmatch(n.replace(".", r"\.").replace("*", r"[^.]+"), t) for t in TOK)
    return n in ("layout.margin",)
for x in C:
    x["dims_ok"] = [d for d in x["dims"] if tok_ok(d)]
    bad = [d for d in x["dims"] if not tok_ok(d)]
    for b in bad: ERR.append(f"{x['id']}: unknown REG-03 token {b}")
    for s in x["states"]:
        if s not in D.STATES: ERR.append(f"{x['id']}: unknown state {s}")
ids = collections.Counter(x["id"] for x in C); ERR += [f"duplicate id {i}" for i, n in ids.items() if n > 1]
ch05 = [x for x in C if x["ch05"]]
if len(ch05) != 51: ERR.append(f"Ch05 count {len(ch05)} != 51")
# Design Center card controls
cards = {}
for f in glob.glob(f"{DC}/components/*/preview.html"):
    nm = f.split("/")[-2]; s = open(f).read()
    ctl = {}
    for m in re.finditer(r"\{key:'(\w+)',label:'([^']+)',def:'[^']*',options:\[(.*?)\]\}", s):
        ctl[m.group(2)] = re.findall(r"\['[^']*','([^']+)'\]", m.group(3))
    hexes = sorted(set(h.upper() for h in re.findall(r"#[0-9A-Fa-f]{6}\b", s)))
    cards[nm] = dict(controls=ctl, size=len(s), v1_neutrals=any(h in hexes for h in ["#171717", "#737373"]), aria=len(re.findall(r"aria-|role=", s)))
# coverage of states in DC demo
SMAP = {"default": [""], "pressed": ["pressed"], "focused": ["focused"], "disabled": ["disabled", "nothing selected"], "loading": ["loading", "searching", "verifying", "submitting"], "error": ["error", "incorrect", "expired", "conflict"], "filled": ["filled", "complete"], "readonly": ["read-only"], "selected": ["selected", "| on", "yes", "option 1", "specialist 1", "today", "1st", "mixed", "home", "saved", "unread"], "unselected": ["unselected", "| off", "| no", "all unselected", "any specialist", "not saved", "read"], "unavailable": ["unavailable", "no slots"], "expanded": ["expanded", "open"], "collapsed": ["closed", "preview"], "hover": ["hover"], "empty": ["no slots"], "pending": ["pending"], "confirmed": ["confirmed"], "unknown": ["unknown"], "processing": ["processing", "submitting", "verifying"]}
for x in C:
    cd = cards.get(x["card"] or "", {})
    opts = "| " + " | ".join(o.lower() for v in cd.get("controls", {}).values() for o in v)
    x["dc_states"] = [s for s in x["states"] if any(k in opts for k in SMAP.get(s, [s]))] if cd else []
    if "selected" in x["dc_states"] and "unselected" in x["states"] and "unselected" not in x["dc_states"]: x["dc_states"].append("unselected")
    x["dc_missing_states"] = [s for s in x["states"] if s not in x["dc_states"]] if cd else x["states"]
    x["dc_controls"] = cd.get("controls", {})
    x["dc_status"] = "Demo in Design Center" if cd and x["card"] not in ("TokenStudio",) else ("Shown in a foundations tool" if cd else "No demo")
    x["impl_status"] = "Unknown (app not available)"
    x["verify"] = "Not verified"
# screens (reference mockups)
SCREENS = json.load(open("/home/user/gen/tok/_screens.json"))["screens"]
EXTRA = {"Header": "Header", "BottomNav": "BottomNav", "BookingFooter": "BookingFooter"}
for x in C: x["screens"] = SCREENS.get(x["card"] or "", []) if x["card"] not in ("TokenStudio", "ScreenTemplates", "ArabicFormatting") else []
for x in C:
    if x["id"] == "CR-TX-02": x["screens"] = ["Main", "Search", "Salon", "Review", "Confirmed", "Bookings", "Manage"]
    if x["id"] == "CR-CT-01": x["screens"] = ["Main", "Search", "Explore", "Salon"]
# composition
COMP = {"CL-01": ["CR-TX-02", "CR-CT-01", "BT-07", "CR-FD-01"], "CL-02": ["CR-TX-02", "CR-CT-01", "CR-FD-02"], "CL-03": ["CR-TX-02", "SL-10", "CR-FD-02", "OV-01"],
 "CL-05": ["SL-07", "CR-CT-01"], "CL-07": ["SL-04", "CR-TX-02", "BT-02", "BT-04", "CR-FD-01"], "CL-08": ["SL-04", "BT-04", "CR-FD-02"], "CL-09": ["CR-CT-01", "OV-01"],
 "CL-10": ["CR-FD-01", "SL-05", "CR-FD-02"], "CL-11": ["CR-FD-01", "SL-08", "CR-FD-02"], "CL-12": ["CR-TX-02", "CR-FD-02", "CL-14"], "CL-15": ["SL-07", "SL-06"],
 "CR-TX-01": ["BT-01", "CR-TX-02", "CR-FD-02"], "OV-02": ["BT-01", "BT-07", "SL-01", "SL-07"], "OV-03": ["BT-05", "BT-02"], "IN-02": ["CR-FD-01", "BT-07"],
 "IN-11": ["SL-06", "SL-07"], "IN-09": ["SL-10"], "IN-10": ["SL-10"], "CR-NV-01": ["CR-NV-03", "BT-07"], "CR-NV-02": ["CR-FD-01", "SL-05"], "CR-SS-01": ["CR-FD-01", "BT-02"],
 "CR-SS-02": ["CR-FD-01", "BT-02", "CL-14"], "CR-SS-03": ["BT-02", "LD-01"], "BT-01": ["LD-02", "CR-FD-01"], "SL-01": ["CR-FD-01"], "SL-03": ["CR-FD-01"],
 "SH-01": ["CR-NV-01", "CR-NV-02", "IN-02", "CL-01", "CL-07"], "SH-02": ["CR-NV-01", "CL-02", "SL-01", "CR-SS-01"], "SH-03": ["CR-NV-01", "CL-03", "CL-09", "CR-TX-01"],
 "SH-04": ["CR-NV-01", "SL-10", "CL-05", "CR-TX-01", "IN-01"], "SH-05": ["CR-SS-04", "CL-12", "BT-01"], "SH-06": ["CR-NV-01", "CL-11"]}
for x in C:
    x["uses"] = COMP.get(x["id"], [])
    for u in x["uses"]:
        if u not in byid: ERR.append(f"{x['id']} uses unknown {u}")
for x in C: x["used_by"] = sorted(y["id"] for y in C if x["id"] in y["uses"])
# a11y deficiencies observed in DC cards (static)
for x in C:
    cd = cards.get(x["card"] or "")
    x["dc_aria"] = cd["aria"] if cd else 0
json.dump(dict(errors=ERR, cards={k: dict(v, controls=v["controls"]) for k, v in cards.items()}), open("/home/user/gen/cmp/_val.json", "w"), indent=1, ensure_ascii=False)
if __name__ == "__main__":
    print("components", len(C), "ch05", len(ch05), "errors", ERR)
    for x in C[:60]: print(x["id"], x["card"], "dc_states", x["dc_states"], "missing", x["dc_missing_states"])
