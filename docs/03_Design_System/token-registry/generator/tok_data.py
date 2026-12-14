# SALONA Master Design Token Registry: single source of truth.
# Every token: id, name (dot path), level, family, value|ref, src, status, purpose, plus optional fields.
VERSION = "1.0.0"
DATE = "2026-12-14"
# status vocabulary
ST = {
 "approved": "Approved in an approved chapter (Ch02, Ch05, Ch06, Ch07, Ch08)",
 "provisional": "From Ch04, whose header still reads 'Proposed for approval' (U-L1). Used, but not final",
 "proposed": "Registry technical decision with no chapter value. Needs owner approval",
 "open": "Conflict or missing value. Owner decision required before use",
 "deprecated": "Superseded. Do not use for new work",
 "external": "External platform rule or standard, not a Salona decision",
}
T = []
def t(name, family, level, value=None, ref=None, src="", status="approved", purpose="", **kw):
    d = dict(name=name, family=family, level=level, value=value, ref=ref, src=src, status=status, purpose=purpose)
    d.update(kw); T.append(d); return d

CH04 = "provisional"
# ---------------- PRIMITIVES ----------------
for v in [0,2,4,8,12,16,20,24,32,40,48,64]:
    t(f"space.{v}", "spacing", "primitive", f"{v}px" if v else "0", src="Ch04 §4.2 LS-01-A", status=CH04,
      purpose={0:"No space",2:"Optical correction only",32:"Selective: major sections",40:"Selective",48:"Selective",64:"Selective"}.get(v,"Routine spacing (4–24)"),
      prohibited="Values off this scale" if v else "")
SIZE_SRC = {
 4:"Ch05 §8.4 sheet handle height; Ch07 §14.2 progress height", 10:"Ch05 §7.8 radio inner indicator",
 12:"Ch05 §6.3 icon xs; Ch07 §14.2 skeleton text", 16:"Ch05 §6.3 icon sm; badge min", 20:"Ch05 §6.3 icon md; checkbox, radio, toggle thumb",
 24:"Ch05 §6.3 icon lg; nav icon", 26:"Ch05 §7.9 toggle height", 32:"Ch05 §3.3 small button; chip; add control; icon xl; sheet handle width",
 36:"Ch05 §12 chip comfortable", 40:"Ch05 §3.3 medium button; compact input; segment; time slot", 44:"Ch05 §4 search; toggle width; popover row; iOS target",
 48:"Ch05 §3.3 primary button; input; list row; avatar; icon display; Ch08 touch target", 52:"Ch05 §3.3 large button; input lg; Ch06 header baseline",
 56:"Ch05 §7.11 date tile min", 60:"Ch06 bottom nav baseline", 64:"Ch05 §5.5 service row min; specialist row", 80:"Ch04 §11.2 service row max; Ch05 §5.5 64–80",
 72:"Ch05 §5.6 image-supported service thumbnail (72–80)", 96:"Ch05 §12 textarea min", 100:"Ch05 §12 salon search image", 160:"Ch04 §8.1 discovery grid minmax (provisional)",
 180:"Ch05 §8.9 popover min width", 260:"Ch05 §8.9 popover max width", 360:"Ch05 §8.7 dialog max width",
 480:"Ch04 §13.4 auth width", 560:"Ch04 §13.4 form width", 640:"Ch04 §13.4 booking width", 720:"Ch04 §13.4 reading width", 1200:"Ch04 §13.4 wide width",
}
for v, s in SIZE_SRC.items():
    t(f"size.{v}", "dimension", "primitive", f"{v}px", src=s, status=CH04 if s.startswith("Ch04") else "approved",
      purpose="Component or layout dimension")
for k, v in [("none","0"),("xs","4px"),("sm","6px"),("md","8px"),("image","10px"),("lg","12px"),("xl","16px"),("sheet","24px"),("circle","50%"),("pill","9999px")]:
    t(f"radius.{k}", "radius", "primitive", v, src="Ch02 §6.2–6.3 VI-03-G",
      purpose={"sheet":"Top corners of bottom sheets only","circle":"Avatars, radio","pill":"Toggle track only (approved geometry exception, Ch05 §7.9)"}.get(k,"Controlled geometry"),
      prohibited="Radii above 16 except sheet top; pill on buttons or cards" if k in ("sheet","pill") else "")
for k, v in [("0","0"),("1","1px"),("2","2px")]:
    t(f"border-width.{k}", "border", "primitive", v, src="Ch02 §7.2")
for k, v in [("none","none"),("low","0 1px 3px rgba(0, 0, 0, 0.06)"),("medium","0 4px 12px rgba(0, 0, 0, 0.08)"),("high","0 8px 24px rgba(0, 0, 0, 0.12)")]:
    t(f"shadow.{k}", "elevation", "primitive", v, src="Ch02 §8.2 VI-03-E Zero-Elevation", purpose="Use only where §8.3 lists it", prohibited="Decorative shadows; shadows on cards, sheets, rows")
t("opacity.scrim", "opacity", "primitive", "0.4", src="Ch02 §3.3; Ch05 §8.7; Ch07 §5.7", status="open",
  purpose="Scrim behind sheets and dialogs. Ch02 calls 40% an initial value that must be checked (D-15)")
for k, v in [("instant",0),("micro",100),("fast",150),("standard",200),("medium",260),("extended",320)]:
    t(f"duration.{k}", "motion", "primitive", f"{v}ms", src="Ch07 §5.3 master duration scale", purpose="Transition duration", reduced="0ms")
for k, v, s in [("toast",3000,"Ch05 §8.10"),("loading-delay",150,"Ch07 §14.2"),("spinner-cycle",1000,"Ch07 §14.2")]:
    t(f"duration.display.{k}", "timing", "primitive", f"{v}ms", src=s, purpose="Display or loop timing, not a transition")
for k, v in [("linear","linear"),("enter","cubic-bezier(0, 0, 0.2, 1)"),("exit","cubic-bezier(0.4, 0, 1, 1)"),("standard","cubic-bezier(0.4, 0, 0.2, 1)")]:
    t(f"easing.{k}", "motion", "primitive", v, css=f"--ease-{k}", src="Ch07 §5.4", prohibited="Bounce, overshoot, spring by default")
for k, v in [("standard",360),("medium",600),("expanded",840),("wide",1200)]:
    t(f"breakpoint.{k}", "breakpoint", "primitive", f"{v}px", src="Ch04 §13.2 LS-04-A", status=CH04,
      purpose={"standard":"360–599 (narrow is below 360)","medium":"600–839","expanded":"840–1199","wide":"1200 and up"}[k])
for v in [320,360,390,430,600,768,1024,1440]:
    t(f"viewport.test.{v}", "test-width", "primitive", f"{v}px", src="Ch04 §21.1", status=CH04, purpose="Test width, not a breakpoint")
for k, v in [("listing","4 / 3"),("cover","16 / 9"),("gallery","4 / 3"),("square","1 / 1")]:
    t(f"aspect.{k}", "image", "primitive", v, src="Ch02 §9.4 VI-04")
t("icon.stroke", "icon", "primitive", "1.75", src="Ch05 §6.2", purpose="Lucide stroke-width in 24×24 viewBox units",
  note="Unitless by design: SVG stroke-width in user units scales with the icon. Documented unit exception")
t("icon.viewbox", "icon", "primitive", "24", src="Ch05 §6.2", note="SVG viewBox units, unitless")
for k, v in [("base",0),("content",1),("sticky",100),("navigation",200),("floating",300),("overlay",400),("modal",500),("notification",600)]:
    t(f"layer.{k}", "layer", "primitive", str(v), status="proposed", src="Order from Ch05 §8.14 and brief §20; numbers are a registry proposal (TK-D06)",
      purpose="Controlled z-index order", note="z-index is unitless by CSS definition")
t("touch.ios", "accessibility", "primitive", "44pt", src="Ch08 §11.3 (Apple HIG)", status="external", purpose="iOS minimum target")
t("touch.android", "accessibility", "primitive", "48dp", src="Ch08 §11.3 (Material)", status="external", purpose="Android target")
t("touch.wcag-min", "accessibility", "primitive", "24px", src="WCAG 2.2 SC 2.5.8 Target Size (Minimum), AA", status="external", purpose="Legal web floor, never the design target")
t("focus.offset", "border", "primitive", "2px", src="Ch08 §13 --focus-offset")
t("focus.scroll-clearance", "accessibility", "primitive", "16px", src="Ch08 §13 --focus-scroll-clearance")
for k in ["top","right","bottom","left"]:
    t(f"safe-area.{k}", "safe-area", "primitive", f"env(safe-area-inset-{k}, 0px)", src="Ch05 CD-R65; Ch06 dynamic safe area", purpose="Real device inset; never hardcoded")
for k, v in [("mobile",4),("tablet",8),("wide",12)]:
    t(f"grid.columns.{k}", "grid", "primitive", str(v), src="Ch04 §8.1 LS-02-A", status=CH04, note="Column count, unitless by definition")

# ---------------- SEMANTIC ----------------
S = lambda name, fam, ref, src, **kw: t(name, fam, "semantic", ref=ref, src=src, **kw)
S("space.text.related","spacing","space.4","Ch04 §4.3; Ch05 §5.5",status=CH04,purpose="Name to duration, location, qualifier",range="4–8 heading to description")
S("space.icon-label","spacing","space.8","Ch04 §4.3; Ch05 §3.3",status=CH04,purpose="Icon to label inside controls")
S("space.inline","spacing","space.8","Ch04 §4.3",status=CH04,purpose="Inline items, related controls")
S("space.label-field","spacing","space.8","Ch04 §7.1; Ch05 §4.2",status=CH04)
S("space.field-helper","spacing","space.4","Ch04 §7.1; Ch05 §12",status=CH04,range="4–8")
S("space.group.compact","spacing","space.12","Ch04 §4.3",status=CH04,purpose="Compact grouping, list items, heading to content")
S("space.group.standard","spacing","space.16","Ch04 §4.3",status=CH04,purpose="Ordinary grouping, form fields")
S("space.section","spacing","space.24","Ch04 §4.3",status=CH04)
S("space.section-major","spacing","space.32","Ch04 §4.3",status=CH04)
S("space.form.field-gap","spacing","space.16","Ch05 §12 --form-field-gap",status=CH04)
S("space.nav.icon-label","spacing","space.4","Ch05 §6.6; Ch06",status=CH04,purpose="Bottom nav icon to label only")
S("layout.margin.narrow","layout","space.12","Ch04 §5.1, §20.4 (<360)",status=CH04,range="12–16")
S("layout.margin.standard","layout","space.16","Ch04 §5.1",status=CH04)
S("layout.margin.large","layout","space.16","Ch04 §5.1",status=CH04,range="16–20; baseline 16")
S("layout.margin.tablet","layout","space.24","Ch04 §5.1, §20.4 (≥600)",status=CH04,range="24–32")
S("layout.margin.desktop","layout","space.32","Ch04 §5.1, §20.4 (≥1200)",status=CH04,range="32–48")
S("layout.gutter.mobile","grid","space.12","Ch04 §8.1",status=CH04)
S("layout.gutter.tablet","grid","space.16","Ch04 §8.1",status=CH04)
S("layout.gutter.wide","grid","space.24","Ch04 §8.1",status=CH04)
for k, v in [("auth",480),("form",560),("booking",640),("reading",720),("wide",1200)]:
    S(f"layout.content.{k}","layout",f"size.{v}","Ch04 §13.4 LS-04-B",status=CH04)
S("layout.discovery.min-column","grid","size.160","Ch04 §8.1",status=CH04,purpose="Discovery grid minmax threshold, provisional in Ch04 itself")
for k, r in [("control","radius.md"),("control-sm","radius.sm"),("image","radius.image"),("container","radius.lg"),("dialog","radius.xl"),("sheet","radius.sheet"),("avatar","radius.circle"),("toggle","radius.pill"),("checkbox","radius.xs")]:
    S(f"radius.role.{k}","radius",r,"Ch02 §6.3; Ch05")
for k, r, s in [("divider","border-width.1","Ch02 §7.2 decorative"),("structural","border-width.1","Ch02 §7.2 subtle"),("interactive","border-width.1","Ch02 §7.2"),("selected","border-width.2","Ch02 §7.2"),("focus","border-width.2","Ch02 §7.2; Ch08 §10.4"),("error","border-width.1","Ch02 §7.2")]:
    S(f"border.{k}","border",r,s,colour={"divider":"color.border.divider","structural":"color.border.subtle","interactive":"color.border.interactive","selected":"color.border.selected","focus":"color.focus.ring","error":"color.feedback.error"}[k])
for k, r in [("flat","shadow.none"),("popover","shadow.medium"),("toast","shadow.medium"),("dialog","shadow.high"),("sticky","shadow.low")]:
    S(f"elevation.{k}","elevation",r,"Ch02 §8.3",purpose={"flat":"Cards, rows, sheets, nav, headers","dialog":"Only when needed","sticky":"Sticky footer, only when content scrolls under it","toast":"When necessary","popover":"Dropdown and popover"}[k])
S("motion.selection","motion",None,"Ch07 §14.1 --motion-selection; §5.5 100–120",value="120ms",purpose="Filter, date, time selection",
  note="Ch07-approved override outside the master scale (TK-D04). Not rounded",reduced="0ms")
for k, r, s in [("focus","duration.micro","Ch07 §14.1"),("press","duration.micro","Ch07 §5.5 0–100"),("toggle","duration.fast","Ch07 §14.1 (range 150–200)"),("icon","duration.fast","Ch07 §14.1"),
                ("expand","duration.standard","Ch07 §14.1 (range 150–220)"),("collapse","duration.standard","Ch07 §14.1 (range 150–200)"),
                ("sheet.enter","duration.medium","Ch07 §5.7"),("sheet.exit","duration.standard","Ch07 §5.7"),("dialog.enter","duration.standard","Ch07 §5.8"),("dialog.exit","duration.fast","Ch07 §5.8"),
                ("popover.enter","duration.fast","Ch07 §5.8"),("popover.exit","duration.micro","Ch07 §5.8"),("screen","duration.medium","Ch07 §5.5"),("toast.enter","duration.fast","Ch07 §14.1"),("feedback.inline","duration.fast","Ch07 §14.1")]:
    S(f"motion.{k}","motion",r,s,reduced="0ms")
S("touch.target","accessibility","size.48","Ch08 §11.3 --touch-target-preferred; Ch05",purpose="Web interaction area (mobile and desktop standalone)")
S("focus.width","border","border-width.2","Ch08 §13")
S("focus.ring-offset","border","focus.offset","Ch08 §13")
S("safe-area.footer","safe-area","safe-area.bottom","Ch05 §3.9, §8.4")

# ---------------- COMPONENT (Ch05 §12 names kept as CSS names) ----------------
def C(name, ref=None, src="Ch05 §12", css=None, value=None, comp=None, **kw):
    return t(name, kw.pop("family","component"), "component", value=value, ref=ref, src=src, css=css, comp=comp, **kw)
B = "Button"
for sz, h, pi, pb, rad, ic in [("sm",32,12,"open6",'radius.role.control-sm',16),("md",40,16,8,'radius.role.control',20),("primary",48,20,12,'radius.role.control',20),("lg",52,24,12,'radius.role.control',20)]:
    C(f"button.{sz}.min-height", f"size.{h}", "Ch05 §3.3 CD-01", css=f"--button-height-{sz}", comp=B, family="dimension")
    C(f"button.{sz}.padding-inline", f"space.{pi}", "Ch05 §3.3", css=f"--button-padding-{sz}", comp=B, family="spacing")
    if pb == "open6":
        C("button.sm.padding-block", None, "Ch05 §3.3 (6); Ch04 §6.2 (6–8)", value="6px", comp=B, family="spacing", status="open",
          note="6 is not on the Ch04 spacing scale (TK-D03)")
    else:
        C(f"button.{sz}.padding-block", f"space.{pb}", "Ch05 §3.3", comp=B, family="spacing")
    C(f"button.{sz}.radius", rad, "Ch05 §3.3", comp=B, family="radius")
    C(f"button.{sz}.icon", f"size.{ic}", "Ch05 §3.3", comp=B, family="icon")
C("button.icon-gap","space.icon-label","Ch05 §3.3",comp=B,family="spacing")
t("button.height-sm.ch04","dimension","component",value="36px",src="Ch04 §20",status="deprecated",note="Superseded by Ch05 CD-01 (32)",comp=B,css=None,replaced_by="button.sm.min-height")
t("button.height-md.ch04","dimension","component",value="44px",src="Ch04 §20",status="deprecated",note="Superseded by Ch05 CD-01 (40)",comp=B,css=None,replaced_by="button.md.min-height")
F = "BookingFooter"
C("footer.margin-inline","layout.margin.standard","Ch05 §3.9",comp=F,family="spacing")
C("footer.padding-top","space.12","Ch05 §3.9",comp=F,family="spacing")
C("footer.padding-bottom",None,"Ch05 §3.9 (12 plus safe area)",value="calc({space.12} + {safe-area.bottom})",comp=F,family="spacing",deps=["space.12","safe-area.bottom"])
C("footer.elevation","elevation.sticky","Ch02 §8.3",comp=F,family="elevation")
I = "TextField"
for k, v in [("sm",40),("default",48),("lg",52)]:
    C(f"input.{k}.min-height",f"size.{v}","Ch05 §4.4",css=f"--input-height-{k}",comp=I,family="dimension")
C("input.radius","radius.role.control","Ch05 §4.2",css="--input-radius",comp=I,family="radius")
C("input.padding-inline","space.12","Ch05 §12 (12–16)",css="--input-padding-inline",comp=I,family="spacing")
C("input.label-gap","space.label-field","Ch05 §4.2",css="--input-label-gap",comp=I,family="spacing")
C("input.helper-gap","space.field-helper","Ch05 §12",css="--input-helper-gap",comp=I,family="spacing")
C("input.border","border.interactive","Ch05 §4.2",comp=I,family="border")
C("input.border-focus","border.focus","Ch05 §4.2",comp=I,family="border")
C("textarea.min-height","size.96","Ch05 §12",css="--textarea-min-height",comp=I,family="dimension")
SF="SearchField"
C("search.min-height","size.44","Ch05 §12 (Ch04 44–48)",css="--search-height",comp=SF,family="dimension")
C("search.radius","radius.role.image","Ch05 §4",css="--search-radius",comp=SF,family="radius")
CH="FilterChip"
C("chip.height","size.32","Ch05 §7.3 (32–36)",css="--chip-height",comp=CH,family="dimension")
C("chip.height-comfortable","size.36","Ch05 §12",css="--chip-height-comfortable",comp=CH,family="dimension")
C("chip.radius","radius.role.control-sm","Ch05 §7.3",css="--chip-radius",comp=CH,family="radius")
C("chip.padding-inline","space.12","Ch05 §7.3",css="--chip-padding-inline",comp=CH,family="spacing")
C("chip.gap","space.inline","Ch05 §7.3",css="--chip-gap",comp=CH,family="spacing")
C("chip.icon","size.16","Ch05 §7.3",comp=CH,family="icon")
C("checkbox.size","size.20","Ch05 §7.7",css="--checkbox-size",comp="Checkbox",family="dimension")
C("checkbox.radius","radius.role.checkbox","Ch05 §7.7",css="--checkbox-radius",comp="Checkbox",family="radius")
C("checkbox.check","size.16","Ch05 §7.7 (14–16)",comp="Checkbox",family="icon",note="Range 14–16; 14 is not an icon size, 16 used")
C("radio.size","size.20","Ch05 §7.8",css="--radio-size",comp="Radio",family="dimension")
C("radio.indicator","size.10","Ch05 §7.8",css="--radio-indicator-size",comp="Radio",family="dimension")
C("toggle.width","size.44","Ch05 §7.9",css="--toggle-width",comp="Toggle",family="dimension")
C("toggle.height","size.26","Ch05 §7.9",css="--toggle-height",comp="Toggle",family="dimension")
C("toggle.thumb","size.20","Ch05 §7.9",css="--toggle-thumb-size",comp="Toggle",family="dimension")
C("toggle.radius","radius.role.toggle","Ch05 §7.9",comp="Toggle",family="radius")
C("segment.height","size.40","Ch05 §7.10 (40–44)",css="--segment-height",comp="SegmentedControl",family="dimension")
C("segment.radius","radius.role.control","Ch05 §7.10",css="--segment-radius",comp="SegmentedControl",family="radius")
C("segment.selected-radius","radius.role.control-sm","Ch05 §7.10",comp="SegmentedControl",family="radius")
C("date-tile.min-height","size.56","Ch05 §7.11 (56–64)",css="--date-tile-min-height",comp="DateSelector",family="dimension")
C("date-tile.radius","radius.role.control","Ch05 §7.11",comp="DateSelector",family="radius")
C("time-slot.min-height","size.40","Ch05 §7.12",css="--time-slot-min-height",comp="TimeSlots",family="dimension")
C("time-slot.radius","radius.role.control","Ch05 §7.12",css="--time-slot-radius",comp="TimeSlots",family="radius")
C("time-slot.gap","space.inline","Ch05 §7.12",css="--time-slot-gap",comp="TimeSlots",family="spacing")
C("badge.min-size","size.16","Ch05 §12",css="--badge-min-size",comp="StatusIndicator",family="dimension")
C("card.radius","radius.role.container","Ch05 §12",css="--card-radius",comp="BookingCard",family="radius")
C("card.padding","space.16","Ch05 §12",css="--card-padding",comp="BookingCard",family="spacing")
C("card.elevation","elevation.flat","Ch05 §12",css="--card-shadow",comp="BookingCard",family="elevation")
C("list-row.min-height","size.48","Ch05 §12 (Ch04 48–56)",css="--list-row-min-height",comp="SettingsRow",family="dimension")
C("list-row.padding-block","space.12","Ch05 §12",css="--list-row-padding-block",comp="SettingsRow",family="spacing")
C("service-row.min-height","size.64","Ch05 §5.5 (64–80)",css="--service-row-min-height",comp="ServiceRow",family="dimension",max="size.80")
C("service-row.padding-block","space.12","Ch05 §5.5",comp="ServiceRow",family="spacing")
C("service-row.thumb","size.72","Ch05 §5.6 (72–80, radius 8)",comp="ServiceRow",family="dimension")
C("service-row.gap","space.inline","Ch05 §12",css="--service-row-gap",comp="ServiceRow",family="spacing")
C("service-row.action","size.32","Ch05 §7.13",css="--service-action-visual-size",comp="ServiceRow",family="dimension")
C("service-row.action-radius","radius.role.control-sm","Ch05 §7.13",comp="ServiceRow",family="radius")
C("salon.image-radius","radius.role.image","Ch05 §12",css="--salon-image-radius",comp="SalonDiscoveryCard",family="radius")
C("salon.image-ratio","aspect.listing","Ch02 §9.4",comp="SalonDiscoveryCard",family="image")
C("salon.grid-gap","space.12","Ch05 §12",css="--salon-grid-gap",comp="SalonDiscoveryCard",family="spacing")
C("salon.search-image","size.100","Ch05 §12 (96–112)",css="--salon-search-image-size",comp="SalonSearchResult",family="dimension")
C("specialist.row-min-height","size.64","Ch05 §12",css="--specialist-row-min-height",comp="SpecialistRow",family="dimension")
C("specialist.avatar","size.48","Ch05 §12",css="--specialist-avatar-size",comp="SpecialistRow",family="dimension")
for k, v in [("xs",12),("sm",16),("md",20),("lg",24),("xl",32),("display",48)]:
    C(f"icon.size.{k}",f"size.{v}","Ch05 §6.3",css=f"--icon-size-{k}",comp=None,family="icon")
SH="BottomSheet"
C("sheet.radius","radius.role.sheet","Ch05 §8.4 (top corners)",css="--sheet-radius",comp=SH,family="radius")
C("sheet.padding","space.16","Ch05 §8.4",css="--sheet-padding",comp=SH,family="spacing")
C("sheet.section-gap","space.section","Ch05 §12",css="--sheet-section-gap",comp=SH,family="spacing")
C("sheet.handle-width","size.32","Ch05 §8.4",css="--sheet-handle-width",comp=SH,family="dimension")
C("sheet.handle-height","size.4","Ch05 §8.4",css="--sheet-handle-height",comp=SH,family="dimension")
C("sheet.elevation","elevation.flat","Ch02 §8.3 (scrim separates)",comp=SH,family="elevation")
C("sheet.motion.enter","motion.sheet.enter","Ch07 §5.7",comp=SH,family="motion")
C("sheet.motion.exit","motion.sheet.exit","Ch07 §5.7",comp=SH,family="motion")
D="Dialog"
C("dialog.max-width","size.360","Ch05 §8.7",css="--modal-max-width",comp=D,family="dimension")
C("dialog.margin","space.24","Ch05 §8.7",css="--modal-screen-gap",comp=D,family="spacing")
C("dialog.padding","space.24","Ch05 §8.7",css="--modal-padding",comp=D,family="spacing")
C("dialog.radius","radius.role.dialog","Ch05 §8.7",css="--modal-radius",comp=D,family="radius")
C("dialog.elevation","elevation.dialog","Ch05 §8.7",comp=D,family="elevation")
C("dialog.motion.enter","motion.dialog.enter","Ch07 §5.8",comp=D,family="motion")
C("dialog.motion.exit","motion.dialog.exit","Ch07 §5.8",comp=D,family="motion")
P="Popover"
C("popover.min-width","size.180","Ch05 §8.9",comp=P,family="dimension")
C("popover.max-width","size.260","Ch05 §8.9",comp=P,family="dimension")
C("popover.radius","radius.role.container","Ch05 §8.9",css="--popover-radius",comp=P,family="radius")
C("popover.padding","space.8","Ch05 §12 (8–12)",css="--popover-padding",comp=P,family="spacing")
C("popover.row-min-height","size.44","Ch05 §8.9 (44–48)",comp=P,family="dimension")
C("popover.elevation","elevation.popover","Ch05 §12",css="--popover-elevation",comp=P,family="elevation")
C("toast.radius","radius.role.control","Ch05 §8.10",css="--toast-radius",comp="Toast",family="radius")
C("toast.padding-inline","space.16","Ch05 §8.10",comp="Toast",family="spacing")
C("toast.padding-block","space.12","Ch05 §8.10 (10–12)",comp="Toast",family="spacing",note="10 is off-scale; 12 used")
C("toast.duration","duration.display.toast","Ch05 §8.10",css="--toast-duration",comp="Toast",family="timing")
C("nav.bottom.height","size.60","Ch06 §8 baseline (56–64), plus safe area",css="--navigation-bottom-height",comp="BottomNav",family="dimension")
C("nav.bottom.icon","size.24","Ch05 §6.6",comp="BottomNav",family="icon")
C("nav.bottom.icon-label","space.nav.icon-label","Ch05 §6.6",comp="BottomNav",family="spacing")
C("nav.header.height","size.52","Ch06 baseline (48–56)",css="--navigation-header-height",comp="Header",family="dimension")
C("nav.header.icon","size.24","Ch06",comp="Header",family="icon")
C("skeleton.text-radius","radius.xs","Ch07 §14.2",comp="SystemStates",family="radius")
C("skeleton.text-height","size.12","Ch07 §14.2",comp="SystemStates",family="dimension")
C("skeleton.heading-height","size.20","Ch07 §14.2",comp="SystemStates",family="dimension")
C("progress.height","size.4","Ch07 §14.2",comp="SystemStates",family="dimension")
C("loading.delay","duration.display.loading-delay","Ch07 §14.2",comp="SystemStates",family="timing")
C("context.radius","radius.role.control","Ch05 §12",css="--context-radius",comp="PriceSummary",family="radius")
C("context.padding","space.12","Ch05 §12",css="--context-padding",comp="PriceSummary",family="spacing")

# ---------------- DECISIONS ----------------
DEC = [
 ("TK-D01","open","Ch04 still reads 'Proposed for approval'","All spacing, margin, grid, breakpoint, test-width and content-width tokens are provisional. Approved Ch05 consumes the 4–24 spacing values, but that does not approve the scale itself.","Confirm Ch04 as approved, then promote the provisional tokens in one change."),
 ("TK-D02","resolved","Standard button 40 vs 40–44","Ch05 CD-01 sets 40 and supersedes Ch04's 44. The Ch04 values 36 and 44 are kept as deprecated tokens only.","None. 40 is used."),
 ("TK-D03","open","Small button vertical padding 6","Ch05 §3.3 gives 6, which is not on the spacing scale. A secondary small button has 6+20+6 = 32 plus a 1px border on each side = 34, above its 32 height.","Treat heights as min-height with centred content, draw borders inset (box-shadow inset, as the Design Center already does), and do not tokenise vertical padding. Or add 6 to the spacing scale."),
 ("TK-D04","resolved","Motion 120 and 220 ms","120 is an explicit Ch07 §14.1 token (--motion-selection), kept as a named override and not rounded. 220 is only the top of the Ch07 §5.5 expand range; §14.1 sets expand to 200, so 220 is not tokenised.","None."),
 ("TK-D05","open","Scrim opacity 40%","Ch02 calls 0.40 an initial value to be checked (colour D-15).","Confirm 40% after a contrast check against real screens."),
 ("TK-D06","open","Layer numbers","No chapter gives z-index values. Order is taken from Ch05 §8.14 and the brief; the numbers 0/1/100/…/600 are a proposal.","Approve the order and numbers, or replace them with the app's existing values once the app is visible."),
 ("TK-D07","resolved","Brief's 'full' radius","Ch02 has two values: circle 50% (avatars, radio) and pill 9999px (toggle track only). No 'full' token is added. The Design Center card that uses 999px is flagged.","None."),
 ("TK-D08","open","Native units","Tokens are CSS px for the web reference. iOS pt and Android dp mapping waits for the app platform (same as T-D09).","Tell us the app stack."),
 ("TK-D09","resolved","Ch05 §8.15 motion ranges","Ch05 calls these indicative and hands motion to Ch07. Ch07 §5.7–5.8 values are used.","None."),
 ("TK-D10","open","Toast vertical padding 10–12 and checkbox check 14–16","Lower ends 10 and 14 are off-scale. The registry uses 12 and 16, which are inside the approved ranges.","Confirm the upper values."),
 ("TK-D11","resolved","Icon stroke 1.75 is unitless","SVG stroke-width uses viewBox units and must scale with the icon. Documented exception to 'no unitless CSS'. Grid columns and z-index are unitless by CSS definition.","None."),
]
