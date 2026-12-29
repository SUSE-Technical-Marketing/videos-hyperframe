import json, math, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "shared" / "lib"))
from suse_parts import inline, snow as make_snow, landscape, LAND_SPEED
OUT = "/Users/jerp/src/suse-tmm/hyperframe/santa-application-collection/index.html"
MONO = 'font-family="SUSE Mono, ui-monospace, monospace" font-weight="500"'
SANS = 'font-family="SUSE, system-ui, sans-serif"'

# ---------- snow (shared generator)
NF = 110
snow = make_snow(NF)

# ---------- Santa headshot (shared art: shared/lib/svg/santa.svg)
SANTA = inline("santa")

# ---------- dimmed snowy landscape we travel over (shared generator)
land = landscape()
LSPEED = LAND_SPEED

# ---------- the sleigh and its parts, placed around it (right of the Santa column)
SLEIGH = '<g id="sleigh" opacity="0">' + inline("sleigh", wrap_id="sleigh-art", transform="translate(940 520) scale(0.85)") + '</g>'

TW, TH, BH, TGAP = 244, 84, 70, 8
APPS = [  # name, base label, stack left, stack top, line start (on the stack), anchor (on the sleigh)
    ("gift-tracker", "Node.js", 590, 553, (834, 595), (950, 595)),          # straight, horizontal: the one with the problem
    ("telemetry", "base container", 1604, 820, (1604, 862), (1416, 775)),   # diagonal, to the runner
    ("autopilot", "base container", 1048, 250, (1170, 412), (1170, 605)),   # straight, vertical, to the seat
    ("route-planner", "base container", 1318, 250, (1440, 412), (1380, 596)),  # diagonal, to the dashboard
    ("weather-feed", "base container", 1604, 420, (1604, 462), (1479, 542)),   # diagonal, to the antenna
]
stacks = ""
lines = ""
for i, (name, base, x, y, (sx, sy), (ax, ay)) in enumerate(APPS):
    cx = x + TW // 2
    by = y + TH + TGAP
    lines += (f'<g id="lg{i}" opacity="0"><line id="ln{i}" x1="{sx}" y1="{sy}" x2="{ax}" y2="{ay}" stroke="#bababa" stroke-width="3.5" stroke-dasharray="10 8"/>'
              f'<circle id="dt{i}" cx="{ax}" cy="{ay}" r="9" fill="#bababa"/></g>')
    stacks += (f'<g id="sg{i}">'
               f'<g id="bs{i}" opacity="0"><rect id="br{i}" x="{x}" y="{by}" width="{TW}" height="{BH}" rx="16" fill="#01564a" stroke="#90ebcd" stroke-width="3"/>'
               f'<text x="{cx}" y="{by+44}" text-anchor="middle" {MONO} font-size="26" fill="#90ebcd">{base}</text></g>'
               f'<g id="tg{i}" opacity="0"><rect id="tr{i}" x="{x}" y="{y}" width="{TW}" height="{TH}" rx="18" fill="#025937" stroke="#90ebcd" stroke-width="3"/>'
               f'<text id="tt{i}" x="{cx}" y="{y+52}" text-anchor="middle" {MONO} font-size="28" fill="#ffffff">{name}</text></g>'
               f'</g>')

# the problem: a label on gift-tracker, "source unknown" under its base
GX, GY = APPS[0][2], APPS[0][3]
flag = (f'<g id="flag" opacity="0"><rect x="{GX}" y="{GY-52}" width="{TW}" height="44" rx="22" fill="#fe7c3f"/>'
        f'<text x="{GX+TW//2}" y="{GY-21}" text-anchor="middle" {MONO} font-size="28" fill="#0c322c">Node2Shell</text></g>'
        f'<text id="unk" x="{GX+TW//2}" y="{GY+TH+TGAP+BH+38}" text-anchor="middle" {MONO} font-size="26" fill="#fe7c3f" opacity="0">source unknown</text>')

# the source: the SUSE Application Collection shelf (bottom left), with a Node.js and a base container
SHX, SHY, SHW, SHH = 590, 836, 560, 172
shelf = (f'<g id="shelf" opacity="0"><rect x="{SHX}" y="{SHY}" width="{SHW}" height="{SHH}" rx="22" fill="#025937" stroke="#90ebcd" stroke-width="3"/>'
         f'<text x="{SHX+28}" y="{SHY+146}" {MONO} font-size="26" fill="#90ebcd">SUSE Application Collection</text>'
         f'<rect x="{SHX+24}" y="{SHY+26}" width="{TW}" height="{BH}" rx="16" fill="#01564a" stroke="#90ebcd" stroke-width="3"/>'
         f'<text x="{SHX+24+TW//2}" y="{SHY+26+44}" text-anchor="middle" {MONO} font-size="26" fill="#90ebcd">Node.js</text>'
         f'<rect x="{SHX+24+TW+16}" y="{SHY+26}" width="{TW}" height="{BH}" rx="16" fill="#01564a" stroke="#90ebcd" stroke-width="3"/>'
         f'<text x="{SHX+24+TW+16+TW//2}" y="{SHY+26+44}" text-anchor="middle" {MONO} font-size="26" fill="#90ebcd">base container</text></g>')
SLOT_X, SLOT_Y = GX, GY + TH + TGAP
FLY_X, FLY_Y = SHX + 24, SHY + 26
srcline = (f'<line id="srcln" x1="{GX+TW//2}" y1="{SHY}" x2="{GX+TW//2}" y2="{SLOT_Y+BH+4}" stroke="#90ebcd" stroke-width="3.5" stroke-dasharray="10 8" opacity="0"/>')
flyer = (f'<g id="flyer" opacity="0"><rect x="{FLY_X}" y="{FLY_Y}" width="{TW}" height="{BH}" rx="16" fill="#01564a" stroke="#90ebcd" stroke-width="3"/>'
         f'<text x="{FLY_X+TW//2}" y="{FLY_Y+44}" text-anchor="middle" {MONO} font-size="26" fill="#90ebcd">Node.js</text></g>')
FLY_DX, FLY_DY = SLOT_X - FLY_X, SLOT_Y - FLY_Y
scan = ('<g id="scan" opacity="0"><rect x="0" y="236" width="70" height="790" fill="#ffffff" opacity="0.07"/>'
        '<rect x="66" y="236" width="4" height="790" rx="2" fill="#90ebcd" opacity="0.85"/></g>')

# the "checkmark report" from the first film (scene 9): a verify panel with checked rows and a signature strip
VERIFY = inline("verify-panel", prefix="s9-", wrap_id="verify", transform="translate(930 215)", hide=["pa", "pr0", "pr1", "pr2", "pr3", "seal"])

STAGE = f'''
        <svg id="stage-svg" class="svg-full" width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg" data-layout-allow-overlap>
          <g id="stage">
            <g id="world">
            {SLEIGH}
            <g id="lines">{lines}</g>
            {stacks}
            {flag}
            {shelf}
            {srcline}
            {flyer}
            {scan}
            </g>
            {VERIFY}
          </g>
        </svg>'''


# ---------- the lighted tree on the end card (same tree as the Liz films)
# floor, tree (with lights) and gifts: shared art. tree.svg and gifts.svg are drawn around the tree axis on the ground line.
TREE = ('<svg id="tree-svg" class="svg-full" width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg">'
        + inline("floor", wrap_id="xfloor", transform="translate(0 1012)", opacity=0)
        + '<g transform="translate(1650 1012)">'
        + inline("tree", prefix="x", wrap_id="tree", opacity=0)
        + inline("gifts", prefix="x", hide=["g0", "g1", "g2"])
        + '</g></svg>')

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

CO = [
    ("co1", "gift-tracker has the Node2Shell vulnerability."),
    ("co2", "No tracker, no idea where the gifts go."),
    ("co3", "Or worse: someone else finds them."),
    ("co4", "Take Node.js from a source I trust."),
    ("co6", "Check again."),
    ("co7", "All clear. Ready for the big night."),
]
callouts = "".join(f'''
        <div class="co" id="{i}" style="opacity:0" data-layout-allow-overlap><span class="ln" id="{i}-tx">{t}</span></div>''' for i, t in CO)
callouts = callouts.replace('<div class="co" id="co1" style="opacity:0"', '<div class="co" id="co1" style="opacity:0; width:468px; padding-left:26px; padding-right:26px"').replace('<span class="ln" id="co1-tx">gift-tracker has the Node2Shell vulnerability.</span>', '<span class="ln" id="co1-tx" style="font-size:36px">gift-tracker has the<br>Node2Shell vulnerability.</span>')
callouts += '''
        <div class="co" id="co5" style="opacity:0" data-layout-allow-overlap><span class="ln" id="co5-a">I only trust</span><span class="ln" id="co5-b">what I can verify.</span></div>'''

BODY = f'''
    <div id="root" data-composition-id="main" data-start="0" data-duration="__LEN__" data-width="1920" data-height="1080">

      <section id="land-clip" class="clip" data-start="0" data-duration="__STORY__" data-track-index="0" data-layout-allow-overlap data-layout-allow-overflow>
        <svg id="land-svg" class="svg-full" width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg"><g id="land" opacity="0">{land}</g></svg>
      </section>

      <section id="snow-clip" class="clip" data-start="0" data-duration="__LEN__" data-track-index="1" data-layout-allow-overlap data-layout-allow-overflow>
        <svg class="svg-full" width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg">{snow}</svg>
      </section>

      <section id="story" class="clip" data-start="0" data-duration="__STORY__" data-track-index="3">
        <div class="block step-label" id="h1">Getting the sleigh ready...</div>
        <div class="block step-label" id="h2" style="opacity:0">Build on a trusted base with <span class="hl">SUSE Application Collection</span></div>
        <div class="co" id="co0" style="opacity:0; width:660px" data-layout-allow-overlap><span class="ln" id="co0-tx">Pre-flight check.</span></div>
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
      </section>

      <section id="logo-clip" class="clip" data-start="0" data-duration="__LEN__" data-track-index="4">
        <img class="logo" id="logo" src="assets/SUSE_Logo-hor_L_Green-White-neg_sRGB.svg" alt="SUSE" />
      </section>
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
        const LAND = __LAND__;
        const XL = 15, XLT = Array.from({ length: XL }, (_, i) => __END__ + 1.2 + 0.22 * i);
        const N = 5, PERSIMMON = "#fe7c3f", MINT = "#90ebcd", GREEN = "#30ba78";
        const sweep = (t0) => {
          tl.fromTo("#scan", { opacity: 0, x: 500 }, { opacity: 1, duration: 0.3, ease: "power1.out" }, t0);
          tl.fromTo("#scan", { x: 500 }, { x: 1840, duration: 2.0, ease: "none", immediateRender: false }, t0);
          tl.to("#scan", { opacity: 0, duration: 0.3, ease: "power1.in" }, t0 + 1.8);
        };

        // ---- scene 1: pre-flight check; the sleigh and its parts, each on its base
        tl.fromTo("#land", { opacity: 0 }, { opacity: 1, duration: 1.4, ease: "power2.out" }, 0);
        tl.fromTo("#land", { opacity: 1 }, { opacity: 0, duration: 1.2, ease: "power2.inOut", immediateRender: false }, 4.2);
        initTyper("h1", 0.4, 24);
        tl.fromTo("#santa", { opacity: 0, y: 50 }, { opacity: 1, y: 0, duration: 0.7, ease: "back.out(1.8)" }, 0.8);
        say("co0", 1.6, 2.8);
        fadeUp("#sleigh", 4.8, 24);
        for (let i = 0; i < N; i++) { fadeUp("#tg" + i, 5.2 + 0.45 * i, 24); fadeUp("#bs" + i, 5.35 + 0.45 * i, 24); show("#lg" + i, 5.6 + 0.45 * i, 0.5); }

        // ---- scene 2: the check finds a problem in gift-tracker
        sweep(7.6);
        tl.to("#tr0", { attr: { stroke: PERSIMMON, "stroke-width": 6 }, duration: 0.4 }, 8.0);
        tl.to("#br0", { attr: { stroke: PERSIMMON, "stroke-width": 6 }, duration: 0.4 }, 8.0);
        tl.to("#ln0", { attr: { stroke: PERSIMMON }, duration: 0.4 }, 8.1);
        tl.to("#dt0", { attr: { fill: PERSIMMON }, duration: 0.4 }, 8.1);
        show("#sack-o", 8.2, 0.5);
        fadeUp("#flag", 8.1, 14);
        say("co1", 8.4, 3.0);
        show("#unk", 11.6, 0.5);
        say("co2", 11.6, 3.0);
        say("co3", 14.8, 3.0);

        // ---- scene 3: the source: SUSE Application Collection
        hide("#h1", 17.6);
        tl.fromTo("#h2", { opacity: 0 }, { opacity: 1, duration: 0.1 }, 18.2);
        initTyper("h2", 18.2, 24);
        fadeUp("#shelf", 18.6, 24);
        say("co4", 18.8, 3.2);
        show("#srcln", 20.2, 0.5);
        tl.fromTo("#flyer", { opacity: 0, x: 0, y: 0 }, { opacity: 1, duration: 0.3 }, 20.4);
        tl.fromTo("#flyer", { x: 0, y: 0 }, { x: __FDX__, y: __FDY__, duration: 1.2, ease: "power2.inOut", immediateRender: false }, 20.6);
        hide("#bs0", 21.4, 0.3); hide("#unk", 20.4, 0.4);
        tl.to("#tr0", { attr: { stroke: MINT, "stroke-width": 3 }, duration: 0.5 }, 21.6);
        tl.to("#ln0", { attr: { stroke: MINT }, duration: 0.5 }, 21.6);
        tl.to("#dt0", { attr: { fill: MINT }, duration: 0.5 }, 21.6);
        hide("#sack-o", 21.6, 0.5); hide("#flag", 21.6, 0.5);
        hide("#srcln", 22.0, 0.5);

        // ---- scene 4: the checkmark report (from the first film): everything else dims behind it
        tl.to("#world", { opacity: 0.1, duration: 0.6, ease: "power2.inOut" }, 22.6);
        fadeUp("#s9-pa", 23.0, 16);
        tl.fromTo("#s9-prog", { attr: { width: 0 } }, { attr: { width: 736 }, duration: 1.2, ease: "power1.inOut" }, 23.3);
        [24.4, 25.4, 26.4, 27.4].forEach((t, i) => fadeUp("#s9-pr" + i, t, 10));   // provenance, SBOM, scans, OpenVEX
        fadeUp("#s9-seal", 28.4, 12);                                                // the signature strip
        fadeUp("#co5", 23.2, 16); initTyper("co5-a", 23.45, 42); initTyper("co5-b", 24.2, 42); fadeOut("#co5", 29.2);
        hide("#verify", 31.0);
        tl.to("#world", { opacity: 1, duration: 0.6, ease: "power2.inOut" }, 31.2);

        // ---- scene 5: check again: everything green
        say("co6", 31.7, 2.0);
        sweep(31.9);
        tl.to(".sf", { attr: { fill: GREEN }, duration: 1.2, ease: "power2.inOut" }, 32.5);
        tl.to("#ln0, #ln1, #ln2, #ln3, #ln4", { attr: { stroke: MINT }, duration: 0.6 }, 32.5);
        tl.to("#dt1, #dt2, #dt3, #dt4", { attr: { fill: MINT }, duration: 0.6 }, 32.5);
        for (let i = 0; i < N; i++) {
          tl.to("#tr" + i, { attr: { fill: GREEN }, duration: 0.8, ease: "power2.inOut" }, 32.7 + 0.15 * i);
          tl.to("#tt" + i, { attr: { fill: "#0c322c" }, duration: 0.8, ease: "power2.inOut" }, 32.7 + 0.15 * i);
        }
        say("co7", 34.1, 3.4);
        fadeOut("#stage", 37.9); fadeOut("#h2", 37.9); fadeOut("#santa", 37.9);

        // ---- end card
        fadeUp("#e-h1", __END__ + 0.6);
        fadeUp("#e-h2", __END__ + 1.6);
        fadeUp("#e-sub", __END__ + 3.0);
        fadeUp("#e-cta", __END__ + 3.8, 14);
        tl.fromTo("#e-santa", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.7, ease: "back.out(1.8)" }, __END__ + 4.6);
        fadeUp("#e-santa-cap", __END__ + 5.0, 12);
        tl.fromTo("#xfloor", { opacity: 0 }, { opacity: 0.09, duration: 1.0, ease: "power2.out" }, __END__ + 0.2);   // snowy floor under the tree
        tl.fromTo("#tree", { opacity: 0 }, { opacity: 1, duration: 1.0, ease: "power2.out" }, __END__ + 0.4);
        [0, 1, 2].forEach((i) => fadeUp("#xg" + i, __END__ + 4.8 + 0.4 * i, 20));   // the gifts arrive once the lights are on   // the tree, then its lights come on

        // snow flurry and landscape scroll: pure functions of t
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
STORY = 38.4; END = 38.8; LEN = 51.0
subs = {"__FDX__": str(FLY_DX), "__FDY__": str(FLY_DY), "__LEN__": "51", "__STORY__": str(STORY), "__END__": str(END), "__ENDD__": str(LEN - END), "__LAND__": json.dumps(list(LSPEED.items()))}
for k, v in subs.items():
    BODY = BODY.replace(k, v); JS = JS.replace(k, v)
html = ('<!doctype html>\n<html lang="en">\n  <head>\n    <meta charset="UTF-8" />\n    <meta name="viewport" content="width=1920, height=1080" />\n'
        '    <title>Santa Application Collection</title>\n    <script src="assets/vendor/gsap.min.js"></script>\n    <style>' + CSS + '    </style>\n  </head>\n  <body>'
        + BODY + '    <script>' + JS + '    </script>\n  </body>\n</html>\n')
open(OUT, "w").write(html)
print("ok", len(html))
