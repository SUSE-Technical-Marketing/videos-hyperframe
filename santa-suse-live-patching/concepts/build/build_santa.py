import json, math, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "shared" / "lib"))
from suse_parts import inline, snow as make_snow
OUT = "/Users/jerp/src/suse-tmm/hyperframe/santa-suse-live-patching/index.html"
MONO = 'font-family="SUSE Mono, ui-monospace, monospace" font-weight="500"'

# Santa checks his reindeer before the big night: some need a patch. SUSE Multi Linux Manager shows pending / patched in one place. Santa only.
NF = 110
snow = make_snow(NF)
SANTA = inline("santa")

from suse_parts import landscape, LAND_SPEED
land = landscape()
# First-person cockpit: the landscape slides past below the windshield; the dashboard sits in front: map, status display, knobs, lights.
MAPX, MAPY, MAPW, MAPH = 600, 690, 410, 270              # map display bezel
STX, STY, STW, STH = 1040, 690, 570, 270                 # status display bezel
RR = STX + STW - 36                                       # right edge of the status pills
GX, KX = 1744, (1690, 1800)                               # gauge centre x, knob centres x


def pill(i, x_right, y, w, fill, txt, op):
    return (f'<g id="{i}" opacity="{op}"><rect x="{x_right - w}" y="{y}" width="{w}" height="40" rx="20" fill="{fill}"/>'
            f'<text x="{x_right - w / 2}" y="{y + 28}" text-anchor="middle" {MONO} font-size="22" fill="#0c322c">{txt}</text></g>')


def knob(cx, cy, r, gid):
    ticks = "".join(f'<line x1="{cx + (r + 6) * math.sin(math.radians(a)):.1f}" y1="{cy - (r + 6) * math.cos(math.radians(a)):.1f}" x2="{cx + (r + 12) * math.sin(math.radians(a)):.1f}" y2="{cy - (r + 12) * math.cos(math.radians(a)):.1f}" stroke="#90ebcd" stroke-width="3" stroke-linecap="round" opacity="0.7"/>' for a in range(-120, 121, 40))
    return (ticks + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#0c322c" stroke="#90ebcd" stroke-width="4"/><circle cx="{cx}" cy="{cy}" r="{r - 9}" fill="#01564a" stroke="#90ebcd" stroke-opacity="0.5" stroke-width="2"/>'
            f'<g id="{gid}"><g transform="translate({cx} {cy})"><g id="{gid}-r"><line x1="0" y1="0" x2="0" y2="{-(r - 6)}" stroke="#ffffff" stroke-width="5" stroke-linecap="round"/></g></g></g>')


# map: grid, the route and the sleigh marker (moved by render())
grid = "".join(f'<line x1="{MAPX + 24 + k * 50}" y1="{MAPY + 56}" x2="{MAPX + 24 + k * 50}" y2="{MAPY + MAPH - 24}" stroke="#90ebcd" stroke-opacity="0.18" stroke-width="2"/>' for k in range(8)) + \
       "".join(f'<line x1="{MAPX + 24}" y1="{MAPY + 56 + k * 50}" x2="{MAPX + MAPW - 24}" y2="{MAPY + 56 + k * 50}" stroke="#90ebcd" stroke-opacity="0.18" stroke-width="2"/>' for k in range(5))
ROUTE = f"M {MAPX+50} {MAPY+230} C {MAPX+110} {MAPY+130} {MAPX+170} {MAPY+210} {MAPX+230} {MAPY+130} S {MAPX+330} {MAPY+90} {MAPX+370} {MAPY+110}"
MAP = (f'<rect x="{MAPX}" y="{MAPY}" width="{MAPW}" height="{MAPH}" rx="26" fill="#0c322c" stroke="#90ebcd" stroke-width="4"/>'
       f'<rect x="{MAPX + 14}" y="{MAPY + 14}" width="{MAPW - 28}" height="{MAPH - 28}" rx="16" fill="#01564a"/>'
       f'<text x="{MAPX + 30}" y="{MAPY + 46}" {MONO} font-size="22" fill="#90ebcd">route</text>' + grid +
       f'<path id="route" d="{ROUTE}" fill="none" stroke="#90ebcd" stroke-width="4" stroke-dasharray="4 12" stroke-linecap="round" opacity="0.7"/>'
       f'<circle cx="{MAPX + 370}" cy="{MAPY + 110}" r="9" fill="#ffffff"/>'
       f'<g id="mk"><circle id="mk-p" r="16" fill="#90ebcd" opacity="0.3"/><path d="M0 -12 L9 9 L0 4 L-9 9 Z" fill="#ffffff" stroke="#0c322c" stroke-width="2" stroke-linejoin="round"/></g>')

# status display: Kernel and Sleigh rows, a thin progress bar, the master lamp
BARX, BARW = STX + 36, STW - 72
STATUS = (f'<rect x="{STX}" y="{STY}" width="{STW}" height="{STH}" rx="26" fill="#0c322c" stroke="#90ebcd" stroke-width="4"/>'
          f'<rect x="{STX + 14}" y="{STY + 14}" width="{STW - 28}" height="{STH - 28}" rx="16" fill="#025937"/>'
          f'<text x="{STX + 36}" y="{STY + 56}" {MONO} font-size="22" fill="#90ebcd">sleigh status</text>'
          f'<circle id="master" cx="{STX + STW - 46}" cy="{STY + 46}" r="13" fill="#30ba78"/><circle id="master-g" cx="{STX + STW - 46}" cy="{STY + 46}" r="22" fill="#30ba78" opacity="0.3"/>'
          f'<text x="{STX + 36}" y="{STY + 130}" {MONO} font-size="30" fill="#ffffff">Kernel</text>'
          + pill("pk-run", RR, STY + 98, 170, "#30ba78", "running", 1)
          + pill("pk-fix", RR, STY + 98, 340, "#fe7c3f", "critical fix available", 0)
          + pill("pk-ok", RR, STY + 98, 170, "#30ba78", "patched", 0) +
          f'<rect x="{BARX}" y="{STY + 152}" width="{BARW}" height="10" rx="5" fill="#01564a"/><rect id="bar" x="{BARX}" y="{STY + 152}" width="0" height="10" rx="5" fill="#90ebcd"/>'
          f'<text x="{STX + 36}" y="{STY + 226}" {MONO} font-size="30" fill="#ffffff">Sleigh</text>'
          + pill("ps-fly", RR, STY + 194, 170, "#30ba78", "flying", 1))

# gauge, knobs, lamps and switches on the right
def arc(a0, a1, r, col, w=7):
    x0, y0 = GX + r * math.sin(math.radians(a0)), 790 - r * math.cos(math.radians(a0))
    x1, y1 = GX + r * math.sin(math.radians(a1)), 790 - r * math.cos(math.radians(a1))
    return f'<path d="M {x0:.1f} {y0:.1f} A {r} {r} 0 0 1 {x1:.1f} {y1:.1f}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>'


gauge = (arc(-84, 8, 62, "#30ba78") + arc(14, 46, 62, "#90ebcd") + arc(52, 84, 62, "#fe7c3f")
         + "".join(f'<line x1="{GX + 50 * math.sin(math.radians(a)):.1f}" y1="{790 - 50 * math.cos(math.radians(a)):.1f}" x2="{GX + 56 * math.sin(math.radians(a)):.1f}" y2="{790 - 56 * math.cos(math.radians(a)):.1f}" stroke="#90ebcd" stroke-width="3"/>' for a in range(-70, 71, 35))
         + f'<g transform="translate({GX} 790)"><g id="needle"><line x1="0" y1="0" x2="0" y2="-48" stroke="#ffffff" stroke-width="5" stroke-linecap="round"/></g></g><circle cx="{GX}" cy="790" r="9" fill="#0c322c" stroke="#90ebcd" stroke-width="3"/>')
lamps = "".join(f'<circle id="lp{k}" cx="{1660 + 42 * k}" cy="936" r="11" fill="#30ba78"/>' for k in range(5))
switches = "".join(f'<rect x="{1662 + 62 * k}" y="984" width="44" height="22" rx="11" fill="#0c322c" stroke="#90ebcd" stroke-width="3"/><circle id="sw{k}" cx="{1673 + 62 * k + (22 if k != 1 else 0)}" cy="995" r="8" fill="#ffffff"/>' for k in range(3))
buttons = "".join(f'<circle cx="{MAPX + 40 + 52 * k}" cy="1002" r="14" fill="#0c322c" stroke="#90ebcd" stroke-width="3"/>' for k in range(6))
# presents counter (replaces the slider): counts down during the flight, set by render()
slider = (f'<rect x="{STX}" y="974" width="{STW}" height="64" rx="18" fill="#0c322c" stroke="#90ebcd" stroke-width="4"/><rect x="{STX + 10}" y="984" width="{STW - 20}" height="44" rx="12" fill="#025937"/>'
          f'<text x="{STX + 30}" y="1014" {MONO} font-size="20" fill="#90ebcd">presents on board</text>'
          f'<text id="cnt" x="{STX + STW - 30}" y="1016" text-anchor="end" {MONO} font-size="34" fill="#ffffff">2,400,000,000</text>')
bulbs = "".join(f'<circle id="bl{k}" cx="{700 + 125 * k}" cy="654" r="6" fill="#90ebcd"/>' for k in range(10))

FRAME = ('<rect x="0" y="0" width="1920" height="30" fill="#01564a"/><rect x="0" y="0" width="28" height="1080" fill="#01564a"/><rect x="1892" y="0" width="28" height="1080" fill="#01564a"/>'
         '<path d="M 28 700 V 54 Q 28 30 52 30 H 1868 Q 1892 30 1892 54 V 700" fill="none" stroke="#90ebcd" stroke-width="3"/>')
CANE = ('<defs><pattern id="cane" width="28" height="14" patternUnits="userSpaceOnUse" patternTransform="skewX(-40)"><rect width="14" height="14" fill="#ffffff"/><rect x="14" width="14" height="14" fill="#30ba78"/></pattern></defs>'
        '<rect x="600" y="676" width="1320" height="12" fill="url(#cane)" opacity="0.9"/>')


def star(cx, cy, R, r):
    pts = []
    for k in range(10):
        a = math.radians(-90 + 36 * k); rad = R if k % 2 == 0 else r
        pts.append(f"{cx + rad * math.cos(a):.1f},{cy + rad * math.sin(a):.1f}")
    return " ".join(pts)


STAR = (f'<circle id="hs-g" cx="1130" cy="622" r="40" fill="#90ebcd" opacity="0.2"/><polygon points="{star(1130, 622, 30, 13)}" fill="#90ebcd" stroke="#ffffff" stroke-width="3" stroke-linejoin="round"/>'
        '<rect x="1118" y="640" width="24" height="12" fill="#01564a" stroke="#90ebcd" stroke-width="3"/>')
SCREWS = "".join(f'<circle cx="{x + dx}" cy="{y + dy}" r="4" fill="#90ebcd" opacity="0.55"/>' for (x, y, w, h) in [(MAPX, MAPY, MAPW, MAPH), (STX, STY, STW, STH)] for dx in (14, w - 14) for dy in (14, h - 14))
GLARE = (f'<path d="M {MAPX + 120} {MAPY + 14} L {MAPX + 200} {MAPY + 14} L {MAPX + 90} {MAPY + MAPH - 14} L {MAPX + 14} {MAPY + MAPH - 14} L {MAPX + 14} {MAPY + MAPH - 60} Z" fill="#ffffff" opacity="0.04"/>'
         f'<path d="M {STX + 150} {STY + 14} L {STX + 240} {STY + 14} L {STX + 120} {STY + STH - 14} L {STX + 30} {STY + STH - 14} Z" fill="#ffffff" opacity="0.04"/>')
STITCH = '<line x1="590" y1="1046" x2="1900" y2="1046" stroke="#90ebcd" stroke-width="3" stroke-dasharray="14 10" opacity="0.45"/>'


def holly(x, y, flip):
    f = -1 if flip else 1
    return (f'<g transform="translate({x} {y}) scale({f} 1)"><path d="M0 0 C 18 -22 46 -22 58 -6 C 40 -2 20 6 0 0 Z" fill="#30ba78" stroke="#0c322c" stroke-width="2"/>'
            f'<path d="M0 0 C 14 24 44 26 56 10 C 38 4 18 -4 0 0 Z" fill="#025937" stroke="#90ebcd" stroke-width="2"/>'
            '<circle cx="2" cy="2" r="7" fill="#ffffff"/><circle cx="-8" cy="-2" r="6" fill="#ffffff"/><circle cx="-4" cy="10" r="6" fill="#ffffff"/></g>')


# map landmarks: pines and little houses along the route
LANDM = "".join(f'<path d="M {x} {y - 22} L {x + 11} {y} L {x - 11} {y} Z" fill="#30ba78" opacity="0.7"/>' for x, y in [(MAPX + 80, MAPY + 120), (MAPX + 105, MAPY + 140), (MAPX + 300, MAPY + 215), (MAPX + 330, MAPY + 200), (MAPX + 190, MAPY + 95)]) + \
        "".join(f'<path d="M {x - 11} {y} V {y - 12} L {x} {y - 22} L {x + 11} {y - 12} V {y} Z" fill="#ffffff" opacity="0.55"/>' for x, y in [(MAPX + 270, MAPY + 160), (MAPX + 140, MAPY + 215)])

DASH = (f'<g id="dash" opacity="0">{FRAME}'
        f'<path d="M 540 1080 L 540 720 Q 540 640 640 640 L 1920 640 L 1920 1080 Z" fill="#01564a" stroke="#90ebcd" stroke-width="4"/>'
        f'<path d="M 560 668 Q 560 646 640 646 L 1920 646 L 1920 672 L 600 672 Q 560 672 560 668 Z" fill="#025937"/>{bulbs}'
        f'{CANE}{MAP}{LANDM}{STATUS}{SCREWS}{GLARE}{gauge}{knob(KX[0], 868, 28, "kn0")}{knob(KX[1], 868, 28, "kn1")}{lamps}{switches}{buttons}{slider}{STITCH}{holly(572, 690, False)}{holly(1850, 690, True)}{STAR}</g>')

STAGE = f'''
        <svg id="stage-svg" class="svg-full" width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg" data-layout-allow-overlap>
          <g id="stage">{DASH}</g>
        </svg>'''

# ---------- end card: floor, tree with lights, gifts (shared art)
TREE = ('<svg id="tree-svg" class="svg-full" width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg">'
        + inline("floor", wrap_id="xfloor", transform="translate(0 1012)", opacity=0)
        + '<g transform="translate(1650 1012)">'
        + inline("tree", prefix="x", wrap_id="tree", opacity=0)
        + inline("gifts", prefix="x", hide=["g0", "g1", "g2"])
        + '</g>'
        + '</svg>')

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
      .step-label { top: 80px; width: 1400px; font-size: 56px; font-weight: 500; line-height: 1.15; color: var(--fog6); }
      .tw-caret { display: inline-block; width: 0; height: 1em; position: relative; }
      .tw-caret::after { content: ""; position: absolute; left: 3px; top: 0.1em; width: 4px; height: 0.85em; background: var(--mint); }
      .ln { display: block; }
      .hl { color: var(--persimmon); }
      .co { position: absolute; left: 72px; bottom: 440px; width: 468px; padding: 26px 32px 30px; border-radius: 24px; background: var(--jungle2); box-shadow: 0 26px 60px rgba(0,0,0,.32), 0 4px 12px rgba(0,0,0,.18); }
      .co::after { content: ""; position: absolute; left: 150px; bottom: -56px; width: 0; height: 0; border-left: 26px solid transparent; border-right: 26px solid transparent; border-top: 58px solid var(--jungle2); }
      .co .ln { font-size: 38px; font-weight: 400; line-height: 1.3; color: var(--white); text-wrap: balance; }
      .co .ln + .ln { margin-top: 18px; }
      .end-h { font-size: 112px; font-weight: 500; line-height: 1.04; letter-spacing: -0.015em; }
      .end-sub { font-size: 52px; font-weight: 400; line-height: 1.22; color: var(--mint); }
'''
def bubble(i, html, cls="", style=""):
    c = "co" + ((" " + cls) if cls else "")
    st = "opacity:0" + (("; " + style) if style else "")
    return f'\n        <div class="{c}" id="{i}" style="{st}" data-layout-allow-overlap><span class="ln" id="{i}-tx">{html}</span></div>'

callouts = (bubble("co0", "Smooth flight tonight.<br>Cocoa in hand.")
            + bubble("co1", "A critical kernel fix?<br>Now? Mid-flight?")
            + bubble("co2", "I can't reboot while<br>I'm flying. But I<br>can live-patch!")
            + bubble("co3", "Patched. And I didn't<br>spill a drop of cocoa.")
            + bubble("co4", "On to the next<br>chimney."))

BODY = f'''
    <div id="root" data-composition-id="main" data-start="0" data-duration="__LEN__" data-width="1920" data-height="1080">

      <section id="snow-clip" class="clip" data-start="0" data-duration="__LEN__" data-track-index="1" data-layout-allow-overlap data-layout-allow-overflow>
        <svg class="svg-full" width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg">{snow}</svg>
      </section>

      <section id="land-clip" class="clip" data-start="0" data-duration="__STORY__" data-track-index="0" data-layout-allow-overlap data-layout-allow-overflow>
        <svg id="land-svg" class="svg-full" width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg"><g id="landw" transform="translate(0 -250)"><g id="land" opacity="0">{land}<rect x="0" y="1080" width="1920" height="300" fill="#ffffff" opacity="0.04"/><rect x="0" y="1080" width="1920" height="300" fill="#ffffff" opacity="0.06"/><rect x="0" y="1080" width="1920" height="300" fill="#ffffff" opacity="0.085"/></g></g></svg>
      </section>

      <section id="story" class="clip" data-start="0" data-duration="__STORY__" data-track-index="3">
        <div class="block step-label" id="h1">The big night, high above the clouds...</div>
        <div class="block step-label" id="h2" style="opacity:0">Fix the kernel while it runs with <span class="hl">SUSE Linux Enterprise</span> Live Patching</div>
        <svg id="santa-svg" class="svg-full" width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg"><g transform="translate(306 810)"><g id="santa" opacity="0"><g transform="scale(2.4)">{SANTA}</g><text x="0" y="132" text-anchor="middle" font-family="SUSE Mono, ui-monospace, monospace" font-weight="500" font-size="29" fill="#90ebcd">Santa</text></g></g></svg>
        {STAGE}
        {callouts}
      </section>

      <section id="end" class="clip" data-hold data-start="__END__" data-duration="__ENDD__" data-track-index="3">
        {TREE}
        <div class="block end-h" id="e-h1" style="top: 300px; width: 1300px">Fixed in-flight</div>
        <div class="block end-h" id="e-h2" style="top: 428px; width: 1300px">No landing required</div>
        <div class="block end-sub" id="e-sub" style="top: 610px; width: 1400px">Critical kernel fixes, no reboot.</div>
        <div class="block mono" id="e-cta" style="top: 694px; width: 1300px; font-size: 38px; color: var(--fog6)">SUSE Linux Enterprise Live Patching</div>
        <svg id="e-santa" width="170" height="170" viewBox="-38 -38 76 76" xmlns="http://www.w3.org/2000/svg" style="position:absolute; left:72px; top:790px; opacity:0">{SANTA}</svg>
        <div id="e-santa-cap" class="mono" style="position:absolute; left:72px; top:968px; width:170px; text-align:center; font-size:32px; color: var(--mint); opacity:0">Santa</div>
      </section>

      <section id="logo-clip" class="clip" data-start="0" data-duration="__LEN__" data-track-index="4">
        <img class="logo" id="logo" src="assets/SUSE_Logo-hor_L_Green-White-neg_sRGB.svg" alt="SUSE" />
      </section>

      <audio id="music" src="assets/544_full_christmas-presents_0150.wav" data-start="0" data-duration="__LEN__" data-track-index="10" data-volume="0.46" data-fade-in="1.5" data-fade-out="4"></audio>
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
        const XL = 15, XLT = Array.from({ length: XL }, (_, i) => __END__ + 1.2 + 0.22 * i);
        const PERSIMMON = "#fe7c3f", MINT = "#90ebcd", GREEN = "#30ba78";
        const LAND = __LAND__;
        const FIX = 17.0, ARR = 18.6;                       // the fix starts to apply; the kernel is patched

        // ---- scene 1: a steady flight, the landscape sliding beneath us
        tl.fromTo("#land", { opacity: 0 }, { opacity: 1, duration: 1.4, ease: "power2.out" }, 0);
        tl.fromTo("#dash", { opacity: 0 }, { opacity: 1, duration: 1.2, ease: "power2.out" }, 0.4);
        initTyper("h1", 0.4, 24);
        tl.fromTo("#santa", { opacity: 0, y: 50 }, { opacity: 1, y: 0, duration: 0.7, ease: "back.out(1.8)" }, 0.8);
        say("co0", 1.8, 2.6);

        // ---- scene 2: a critical fix is available, and the flight goes on
        hide("#pk-run", 6.0, 0.3); show("#pk-fix", 6.2, 0.4);
        say("co1", 6.4, 3.8);
        hide("#h1", 10.4);
        tl.fromTo("#h2", { opacity: 0 }, { opacity: 1, duration: 0.1 }, 11.0);
        initTyper("h2", 11.0, 24);

        // ---- scene 3: a reboot is not an option
        say("co2", 13.2, 3.4);

        // ---- scene 4: the fix is applied in flight; nothing else changes
        tl.fromTo("#bar", { attr: { width: 0 } }, { attr: { width: __BARW__ }, duration: ARR - FIX, ease: "power1.inOut" }, FIX);
        hide("#pk-fix", ARR, 0.3); show("#pk-ok", ARR + 0.2, 0.4);
        hide("#bar", ARR + 1.0, 0.5);
        say("co3", 19.0, 3.6);

        // ---- scene 5: all set
        say("co4", 23.6, 3.4);
        fadeOut("#stage", 27.6); fadeOut("#h2", 27.6); fadeOut("#santa", 27.6);
        tl.fromTo("#land", { opacity: 1 }, { opacity: 0, duration: 1.0, ease: "power2.inOut", immediateRender: false }, 27.8);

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

        // snow, the tree lights and the reindeer's troubles: pure functions of t
        const NF = 110, flakes = Array.from({ length: NF }, (_, i) => $("sn" + i));
        const sm = (x) => { x = Math.min(1, Math.max(0, x)); return x * x * (3 - 2 * x); };
        const set = (id, a, v) => $(id).setAttribute(a, v);
        function render(t) {
          const wind = 150 * (1 - Math.cos(0.35 * t)) + 36 * Math.sin(0.9 * t + 1) - 36 * Math.sin(1);
          flakes.forEach((f, i) => {
            const d = (i * 7) % 3, k = [0.45, 0.8, 1.25][d];
            const x0 = (i * 211) % 1920, y0 = (i * 397) % 1100, sp = [26, 44, 70][d] + ((i * 17) % 14), sw = (10 + ((i * 7) % 18)) * k;
            f.setAttribute("cx", ((((x0 + wind * k + sw * Math.sin(0.9 * t + i * 1.3) + 40) % 1960) + 1960) % 1960 - 20).toFixed(1));
            f.setAttribute("cy", ((((y0 + sp * t + 9 * Math.sin(1.7 * t + i)) % 1100) + 1100) % 1100 - 20).toFixed(1));
          });
          for (let i = 0; i < XL; i++) {
            const on = t >= XLT[i], k = Math.min(1, Math.max(0, (t - XLT[i]) / 0.5)), tw = 0.75 + 0.25 * Math.sin(2.2 * t + i * 1.7);
            $("xlc" + i).setAttribute("fill", on ? (i % 2 ? "#ffffff" : "#90ebcd") : "#01564a");
            $("xlg" + i).setAttribute("opacity", (on ? 0.34 * tw * k : 0).toFixed(3));
          }
          const sk = Math.min(1, Math.max(0, (t - (XLT[XL - 1] + 0.3)) / 0.6));
          $("xstar").setAttribute("opacity", (0.35 + 0.65 * sk).toFixed(3));
          $("xstar-glow").setAttribute("opacity", (0.3 * sk * (0.8 + 0.2 * Math.sin(2.6 * t))).toFixed(3));

          // the landscape slides past below the windshield; a gentle sway
          if (t < __STORY__) LAND.forEach(([id, sp]) => $(id).setAttribute("transform", "translate(" + (-((sp * t) % 1920)).toFixed(1) + " 0)"));
          $("landw").setAttribute("transform", "translate(0 " + (-250 + 5 * Math.sin(1.1 * t)).toFixed(2) + ")");
          // dashboard: the map marker follows the route, the needle hovers, bulbs twinkle, lamps and knobs react to the alert and the patch
          const rt = $("route"), RL = rt.getTotalLength(), pt = rt.getPointAtLength(RL * (0.1 + 0.8 * Math.min(1, t / __STORY__)));
          $("mk").setAttribute("transform", "translate(" + pt.x.toFixed(1) + " " + pt.y.toFixed(1) + ")");
          $("hs-g").setAttribute("opacity", (0.2 + 0.15 * Math.sin(3.1 * t)).toFixed(3));
          $("mk-p").setAttribute("r", (16 + 4 * Math.sin(3 * t)).toFixed(1));
          $("needle").setAttribute("transform", "rotate(" + (18 + 4 * Math.sin(2.1 * t) + 2 * Math.sin(5.3 * t)).toFixed(2) + ")");
          for (let k = 0; k < 10; k++) $("bl" + k).setAttribute("opacity", (0.55 + 0.45 * Math.sin(2.2 * t + k * 0.9)).toFixed(3));
          const alert = t >= 6.0 && t < ARR, pulse = 0.55 + 0.45 * Math.sin(7 * t);
          set("master", "fill", alert ? PERSIMMON : GREEN); set("master-g", "fill", alert ? PERSIMMON : GREEN); set("master-g", "opacity", alert ? (0.2 + 0.5 * pulse).toFixed(3) : 0.3);
          for (let k = 0; k < 5; k++) set("lp" + k, "fill", k === 2 && alert ? PERSIMMON : k === 3 ? MINT : GREEN);
          set("lp2", "opacity", alert ? (0.5 + 0.5 * pulse).toFixed(3) : 1);
          set("kn0-r", "transform", "rotate(" + (-40 + 6 * Math.sin(0.7 * t)).toFixed(2) + ")");
          set("kn1-r", "transform", "rotate(" + (-20 + 70 * sm((t - ARR) / 1.2)).toFixed(2) + ")");
          // presents left on the sleigh: monotone, never pauses (not even while the patch applies)
          const tt = Math.min(t, __STORY__), left = Math.max(0, Math.round(2400000000 - 60000000 * tt - 6000000 * (1 - Math.cos(0.9 * tt))));
          $("cnt").textContent = left.toString().replace(/\B(?=(\d{3})+(?!\d))/g, ",");
          runTypers(t);
        }
        const proxy = { t: 0 };
        tl.fromTo(proxy, { t: 0 }, { t: __LEN__, duration: __LEN__, ease: "none", onUpdate: () => render(proxy.t) }, 0);
        render(0);
        window.__timelines = window.__timelines || {};
        window.__timelines["main"] = tl;
      })();
'''

STORY = 28.8; END = 29.2; LEN = 42.0
subs = {"__LAND__": json.dumps([[k, v * 3] for k, v in LAND_SPEED.items()]), "__BARW__": str(BARW), "__LEN__": "42", "__STORY__": str(STORY), "__END__": str(END), "__ENDD__": str(round(LEN - END, 1))}
for k, v in subs.items():
    BODY = BODY.replace(k, v)
    JS = JS.replace(k, v)
html = ('<!doctype html>\n<html lang="en">\n  <head>\n    <meta charset="UTF-8" />\n    <meta name="viewport" content="width=1920, height=1080" />\n'
        '    <title>Santa SUSE Linux Enterprise Live Patching</title>\n    <script src="assets/vendor/gsap.min.js"></script>\n    <style>' + CSS + '    </style>\n  </head>\n  <body>'
        + BODY + '    <script>' + JS + '    </script>\n  </body>\n</html>\n')
open(OUT, "w").write(html)
print("ok", len(html))
