import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "shared" / "lib"))
from suse_parts import inline
OUT = "/Users/jerp/src/suse-tmm/hyperframe/santa-suse-observability/index.html"
MONO = 'font-family="SUSE Mono, ui-monospace, monospace" font-weight="500"'
SANS = 'font-family="SUSE, system-ui, sans-serif"'

# ---------- snow (same flurry as the Liz films)
NF = 110
def depth(i): return (i * 7) % 3
snow = "".join(f'<circle id="sn{i}" r="{[1.0,1.6,2.3][depth(i)]}" fill="#fff" opacity="{[0.30,0.45,0.65][depth(i)]}"/>' for i in range(NF))

# ---------- end card: floor, tree with lights, gifts (shared art)
TREE = ('<svg id="tree-svg" class="svg-full" width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg">'
        + inline("floor", wrap_id="xfloor", transform="translate(0 1012)", opacity=0)
        + '<g transform="translate(1650 1012)">'
        + inline("tree", prefix="x", wrap_id="tree", opacity=0)
        + inline("gifts", prefix="x", hide=["g0", "g1", "g2"])
        + '</g>'
        + '</svg>')

# ---------- Santa headshot (same construction as Sue's)
SANTA = ('<circle r="36" fill="#01564a" stroke="#90ebcd" stroke-width="1.6" />'
         '<path d="M-26 24.9 C-26 8 -14 5 0 5 C14 5 26 8 26 24.9 A36 36 0 0 1 -26 24.9 Z" fill="#30ba78" />'
         '<path d="M-9 5.2 C-5 9 5 9 9 5.2 L9 9 C4 12 -4 12 -9 9 Z" fill="#ffffff" />'
         '<rect x="-3.5" y="-3" width="7" height="12" rx="3" fill="#90ebcd" />'
         '<ellipse cx="0" cy="-12" rx="12" ry="14" fill="#90ebcd" />'
         '<path d="M-12.6 -9 C-13.5 6 -7 15 0 15 C7 15 13.5 6 12.6 -9 C9 -3.5 5 -5 0 -3.6 C-5 -5 -9 -3.5 -12.6 -9 Z" fill="#ffffff" />'
         '<circle cx="-4.2" cy="-10.5" r="1.4" fill="#0c322c" /><circle cx="4.2" cy="-10.5" r="1.4" fill="#0c322c" />'
         '<path d="M-14 -17 C-15 -36 5 -42 18 -33 C21 -30 19 -27 15 -27 L15 -17 Z" fill="#30ba78" />'
         '<rect x="-16" y="-21" width="32" height="8" rx="4" fill="#ffffff" />'
         '<circle cx="19" cy="-32" r="5" fill="#ffffff" />')


# ---------- dimmed snowy landscape we travel over (seamless: integer sine frequencies over the 1920 px period)
import math
LW = 1920
def hill_y(x, base, comps):
    return base - sum(a * math.sin(2 * math.pi * f * x / LW + ph) for a, f, ph in comps)
def hill_layer(lid, base, comps, opacity, trees):
    pts = [(x, hill_y(x, base, comps)) for x in range(0, LW + 1, 24)]
    d = "M" + " L".join(f"{x} {y:.1f}" for x, y in pts) + f" L{LW} 1080 L0 1080 Z"
    t = ""
    for tx, th in trees:
        ty = hill_y(tx, base, comps) + 6
        t += f'<path d="M{tx} {ty-th:.1f} L{tx+th*0.36:.1f} {ty-th*0.35:.1f} L{tx+th*0.2:.1f} {ty-th*0.35:.1f} L{tx+th*0.46:.1f} {ty:.1f} L{tx-th*0.46:.1f} {ty:.1f} L{tx-th*0.2:.1f} {ty-th*0.35:.1f} L{tx-th*0.36:.1f} {ty-th*0.35:.1f} Z" fill="#025937" opacity="0.55"/>'
    one = f'<path d="{d}" fill="#ffffff" opacity="{opacity}"/>' + t
    return f'<g id="{lid}"><g>{one}</g><g transform="translate({LW} 0)">{one}</g></g>'
land = (hill_layer("ls1", 770, [(26, 2, 0.5), (14, 5, 1.7)], 0.04, [(210, 40), (640, 34), (1010, 44), (1480, 36), (1790, 40)])
        + hill_layer("ls2", 862, [(34, 2, 2.2), (16, 4, 0.3)], 0.06, [(120, 62), (420, 54), (760, 70), (1130, 58), (1450, 66), (1760, 56)])
        + hill_layer("ls3", 962, [(40, 3, 1.0), (18, 7, 2.4)], 0.085, [(90, 96), (360, 80), (690, 104), (980, 84), (1290, 100), (1640, 90)]))
LSPEED = {"ls1": 10, "ls2": 22, "ls3": 44}

# ---------- timing (seconds)
TS = 5.8      # the dashboard clock starts rolling as soon as the UI fades in
TOUT = 13.4   # the outage starts (at the top)
TF = 32.0     # the pod is ready again
TEND = 35.2   # the dashboard is gone
MX0, SPD = 1088, 20          # time marker: x at TS, px per second (20 px = 1 minute of dashboard time)
MXF = lambda t: MX0 + (min(max(t, TS), TEND) - TS) * SPD
XO, XF = MXF(TOUT), MXF(TF)

# ---------- the Observability window (right of the Santa column)
WL, WR, WT, WB = 560, 1848, 196, 1030
NODES = [  # name, x, y, state
    ("sleigh", 740, 390, "prop"), ("autopilot", 740, 500, "prop"),
    ("route-planner", 740, 620, "prop"), ("reindeer", 970, 620, "ok"), ("weather-feed", 1200, 620, "ok"), ("compass-gps", 1430, 620, "ok"),
    ("route-cache", 740, 740, "crit"), ("telemetry", 970, 740, "ok"), ("forecast-db", 1200, 740, "ok"), ("gps-relay", 1430, 740, "ok"),
]
P = {n: (x, y) for n, x, y, s in NODES}
EDGES = [  # parent, child, on the chain
    ("sleigh", "autopilot", True),
    ("autopilot", "route-planner", True), ("autopilot", "reindeer", False), ("autopilot", "weather-feed", False), ("autopilot", "compass-gps", False),
    ("route-planner", "route-cache", True),
    ("reindeer", "telemetry", False), ("weather-feed", "forecast-db", False), ("compass-gps", "gps-relay", False),
]
CHAIN = ["route-cache", "route-planner", "autopilot", "sleigh"]
CHAIN_EDGES = {("route-planner", "route-cache"): 0, ("autopilot", "route-planner"): 1, ("sleigh", "autopilot"): 2}

def edge_d(a, b):
    (x1, y1), (x2, y2) = P[a], P[b]
    y1 += 34; y2 -= 36
    return f"M{x1} {y1} C{x1} {y1+36} {x2} {y2-36} {x2} {y2}"

edges = ""
for i, (a, b, ch) in enumerate(EDGES):
    d = edge_d(a, b)
    edges += f'<g id="eg{i}" data-layout-ignore><path d="{d}" fill="none" stroke="#bababa" stroke-width="2.2" stroke-dasharray="7 7" opacity="0.6" marker-end="url(#arr)"/>'
    if ch:
        edges += f'<path id="ec{CHAIN_EDGES[(a,b)]}" d="{d}" fill="none" stroke="#fe7c3f" stroke-width="4.5" opacity="0" marker-end="url(#arrp)"/>'
    edges += '</g>'

HALO = 'stroke="#01564a" stroke-width="11" stroke-linejoin="round" paint-order="stroke"'
nodes = ""
for n, x, y, s in NODES:
    nodes += f'<g id="ng-{n}" transform="translate({x} {y})">'
    if s == "crit":
        nodes += f'<rect id="nh-{n}" x="-46" y="-46" width="92" height="92" rx="20" fill="none" stroke="#fe7c3f" stroke-width="6" opacity="0"/>'
    nodes += '<rect x="-32" y="-32" width="64" height="64" rx="12" fill="#30ba78"/><circle r="11" fill="#0c322c" opacity="0.85"/><circle r="4.5" fill="#90ebcd"/>'
    if s in ("prop", "crit"):
        nodes += f'<rect id="no-{n}" x="-36" y="-36" width="72" height="72" rx="15" fill="none" stroke="#fe7c3f" stroke-width="6" opacity="0"/>'
    if s == "crit":
        nodes += f'<rect id="nf-{n}" x="-32" y="-32" width="64" height="64" rx="12" fill="#fe7c3f" opacity="0"/>'
        nodes += f'<g id="nb-{n}" opacity="0"><circle cx="32" cy="-32" r="17" fill="#0c322c" stroke="#fe7c3f" stroke-width="3.5"/><text x="32" y="-25" text-anchor="middle" {MONO} font-size="22" fill="#ffffff">1</text></g>'
    ly, fill = (-56, "#ffffff") if s == "crit" else (-48, "#bababa")
    nodes += f'<text x="0" y="{ly}" text-anchor="middle" {MONO} font-size="24" fill="{fill}" {HALO}>{n}</text></g>'

# tabs and filter
tabs = ""
for lab, dx, act in [("Overview", 28, False), ("Topology", 190, True), ("Events", 352, False), ("Metrics", 476, False)]:
    tabs += f'<text x="{WL+dx}" y="284" {MONO} font-size="26" fill="{"#90ebcd" if act else "#bababa"}">{lab}</text>'
tabs += f'<rect x="{WL+190}" y="296" width="124" height="4" rx="2" fill="#90ebcd"/>'
chip = (f'<rect x="{WR-30-350}" y="256" width="350" height="38" rx="19" fill="none" stroke="#bababa" stroke-width="2"/>'
        f'<text x="{WR-30-175}" y="283" text-anchor="middle" {MONO} font-size="24" fill="#bababa">Clusters: north-pole</text>')
BOLT = "M0 -13 L-8 3 L-1 3 L-3 13 L8 -4 L1 -4 Z"
tool = ""
for i, x in enumerate([1690, 1742, 1794]):
    tool += f'<rect x="{x}" y="318" width="44" height="44" rx="10" fill="#01564a" stroke="#bababa" stroke-width="2"/>'
    tool += f'<path d="{BOLT}" transform="translate({x+22} 340)" fill="none" stroke="#bababa" stroke-width="2.2" stroke-linejoin="round"/>'
tool += '<rect id="tb2on" x="1794" y="318" width="44" height="44" rx="10" fill="#30ba78" opacity="0"/>'
tool += f'<path id="tb2bolt" d="{BOLT}" transform="translate(1816 340)" fill="#0c322c" stroke="#0c322c" stroke-width="2" stroke-linejoin="round" opacity="0"/>'

# time bar: the marker moves right while the film plays
TL, TR = 740, 1800
ticks = ""
for x, lab in [(800, "14:00"), (1000, "14:10"), (1200, "14:20"), (1400, "14:30"), (1600, "14:40")]:
    ticks += f'<text x="{x}" y="884" text-anchor="middle" {MONO} font-size="22" fill="#90ebcd">{lab}</text><line x1="{x}" y1="892" x2="{x}" y2="902" stroke="#bababa" stroke-width="2"/>'
EVX = [760 + i * 28 for i in range(37)]
bars = ""
for i, x in enumerate(EVX):
    h = 6 + ((i * 7) % 5) * 5
    bars += f'<rect id="ev{i}" x="{x}" y="{1004-h}" width="10" height="{h}" rx="2" fill="#90ebcd" opacity="0"/>'
OB = [(0, 44), (14, 30), (28, 54), (42, 26), (80, 38), (170, 30), (300, 36)]    # persimmon bars: things go wrong
for i, (dx, h) in enumerate(OB):
    bars += f'<rect id="eo{i}" x="{XO+dx:.1f}" y="{1004-h}" width="10" height="{h}" rx="2" fill="#fe7c3f" opacity="0"/>'
CHX = 1195   # the config change happened at 14:20 (the 14:20 tick is at x=1200); shown only after "Show last change"
bars += f'<rect id="ech" x="{CHX}" y="954" width="10" height="50" rx="2" fill="#ffffff" opacity="0"/>'
bars += (f'<g id="echt" opacity="0"><rect x="826" y="958" width="340" height="44" rx="22" fill="#ffffff"/>'
         f'<path d="M1164 970 L1164 990 L1184 980 Z" fill="#ffffff"/>'
         f'<text x="996" y="988" text-anchor="middle" {MONO} font-size="26" fill="#0c322c">Config change 14:20</text></g>')
bars += f'<rect id="ef" x="{XF:.1f}" y="{1004-46}" width="10" height="46" rx="2" fill="#30ba78" opacity="0"/>'
timebar = (
    f'<line x1="{WL+28}" y1="796" x2="{WR-28}" y2="796" stroke="#bababa" stroke-width="2" opacity="0.5"/>'
    f'<rect x="{WL+28}" y="808" width="190" height="40" rx="20" fill="none" stroke="#bababa" stroke-width="2"/>'
    f'<text x="{WL+28+95}" y="836" text-anchor="middle" {MONO} font-size="24" fill="#bababa">Last 1 hour</text>'
    f'<rect x="{WL+238}" y="808" width="250" height="40" rx="20" fill="none" stroke="#bababa" stroke-width="2"/>'
    f'<text id="clk" x="{WL+238+125}" y="836" text-anchor="middle" {MONO} font-size="24" fill="#bababa">Today, 14:18</text>'
    f'<text x="{WL+28}" y="916" {MONO} font-size="24" fill="#bababa">Health</text>'
    f'<rect id="hg1" x="{TL}" y="910" width="0" height="8" rx="4" fill="#30ba78"/>'
    f'<rect id="ho" x="{XO:.1f}" y="910" width="0" height="8" fill="#fe7c3f"/>'
    f'<rect id="hg2" x="{XF:.1f}" y="910" width="0" height="8" fill="#30ba78"/>'
    + ticks +
    f'<text x="{WL+28}" y="1000" {MONO} font-size="24" fill="#bababa">Events</text>' + bars +
    '<g id="mk"><line x1="0" y1="862" x2="0" y2="1004" stroke="#ffffff" stroke-width="2.5"/>'
    '<rect x="-42" y="834" width="84" height="28" rx="8" fill="#ffffff"/>'
    f'<text id="mk-t" x="0" y="855" text-anchor="middle" {MONO} font-size="22" fill="#0c322c">14:18</text></g>'
)

# detail card for the culprit
CL, CR = 920, 1830
rows = ""
for i, (lab, bad) in enumerate([("Pod ready state", True), ("Restarts for containers", True), ("Pod waiting state", True), ("OOM killed", False)]):
    cy = 532 + i * 36
    rows += f'<circle cx="{CL+42}" cy="{cy}" r="7" fill="#30ba78"/>'
    rows += f'<text x="{CL+64}" y="{cy+8}" {MONO} font-size="24" fill="#ffffff">{lab}</text>'
    rows += f'<rect x="1480" y="{cy-4}" width="320" height="8" rx="4" fill="#30ba78"/>'
    if bad:
        rows += f'<circle id="cd{i}" cx="{CL+42}" cy="{cy}" r="7" fill="#fe7c3f"/>'
        rows += f'<rect id="cs{i}" x="{1600+i*16}" y="{cy-4}" width="{200-i*16}" height="8" rx="4" fill="#fe7c3f"/>'
card = f'''
        <g id="card" opacity="0">
          <rect x="{CL}" y="372" width="{CR-CL}" height="394" rx="22" fill="#025937" stroke="#90ebcd" stroke-width="3"/>
          <text x="{CL+34}" y="428" {SANS} font-weight="500" font-size="38" fill="#ffffff">route-cache</text>
          <text x="{CL+262}" y="428" {MONO} font-size="24" fill="#bababa">(pod)</text>
          <rect id="pill-c" x="1660" y="396" width="140" height="40" rx="20" fill="none" stroke="#fe7c3f" stroke-width="3"/>
          <text id="pill-ct" x="1730" y="424" text-anchor="middle" {MONO} font-size="24" fill="#fe7c3f">Critical</text>
          <rect id="pill-k" x="1660" y="396" width="140" height="40" rx="20" fill="#30ba78" opacity="0"/>
          <text id="pill-kt" x="1730" y="424" text-anchor="middle" {MONO} font-size="24" fill="#0c322c" opacity="0">Clear</text>
          <line x1="{CL+34}" y1="452" x2="1796" y2="452" stroke="#90ebcd" stroke-width="2" opacity="0.45"/>
          <text x="{CL+34}" y="490" {SANS} font-weight="500" font-size="30" fill="#ffffff">Monitors</text>
          <text id="unh-a" x="1796" y="489" text-anchor="end" {MONO} font-size="24" fill="#fe7c3f">3 / 4 unhealthy</text>
          <text id="unh-b" x="1796" y="489" text-anchor="end" {MONO} font-size="24" fill="#30ba78" opacity="0">All clear</text>
          {rows}
          <g id="lcb"><rect id="lcb-r" x="{CL+34}" y="672" width="270" height="46" rx="23" fill="none" stroke="#90ebcd" stroke-width="2.5"/>
            <text x="{CL+34+135}" y="703" text-anchor="middle" {MONO} font-size="24" fill="#90ebcd">Show last change</text></g>
          <g id="lc" opacity="0">
            <rect x="{CL+34}" y="662" width="{1796-CL-34}" height="94" rx="14" fill="#0c322c" stroke="#bababa" stroke-width="2"/>
            <text x="{CL+54}" y="688" {MONO} font-size="22" fill="#bababa">Last change: config edited, 14:20</text>
            <text id="lc-ok" x="1776" y="688" text-anchor="end" {MONO} font-size="22" fill="#30ba78" opacity="0">Rolled back</text>
            <text x="{CL+54}" y="718" {MONO} font-size="26" fill="#bababa">-  eviction: lru</text>
            <text id="lc-bad" x="{CL+54}" y="746" {MONO} font-size="26" fill="#fe7c3f">+  eviction: lur</text>
            <text id="lc-good" x="{CL+54}" y="746" {MONO} font-size="26" fill="#30ba78" opacity="0">+  eviction: lru</text>
          </g>
        </g>'''

DASH = f'''
        <svg id="dash-svg" class="svg-full" width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg" data-layout-allow-overlap>
          <defs>
            <marker id="arr" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" orient="auto"><path d="M1 1 L9 5 L1 9" fill="none" stroke="#bababa" stroke-width="1.6"/></marker>
            <marker id="arrp" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="9" markerHeight="9" orient="auto"><path d="M1 1 L9 5 L1 9" fill="none" stroke="#fe7c3f" stroke-width="1.8"/></marker>
          </defs>
          <g id="dash" opacity="0">
            <rect x="{WL}" y="{WT}" width="{WR-WL}" height="{WB-WT}" rx="22" fill="#01564a" stroke="#bababa" stroke-width="4"/>
            <line x1="{WL}" y1="248" x2="{WR}" y2="248" stroke="#bababa" stroke-width="3"/>
            <circle cx="{WL+28}" cy="222" r="7" fill="#bababa"/><circle cx="{WL+54}" cy="222" r="7" fill="#bababa"/><circle cx="{WL+80}" cy="222" r="7" fill="#bababa"/>
            <text x="{WL+114}" y="232" {MONO} font-size="29" fill="#bababa">SUSE Observability</text>
            {tabs}{chip}
            <line x1="{WL}" y1="302" x2="{WR}" y2="302" stroke="#bababa" stroke-width="2" opacity="0.5"/>
            {tool}
            {edges}{nodes}
            {timebar}{card}
          </g>
        </svg>'''

CO = [
    ("co1", "All green so far."),
    ("co2", "Wait. The sleigh has a problem."),
    ("co3", "Show me the cause."),
    ("co4", "It all leads to one cache."),
    ("co5", "What changed?"),
    ("co6", "A typo in the config."),
    ("co7", "Roll it back."),
    ("co8", "Green again. Good."),
]
callouts = "".join(f'''
        <div class="co" id="{i}" style="opacity:0" data-layout-allow-overlap><span class="ln" id="{i}-tx">{t}</span></div>''' for i, t in CO)

CSS = '''
      @font-face { font-family: "SUSE"; src: url("assets/fonts/SUSE-wght.ttf") format("truetype"); font-weight: 100 800; font-style: normal; }
      @font-face { font-family: "SUSE Mono"; src: url("assets/fonts/SUSEMono-wght.ttf") format("truetype"); font-weight: 100 800; font-style: normal; }
      :root { --pine: #0c322c; --jungle: #30ba78; --jungle2: #025937; --pine2: #01564a; --mint: #90ebcd; --persimmon: #fe7c3f; --fog6: #bababa; --white: #ffffff; }
      * { margin: 0; padding: 0; box-sizing: border-box; }
      html, body { width: 1920px; height: 1080px; overflow: hidden; background: var(--pine); }
      #root { position: relative; width: 100%; height: 100%; overflow: hidden; background: var(--pine); font-family: "SUSE", system-ui, sans-serif; color: var(--white); text-align: left; }
      .clip { position: absolute; inset: 0; }
      .mono { font-family: "SUSE Mono", ui-monospace, monospace; font-weight: 500; }
      .block { position: absolute; left: 72px; display: block; }
      .svg-full { position: absolute; left: 0; top: 0; display: block; }
      .logo { position: absolute; left: 1488px; top: 35px; width: 400px; height: 133px; display: block; }
      .step-label { top: 80px; width: 1300px; font-size: 56px; font-weight: 500; line-height: 1.15; color: var(--fog6); }
      .tw-caret { display: inline-block; width: 0; height: 1em; position: relative; }
      .tw-caret::after { content: ""; position: absolute; left: 3px; top: 0.1em; width: 4px; height: 0.85em; background: var(--mint); }
      .ln { display: block; }
      .hl { color: var(--persimmon); }
      .co { position: absolute; left: 72px; bottom: 440px; width: 468px; padding: 26px 32px 30px; border-radius: 24px; background: var(--jungle2); box-shadow: 0 26px 60px rgba(0,0,0,.32), 0 4px 12px rgba(0,0,0,.18); }
      .co::after { content: ""; position: absolute; left: 150px; bottom: -56px; width: 0; height: 0; border-left: 26px solid transparent; border-right: 26px solid transparent; border-top: 58px solid var(--jungle2); }
      .co .ln { font-size: 38px; font-weight: 400; line-height: 1.3; color: var(--white); text-wrap: balance; }
      .co .ln + .ln { margin-top: 18px; }
      #cursor { position: absolute; left: 0; top: 0; width: 56px; height: 56px; opacity: 0; }
      .end-h { font-size: 112px; font-weight: 500; line-height: 1.04; letter-spacing: -0.015em; }
      .end-sub { font-size: 52px; font-weight: 400; line-height: 1.22; color: var(--mint); }
'''

BODY = f'''
    <div id="root" data-composition-id="main" data-start="0" data-duration="__LEN__" data-width="1920" data-height="1080">

      <section id="land-clip" class="clip" data-start="0" data-duration="__STORY__" data-track-index="0" data-layout-allow-overlap data-layout-allow-overflow>
        <svg id="land-svg" class="svg-full" width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg"><g id="land" opacity="0">{land}</g></svg>
      </section>

      <section id="snow-clip" class="clip" data-start="0" data-duration="__LEN__" data-track-index="1" data-layout-allow-overlap data-layout-allow-overflow>
        <svg class="svg-full" width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg">{snow}</svg>
      </section>

      <section id="story" class="clip" data-start="0" data-duration="__STORY__" data-track-index="3">
        <div class="block step-label" id="h1">Getting ready for the big night...</div>
        <div class="block step-label" id="h2" style="opacity:0">From symptom to cause in <span class="hl">SUSE Observability</span></div>
        <div class="co" id="co0" style="opacity:0; width:660px" data-layout-allow-overlap><span class="ln" id="t1">Time to <span style="white-space:nowrap">test-drive</span> the sleigh.</span><span class="ln" id="t2">Are all systems operational?</span></div>
        <svg id="santa-svg" class="svg-full" width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg"><g transform="translate(306 810)"><g id="santa" opacity="0"><g transform="scale(2.4)">{SANTA}</g><text x="0" y="132" text-anchor="middle" font-family="SUSE Mono, ui-monospace, monospace" font-weight="500" font-size="29" fill="#90ebcd">Santa</text></g></g></svg>
        {DASH}
        {callouts}
        <svg id="cursor" viewBox="0 0 56 56" xmlns="http://www.w3.org/2000/svg" data-layout-ignore><path d="M10 6 L10 44 L21 34 L29 50 L36 47 L28 31 L43 31 Z" fill="#ffffff" stroke="#0c322c" stroke-width="3" stroke-linejoin="round"/></svg>
      </section>

      <section id="end" class="clip" data-hold data-start="__END__" data-duration="__ENDD__" data-track-index="3">
        {TREE}
        <div class="block end-h" id="e-h1" style="top: 300px; width: 1300px">Ready for</div>
        <div class="block end-h" id="e-h2" style="top: 428px; width: 1300px">the big night.</div>
        <div class="block end-sub" id="e-sub" style="top: 610px; width: 1400px">Spot the cause before the sleigh does.</div>
        <div class="block mono" id="e-cta" style="top: 694px; width: 1300px; font-size: 38px; color: var(--fog6)">SUSE Observability</div>
        <svg id="e-santa" width="170" height="170" viewBox="-38 -38 76 76" xmlns="http://www.w3.org/2000/svg" style="position:absolute; left:72px; top:790px; opacity:0">{SANTA}</svg>
        <div id="e-santa-cap" class="mono" style="position:absolute; left:72px; top:968px; width:170px; text-align:center; font-size:32px; color: var(--mint); opacity:0">Santa</div>
      </section>

      <section id="logo-clip" class="clip" data-start="0" data-duration="__LEN__" data-track-index="4">
        <img class="logo" id="logo" src="assets/SUSE_Logo-hor_L_Green-White-neg_sRGB.svg" alt="SUSE" />
      </section>

      <audio id="music" src="assets/175_full_expect-the-unexpected_0154.wav" data-start="0" data-duration="__LEN__" data-media-start="14" data-track-index="10" data-volume="0.7" data-fade-in="1.5" data-fade-out="4"></audio>
    </div>
'''

JS = '''
      (function () {
        const tl = gsap.timeline({ paused: true });
        const $ = (id) => document.getElementById(id);
        const fadeUp = (sel, at, dist) => tl.fromTo(sel, { opacity: 0, y: dist == null ? 28 : dist }, { opacity: 1, y: 0, duration: 0.6, ease: "power3.out" }, at);
        const fadeOut = (sel, at) => tl.fromTo(sel, { opacity: 1 }, { opacity: 0, duration: 0.5, ease: "power2.in", immediateRender: false }, at);
        const show = (sel, at, d) => tl.fromTo(sel, { opacity: 0 }, { opacity: 1, duration: d || 0.5, ease: "power2.out" }, at);
        const hide = (sel, at, d) => tl.fromTo(sel, { opacity: 1 }, { opacity: 0, duration: d || 0.5, ease: "power2.inOut", immediateRender: false }, at);
        const typers = [];
        const initTyper = (id, t0, cps) => {
          const host = $(id), chars = [];
          const walk = (node) => Array.from(node.childNodes).forEach((n) => {
            if (n.nodeType === 3) {
              const frag = document.createDocumentFragment();
              for (const ch of n.textContent) { const sp = document.createElement("span"); sp.textContent = ch; frag.appendChild(sp); chars.push(sp); }
              n.replaceWith(frag);
            } else if (n.nodeType === 1) walk(n);
          });
          walk(host);
          const caret = document.createElement("span"); caret.className = "tw-caret";
          typers.push({ chars, caret, t0, cps, last: -1 });
        };
        const say = (id, at, hold) => { fadeUp("#" + id, at, 16); initTyper(id + "-tx", at + 0.25, 42); fadeOut("#" + id, at + hold); };
        const runTypers = (t) => typers.forEach((ty) => {
          const len = ty.chars.length, n = Math.max(0, Math.min(len, Math.floor((t - ty.t0) * ty.cps)));
          if (n !== ty.last) {
            ty.chars.forEach((c, i) => (c.style.opacity = i < n ? "1" : "0"));
            if (n < len) ty.chars[n].before(ty.caret); else ty.chars[len - 1].after(ty.caret);
            ty.last = n;
          }
          ty.caret.style.opacity = t >= ty.t0 && t < ty.t0 + len / ty.cps ? "1" : "0";
        });
        const TS = __TS__, TOUT = __TOUT__, TF = __TF__, TEND = __TEND__, MX0 = __MX0__, SPD = __SPD__;
        const MARK = (t) => MX0 + (Math.min(Math.max(t, TS), TEND) - TS) * SPD;   // the time marker moves right while the film plays
        const XO = MARK(TOUT), XF = MARK(TF), TL = __TL__;
        const EVX = __EVX__, EO = __EO__;
        const LAND = __LAND__;
        const NON_CHAIN = __NONCHAIN__;
        const NON_EDGES = __NONEDGES__;

        // ---- scene 1 (0-8): Santa asks for the dry run; the dashboard fades in on the right
        tl.fromTo("#land", { opacity: 0 }, { opacity: 1, duration: 1.4, ease: "power2.out" }, 0);   // the dimmed landscape we travel over
        tl.fromTo("#land", { opacity: 1 }, { opacity: 0, duration: 1.2, ease: "power2.inOut", immediateRender: false }, 7.6);
        initTyper("h1", 0.4, 24);
        tl.fromTo("#santa", { opacity: 0, y: 50 }, { opacity: 1, y: 0, duration: 0.7, ease: "back.out(1.8)" }, 0.8);
        fadeUp("#co0", 1.6, 24);
        initTyper("t1", 2.2, 42);
        initTyper("t2", 3.9, 42);
        fadeUp("#dash", 5.8, 24);
        fadeOut("#co0", 5.3); fadeOut("#h1", 7.6);

        // ---- scene 2 (8.4-17.4): all green, then the outage shows at the top and percolates down
        tl.fromTo("#h2", { opacity: 0 }, { opacity: 1, duration: 0.1 }, 8.4);
        initTyper("h2", 8.4, 24);
        say("co1", 7.0, 2.2);
        
        show("#no-sleigh", TOUT);
        show("#ec2", TOUT + 0.7); show("#no-autopilot", TOUT + 1.1);
        show("#ec1", TOUT + 1.8); show("#no-route-planner", TOUT + 2.2);
        show("#ec0", TOUT + 2.9);
        show("#nf-route-cache", TOUT + 3.3); show("#no-route-cache", TOUT + 3.3); show("#nh-route-cache", TOUT + 3.3, 0.7); show("#nb-route-cache", TOUT + 3.5);
        say("co2", 14.0, 3.4);

        // ---- scene 3 (17.8-25): the root-cause view isolates the chain
        say("co3", 17.9, 3.5);
        tl.fromTo("#cursor", { opacity: 0, x: 1500, y: 520 }, { opacity: 1, x: 1808, y: 334, duration: 1.2, ease: "power2.inOut" }, 18.6);
        tl.fromTo("#tb2on", { opacity: 0 }, { opacity: 1, duration: 0.25 }, 20.2);
        tl.fromTo("#tb2bolt", { opacity: 0 }, { opacity: 1, duration: 0.25 }, 20.2);
        tl.fromTo("#cursor", { opacity: 1 }, { opacity: 0, duration: 0.4, immediateRender: false }, 20.9);
        NON_CHAIN.forEach((n) => tl.fromTo("#ng-" + n, { opacity: 1 }, { opacity: 0.14, duration: 0.9, ease: "power2.inOut", immediateRender: false }, 20.5));
        NON_EDGES.forEach((i) => tl.fromTo("#eg" + i, { opacity: 1 }, { opacity: 0.1, duration: 0.9, ease: "power2.inOut", immediateRender: false }, 20.5));
        say("co4", 21.8, 3.0);

        // ---- scene 4 (25-35): details, "Show last change", the typo, the roll-back
        fadeUp("#card", 25.2, 24);
        say("co5", 25.8, 2.6);
        tl.fromTo("#cursor", { opacity: 0, x: 1300, y: 600 }, { opacity: 1, x: 1056, y: 686, duration: 1.0, ease: "power2.inOut" }, 26.2);
        tl.fromTo("#lcb-r", { attr: { fill: "rgba(144,235,205,0)" } }, { attr: { fill: "rgba(144,235,205,0.45)" }, duration: 0.15, yoyo: true, repeat: 1, immediateRender: false }, 27.5);
        tl.fromTo("#cursor", { opacity: 1 }, { opacity: 0, duration: 0.4, immediateRender: false }, 27.9);
        hide("#lcb", 27.8, 0.3); show("#lc", 28.1, 0.5); show("#ech", 28.2, 0.4); show("#echt", 28.2, 0.5);   // the change shows once the diff is opened
        say("co6", 28.6, 1.9);
        say("co7", 30.6, 1.8);
        // the roll-back: the line is restored, the pod starts, the monitors clear
        hide("#lc-bad", 31.2, 0.4); show("#lc-good", 31.4, 0.5); show("#lc-ok", 31.6, 0.5);
        [0, 1, 2].forEach((i, k) => { hide("#cd" + i, 31.8 + 0.2 * k, 0.5); hide("#cs" + i, 31.8 + 0.2 * k, 0.5); });
        tl.fromTo("#pill-c", { opacity: 1 }, { opacity: 0, duration: 0.4, immediateRender: false }, 32.0); hide("#pill-ct", 32.0, 0.4);
        show("#pill-k", 32.2, 0.5); show("#pill-kt", 32.2, 0.5);
        hide("#unh-a", 32.0, 0.4); show("#unh-b", 32.2, 0.5);
        // the chain clears from the cause back up to the sleigh; the rest of the view returns
        hide("#nf-route-cache", 32.0); hide("#no-route-cache", 32.0); hide("#nh-route-cache", 32.0); hide("#nb-route-cache", 32.0);
        hide("#ec0", 32.4); hide("#no-route-planner", 32.6);
        hide("#ec1", 33.0); hide("#no-autopilot", 33.2);
        hide("#ec2", 33.6); hide("#no-sleigh", 33.8);
        NON_CHAIN.forEach((n) => tl.to("#ng-" + n, { opacity: 1, duration: 0.8, ease: "power2.inOut" }, 32.0));
        NON_EDGES.forEach((i) => tl.to("#eg" + i, { opacity: 1, duration: 0.8, ease: "power2.inOut" }, 32.0));
        tl.to("#tb2on", { opacity: 0, duration: 0.3 }, 32.0); tl.to("#tb2bolt", { opacity: 0, duration: 0.3 }, 32.0);
        say("co8", 32.6, 2.4);
        fadeOut("#dash", TEND - 0.2); fadeOut("#h2", TEND - 0.2); fadeOut("#santa", TEND - 0.2);

        // ---- end card
        fadeUp("#e-h1", __END__ + 0.6);
        fadeUp("#e-h2", __END__ + 1.6);
        fadeUp("#e-sub", __END__ + 3.0);
        fadeUp("#e-cta", __END__ + 3.8, 14);
        tl.fromTo("#e-santa", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.7, ease: "back.out(1.8)" }, __END__ + 4.6);
        fadeUp("#e-santa-cap", __END__ + 5.0, 12);
        tl.fromTo("#xfloor", { opacity: 0 }, { opacity: 0.09, duration: 1.0, ease: "power2.out" }, __END__ + 0.2);
        tl.fromTo("#tree", { opacity: 0 }, { opacity: 1, duration: 1.0, ease: "power2.out" }, __END__ + 0.4);
        [0, 1, 2].forEach((i) => fadeUp("#xg" + i, __END__ + 4.8 + 0.4 * i, 20));
        const XL = 15, XLT = Array.from({ length: XL }, (_, i) => __END__ + 1.2 + 0.22 * i);

        // snow flurry and the dashboard clock: pure functions of t
        const NF = 110, flakes = Array.from({ length: NF }, (_, i) => $("sn" + i));
        function render(t) {
          const wind = 150 * (1 - Math.cos(0.35 * t)) + 36 * Math.sin(0.9 * t + 1) - 36 * Math.sin(1);
          flakes.forEach((f, i) => {
            const d = (i * 7) % 3, k = [0.45, 0.8, 1.25][d];
            const x0 = (i * 211) % 1920, y0 = (i * 397) % 1100, sp = [26, 44, 70][d] + ((i * 17) % 14), sw = (10 + ((i * 7) % 18)) * k;
            f.setAttribute("cx", ((((x0 + wind * k + sw * Math.sin(0.9 * t + i * 1.3) + 40) % 1960) + 1960) % 1960 - 20).toFixed(1));
            f.setAttribute("cy", ((((y0 + sp * t + 9 * Math.sin(1.7 * t + i)) % 1100) + 1100) % 1100 - 20).toFixed(1));
          });
          if (t < 9) LAND.forEach(([id, sp]) => $(id).setAttribute("transform", "translate(" + (-((sp * t) % 1920)).toFixed(1) + " 0)"));
          $("nh-route-cache").setAttribute("stroke-width", (5 + 3 * Math.sin(3.2 * t)).toFixed(2));
          const m = MARK(t);
          $("hg1").setAttribute("width", Math.max(0, Math.min(m, XO) - TL).toFixed(1));
          $("ho").setAttribute("width", Math.max(0, Math.min(m, XF) - XO).toFixed(1));
          $("hg2").setAttribute("width", Math.max(0, m - XF).toFixed(1));
          $("mk").setAttribute("transform", "translate(" + m.toFixed(1) + " 0)");
          const mins = 14 * 60 + (m - 800) / 20, hh = Math.floor(mins / 60), mm = Math.floor(mins % 60);
          const hm = hh + ":" + (mm < 10 ? "0" : "") + mm;
          $("mk-t").textContent = hm; $("clk").textContent = "Today, " + hm;
          EVX.forEach((x, i) => $("ev" + i).setAttribute("opacity", x <= m ? 0.55 : 0));
          EO.forEach((x, i) => $("eo" + i).setAttribute("opacity", x <= m ? 1 : 0));
          $("ef").setAttribute("opacity", XF <= m ? 1 : 0);
          for (let i = 0; i < XL; i++) {
            const on = t >= XLT[i], k = Math.min(1, Math.max(0, (t - XLT[i]) / 0.5)), tw = 0.75 + 0.25 * Math.sin(2.2 * t + i * 1.7);
            $("xlc" + i).setAttribute("fill", on ? (i % 2 ? "#ffffff" : "#90ebcd") : "#01564a");
            $("xlg" + i).setAttribute("opacity", (on ? 0.34 * tw * k : 0).toFixed(3));
          }
          const sk = Math.min(1, Math.max(0, (t - (XLT[XL - 1] + 0.3)) / 0.6));
          $("xstar").setAttribute("opacity", (0.35 + 0.65 * sk).toFixed(3));
          $("xstar-glow").setAttribute("opacity", (0.3 * sk * (0.8 + 0.2 * Math.sin(2.6 * t))).toFixed(3));
          runTypers(t);
        }
        const proxy = { t: 0 };
        tl.fromTo(proxy, { t: 0 }, { t: __LEN__, duration: __LEN__, ease: "none", onUpdate: () => render(proxy.t) }, 0);
        render(0);
        window.__timelines = window.__timelines || {};
        window.__timelines["main"] = tl;
      })();
'''
STORY = 35.2; END = 35.6; LEN = 45.0
non_chain = [n for n, x, y, s in NODES if n not in CHAIN]
non_edges = [i for i, (a, b, ch) in enumerate(EDGES) if not ch]
subs = {"__LEN__": "45", "__STORY__": str(STORY), "__END__": str(END), "__ENDD__": str(LEN - END),
        "__LAND__": json.dumps(list(LSPEED.items())), "__NONCHAIN__": json.dumps(non_chain), "__NONEDGES__": json.dumps(non_edges),
        "__TS__": str(TS), "__TOUT__": str(TOUT), "__TF__": str(TF), "__TEND__": str(TEND), "__MX0__": str(MX0), "__SPD__": str(SPD),
        "__TL__": str(TL), "__EVX__": json.dumps(EVX), "__EO__": json.dumps([round(XO + dx, 1) for dx, h in OB])}
for k, v in subs.items():
    BODY = BODY.replace(k, v); JS = JS.replace(k, v)
html = ('<!doctype html>\n<html lang="en">\n  <head>\n    <meta charset="UTF-8" />\n    <meta name="viewport" content="width=1920, height=1080" />\n'
        '    <title>Santa SUSE Observability</title>\n    <script src="assets/vendor/gsap.min.js"></script>\n    <style>' + CSS + '    </style>\n  </head>\n  <body>'
        + BODY + '    <script>' + JS + '    </script>\n  </body>\n</html>\n')
open(OUT, "w").write(html)
print("ok", len(html))
