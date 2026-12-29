LIGHTS=[(1650,420),(1622,500),(1680,520),(1620,580),(1690,600),(1580,680),(1650,660),(1720,690),(1560,760),(1650,780),(1740,760),(1500,880),(1600,900),(1700,890),(1800,880)]
lights="".join(f'<g id="lt{i}"><circle id="lg{i}" cx="{x}" cy="{y}" r="17" fill="#90ebcd" opacity="0"/><circle id="lc{i}" cx="{x}" cy="{y}" r="8" fill="#01564a" stroke="#0c322c" stroke-width="2"/></g>' for i,(x,y) in enumerate(LIGHTS))
rows=[("Rancher agent","Clusters and workloads healthy?"),("Observability agent","Anything alerting?"),("Security agent","Any workload vulnerable?")]
rowhtml=""
for i,(a,q) in enumerate(rows):
    top=28+i*120
    rowhtml+=f'''
          <div class="row" id="r{i}" style="top:{top}px">
            <span class="agent mono">{a}</span>
            <span class="q">{q}</span>
            <span class="slot"><span class="chk mono" id="r{i}-chk">checking</span><span class="v ok mono" id="r{i}-ok">nice</span>{'<span class="v bad mono" id="r2-bad">naughty</span>' if i==2 else ''}</span>
          </div>'''
snow="".join(f'<circle id="sn{i}" r="{2+(i*7)%4}" fill="#fff" opacity="{0.35+((i*13)%5)*0.12:.2f}"/>' for i in range(46))
html=f'''<!doctype html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <title>Liz checks the list</title>
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "SUSE"; src: url("assets/fonts/SUSE-wght.ttf") format("truetype"); font-weight: 100 800; font-style: normal; }}
      @font-face {{ font-family: "SUSE Mono"; src: url("assets/fonts/SUSEMono-wght.ttf") format("truetype"); font-weight: 100 800; font-style: normal; }}
      :root {{ --pine: #0c322c; --jungle: #30ba78; --jungle2: #025937; --pine2: #01564a; --mint: #90ebcd; --persimmon: #fe7c3f; --fog6: #bababa; --white: #ffffff; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1920px; height: 1080px; overflow: hidden; background: var(--pine); }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; background: var(--pine); font-family: "SUSE", system-ui, sans-serif; color: var(--white); text-align: left; }}
      .clip {{ position: absolute; inset: 0; }}
      .mono {{ font-family: "SUSE Mono", ui-monospace, monospace; font-weight: 500; }}
      .block {{ position: absolute; left: 72px; display: block; }}
      .svg-full {{ position: absolute; left: 0; top: 0; display: block; }}
      .logo {{ position: absolute; left: 1488px; top: 35px; width: 400px; height: 133px; display: block; }}
      .step-label {{ top: 80px; width: 1300px; font-size: 56px; font-weight: 500; line-height: 1.15; color: var(--fog6); }}
      .tw-caret {{ display: inline-block; width: 0; height: 1em; position: relative; }}
      .tw-caret::after {{ content: ""; position: absolute; left: 3px; top: 0.1em; width: 4px; height: 0.85em; background: var(--mint); }}
      #list {{ position: absolute; left: 72px; top: 240px; width: 1160px; height: 400px; border-radius: 24px; background: var(--jungle2); box-shadow: 0 26px 60px rgba(0,0,0,.32), 0 4px 12px rgba(0,0,0,.18); }}
      .row {{ position: absolute; left: 40px; width: 1080px; height: 100px; opacity: 0; }}
      .agent {{ position: absolute; left: 0; top: 0; height: 44px; padding: 0 18px; border-radius: 22px; background: var(--jungle); color: var(--pine); font-size: 29px; line-height: 44px; }}
      .q {{ position: absolute; left: 0; top: 52px; font-size: 38px; font-weight: 400; line-height: 48px; color: var(--white); white-space: nowrap; }}
      .slot {{ position: absolute; right: 0; top: 22px; width: 200px; height: 56px; }}
      .slot > * {{ position: absolute; right: 0; top: 0; }}
      .chk {{ height: 56px; line-height: 56px; font-size: 29px; color: var(--fog6); opacity: 0; }}
      .v {{ height: 56px; width: 180px; border-radius: 28px; text-align: center; line-height: 56px; font-size: 29px; color: var(--pine); opacity: 0; }}
      .ok {{ background: var(--jungle); }}
      .bad {{ background: var(--persimmon); }}
      #r2-hl {{ position: absolute; left: 20px; top: 252px; width: 1120px; height: 120px; border-radius: 18px; border: 4px solid var(--persimmon); opacity: 0; }}
      .bubble {{ position: absolute; left: 290px; width: 940px; padding: 22px 34px 26px; border-radius: 32px; background: var(--pine2); border: 4px solid var(--mint); font-size: 40px; font-weight: 500; line-height: 1.28; color: var(--white); opacity: 0; }}
      .bubble::before {{ content: ""; position: absolute; left: -17px; top: 44px; width: 26px; height: 26px; background: var(--pine2); border-left: 4px solid var(--mint); border-bottom: 4px solid var(--mint); transform: rotate(45deg); }}
      .hl {{ color: var(--persimmon); }}
      #approve {{ position: absolute; left: 290px; top: 880px; width: 260px; height: 72px; border-radius: 36px; background: var(--mint); color: var(--pine); font-size: 32px; line-height: 72px; text-align: center; opacity: 0; }}
      #closing {{ position: absolute; left: 290px; top: 760px; width: 1100px; font-size: 56px; font-weight: 500; color: var(--white); line-height: 1.15; opacity: 0; }}
      #liz {{ position: absolute; left: 72px; top: 690px; width: 190px; height: 190px; opacity: 0; }}
      #cursor {{ position: absolute; left: 0; top: 0; width: 56px; height: 56px; opacity: 0; }}
      .end-h {{ font-size: 116px; font-weight: 500; line-height: 1.04; letter-spacing: -0.015em; }}
      .end-sub {{ font-size: 52px; font-weight: 400; line-height: 1.22; color: var(--mint); }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="46" data-width="1920" data-height="1080">

      <!-- snow: a pure function of t, behind everything -->
      <section id="snow-clip" class="clip" data-start="0" data-duration="46" data-track-index="1" data-layout-allow-overlap data-layout-allow-overflow>
        <svg class="svg-full" width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg">{snow}</svg>
      </section>

      <!-- the tree, the whole film: lights come on with each nice verdict -->
      <section id="tree-clip" class="clip" data-start="0" data-duration="46" data-track-index="2">
        <svg id="tree-svg" class="svg-full" width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg">
          <g id="tree" opacity="0">
            <rect x="1626" y="950" width="48" height="62" rx="8" fill="#01564a" />
            <path d="M1650 360 L1780 560 L1520 560 Z" fill="#025937" stroke="#30ba78" stroke-width="4" stroke-linejoin="round" />
            <path d="M1650 470 L1825 720 L1475 720 Z" fill="#025937" stroke="#30ba78" stroke-width="4" stroke-linejoin="round" />
            <path d="M1650 600 L1865 960 L1435 960 Z" fill="#025937" stroke="#30ba78" stroke-width="4" stroke-linejoin="round" />
            <path id="star" d="M1650 308 L1664 336 L1695 340 L1672 361 L1678 392 L1650 377 L1622 392 L1628 361 L1605 340 L1636 336 Z" fill="#90ebcd" stroke="#0c322c" stroke-width="3" stroke-linejoin="round" opacity="0.35" />
            <circle id="star-glow" cx="1650" cy="352" r="62" fill="#90ebcd" opacity="0" />
            {lights}
          </g>
          <g id="gifts" opacity="0">
            <g id="gift0" opacity="0"><rect x="1440" y="950" width="96" height="64" rx="10" fill="#30ba78" stroke="#0c322c" stroke-width="3"/><rect x="1482" y="950" width="12" height="64" fill="#90ebcd"/></g>
            <g id="gift1" opacity="0"><rect x="1750" y="940" width="110" height="74" rx="10" fill="#01564a" stroke="#90ebcd" stroke-width="3"/><rect x="1798" y="940" width="14" height="74" fill="#90ebcd"/></g>
            <g id="gift2" opacity="0"><rect x="1550" y="972" width="70" height="42" rx="8" fill="#90ebcd" stroke="#0c322c" stroke-width="3"/><rect x="1580" y="972" width="10" height="42" fill="#30ba78"/></g>
          </g>
          <line x1="1380" y1="1014" x2="1920" y2="1014" stroke="#bababa" stroke-width="3" opacity="0.4"/>
        </svg>
      </section>

      <section id="story" class="clip" data-start="0" data-duration="35" data-track-index="3">
        <div class="block step-label" id="h1">Liz is making a list</div>
        <div class="block step-label" id="h2">The crew checks each line</div>
        <div id="list" style="opacity:0">{rowhtml}
          <div id="r2-hl"></div>
        </div>
        <img id="liz" src="assets/logos/liz-extension-icon.svg" alt="Liz" />
        <div class="bubble" id="b1" style="top: 690px"><span class="hl">payments</span> runs an image with a known vulnerability. Want me to update it?</div>
        <div id="approve" class="mono">Approve</div>
        <div class="bubble" id="b2" style="top: 700px">Updated. <span style="color: var(--mint)">payments</span> is nice now.</div>
        <div id="closing">Checked twice. Approved by you.</div>
        <svg id="cursor" viewBox="0 0 56 56" xmlns="http://www.w3.org/2000/svg" data-layout-ignore><path d="M10 6 L10 44 L21 34 L29 50 L36 47 L28 31 L43 31 Z" fill="#ffffff" stroke="#0c322c" stroke-width="3" stroke-linejoin="round"/></svg>
      </section>

      <section id="end" class="clip" data-hold data-start="35" data-duration="11" data-track-index="3">
        <div class="block end-h" id="e-h" style="top: 330px; width: 1200px">Happy holidays.</div>
        <div class="block end-sub" id="e-sub" style="top: 500px; width: 1200px">Ask Liz in SUSE Rancher Prime.</div>
        <img id="e-liz" src="assets/logos/liz-extension-icon.svg" alt="Liz" style="position:absolute; left:72px; top:690px; width:200px; height:200px" />
        <div id="e-cap" class="mono" style="position:absolute; left:296px; top:770px; font-size:40px; color: var(--mint)">Liz</div>
      </section>

      <section id="logo-clip" class="clip" data-start="0" data-duration="46" data-track-index="4">
        <img class="logo" id="logo" src="assets/SUSE_Logo-hor_L_Green-White-neg_sRGB.svg" alt="SUSE" />
      </section>
    </div>
    <script>
      (function () {{
        const tl = gsap.timeline({{ paused: true }});
        const $ = (id) => document.getElementById(id);
        const clamp01 = (x) => (x < 0 ? 0 : x > 1 ? 1 : x);
        const seg = (t, a, d) => clamp01((t - a) / d);
        const fadeUp = (sel, at, dist) => tl.fromTo(sel, {{ opacity: 0, y: dist == null ? 28 : dist }}, {{ opacity: 1, y: 0, duration: 0.6, ease: "power3.out" }}, at);
        const fadeOut = (sel, at) => tl.fromTo(sel, {{ opacity: 1 }}, {{ opacity: 0, duration: 0.5, ease: "power2.in", immediateRender: false }}, at);
        const swap = (a, b, at) => {{ tl.fromTo(a, {{ opacity: 1 }}, {{ opacity: 0, duration: 0.25, immediateRender: false }}, at); tl.fromTo(b, {{ opacity: 0 }}, {{ opacity: 1, duration: 0.35, ease: "power2.out" }}, at); }};

        // typewriter headers (24 characters/s, mint caret)
        const typers = [];
        const initTyper = (id, t0, cps) => {{
          const host = $(id), chars = [];
          Array.from(host.childNodes).forEach((n) => {{
            if (n.nodeType === 3) {{
              const frag = document.createDocumentFragment();
              for (const ch of n.textContent) {{ const sp = document.createElement("span"); sp.textContent = ch; frag.appendChild(sp); chars.push(sp); }}
              n.replaceWith(frag);
            }}
          }});
          const caret = document.createElement("span"); caret.className = "tw-caret";
          typers.push({{ chars, caret, t0, cps, last: -1 }});
        }};
        initTyper("h1", 1.0, 24);
        initTyper("h2", 9.8, 24);
        const runTypers = (t) => typers.forEach((ty) => {{
          const len = ty.chars.length, n = Math.max(0, Math.min(len, Math.floor((t - ty.t0) * ty.cps)));
          if (n !== ty.last) {{
            ty.chars.forEach((c, i) => (c.style.opacity = i < n ? "1" : "0"));
            if (n < len) ty.chars[n].before(ty.caret); else ty.chars[len - 1].after(ty.caret);
            ty.last = n;
          }}
          ty.caret.style.opacity = t >= ty.t0 && t < ty.t0 + len / ty.cps ? "1" : "0";
        }});

        // ---- 0-9: Liz makes the list ----
        tl.fromTo("#tree", {{ opacity: 0 }}, {{ opacity: 1, duration: 1.0, ease: "power2.out" }}, 0.3);
        tl.fromTo("#liz", {{ opacity: 0, y: 50 }}, {{ opacity: 1, y: 0, duration: 0.7, ease: "back.out(1.8)" }}, 0.6);
        fadeUp("#list", 2.2, 24);
        [3.2, 4.8, 6.4].forEach((t, i) => fadeUp("#r" + i, t, 14));
        fadeOut("#h1", 9.0);

        // ---- 9.6-25: the crew checks each line ----
        tl.fromTo("#h2", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.1 }}, 9.7);
        const V = [11.6, 13.6, 15.6];
        V.forEach((T, i) => {{
          tl.fromTo("#r" + i + "-chk", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, T - 1.4);
          tl.fromTo("#r" + i + "-chk", {{ opacity: 1 }}, {{ opacity: 0, duration: 0.2, immediateRender: false }}, T - 0.1);
          if (i < 2) tl.fromTo("#r" + i + "-ok", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.45, ease: "back.out(2)" }}, T);
        }});
        tl.fromTo("#r2-bad", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.45, ease: "back.out(2)" }}, V[2]);
        tl.fromTo("#r2-hl", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, V[2]);

        // Liz explains the naughty one and asks; a person approves
        fadeUp("#b1", 17.8, 18);
        fadeUp("#approve", 20.0, 14);
        tl.fromTo("#cursor", {{ opacity: 0, x: 640, y: 1010 }}, {{ opacity: 1, x: 410, y: 925, duration: 1.0, ease: "power2.inOut" }}, 21.0);
        tl.fromTo("#approve", {{ scale: 1 }}, {{ scale: 0.92, duration: 0.12, yoyo: true, repeat: 1, ease: "power1.inOut", immediateRender: false }}, 22.2);
        tl.fromTo("#cursor", {{ opacity: 1 }}, {{ opacity: 0, duration: 0.4, immediateRender: false }}, 22.8);
        tl.fromTo("#r2-bad", {{ opacity: 1 }}, {{ opacity: 0, duration: 0.25, immediateRender: false }}, 22.6);
        tl.fromTo("#r2-ok", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.45, ease: "back.out(2)" }}, 22.8);
        tl.fromTo("#r2-hl", {{ opacity: 1 }}, {{ opacity: 0, duration: 0.4, immediateRender: false }}, 22.8);
        fadeOut("#b1", 23.0);
        fadeOut("#approve", 23.0);
        fadeUp("#b2", 23.8, 18);
        fadeOut("#b2", 26.6);
        fadeOut("#h2", 25.4);

        // ---- 27-35: checked twice, approved by you; the tree lights up ----
        fadeUp("#closing", 27.3, 22);
        [28.0, 28.4, 28.8].forEach((t, i) => fadeUp("#gift" + i, t, 20));
        tl.fromTo("#gifts", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.01 }}, 27.9);
        fadeOut("#story", 34.4);

        // ---- 35-46: end card ----
        fadeUp("#e-h", 35.6);
        fadeUp("#e-sub", 36.8);
        tl.fromTo("#e-liz", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.7, ease: "back.out(1.8)" }}, 37.8);
        fadeUp("#e-cap", 38.2, 12);

        // ---- procedural: snow and tree lights, pure functions of t ----
        const flakes = Array.from({{ length: 46 }}, (_, i) => $("sn" + i));
        const LT = [11.6, 11.6, 11.6, 11.6, 11.6, 13.6, 13.6, 13.6, 13.6, 13.6, 22.8, 22.8, 22.8, 27.4, 27.4];
        const LTn = LT.length;
        function render(t) {{
          flakes.forEach((f, i) => {{
            const x0 = (i * 211) % 1920, y0 = (i * 397) % 1100, sp = 38 + ((i * 17) % 30), sw = 16 + ((i * 7) % 20);
            const x = x0 + sw * Math.sin(0.6 * t + i), y = (y0 + sp * t) % 1100 - 20;
            f.setAttribute("cx", x.toFixed(1)); f.setAttribute("cy", y.toFixed(1));
          }});
          for (let i = 0; i < LTn; i++) {{
            const on = t >= LT[i], k = clamp01((t - LT[i]) / 0.5), tw = 0.75 + 0.25 * Math.sin(2.2 * t + i * 1.7);
            const c = $("lc" + i), g = $("lg" + i);
            c.setAttribute("fill", on ? (i % 2 ? "#ffffff" : "#90ebcd") : "#01564a");
            g.setAttribute("opacity", (on ? 0.34 * tw * k : 0).toFixed(3));
          }}
          const star = t >= 27.4 ? 1 : 0.35;
          $("star").setAttribute("opacity", star.toFixed(2));
          $("star-glow").setAttribute("opacity", (t >= 27.4 ? 0.22 * (0.8 + 0.2 * Math.sin(2.2 * t)) * clamp01((t - 27.4) / 0.6) : 0).toFixed(3));
          runTypers(t);
        }}
        const proxy = {{ t: 0 }};
        tl.fromTo(proxy, {{ t: 0 }}, {{ t: 46, duration: 46, ease: "none", onUpdate: () => render(proxy.t) }}, 0);
        render(0);
        window.__timelines = window.__timelines || {{}};
        window.__timelines["main"] = tl;
      }})();
    </script>
  </body>
</html>
'''
open("/Users/jerp/src/suse-tmm/hyperframe/santa-liz-nice-list/index.html","w").write(html)
print("written", len(html))
