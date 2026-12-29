import json, math, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "shared" / "lib"))
from suse_parts import inline, snow as make_snow
OUT = "/Users/jerp/src/suse-tmm/hyperframe/santa-application-collection/index.html"
MONO = 'font-family="SUSE Mono, ui-monospace, monospace" font-weight="500"'

# v2: Mrs. Santa is baking cookies and finds an unlabeled "secret spice".
# (v1, the sleigh film with the gift-tracker, is frozen in concepts/v1-sleigh-gift-tracker/)
NF = 110
snow = make_snow(NF)
SANTA = inline("santa")
MRS = inline("mrs-santa")

# ---------- the kitchen (right of the Santa column)
JB = 520                                   # the top shelf: jars stand on y = 520
HOME = [(1060, "flour"), (1250, "sugar"), (1440, "butter")]
MYX = 1630                                 # the mystery jar's slot


def jar(prefix, x, y, label):
    t = f'<text x="0" y="-86" text-anchor="middle" {MONO} font-size="28" fill="#ffffff">{label}</text>' if label else ""
    return f'<g transform="translate({x} {y})">{inline("jar", prefix=prefix)}{t}</g>'


home = "".join(f'<g id="jg{i}" opacity="0">{jar(f"j{i}-", x, JB, lab)}</g>' for i, (x, lab) in enumerate(HOME))
mystery = (f'<g id="jgm" opacity="0"><g transform="translate({MYX} {JB})">{inline("jar", prefix="jm-")}'
           f'<text x="0" y="-70" text-anchor="middle" {MONO} font-size="48" fill="#fe7c3f">?</text></g></g>')
plank = f'<g id="plank" opacity="0"><rect x="960" y="{JB}" width="780" height="16" rx="8" fill="#025937" stroke="#90ebcd" stroke-width="3"/></g>'
flag = (f'<g id="flag" opacity="0"><rect x="{MYX-122}" y="268" width="244" height="44" rx="22" fill="#fe7c3f"/>'
        f'<text x="{MYX}" y="299" text-anchor="middle" {MONO} font-size="28" fill="#0c322c">secret spice</text></g>'
        f'<text id="unk" x="{MYX}" y="{JB+16+38}" text-anchor="middle" {MONO} font-size="28" fill="#fe7c3f" opacity="0">source unknown</text>')

PX, PY, PW, PH = 1250, 700, 540, 310       # the SUSE Application Collection pantry
PJ = [(PX + 24 + 75 + 168 * i, lab) for i, lab in enumerate(["spice", "flour", "sugar"])]
PJB = PY + 24 + 200                        # jar bottoms in the pantry
pantry = (f'<g id="pantry" opacity="0"><rect x="{PX}" y="{PY}" width="{PW}" height="{PH}" rx="22" fill="#025937" stroke="#90ebcd" stroke-width="3"/>'
          + "".join(jar(f"p{i}-", x, PJB, lab) for i, (x, lab) in enumerate(PJ))
          + f'<text x="{PX+28}" y="{PJB+52}" {MONO} font-size="28" fill="#90ebcd">SUSE Application Collection</text></g>')
FLY_DX, FLY_DY = MYX - PJ[0][0], JB - PJB
flyer = f'<g id="flyer" opacity="0">{jar("fl-", PJ[0][0], PJB, "spice")}</g>'

COUNTER = f'<g id="cnt" opacity="0"><g transform="translate(880 1010)">{inline("counter")}</g></g>'
MSANTA = (f'<g id="ms" opacity="0"><g transform="translate(720 690)"><g transform="scale(2.2)">{MRS}</g>'
          f'<text x="0" y="124" text-anchor="middle" {MONO} font-size="29" fill="#90ebcd">Mrs. Santa</text></g></g>')

VERIFY = inline("verify-panel", prefix="s9-", wrap_id="verify", transform="translate(930 215)", hide=["pa", "pr0", "pr1", "pr2", "pr3", "seal"])

STAGE = f'''
        <svg id="stage-svg" class="svg-full" width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg" data-layout-allow-overlap>
          <g id="stage">
            <g id="world">
            {COUNTER}
            {MSANTA}
            {plank}
            {home}
            {mystery}
            {flag}
            {pantry}
            {flyer}
            </g>
            {VERIFY}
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
      .co.ms { left: 800px; top: 560px; bottom: auto; width: 400px; }
      .co.ms::after { left: -50px; bottom: auto; top: 56px; border-left: 0; border-right: 56px solid var(--jungle2); border-top: 26px solid transparent; border-bottom: 26px solid transparent; }
      .co.ms.one::after { top: 27px; }
      .end-h { font-size: 112px; font-weight: 500; line-height: 1.04; letter-spacing: -0.015em; }
      .end-sub { font-size: 52px; font-weight: 400; line-height: 1.22; color: var(--mint); }
'''


def bubble(i, html, cls="", style=""):
    c = "co" + ((" " + cls) if cls else "")
    st = "opacity:0" + (("; " + style) if style else "")
    return f'\n        <div class="{c}" id="{i}" style="{st}" data-layout-allow-overlap><span class="ln" id="{i}-tx">{html}</span></div>'


callouts = (bubble("co0", "Mrs. Santa is<br>baking cookies.")
            + bubble("ms1", "A secret spice?<br>Who made this?", "ms")
            + bubble("co2", "No label, no idea<br>what's in it.")
            + bubble("co3", "Or worse: someone<br>tampered with it.")
            + bubble("co4", "Take the spice from<br>a pantry I trust.")
            + bubble("ms2", "Check again.", "ms one", "top:584px; width:340px")
            + bubble("co7", "All clear. Ready<br>for the big night."))
callouts += '''
        <div class="co" id="co5" style="opacity:0" data-layout-allow-overlap><span class="ln" id="co5-a">I only trust</span><span class="ln" id="co5-b">what I can verify.</span></div>'''

BODY = f'''
    <div id="root" data-composition-id="main" data-start="0" data-duration="__LEN__" data-width="1920" data-height="1080">

      <section id="snow-clip" class="clip" data-start="0" data-duration="__LEN__" data-track-index="1" data-layout-allow-overlap data-layout-allow-overflow>
        <svg class="svg-full" width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg">{snow}</svg>
      </section>

      <section id="story" class="clip" data-start="0" data-duration="__STORY__" data-track-index="3">
        <div class="block step-label" id="h1">Baking for the big night...</div>
        <div class="block step-label" id="h2" style="opacity:0">Bake from a trusted pantry with <span class="hl">SUSE Application Collection</span></div>
        <svg id="santa-svg" class="svg-full" width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg"><g transform="translate(306 810)"><g id="santa" opacity="0"><g transform="scale(2.4)">{SANTA}</g><text x="0" y="132" text-anchor="middle" font-family="SUSE Mono, ui-monospace, monospace" font-weight="500" font-size="29" fill="#90ebcd">Santa</text></g></g></svg>
        {STAGE}
        {callouts}
      </section>

      <section id="end" class="clip" data-hold data-start="__END__" data-duration="__ENDD__" data-track-index="3">
        {TREE}
        <div class="block end-h" id="e-h1" style="top: 300px; width: 1300px">Ready for</div>
        <div class="block end-h" id="e-h2" style="top: 428px; width: 1300px">the big night.</div>
        <div class="block end-sub" id="e-sub" style="top: 610px; width: 1400px">Build on a trusted base.</div>
        <div class="block mono" id="e-cta" style="top: 694px; width: 1300px; font-size: 38px; color: var(--fog6)">SUSE Application Collection</div>
        <svg id="e-santa" width="170" height="170" viewBox="-38 -38 76 76" xmlns="http://www.w3.org/2000/svg" style="position:absolute; left:72px; top:790px; opacity:0">{SANTA}</svg>
        <div id="e-santa-cap" class="mono" style="position:absolute; left:72px; top:968px; width:170px; text-align:center; font-size:32px; color: var(--mint); opacity:0">Santa</div>
        <svg id="e-ms" width="170" height="170" viewBox="-38 -38 76 76" xmlns="http://www.w3.org/2000/svg" style="position:absolute; left:282px; top:790px; opacity:0">{MRS}</svg>
        <div id="e-ms-cap" class="mono" style="position:absolute; left:257px; top:968px; width:220px; text-align:center; font-size:32px; color: var(--mint); opacity:0">Mrs. Santa</div>
      </section>

      <section id="logo-clip" class="clip" data-start="0" data-duration="__LEN__" data-track-index="4">
        <img class="logo" id="logo" src="assets/SUSE_Logo-hor_L_Green-White-neg_sRGB.svg" alt="SUSE" />
      </section>

      <audio id="music" src="assets/531_full_cinnamon-chocolate_0124.wav" data-start="0" data-duration="__LEN__" data-track-index="10" data-volume="0.6" data-fade-in="1.5" data-fade-out="4"></audio>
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

        // ---- scene 1: Mrs. Santa is baking; the kitchen
        initTyper("h1", 0.4, 24);
        tl.fromTo("#santa", { opacity: 0, y: 50 }, { opacity: 1, y: 0, duration: 0.7, ease: "back.out(1.8)" }, 0.8);
        say("co0", 1.6, 2.8);
        fadeUp("#cnt", 5.0, 24); fadeUp("#ms", 5.2, 24); fadeUp("#plank", 5.4, 16);
        for (let i = 0; i < 3; i++) fadeUp("#jg" + i, 5.9 + 0.45 * i, 24);

        // ---- scene 2: the unlabeled jar
        fadeUp("#jgm", 8.2, 24);
        tl.to("#jm-body", { attr: { stroke: PERSIMMON, "stroke-width": 6 }, duration: 0.4 }, 8.6);
        tl.to("#jm-lid", { attr: { fill: PERSIMMON }, duration: 0.4 }, 8.6);
        fadeUp("#flag", 8.7, 14);
        say("ms1", 8.6, 2.9);
        show("#unk", 11.9, 0.5);
        say("co2", 11.9, 2.8);
        say("co3", 15.1, 2.6);

        // ---- scene 3: the source: SUSE Application Collection
        hide("#h1", 17.9);
        tl.fromTo("#h2", { opacity: 0 }, { opacity: 1, duration: 0.1 }, 18.5);
        initTyper("h2", 18.5, 24);
        fadeUp("#pantry", 18.9, 24);
        say("co4", 19.1, 3.0);
        tl.fromTo("#flyer", { opacity: 0, x: 0, y: 0 }, { opacity: 1, duration: 0.3 }, 20.5);
        tl.fromTo("#flyer", { x: 0, y: 0 }, { x: __FDX__, y: __FDY__, duration: 1.2, ease: "power2.inOut", immediateRender: false }, 20.7);
        hide("#jgm", 21.3, 0.4); hide("#flag", 21.1, 0.5); hide("#unk", 20.9, 0.4);

        // ---- scene 4: the ingredient label (checkmark report, wording B); the kitchen dims behind it
        tl.to("#world", { opacity: 0.1, duration: 0.6, ease: "power2.inOut" }, 23.2);
        fadeUp("#s9-pa", 23.6, 16);
        tl.fromTo("#s9-prog", { attr: { width: 0 } }, { attr: { width: 736 }, duration: 1.2, ease: "power1.inOut" }, 23.9);
        [25.0, 26.0, 27.0, 28.0].forEach((t, i) => fadeUp("#s9-pr" + i, t, 10));   // who made it, what is in it, anything nasty, does it matter
        fadeUp("#s9-seal", 29.0, 12);                                              // not tampered with
        fadeUp("#co5", 23.8, 16); initTyper("co5-a", 24.05, 42); initTyper("co5-b", 24.8, 42); fadeOut("#co5", 29.8);
        hide("#verify", 31.6);
        tl.to("#world", { opacity: 1, duration: 0.6, ease: "power2.inOut" }, 31.8);

        // ---- scene 5: check again: every jar green
        say("ms2", 32.4, 2.0);
        tl.to(".jf", { attr: { fill: GREEN }, duration: 1.2, ease: "power2.inOut" }, 33.2);
        say("co7", 34.9, 3.4);
        fadeOut("#stage", 38.7); fadeOut("#h2", 38.7); fadeOut("#santa", 38.7);

        // ---- end card
        fadeUp("#e-h1", __END__ + 0.6);
        fadeUp("#e-h2", __END__ + 1.6);
        fadeUp("#e-sub", __END__ + 3.0);
        fadeUp("#e-cta", __END__ + 3.8, 14);
        tl.fromTo("#e-santa", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.7, ease: "back.out(1.8)" }, __END__ + 4.6);
        fadeUp("#e-santa-cap", __END__ + 5.0, 12);
        tl.fromTo("#e-ms", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.7, ease: "back.out(1.8)" }, __END__ + 5.0);
        fadeUp("#e-ms-cap", __END__ + 5.4, 12);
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
subs = {"__FDX__": str(FLY_DX), "__FDY__": str(FLY_DY), "__LEN__": "50", "__STORY__": str(STORY), "__END__": str(END), "__ENDD__": str(round(LEN - END, 1))}
for k, v in subs.items():
    BODY = BODY.replace(k, v)
    JS = JS.replace(k, v)
html = ('<!doctype html>\n<html lang="en">\n  <head>\n    <meta charset="UTF-8" />\n    <meta name="viewport" content="width=1920, height=1080" />\n'
        '    <title>Santa Application Collection</title>\n    <script src="assets/vendor/gsap.min.js"></script>\n    <style>' + CSS + '    </style>\n  </head>\n  <body>'
        + BODY + '    <script>' + JS + '    </script>\n  </body>\n</html>\n')
open(OUT, "w").write(html)
print("ok", len(html))
