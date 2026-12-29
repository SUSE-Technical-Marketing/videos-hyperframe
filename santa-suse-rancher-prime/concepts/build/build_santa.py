import json, math, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "shared" / "lib"))
from suse_parts import inline, snow as make_snow
OUT = "/Users/jerp/src/suse-tmm/hyperframe/santa-suse-rancher-prime/index.html"
MONO = 'font-family="SUSE Mono, ui-monospace, monospace" font-weight="500"'

# Santa runs many workshops (depots = clusters) from one control board: SUSE Rancher Prime. Santa only.
NF = 110
snow = make_snow(NF)
SANTA = inline("santa")

# ---------- the depots: three kinds (on-site, cloud, edge), 3 columns x 2 rows, the board above
COLS = [840, 1240, 1640]
BASE = [680, 925]
SC = 0.9                              # depot scale
ZONES = ["on site", "in the cloud", "at the edge"]
BX, BY = 690, 250                      # board top-left (1090 x 140)
BOT = BY + 140                         # connectors start at the board's bottom edge
KINDS = ["workshop-site", "workshop-cloud", "workshop-edge"] * 2                         # one kind per zone (column)
VERS = ["v1.2", "v1.8", "v1.4", "v1.9", "v1.5", "v1.7"]                                # every workshop runs a different gift-list
NEW = "v2.0"
N = 6
pos = [(COLS[i % 3], BASE[i // 3]) for i in range(N)]


def depot(i):
    return inline(KINDS[i], prefix=f"d{i}-")


def label(i):
    x, y = pos[i]
    return (f'<text id="vo{i}" x="{x}" y="{y+38}" text-anchor="middle" {MONO} font-size="28" fill="#bababa" stroke="#0c322c" stroke-width="12" stroke-linejoin="round" paint-order="stroke" opacity="0">gift-list {VERS[i]}</text>'
            f'<text id="vn{i}" x="{x}" y="{y+38}" text-anchor="middle" {MONO} font-size="28" fill="#30ba78" stroke="#0c322c" stroke-width="12" stroke-linejoin="round" paint-order="stroke" opacity="0">gift-list {NEW}</text>')


depots = "".join(f'<g transform="translate({x} {y}) scale({SC})"><g id="dg{i}" opacity="0">{depot(i)}</g></g>' for i, (x, y) in enumerate(pos))
labels = "".join(label(i) for i in range(N))
connect = '<g id="cn" opacity="0">' + "".join(
    f'<line x1="{x}" y1="{BOT}" x2="{x}" y2="{BASE[1]-180}" stroke="#90ebcd" stroke-width="3" stroke-dasharray="8 10" opacity="0.55"/>' for x in COLS) + '</g>'
packets = "".join(f'<g transform="translate({x} {BOT})"><g id="pk{i}" opacity="0"><circle r="11" fill="#90ebcd"/></g></g>' for i, (x, y) in enumerate(pos))
ZT, ZB = 430, 994                      # zone panels
zones = "".join(f'<rect x="{x-182}" y="{ZT}" width="364" height="{ZB-ZT}" rx="28" fill="#01564a" opacity="0.4" stroke="#90ebcd" stroke-opacity="0.35" stroke-width="2"/>' for x in COLS)
tabs = "".join(f'<g><rect x="{x-112}" y="{ZT-22}" width="224" height="44" rx="22" fill="#0c322c" stroke="#90ebcd" stroke-width="2"/>'
               f'<text x="{x}" y="{ZT+8}" text-anchor="middle" {MONO} font-size="28" fill="#90ebcd">{z}</text></g>' for x, z in zip(COLS, ZONES))
BOARD = f'<g transform="translate({BX} {BY})">{inline("board", prefix="b-", wrap_id="board", opacity=0)}</g>'

STAGE = f'''
        <svg id="stage-svg" class="svg-full" width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg" data-layout-allow-overlap>
          <g id="stage">
            <g id="zn" opacity="0">{zones}</g>
            {connect}
            {packets}
            <g id="zt" opacity="0">{tabs}</g>
            {depots}
            {labels}
            {BOARD}
            <g id="ptr" opacity="0"><circle id="rip" cx="0" cy="0" r="6" fill="none" stroke="#90ebcd" stroke-width="4" opacity="0"/>
              <path d="M0 0 L0 42 L11 32 L19 50 L28 46 L20 29 L34 29 Z" fill="#ffffff" stroke="#0c322c" stroke-width="3" stroke-linejoin="round"/></g>
          </g>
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


callouts = (bubble("co0", "So many workshops.<br>Are they all ready?")
            + bubble("co1", "A unified view of<br>all my workshops.")
            + bubble("co2", "Oh no...<br>Every workshop runs<br>a different gift-list.")
            + bubble("co3", "Send gift-list v2.0<br>to every workshop.")
            + bubble("co4", "All set. Ready<br>for the big night."))

BODY = f'''
    <div id="root" data-composition-id="main" data-start="0" data-duration="__LEN__" data-width="1920" data-height="1080">

      <section id="snow-clip" class="clip" data-start="0" data-duration="__LEN__" data-track-index="1" data-layout-allow-overlap data-layout-allow-overflow>
        <svg class="svg-full" width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg">{snow}</svg>
      </section>

      <section id="story" class="clip" data-start="0" data-duration="__STORY__" data-track-index="3">
        <div class="block step-label" id="h1">Getting ready for the big night...</div>
        <div class="block step-label" id="h2" style="opacity:0">Manage every workshop from one place with <span class="hl">SUSE Rancher Prime</span></div>
        <svg id="santa-svg" class="svg-full" width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg"><g transform="translate(306 810)"><g id="santa" opacity="0"><g transform="scale(2.4)">{SANTA}</g><text x="0" y="132" text-anchor="middle" font-family="SUSE Mono, ui-monospace, monospace" font-weight="500" font-size="29" fill="#90ebcd">Santa</text></g></g></svg>
        {STAGE}
        {callouts}
      </section>

      <section id="end" class="clip" data-hold data-start="__END__" data-duration="__ENDD__" data-track-index="3">
        {TREE}
        <div class="block end-h" id="e-h1" style="top: 300px; width: 1300px">Ready for</div>
        <div class="block end-h" id="e-h2" style="top: 428px; width: 1300px">the big night.</div>
        <div class="block end-sub" id="e-sub" style="top: 610px; width: 1400px">Manage it all from one place.</div>
        <div class="block mono" id="e-cta" style="top: 694px; width: 1300px; font-size: 38px; color: var(--fog6)">SUSE Rancher Prime</div>
        <svg id="e-santa" width="170" height="170" viewBox="-38 -38 76 76" xmlns="http://www.w3.org/2000/svg" style="position:absolute; left:72px; top:790px; opacity:0">{SANTA}</svg>
        <div id="e-santa-cap" class="mono" style="position:absolute; left:72px; top:968px; width:170px; text-align:center; font-size:32px; color: var(--mint); opacity:0">Santa</div>
      </section>

      <section id="logo-clip" class="clip" data-start="0" data-duration="__LEN__" data-track-index="4">
        <img class="logo" id="logo" src="assets/SUSE_Logo-hor_L_Green-White-neg_sRGB.svg" alt="SUSE" />
      </section>

      <audio id="music" src="assets/263_full_a-holiday-they-ll-remember_0153.wav" data-start="0" data-duration="__LEN__" data-track-index="10" data-volume="0.75" data-fade-in="1.5" data-fade-out="4"></audio>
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

        const T0 = [__TIMES__];                              // when depot i's packet leaves the board
        const N = 6;

        // ---- scene 1: workshops of every kind, each running its own gift-list version
        initTyper("h1", 0.4, 24);
        tl.fromTo("#santa", { opacity: 0, y: 50 }, { opacity: 1, y: 0, duration: 0.7, ease: "back.out(1.8)" }, 0.8);
        say("co0", 1.6, 3.0);
        show("#zn", 4.6, 0.8); show("#zt", 4.8, 0.8);
        for (let i = 0; i < N; i++) { fadeUp("#dg" + i, 5.0 + 0.6 * i, 24); fadeUp("#vo" + i, 5.4 + 0.6 * i, 12); }

        // ---- scene 2: one board shows every workshop
        hide("#h1", 10.4);
        tl.fromTo("#h2", { opacity: 0 }, { opacity: 1, duration: 0.1 }, 11.0);
        initTyper("h2", 11.0, 24);
        say("co1", 11.2, 3.2);
        fadeUp("#board", 12.0, 24);
        show("#cn", 13.0, 0.8);
        for (let i = 0; i < N; i++) tl.set("#b-s" + i, { attr: { fill: "#bababa" } }, 0);

        // ---- scene 3: and on the board you see they all differ
        say("co2", 15.8, 3.4);
        for (let i = 0; i < N; i++) {
          const at = 16.4 + 0.3 * i;
          tl.to("#d" + i + "-body", { attr: { stroke: PERSIMMON, "stroke-width": 5 }, duration: 0.4 }, at);
          tl.to("#d" + i + "-lamp", { attr: { fill: PERSIMMON }, duration: 0.4 }, at);
          tl.to("#vo" + i, { attr: { fill: PERSIMMON }, duration: 0.4 }, at);
          tl.to("#b-s" + i, { attr: { fill: PERSIMMON }, duration: 0.4 }, at);
          [0, 1, 2].forEach((k) => tl.to("#d" + i + "-l" + k, { attr: { fill: PERSIMMON }, duration: 0.4 }, at));
        }

        // ---- scene 4: one click, every workshop gets gift-list v2.0
        say("co3", 21.6, 3.2);
        // the mouse pointer moves in from the right and clicks "Roll out" (button centre: board 690,250 + 963,52)
        const PX = 1653, PY = 303;
        tl.set("#ptr", { x: 1980, y: 780, opacity: 0 }, 0);
        tl.to("#ptr", { opacity: 1, duration: 0.3 }, 21.9);
        tl.to("#ptr", { x: PX, y: PY, duration: 1.1, ease: "power2.inOut" }, 21.9);
        tl.to("#ptr", { y: PY + 5, duration: 0.08, ease: "power1.in" }, 23.12);        // press
        tl.to("#ptr", { y: PY, duration: 0.12, ease: "power1.out" }, 23.2);            // release
        tl.fromTo("#rip", { attr: { r: 6 }, opacity: 0.8 }, { attr: { r: 40 }, opacity: 0, duration: 0.6, ease: "power2.out" }, 23.2);
        tl.to("#ptr", { opacity: 0, duration: 0.5, ease: "power2.in" }, 24.4);
        tl.to("#b-send-bg", { attr: { fill: "#ffffff" }, duration: 0.2 }, 23.2);
        tl.to("#b-send-bg", { attr: { fill: GREEN }, duration: 0.5 }, 23.5);
        for (let i = 0; i < N; i++) {
          const t0 = T0[i], dy = (i < 3 ? 500 : 745) - 250 - 140;
          tl.set("#pk" + i, { y: 0, opacity: 0 }, 0);
          tl.to("#pk" + i, { opacity: 1, duration: 0.2 }, t0);
          tl.to("#pk" + i, { y: dy, duration: 1.2, ease: "power1.inOut" }, t0);
          tl.to("#pk" + i, { opacity: 0, duration: 0.3 }, t0 + 1.2);
          const ta = t0 + 1.2;                                // the workshop turns green when the packet arrives
          [0, 1, 2].forEach((k) => tl.to("#d" + i + "-l" + k, { attr: { fill: GREEN }, duration: 0.5 }, ta));
          tl.to("#d" + i + "-lamp", { attr: { fill: GREEN }, duration: 0.5 }, ta);
          tl.to("#d" + i + "-body", { attr: { stroke: MINT, "stroke-width": 3 }, duration: 0.5 }, ta);
          tl.to("#b-s" + i, { attr: { fill: GREEN }, duration: 0.5 }, ta + 0.2);
          hide("#vo" + i, ta, 0.4); show("#vn" + i, ta + 0.2, 0.5);
        }

        // ---- scene 5: all green
        say("co4", 30.6, 4.2);
        fadeOut("#stage", 38.7); fadeOut("#h2", 38.7); fadeOut("#santa", 38.7);

        // ---- end card
        fadeUp("#e-h1", __END__ + 0.6);
        fadeUp("#e-h2", __END__ + 1.6);
        fadeUp("#e-sub", __END__ + 3.0);
        fadeUp("#e-cta", __END__ + 3.8, 14);
        tl.fromTo("#e-santa", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.7, ease: "back.out(1.8)" }, __END__ + 4.6);
        fadeUp("#e-santa-cap", __END__ + 5.0, 12);
        tl.fromTo("#xfloor", { opacity: 0 }, { opacity: 0.09, duration: 1.0, ease: "power2.out" }, __END__ + 0.2);   // snowy floor under the tree
        tl.fromTo("#tree", { opacity: 0 }, { opacity: 1, duration: 1.0, ease: "power2.out" }, __END__ + 0.4);
        [0, 1, 2].forEach((i) => fadeUp("#xg" + i, __END__ + 4.8 + 0.4 * i, 20));   // the gifts arrive once the lights are on

        // snow flurry and the tree lights: pure functions of t
        const NF = 110, flakes = Array.from({ length: NF }, (_, i) => $("sn" + i));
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
          runTypers(t);
        }
        const proxy = { t: 0 };
        tl.fromTo(proxy, { t: 0 }, { t: __LEN__, duration: __LEN__, ease: "none", onUpdate: () => render(proxy.t) }, 0);
        render(0);
        window.__timelines = window.__timelines || {};
        window.__timelines["main"] = tl;
      })();
'''

STORY = 39.1; END = 39.5; LEN = 50.0
TIMES = [round(23.6 + 0.8 * i, 1) for i in range(6)]
subs = {"__TIMES__": ", ".join(map(str, TIMES)), "__LEN__": "50", "__STORY__": str(STORY), "__END__": str(END), "__ENDD__": str(round(LEN - END, 1))}
for k, v in subs.items():
    BODY = BODY.replace(k, v)
    JS = JS.replace(k, v)
html = ('<!doctype html>\n<html lang="en">\n  <head>\n    <meta charset="UTF-8" />\n    <meta name="viewport" content="width=1920, height=1080" />\n'
        '    <title>Santa Rancher Prime</title>\n    <script src="assets/vendor/gsap.min.js"></script>\n    <style>' + CSS + '    </style>\n  </head>\n  <body>'
        + BODY + '    <script>' + JS + '    </script>\n  </body>\n</html>\n')
open(OUT, "w").write(html)
print("ok", len(html))
