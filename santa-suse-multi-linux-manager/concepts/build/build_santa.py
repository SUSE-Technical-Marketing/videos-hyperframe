import json, math, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "shared" / "lib"))
from suse_parts import inline, snow as make_snow
OUT = "/Users/jerp/src/suse-tmm/hyperframe/santa-suse-multi-linux-manager/index.html"
MONO = 'font-family="SUSE Mono, ui-monospace, monospace" font-weight="500"'

# Santa checks his reindeer before the big night: some need a patch. SUSE Multi Linux Manager shows pending / patched in one place. Santa only.
NF = 110
snow = make_snow(NF)
SANTA = inline("santa")
END_RUD = inline("reindeer", prefix="er-")

NAMES = ["Rudolph", "Dasher", "Dancer", "Blitzen", "Comet", "Cupid", "Prancer", "Vixen"]
PENDING = [True, True, True, True, True, True, False, False]      # Comet and Cupid look fine but are pending too
N = len(NAMES)
RX = [790 + 140 * i for i in range(N)]
RY, RS = 330, 1.6
CX, CY, CW, CH = 740, 500, 1100, 480                               # console panel
HEAD, ROWH = 64, 51
BTN = (1650, CY + 8, 160, 48)                                      # "Patch" button x, y, w, h

reindeer = "".join(
    f'<g transform="translate({RX[i]} {RY}) scale({RS})"><g id="rf{i}" opacity="0"><g id="ra{i}">{inline("reindeer", prefix=f"r{i}-")}</g></g></g>'
    f'<text id="rn{i}" x="{RX[i]}" y="{RY + 36 * RS + 32:.0f}" text-anchor="middle" {MONO} font-size="24" fill="#90ebcd" opacity="0">{NAMES[i]}</text>'
    for i in range(N))


def pill(i, kind, x, y):
    fill, txt = ("#fe7c3f", "pending") if kind == "pp" else ("#30ba78", "patched")
    op = 1 if (kind == "pp") == PENDING[i] else 0
    return (f'<g id="{kind}{i}" opacity="{op}"><rect x="{x}" y="{y}" width="170" height="36" rx="18" fill="{fill}"/>'
            f'<text x="{x + 85}" y="{y + 26}" text-anchor="middle" {MONO} font-size="24" fill="#0c322c">{txt}</text></g>')


rows = ""
for i in range(N):
    y = CY + HEAD + ROWH * i
    rows += (f'<g id="row{i}" opacity="0"><line x1="{CX + 24}" y1="{y}" x2="{CX + CW - 24}" y2="{y}" stroke="#90ebcd" stroke-opacity="0.25" stroke-width="2"/>'
             f'<text x="{CX + 40}" y="{y + 35}" {MONO} font-size="28" fill="#ffffff">{NAMES[i]}</text>'
             f'{pill(i, "pp", CX + CW - 40 - 170, y + 7)}{pill(i, "pd", CX + CW - 40 - 170, y + 7)}</g>')
npend = sum(PENDING)
CONSOLE = (f'<g id="con" opacity="0"><rect x="{CX}" y="{CY}" width="{CW}" height="{CH}" rx="24" fill="#025937" stroke="#90ebcd" stroke-width="3"/>'
           f'<text x="{CX + 40}" y="{CY + 42}" {MONO} font-size="28" fill="#90ebcd">Systems</text>'
           f'<text id="cnt-a" x="{CX + 330}" y="{CY + 42}" {MONO} font-size="28" fill="#fe7c3f">{npend} pending</text>'
           f'<text id="cnt-b" x="{CX + 330}" y="{CY + 42}" {MONO} font-size="28" fill="#30ba78" opacity="0">all patched</text>'
           f'<g id="send"><rect id="send-bg" x="{BTN[0]}" y="{BTN[1]}" width="{BTN[2]}" height="{BTN[3]}" rx="24" fill="#30ba78"/>'
           f'<text x="{BTN[0] + BTN[2] // 2}" y="{BTN[1] + 34}" text-anchor="middle" {MONO} font-size="28" fill="#0c322c">Patch</text></g></g>' + rows)
PX, PY = BTN[0] + BTN[2] // 2, BTN[1] + BTN[3] // 2

PUFF = "".join(f'<circle id="pf{k}" cx="{RX[0]}" cy="{RY + 20}" r="{[6, 4.5, 4][k]}" fill="#90ebcd" opacity="0"/>' for k in range(3))
STAGE = f'''
        <svg id="stage-svg" class="svg-full" width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg" data-layout-allow-overlap>
          <g id="stage">
            {reindeer}
            {PUFF}
            {CONSOLE}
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

callouts = (bubble("co0", "Reindeer check before<br>the big night.")
            + bubble("co1", "Wait. Rudolph's nose<br>isn't steady.")
            + bubble("co2", "Is it a cold?<br>Could the others<br>catch it too?")
            + bubble("co3", "Comet and Cupid look<br>fine, but they're<br>pending too.")
            + bubble("co4", "Patch them all.")
            + bubble("co5", "There's the red nose!<br>All patched."))

BODY = f'''
    <div id="root" data-composition-id="main" data-start="0" data-duration="__LEN__" data-width="1920" data-height="1080">

      <section id="snow-clip" class="clip" data-start="0" data-duration="__LEN__" data-track-index="1" data-layout-allow-overlap data-layout-allow-overflow>
        <svg class="svg-full" width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg">{snow}</svg>
      </section>

      <section id="story" class="clip" data-start="0" data-duration="__STORY__" data-track-index="3">
        <div class="block step-label" id="h1">Getting ready for the big night...</div>
        <div class="block step-label" id="h2" style="opacity:0">See and patch every system with <span class="hl">SUSE Multi Linux Manager</span></div>
        <svg id="santa-svg" class="svg-full" width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg"><g transform="translate(306 810)"><g id="santa" opacity="0"><g transform="scale(2.4)">{SANTA}</g><text x="0" y="132" text-anchor="middle" font-family="SUSE Mono, ui-monospace, monospace" font-weight="500" font-size="29" fill="#90ebcd">Santa</text></g></g></svg>
        {STAGE}
        {callouts}
      </section>

      <section id="end" class="clip" data-hold data-start="__END__" data-duration="__ENDD__" data-track-index="3">
        {TREE}
        <div class="block end-h" id="e-h1" style="top: 300px; width: 1300px">Patched before</div>
        <div class="block end-h" id="e-h2" style="top: 428px; width: 1300px">the big night.</div>
        <div class="block end-sub" id="e-sub" style="top: 610px; width: 1400px">See what's pending. Patch it all.</div>
        <div class="block mono" id="e-cta" style="top: 694px; width: 1300px; font-size: 38px; color: var(--fog6)">SUSE Multi Linux Manager</div>
        <svg id="e-santa" width="170" height="170" viewBox="-38 -38 76 76" xmlns="http://www.w3.org/2000/svg" style="position:absolute; left:72px; top:790px; opacity:0">{SANTA}</svg>
        <div id="e-santa-cap" class="mono" style="position:absolute; left:72px; top:968px; width:170px; text-align:center; font-size:32px; color: var(--mint); opacity:0">Santa</div>
        <svg id="e-rud" width="170" height="170" viewBox="-38 -38 76 76" xmlns="http://www.w3.org/2000/svg" style="position:absolute; left:282px; top:790px; opacity:0">{END_RUD}</svg>
        <div id="e-rud-cap" class="mono" style="position:absolute; left:282px; top:968px; width:170px; text-align:center; font-size:32px; color: var(--mint); opacity:0">Rudolph</div>
      </section>

      <section id="logo-clip" class="clip" data-start="0" data-duration="__LEN__" data-track-index="4">
        <img class="logo" id="logo" src="assets/SUSE_Logo-hor_L_Green-White-neg_sRGB.svg" alt="SUSE" />
      </section>

      <audio id="music" src="assets/531_full_twinkling-angels_0145.wav" data-start="0" data-duration="__LEN__" data-track-index="10" data-volume="0.62" data-fade-in="1.5" data-fade-out="4"></audio>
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
        const TS = 7.8, PT = __PT__, RX0 = __RX0__, RY0 = __RY0__;                       // trouble starts; the time each reindeer's row is patched
        const N = __N__;

        // ---- scene 1: the stable
        initTyper("h1", 0.4, 24);
        tl.fromTo("#santa", { opacity: 0, y: 50 }, { opacity: 1, y: 0, duration: 0.7, ease: "back.out(1.8)" }, 0.8);
        say("co0", 1.6, 3.0);
        for (let i = 0; i < N; i++) { fadeUp("#rf" + i, 4.6 + 0.35 * i, 20); fadeUp("#rn" + i, 4.9 + 0.35 * i, 10); }

        // ---- scene 2: something is off (Rudolph's nose, Dasher, Dancer, Blitzen: see render())
        say("co1", 7.6, 3.4);
        hide("#h1", 10.4);
        tl.fromTo("#h2", { opacity: 0 }, { opacity: 1, duration: 0.1 }, 11.0);
        initTyper("h2", 11.0, 24);
        say("co2", 11.6, 3.2);

        // ---- scene 3: the console shows every system: pending or patched
        fadeUp("#con", 12.4, 24);
        for (let i = 0; i < N; i++) fadeUp("#row" + i, 13.0 + 0.3 * i, 14);
        say("co3", 15.6, 3.4);

        // ---- scene 4: one click patches them all
        say("co4", 20.2, 1.8);
        const PX = __PX__, PY = __PY__;
        tl.set("#ptr", { x: 1980, y: 800, opacity: 0 }, 0);
        tl.to("#ptr", { opacity: 1, duration: 0.3 }, 20.5);
        tl.to("#ptr", { x: PX, y: PY, duration: 1.1, ease: "power2.inOut" }, 20.5);
        tl.to("#ptr", { y: PY + 5, duration: 0.08, ease: "power1.in" }, 21.62);
        tl.to("#ptr", { y: PY, duration: 0.12, ease: "power1.out" }, 21.7);
        tl.fromTo("#rip", { attr: { r: 6 }, opacity: 0.8 }, { attr: { r: 40 }, opacity: 0, duration: 0.6, ease: "power2.out" }, 21.7);
        tl.to("#ptr", { opacity: 0, duration: 0.5, ease: "power2.in" }, 22.9);
        tl.to("#send-bg", { attr: { fill: "#ffffff" }, duration: 0.2 }, 21.7);
        tl.to("#send-bg", { attr: { fill: GREEN }, duration: 0.5 }, 22.0);
        PT.forEach((at, i) => { hide("#pp" + i, at, 0.3); show("#pd" + i, at + 0.1, 0.4); });
        hide("#cnt-a", PT[PT.length - 1] + 0.6, 0.4); show("#cnt-b", PT[PT.length - 1] + 0.8, 0.5);

        // ---- scene 5: all patched
        say("co5", 27.0, 4.2);
        fadeOut("#stage", 32.2); fadeOut("#h2", 32.2); fadeOut("#santa", 32.2);

        // ---- end card
        fadeUp("#e-h1", __END__ + 0.6);
        fadeUp("#e-h2", __END__ + 1.6);
        fadeUp("#e-sub", __END__ + 3.0);
        fadeUp("#e-cta", __END__ + 3.8, 14);
        tl.fromTo("#e-santa", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.7, ease: "back.out(1.8)" }, __END__ + 4.6);
        fadeUp("#e-santa-cap", __END__ + 5.0, 12);
        tl.fromTo("#e-rud", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.7, ease: "back.out(1.8)" }, __END__ + 5.0);
        fadeUp("#e-rud-cap", __END__ + 5.4, 12);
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

          // reindeer: trouble from TS until that reindeer's row is patched
          const bad = (i) => t >= TS && t < PT[i], u = t - TS;
          // Rudolph (0): healthy = solid red nose; a cold = the nose flashes icy mint, with a sneeze now and then
          const NOSEC = PERSIMMON;
          if (bad(0)) {
            const lit = Math.sin(17 * t) + Math.sin(29 * t + 1) > -0.6;
            set("r0-nose", "fill", lit ? "#ffffff" : "#0c322c"); set("r0-nose-glow", "fill", MINT); set("r0-nose-glow", "opacity", lit ? 0.55 : 0.05);
          } else { set("r0-nose", "fill", NOSEC); set("r0-nose-glow", "fill", NOSEC); set("r0-nose-glow", "opacity", (0.4 + 0.1 * Math.sin(2.4 * t)).toFixed(3)); }
          const su0 = ((u % 2.6) + 2.6) % 2.6, sp = bad(0) ? (su0 - 1.8) / 0.7 : -1;        // sneeze: lean back, then snap forward and puff
          const qq = (sp - 0.4) / 0.6, lean = sp < 0 || sp > 1 ? 0 : sp < 0.4 ? -9 * sm(sp / 0.4) : (-9 + 17 * sm(qq / 0.25)) * Math.exp(-3 * Math.max(0, qq - 0.25));
          set("ra0", "transform", "rotate(" + lean.toFixed(2) + " 0 20)");
          for (let k = 0; k < 3; k++) {
            const q = (sp - 0.4) / 0.6, on = sp >= 0.4 && sp <= 1, d = 18 + 70 * q, ang = [-0.5, 0.15, 0.8][k];
            set("pf" + k, "cx", (RX0 + 4 + Math.sin(ang) * d * 0.8).toFixed(1)); set("pf" + k, "cy", (RY0 + 24 + Math.cos(ang) * d).toFixed(1));
            set("pf" + k, "opacity", on ? (0.95 * (1 - q * q)).toFixed(3) : 0);
          }
          // the other reindeer have plain dark noses; Rudolph on the end card has the red one
          for (let k = 1; k < N; k++) { set("r" + k + "-nose", "fill", "#0c322c"); set("r" + k + "-nose", "r", 3.2); set("r" + k + "-nose-glow", "opacity", 0); }
          set("er-nose", "fill", NOSEC); set("er-nose-glow", "fill", NOSEC); set("er-nose-glow", "opacity", 0.4);
          // Dasher (1): limps, head dipping slowly
          const dr = bad(1) ? 9 * Math.sin(2.2 * u) : 0, dd = bad(1) ? 3 * Math.abs(Math.sin(2.2 * u)) : 0;
          set("ra1", "transform", "rotate(" + dr.toFixed(2) + " 0 20) translate(0 " + dd.toFixed(2) + ")");
          // Dancer (2): stumbles every 2.4 s
          const su = ((u % 2.4) + 2.4) % 2.4, sr = bad(2) ? 16 * Math.sin(9 * su) * Math.exp(-3 * su) : 0;
          set("ra2", "transform", "rotate(" + sr.toFixed(2) + " 0 20)");
          // Blitzen (3): yawns every 3 s, eyes shut and mouth open
          const yu = ((u % 3) + 3) % 3 / 3, yo = bad(3) ? (yu < 0.15 ? yu / 0.15 : yu < 0.55 ? 1 : yu < 0.7 ? 1 - (yu - 0.55) / 0.15 : 0) : 0;
          set("r3-mouth", "opacity", yo.toFixed(3)); set("r3-eyes", "opacity", (1 - yo).toFixed(3)); set("r3-eyes-closed", "opacity", yo.toFixed(3));
          set("ra3", "transform", "rotate(" + (-6 * yo).toFixed(2) + " 0 20)");
          runTypers(t);
        }
        const proxy = { t: 0 };
        tl.fromTo(proxy, { t: 0 }, { t: __LEN__, duration: __LEN__, ease: "none", onUpdate: () => render(proxy.t) }, 0);
        render(0);
        window.__timelines = window.__timelines || {};
        window.__timelines["main"] = tl;
      })();
'''

STORY = 32.8; END = 33.2; LEN = 46.0
PT = [round(22.1 + 0.7 * i, 1) for i, p in enumerate(PENDING) if p]
subs = {"__RX0__": str(RX[0]), "__RY0__": str(RY), "__PT__": json.dumps(PT), "__N__": str(N), "__PX__": str(PX), "__PY__": str(PY), "__LEN__": "46", "__STORY__": str(STORY), "__END__": str(END), "__ENDD__": str(round(LEN - END, 1))}
for k, v in subs.items():
    BODY = BODY.replace(k, v)
    JS = JS.replace(k, v)
html = ('<!doctype html>\n<html lang="en">\n  <head>\n    <meta charset="UTF-8" />\n    <meta name="viewport" content="width=1920, height=1080" />\n'
        '    <title>Santa SUSE Multi Linux Manager</title>\n    <script src="assets/vendor/gsap.min.js"></script>\n    <style>' + CSS + '    </style>\n  </head>\n  <body>'
        + BODY + '    <script>' + JS + '    </script>\n  </body>\n</html>\n')
open(OUT, "w").write(html)
print("ok", len(html), PT)
