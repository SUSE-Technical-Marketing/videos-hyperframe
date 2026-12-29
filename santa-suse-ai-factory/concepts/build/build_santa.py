import json, math, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "shared" / "lib"))
from suse_parts import inline, snow as make_snow
OUT = "/Users/jerp/src/suse-tmm/hyperframe/santa-suse-ai-factory/index.html"
MONO = 'font-family="SUSE Mono, ui-monospace, monospace" font-weight="500"'

# Santa's AI helper "Jingle": unboxed on the SUSE AI Factory line, kept in a snow globe, guarded by NVIDIA OpenShell.
NF = 110
snow = make_snow(NF)
SANTA = inline("santa")
HELPER = inline("helper")

HX, HY = 1060, 640            # the helper, centre of its disc
GX = 1330                      # the barrier
GG = 1460                      # the guard
LANE = 720                     # the requests run along this lane
GY = 790                       # the ground line
TX = 1690                      # the two places the helper may ask for
YA = 520                       # the weather tile

shadow = f'<ellipse id="bsh" cx="{HX}" cy="892" rx="128" ry="11" fill="#000000" opacity="0"/>'
box = f'<g transform="translate({HX} 890) scale(1.3)"><g id="bx" opacity="0">{inline("box", prefix="bx-")}</g></g>'
TGX, TGY, TGW, TGH = 1200, 776, 340, 118          # the gift tag: both left corners clipped, the hole centred on the left point
CL = 40                                            # size of the clipped corners
HOLEX, HOLEY = TGX + 28, TGY + TGH // 2
KX, KY = HX + 18, 766                              # the knot, on the box's ribbon
tag = (f'<g id="tag" opacity="0">'
       f'<path d="M{KX} {KY} C{KX-18} {KY-6} {KX-26} {KY+14} {KX-12} {KY+22}" fill="none" stroke="#ffffff" stroke-width="4" stroke-linecap="round"/>'
       f'<path d="M{KX} {KY} C{KX+16} {KY+8} {KX+20} {KY+28} {KX+8} {KY+34}" fill="none" stroke="#ffffff" stroke-width="4" stroke-linecap="round"/>'
       f'<g transform="rotate(-4 {HOLEX} {HOLEY})"><path d="M{TGX+CL} {TGY} L{TGX+TGW} {TGY} L{TGX+TGW} {TGY+TGH} L{TGX+CL} {TGY+TGH} L{TGX} {TGY+TGH-CL} L{TGX} {TGY+CL} Z" fill="#0c322c" stroke="#90ebcd" stroke-width="3" stroke-linejoin="round"/>'
       f'<circle cx="{HOLEX}" cy="{HOLEY}" r="6.5" fill="#0c322c" stroke="#90ebcd" stroke-width="2.5"/>'
       f'<text x="{TGX+196}" y="{TGY+46}" text-anchor="middle" {MONO} font-size="28" fill="#ffffff">Made in</text>'
       f'<text x="{TGX+196}" y="{TGY+86}" text-anchor="middle" {MONO} font-size="28" fill="#fe7c3f">SUSE AI Factory</text></g>'
       f'<path d="M{KX} {KY} C{KX+70} {KY+26} {HOLEX-60} {HOLEY-34} {HOLEX} {HOLEY}" fill="none" stroke="#ffffff" stroke-width="4" stroke-linecap="round"/>'
       f'<circle cx="{KX}" cy="{KY}" r="9" fill="#ffffff" stroke="#90ebcd" stroke-width="2.5"/></g>')
helper = f'<g transform="translate({HX} {HY}) scale(2.8)"><g id="hp" opacity="0">{HELPER}</g></g>'
helpercap = f'<text id="hpcap" x="{HX}" y="{HY+132}" text-anchor="middle" {MONO} font-size="29" fill="#90ebcd" opacity="0">Jingle</text>'
globe = f'<g transform="translate({HX} 620)"><g id="globe" opacity="0">{inline("snowglobe")}</g></g>'
guard = (f'<g id="guard" opacity="0"><g transform="translate({GG} {GY}) scale(1.3)">{inline("guard", prefix="g-", hide=["hand"])}'
         f'<image href="assets/openshell-logo.png" x="-44" y="-152" width="88" height="88"/></g></g>')
barrier = f'<g id="barrier" opacity="0"><g transform="translate({GX} {GY}) scale(1.3)">{inline("barrier", prefix="br-")}</g></g>'


def tile(id_, y, w, text, col):
    return (f'<g id="{id_}" opacity="0"><rect id="{id_}-r" x="{TX-w//2}" y="{y-34}" width="{w}" height="68" rx="20" fill="#01564a" stroke="{col}" stroke-width="3"/>'
            f'<text id="{id_}-t" x="{TX}" y="{y+10}" text-anchor="middle" {MONO} font-size="28" fill="{col}">{text}</text></g>')


JARB = GY                 # the cookie jar stands on y = JARB
cookiejar = (f'<g id="ts" opacity="0"><g transform="translate({TX} {JARB})">{inline("jar", prefix="ck-")}'
             f'<text x="0" y="-86" text-anchor="middle" {MONO} font-size="28" fill="#ffffff">cookies</text></g>'
             f'<text id="ts-t" x="{TX}" y="{JARB+46}" text-anchor="middle" {MONO} font-size="28" fill="#bababa">secret-cookies</text></g>')
tiles = tile("tw", YA, 250, "weather-feed", "#bababa") + cookiejar
packets = (f'<g id="pkA" opacity="0"><circle cx="1240" cy="{LANE}" r="15" fill="#90ebcd"/></g>'
           f'<g id="pkB" opacity="0"><circle id="pkB-c" cx="1240" cy="{LANE}" r="15" fill="#90ebcd"/></g>')

STAGE = f'''
        <svg id="stage-svg" class="svg-full" width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg" data-layout-allow-overlap>
          <g id="stage">
            {shadow}
            {box}
            {tag}
            {helper}
            {helpercap}
            {globe}
            {tiles}
            {guard}
            {barrier}
            {packets}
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
      .co.hp { left: 810px; top: 236px; bottom: auto; width: 520px; background: var(--jungle); }
      .co.hp::after { left: 220px; border-top-color: var(--jungle); }
      .co.hp .ln { color: var(--pine); }
'''

def bubble(i, html, cls="", style=""):
    c = "co" + ((" " + cls) if cls else "")
    st = "opacity:0" + (("; " + style) if style else "")
    return f'\n        <div class="{c}" id="{i}" style="{st}" data-layout-allow-overlap><span class="ln" id="{i}-tx">{html}</span></div>'


callouts = (bubble("co0", "A gift for me?")
            + bubble("hp5", "I was built with<br>trusted parts only.<br>No mystery bolts!", "hp")
            + bubble("co0b", "A new AI helper!")
            + bubble("hp0", "Hi Santa! I'm Jingle,<br>your route planner!", "hp")
            + bubble("co1", "Where did you<br>come from?")
            + bubble("co2", "Stay in your<br>snow globe.")
            + bubble("hp1", "I can still<br>see everything!", "hp")
            + bubble("hp2", "Weather for the<br>route, please?", "hp")
            + bubble("hp3", "And now get me all<br>of those secret cookies!", "hp", "width:580px")
            + bubble("co3", "Nice try.<br>Those are mine.")
            + bubble("hp4", "Clear skies tonight!<br>Route's ready.", "hp")
            + bubble("co4", "All set. Ready<br>for the big night."))

BODY = f'''
    <div id="root" data-composition-id="main" data-start="0" data-duration="__LEN__" data-width="1920" data-height="1080">

      <section id="snow-clip" class="clip" data-start="0" data-duration="__LEN__" data-track-index="1" data-layout-allow-overlap data-layout-allow-overflow>
        <svg class="svg-full" width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg">{snow}</svg>
      </section>

      <section id="story" class="clip" data-start="0" data-duration="__STORY__" data-track-index="3">
        <div class="block step-label" id="h1">Getting ready for the big night...</div>
        <div class="block step-label" id="h2" style="opacity:0">Let your AI helper out safely with <span class="hl">SUSE AI Factory</span> with NVIDIA OpenShell</div>
        <svg id="santa-svg" class="svg-full" width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg"><g transform="translate(306 810)"><g id="santa" opacity="0"><g transform="scale(2.4)">{SANTA}</g><text x="0" y="132" text-anchor="middle" font-family="SUSE Mono, ui-monospace, monospace" font-weight="500" font-size="29" fill="#90ebcd">Santa</text></g></g></svg>
        {STAGE}
        {callouts}
      </section>

      <section id="end" class="clip" data-hold data-start="__END__" data-duration="__ENDD__" data-track-index="3">
        {TREE}
        <div class="block end-h" id="e-h1" style="top: 300px; width: 1300px">Ready for</div>
        <div class="block end-h" id="e-h2" style="top: 428px; width: 1300px">the big night.</div>
        <div class="block end-sub" id="e-sub" style="top: 610px; width: 1400px">Let your AI helper work, safely.</div>
        <div class="block mono" id="e-cta" style="top: 694px; width: 1300px; font-size: 38px; color: var(--fog6)">SUSE AI Factory with NVIDIA OpenShell</div>
        <svg id="e-santa" width="170" height="170" viewBox="-38 -38 76 76" xmlns="http://www.w3.org/2000/svg" style="position:absolute; left:72px; top:790px; opacity:0">{SANTA}</svg>
        <div id="e-santa-cap" class="mono" style="position:absolute; left:72px; top:968px; width:170px; text-align:center; font-size:32px; color: var(--mint); opacity:0">Santa</div>
        <svg id="e-hp" width="170" height="170" viewBox="-38 -38 76 76" xmlns="http://www.w3.org/2000/svg" style="position:absolute; left:282px; top:790px; opacity:0">{HELPER}</svg>
        <div id="e-hp-cap" class="mono" style="position:absolute; left:282px; top:968px; width:170px; text-align:center; font-size:32px; color: var(--mint); opacity:0">Jingle</div>
      </section>

      <section id="logo-clip" class="clip" data-start="0" data-duration="__LEN__" data-track-index="4">
        <img class="logo" id="logo" src="assets/SUSE_Logo-hor_L_Green-White-neg_sRGB.svg" alt="SUSE" />
      </section>

      <audio id="music" src="assets/116_full_jolly-christmas_0125.wav" data-start="0" data-duration="__LEN__" data-track-index="10" data-volume="0.6" data-fade-in="1.5" data-fade-out="4"></audio>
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

        const HX = __HX__, GX = __GX__, TX = __TX__;

        // ---- scene 1: a gift arrives for Santa; Jingle is inside
        initTyper("h1", 0.4, 24);
        tl.fromTo("#santa", { opacity: 0, y: 50 }, { opacity: 1, y: 0, duration: 0.7, ease: "back.out(1.8)" }, 0.8);
        tl.fromTo("#bx", { opacity: 0, y: -520 }, { opacity: 1, y: 0, duration: 1.1, ease: "bounce.out" }, 1.8);
        tl.fromTo("#bsh", { opacity: 0 }, { opacity: 0.28, duration: 1.0, ease: "power2.out" }, 2.0);
        say("co0", 3.6, 2.2);
        tl.to("#bx-lid", { y: -90, opacity: 0, duration: 0.7, ease: "power2.out" }, 6.0);
        tl.fromTo("#hp", { opacity: 0, y: 90 }, { opacity: 1, y: 0, duration: 0.8, ease: "back.out(1.6)" }, 6.3);
        say("co0b", 7.0, 2.2);
        say("hp0", 7.6, 2.6);

        // ---- scene 2: where did it come from? built from checked parts
        say("co1", 10.2, 3.0);
        say("hp5", 11.2, 3.6);                           // Jingle answers
        fadeUp("#tag", 9.2, 14);                          // the tag is there before Santa asks and before Jingle answers
        fadeOut("#tag", 15.1);

        // ---- scene 3: the snow globe
        hide("#h1", 15.4);
        tl.fromTo("#h2", { opacity: 0 }, { opacity: 1, duration: 0.1 }, 16.0);
        initTyper("h2", 16.0, 24);
        hide("#bx", 16.0, 0.8); hide("#bsh", 16.0, 0.8);
        fadeUp("#globe", 17.6, 24);
        fadeUp("#hpcap", 17.8, 10);                       // the name comes back once Jingle is in the globe
        say("co2", 18.0, 2.8);
        say("hp1", 20.6, 2.8);

        // ---- scene 4: the guard (NVIDIA OpenShell) checks every request
        fadeUp("#guard", 23.4, 20); fadeUp("#barrier", 23.6, 20);
        fadeUp("#tw", 23.8, 16); fadeUp("#ts", 24.2, 16);
        say("hp2", 25.2, 2.4);
        // approved: the weather request. The guard nods, the barrier lifts, the request goes on to the weather feed
        tl.set("#pkA", { x: 0, y: 0, opacity: 0 }, 0);
        tl.to("#pkA", { opacity: 1, duration: 0.2 }, 26.0);
        tl.to("#pkA", { x: GX - 1240 - 40, duration: 0.8, ease: "power1.in" }, 26.0);
        tl.to("#g-head", { y: 6, duration: 0.15, yoyo: true, repeat: 3, ease: "power1.inOut" }, 26.8);
        tl.to("#br-bar", { y: -160, duration: 0.5, ease: "power2.out" }, 27.5);
        tl.to("#pkA", { x: TX - 1240 - 150, duration: 1.0, ease: "power1.inOut" }, 27.5);
        tl.to("#pkA", { y: __YA__ - __LANE__, duration: 0.7, ease: "power1.inOut" }, 28.5);
        tl.to("#br-bar", { y: 0, duration: 0.5, ease: "power2.in" }, 28.4);
        tl.to("#tw-r", { attr: { stroke: GREEN }, duration: 0.5 }, 29.1);
        tl.to("#tw-t", { attr: { fill: GREEN }, duration: 0.5 }, 29.1);
        tl.to("#pkA", { opacity: 0, duration: 0.3 }, 29.3);
        // bounced: the cookie request. The guard puts up a palm and shakes his head; the request goes back
        say("hp3", 30.0, 3.0);
        tl.set("#pkB", { x: 0, opacity: 0 }, 0);
        tl.to("#pkB", { opacity: 1, duration: 0.2 }, 31.0);
        tl.to("#pkB", { x: GX - 1240 - 40, duration: 0.8, ease: "power1.in" }, 31.0);
        tl.to("#pkB-c", { attr: { fill: PERSIMMON }, duration: 0.2 }, 31.8);
        tl.to("#g-armR", { opacity: 0, duration: 0.15 }, 31.8);
        tl.to("#g-hand", { opacity: 1, duration: 0.2 }, 31.8);
        tl.to("#g-head", { x: 7, duration: 0.1, yoyo: true, repeat: 5, ease: "none" }, 31.8);
        tl.to("#pkB", { x: -30, duration: 0.8, ease: "power2.out" }, 31.9);
        tl.to("#pkB", { opacity: 0, duration: 0.3 }, 32.6);
        tl.to("#ck-body", { attr: { stroke: PERSIMMON, "stroke-width": 6 }, duration: 0.4 }, 31.8);
        tl.to("#ck-lid", { attr: { fill: PERSIMMON }, duration: 0.4 }, 31.8);
        tl.to("#ts-t", { attr: { fill: PERSIMMON }, duration: 0.4 }, 31.8);
        say("co3", 32.4, 2.4);
        tl.to("#g-hand", { opacity: 0, duration: 0.3 }, 33.6);
        tl.to("#g-armR", { opacity: 1, duration: 0.3 }, 33.6);

        // ---- scene 5: all set
        say("hp4", 35.0, 2.0);
        say("co4", 36.4, 2.6);
        fadeOut("#stage", 38.8); fadeOut("#h2", 38.8); fadeOut("#santa", 38.8);

        // ---- end card
        fadeUp("#e-h1", __END__ + 0.6);
        fadeUp("#e-h2", __END__ + 1.6);
        fadeUp("#e-sub", __END__ + 3.0);
        fadeUp("#e-cta", __END__ + 3.8, 14);
        tl.fromTo("#e-santa", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.7, ease: "back.out(1.8)" }, __END__ + 4.6);
        fadeUp("#e-santa-cap", __END__ + 5.0, 12);
        tl.fromTo("#e-hp", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.7, ease: "back.out(1.8)" }, __END__ + 5.0);
        fadeUp("#e-hp-cap", __END__ + 5.4, 12);
        tl.fromTo("#xfloor", { opacity: 0 }, { opacity: 0.09, duration: 1.0, ease: "power2.out" }, __END__ + 0.2);
        tl.fromTo("#tree", { opacity: 0 }, { opacity: 1, duration: 1.0, ease: "power2.out" }, __END__ + 0.4);
        [0, 1, 2].forEach((i) => fadeUp("#xg" + i, __END__ + 4.8 + 0.4 * i, 20));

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
subs = {"__HX__": str(HX), "__GX__": str(GX), "__LANE__": str(LANE), "__YA__": str(YA), "__TX__": str(TX), "__LEN__": "50", "__STORY__": str(STORY), "__END__": str(END), "__ENDD__": str(round(LEN - END, 1))}
for k, v in subs.items():
    BODY = BODY.replace(k, v)
    JS = JS.replace(k, v)
html = ('<!doctype html>\n<html lang="en">\n  <head>\n    <meta charset="UTF-8" />\n    <meta name="viewport" content="width=1920, height=1080" />\n'
        '    <title>Santa AI Factory</title>\n    <script src="assets/vendor/gsap.min.js"></script>\n    <style>' + CSS + '    </style>\n  </head>\n  <body>'
        + BODY + '    <script>' + JS + '    </script>\n  </body>\n</html>\n')
open(OUT, "w").write(html)
print("ok", len(html))
