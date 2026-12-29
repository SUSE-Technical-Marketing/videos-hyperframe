import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "shared" / "lib"))
from suse_parts import inline
FLOOR = inline("floor", wrap_id="xfloor", transform="translate(0 1012)", opacity=0)
LIGHTS=[(1650,420),(1622,500),(1680,520),(1620,580),(1690,600),(1580,680),(1650,660),(1720,690),(1560,760),(1650,780),(1740,760),(1500,880),(1600,900),(1700,890),(1800,880)]
lights="".join(f'<g id="lt{i}"><circle id="lg{i}" cx="{x}" cy="{y}" r="17" fill="#90ebcd" opacity="0"/><circle id="lc{i}" cx="{x}" cy="{y}" r="8" fill="#01564a" stroke="#0c322c" stroke-width="2"/></g>' for i,(x,y) in enumerate(LIGHTS))
NF=110
def depth(i): return (i*7)%3
snow="".join(f'<circle id="sn{i}" r="{[1.0,1.6,2.3][depth(i)]}" fill="#fff" opacity="{[0.30,0.45,0.65][depth(i)]}"/>' for i in range(NF))

RING='<circle r="35" fill="#01564a" stroke="#90ebcd" stroke-width="2"/>'
def av(inner): return f'<svg class="av" viewBox="-36 -36 72 72" width="72" height="72" xmlns="http://www.w3.org/2000/svg">{RING}{inner}</svg>'
JO=av('<path d="M-26 24.9 C-26 8 -14 5 0 5 C14 5 26 8 26 24.9 A36 36 0 0 1 -26 24.9 Z" fill="#30ba78"/><rect x="-3.5" y="-3" width="7" height="12" rx="3" fill="#90ebcd"/><ellipse cx="0" cy="-12" rx="12" ry="14" fill="#90ebcd"/><path d="M-13 -12 C-14 -30 14 -30 13 -12 C8 -20 -8 -20 -13 -12 Z" fill="#bababa"/><circle cx="-4.2" cy="-10.5" r="1.4" fill="#0c322c"/><circle cx="4.2" cy="-10.5" r="1.4" fill="#0c322c"/><path d="M-3.6 -4.2 Q0 -1.2 3.6 -4.2" fill="none" stroke="#0c322c" stroke-width="1.2" stroke-linecap="round"/>')
LIZAV='<div class="av liz"><img src="assets/logos/liz-icon.svg" alt="Liz" /></div>'
# Sue's headshot as in film 1 (same drawing)
SUE='<circle r="36" fill="#01564a" stroke="#90ebcd" stroke-width="1.6" /><path d="M-26 24.9 C-26 8 -14 5 0 5 C14 5 26 8 26 24.9 A36 36 0 0 1 -26 24.9 Z" fill="#30ba78" /><path d="M-7 5.5 L0 18 L7 5.5 Z" fill="#ffffff" /><rect x="-3.5" y="-3" width="7" height="12" rx="3" fill="#90ebcd" /><ellipse cx="0" cy="-12" rx="12" ry="14" fill="#90ebcd" /><path d="M-15 -10 C-18 -34 18 -34 15 -10 L16 3 Q12.5 6 10 3 L10 -17 Q1 -23 -9 -15 L-10 3 Q-12.5 6 -16 3 Z" fill="#ffffff" /><circle cx="-4.2" cy="-10.5" r="1.4" fill="#0c322c" /><circle cx="4.2" cy="-10.5" r="1.4" fill="#0c322c" /><path d="M-3.6 -4.2 Q0 -1.2 3.6 -4.2" fill="none" stroke="#0c322c" stroke-width="1.2" stroke-linecap="round" />'

# ---------- mail cards
SP=18
def mail(mid, left, top, frm, to, subj, body, w=800, lh=38, fs=None):
    fs = fs or lh-6
    h=196+sum(lh if l else SP for l in body)+24
    lines="".join((f'<span class="ln">{l}</span>' if l else f'<span class="ln" style="height:{SP}px"></span>') for l in body)
    return f'''
        <div class="mail" id="{mid}" style="left:{left}px;top:{top}px;width:{w}px;height:{h}px;opacity:0">
          <div class="mbar"><i style="left:26px"></i><i style="left:52px"></i><i style="left:78px"></i><span class="mono mlab" style="left:112px">Inbox</span></div>
          <div class="mrow" style="top:62px"><span class="mono mk">From:</span><span class="mv">{frm}</span></div>
          <div class="mrow" style="top:100px"><span class="mono mk">To:</span><span class="mv">{to}</span></div>
          <div class="mrow" style="top:138px"><span class="mono mk">Subject:</span><span class="mv" style="font-weight:500">{subj}</span></div>
          <div class="mline" style="top:184px"></div>
          <div class="mbody" id="{mid}-tx" style="top:196px;font-size:{fs}px;line-height:{lh}px">{lines}</div>
        </div>''', h
MJ,hJ=mail("mailj",72,200,"Jo","Sue","Question about a deployment",["Hi Sue,","","Can you help me with a deployment that won't start?","I'm new here and not sure how to proceed.","","Best,","Jo"],w=840,lh=40,fs=32)
MR,hR=mail("mailr",1008,200,"Sue","Jo","Automatic reply: Out of office",["Sorry, I'm taking a well deserved break.","For all your platform issues,","ask Liz in <span class=\"hl\">SUSE Rancher Prime</span>."],w=840,lh=40,fs=32)
MR=MR.replace('<span class="mono mlab" style="left:112px">Inbox</span>','<span class="mono mlab" style="left:112px">Inbox</span><span class="sent mono" id="sent">Sent automatically</span>')
MT,hT=mail("mailt",1030,200,"Jo","Sue","Re: Question about a deployment",["Thanks! Liz sorted it.","Enjoy your break."])
MT=MT.replace('<span class="mono mlab" style="left:112px">Inbox</span>','<span class="mono mlab" style="left:112px">Inbox</span><span class="sent mono" id="newp">New</span>')
LIZY=200+hR-126
# the "Out of office" settings card (scene 1): the reply is typed here
SETH=158+3*38+24
SET=f'''
        <div class="mail" id="setc" style="left:1030px;top:200px;width:800px;height:{SETH}px;opacity:0">
          <div class="mbar"><i style="left:26px"></i><i style="left:52px"></i><i style="left:78px"></i><span class="mono mlab" style="left:112px">Out of office</span></div>
          <div class="mrow" style="top:62px"><span class="mono mk">Status:</span><span class="tog" id="tog"><i id="tog-k"></i></span><span class="mono tlab" id="tog-off">Off</span><span class="mono tlab" id="tog-on" style="opacity:0">On</span></div>
          <div class="mrow" style="top:100px"><span class="mono mk">Until:</span><span class="mv">the new year</span></div>
          <div class="mline" style="top:146px"></div>
          <div class="mbody" id="setc-tx" style="top:158px"><span class="ln">Sorry, I'm taking a well deserved break.</span><span class="ln">For all your platform issues,</span><span class="ln">ask Liz in <span class="hl">SUSE Rancher Prime</span>.</span></div>
        </div>'''
M1=M2=M3=""

# ---------- chat
CPS=42
CH=[
 dict(id="c1", who="jo", label="Jo", lines=["Why won't my deployment start?"], t=17.8),
 dict(id="c2", who="liz", label="Liz", lines=["It can't pull its image: the tag does","not exist. Shall I pin it to version 1.4.2?"], t=19.2, button=True),
 dict(id="c3", who="liz", label="Liz", lines=["Done. The deployment is running."], t=25.0),
]
GAP=24; y=30
for m in CH:
    m["h"]=86+46*len(m["lines"])+(84 if m.get("button") else 0); m["top"]=y; y+=m["h"]+GAP
    m["end"]=m["t"]+0.35+sum(len(l) for l in m["lines"])/CPS
msgs=""
for m in CH:
    right = m["who"]=="jo"
    w=int(max(max(len(l) for l in m["lines"])*16.6+80, 300 if m.get("button") else 0))
    left=(1160-72-16-w) if right else 88
    avl=1088 if right else 0
    cls="bub santa" if right else "bub liz"
    avatar=JO if right else LIZAV
    lines="".join(f'<span class="ln">{l}</span>' for l in m["lines"])
    btn='<span class="btn mono" id="btn"><span id="btn-a">Approve</span><span id="btn-b">Approved</span></span>' if m.get("button") else ""
    msgs+=f'''
          <div class="msg" id="{m["id"]}" style="top:{m["top"]}px;height:{m["h"]}px;opacity:0">
            <div class="avw" style="left:{avl}px">{avatar}</div>
            <div class="{cls}" style="left:{left}px;width:{w}px;height:{m["h"]}px"><span class="lab mono">{m["label"]}</span><div class="tx" id="{m["id"]}-tx">{lines}</div>{btn}</div>
          </div>'''
c2=CH[1]
btn_x=72+88+25+120
btn_y=190+(c2["top"]+c2["h"]-18-31)

CSS='''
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
      .mail { position: absolute; border-radius: 22px; background: var(--pine2); border: 4px solid var(--fog6); box-shadow: 0 22px 50px rgba(0,0,0,.28); }
      .mbar { position: absolute; left: 0; top: 0; width: 100%; height: 52px; border-bottom: 3px solid var(--fog6); }
      .mbar i { position: absolute; top: 17.5px; width: 14px; height: 14px; border-radius: 50%; background: var(--fog6); }
      .mlab { position: absolute; top: 7.5px; font-size: 29px; line-height: 34px; color: var(--fog6); }
      .mrow { position: absolute; left: 30px; right: 30px; height: 38px; }
      .mk { position: absolute; left: 0; top: 1px; font-size: 29px; line-height: 36px; color: var(--fog6); }
      .mv { position: absolute; left: 150px; top: 1px; font-size: 30px; line-height: 36px; color: var(--white); white-space: nowrap; }
      .mline { position: absolute; left: 30px; right: 30px; height: 2px; background: var(--fog6); opacity: 0.6; }
      .mbody { position: absolute; left: 30px; right: 30px; font-size: 30px; font-weight: 400; line-height: 38px; color: var(--white); }
      .ln { display: block; white-space: nowrap; }
      .hl { color: var(--persimmon); }
      .tog { position: absolute; left: 150px; top: 2px; width: 66px; height: 34px; border-radius: 17px; background: #0c322c; border: 3px solid var(--fog6); }
      .tog i { position: absolute; left: 4px; top: 4px; width: 20px; height: 20px; border-radius: 50%; background: var(--fog6); }
      .tlab { position: absolute; left: 232px; top: 1px; font-size: 29px; line-height: 36px; color: var(--white); }
      .chip { position: absolute; left: 118px; top: 960px; height: 40px; padding: 0 20px; border-radius: 20px; background: var(--jungle); color: var(--pine); font-size: 29px; line-height: 40px; opacity: 0; }
      .sent { position: absolute; right: 22px; top: 4.5px; height: 40px; padding: 0 20px; border-radius: 20px; background: var(--jungle); color: var(--pine); font-size: 29px; line-height: 40px; opacity: 0; }
      .talk { position: absolute; left: 72px; top: 215px; width: 880px; height: 374px; display: flex; flex-direction: column; justify-content: center; padding: 40px 46px; border-radius: 24px; background: var(--jungle2); box-shadow: 0 26px 60px rgba(0,0,0,.32), 0 4px 12px rgba(0,0,0,.18); opacity: 0; }
      .talk::after { content: ""; position: absolute; left: 150px; bottom: -56px; width: 0; height: 0; border-left: 26px solid transparent; border-right: 26px solid transparent; border-top: 58px solid var(--jungle2); }
      .talk .ln { font-size: 40px; font-weight: 400; line-height: 1.3; color: var(--white); }
      .talk .ln + .ln { margin-top: 22px; }
      #win { position: absolute; left: 72px; top: 190px; width: 1160px; height: 815px; overflow: hidden; }
      #chat { position: absolute; left: 0; top: 0; width: 1160px; height: 815px; }
      .msg { position: absolute; left: 0; width: 1160px; }
      .avw { position: absolute; top: 0; width: 72px; height: 72px; }
      .av { display: block; width: 72px; height: 72px; }
      .av.liz { border-radius: 50%; background: var(--mint); border: 2px solid var(--mint); display: flex; align-items: center; justify-content: center; }
      .av.liz img { width: 56px; height: 56px; display: block; }
      .bub { position: absolute; top: 0; border-radius: 28px; padding: 18px 28px 18px; background: var(--jungle2); box-shadow: 0 14px 32px rgba(0,0,0,.28); }
      .bub.liz { background: var(--pine2); border: 3px solid var(--mint); padding: 15px 25px 15px; }
      .bub.santa { background: var(--jungle); color: var(--pine); }
      .lab { display: block; height: 34px; font-size: 29px; line-height: 34px; color: var(--mint); margin-bottom: 8px; }
      .bub.santa .lab { color: var(--pine); }
      .tx { font-size: 36px; font-weight: 400; line-height: 46px; color: var(--white); }
      .bub.santa .tx { color: var(--pine); font-weight: 500; }
      .btn { position: absolute; left: 25px; bottom: 18px; width: 240px; height: 62px; border-radius: 31px; background: var(--mint); color: var(--pine); font-size: 31px; line-height: 62px; text-align: center; opacity: 0; }
      .btn > span { position: absolute; left: 0; top: 0; width: 100%; }
      #btn-b { opacity: 0; }
      #cursor { position: absolute; left: 0; top: 0; width: 56px; height: 56px; opacity: 0; }
      .end-h { font-size: 112px; font-weight: 500; line-height: 1.04; letter-spacing: -0.015em; }
      .end-sub { font-size: 52px; font-weight: 400; line-height: 1.22; color: var(--mint); }
'''
BODY=f'''
    <div id="root" data-composition-id="main" data-start="0" data-duration="__LEN__" data-width="1920" data-height="1080">

      <section id="snow-clip" class="clip" data-start="0" data-duration="__LEN__" data-track-index="1" data-layout-allow-overlap data-layout-allow-overflow>
        <svg class="svg-full" width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg">{snow}</svg>
      </section>

      <section id="tree-clip" class="clip" data-start="0" data-duration="__LEN__" data-track-index="2">
        <svg id="tree-svg" class="svg-full" width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg">
          {FLOOR}
          <g id="treew"><g id="tree" opacity="0">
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
          </g>
        </svg>
      </section>

      <section id="story" class="clip" data-start="0" data-duration="__STORY__" data-track-index="3">
        <div class="block step-label" id="h1">Dec 20, 16:30</div>
        <div class="block step-label" id="hb" style="opacity:0">Dec 24, 14:10</div>
        <div class="block step-label" id="h2" style="opacity:0">Christmas Eve at the office...</div>
        <div class="block step-label" id="h3" style="opacity:0">Dec 24, 15:05</div>
        <div class="talk" id="talk1"><span class="ln" id="t1">Last thing before the break.</span><span class="ln" id="t2">Anyone on the team can ask Liz.</span><span class="ln" id="t3">Now I can switch off.</span></div>
        <div class="talk" id="talk2"><span class="ln" id="u1">Jo didn't need me.</span><span class="ln" id="u2">Liz explained it.</span></div>
        <svg id="sue-svg" class="svg-full" width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg"><g transform="translate(248 800)"><g id="sue" opacity="0"><g transform="scale(2.6)">__SUE__</g><text x="0" y="142" text-anchor="middle" font-family="SUSE Mono, ui-monospace, monospace" font-weight="500" font-size="29" fill="#bababa">Sue</text></g></g></svg>
        <div class="chip mono" id="chip">Out of office</div>
        {SET}{MJ}{MR}{MT}
        <img id="liz-pop" src="assets/logos/liz-extension-icon.svg" alt="Liz" style="position:absolute; left:1732px; top:__LIZY__px; width:108px; height:108px; opacity:0" />
        <div id="win" data-layout-allow-overflow><div id="chat" data-layout-allow-overflow>{msgs}
        </div></div>
        <svg id="cursor" viewBox="0 0 56 56" xmlns="http://www.w3.org/2000/svg" data-layout-ignore><path d="M10 6 L10 44 L21 34 L29 50 L36 47 L28 31 L43 31 Z" fill="#ffffff" stroke="#0c322c" stroke-width="3" stroke-linejoin="round"/></svg>
      </section>

      <section id="end" class="clip" data-hold data-start="__END__" data-duration="__ENDD__" data-track-index="3">
        <div class="block end-h" id="e-h1" style="top: 300px; width: 1300px">Happy holidays</div>
        <div class="block end-h" id="e-h2" style="top: 428px; width: 1300px">from Sue and Liz.</div>
        <div class="block end-sub" id="e-sub" style="top: 610px; width: 1300px">Platform expertise for everyone on the team.</div>
        <div class="block mono" id="e-cta" style="top: 694px; width: 1300px; font-size: 38px; color: var(--fog6)">Ask Liz. Approve once.</div>
        <svg id="e-sue" width="170" height="170" viewBox="-38 -38 76 76" xmlns="http://www.w3.org/2000/svg" style="position:absolute; left:72px; top:790px; opacity:0">{SUE}</svg>
        <div id="e-sue-cap" class="mono" style="position:absolute; left:72px; top:968px; width:170px; text-align:center; font-size:32px; color: var(--mint); opacity:0">Sue</div>
        <img id="e-liz" src="assets/logos/liz-extension-icon.svg" alt="Liz" style="position:absolute; left:290px; top:790px; width:170px; height:170px; opacity:0" />
        <div id="e-liz-cap" class="mono" style="position:absolute; left:290px; top:968px; width:170px; text-align:center; font-size:32px; color: var(--mint); opacity:0">Liz</div>
      </section>

      <section id="logo-clip" class="clip" data-start="0" data-duration="__LEN__" data-track-index="4">
        <img class="logo" id="logo" src="assets/SUSE_Logo-hor_L_Green-White-neg_sRGB.svg" alt="SUSE" />
      </section>

      <audio id="music" src="assets/560_full_christmas-wonderland-bound_0152.wav" data-start="0" data-duration="__LEN__" data-track-index="10" data-volume="0.75" data-fade-in="1.5" data-fade-out="4"></audio>
    </div>
'''
JS='''
      (function () {
        const tl = gsap.timeline({ paused: true });
        const $ = (id) => document.getElementById(id);
        const clamp01 = (x) => (x < 0 ? 0 : x > 1 ? 1 : x);
        const fadeUp = (sel, at, dist) => tl.fromTo(sel, { opacity: 0, y: dist == null ? 28 : dist }, { opacity: 1, y: 0, duration: 0.6, ease: "power3.out" }, at);
        const fadeOut = (sel, at) => tl.fromTo(sel, { opacity: 1 }, { opacity: 0, duration: 0.5, ease: "power2.in", immediateRender: false }, at);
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
        const runTypers = (t) => typers.forEach((ty) => {
          const len = ty.chars.length, n = Math.max(0, Math.min(len, Math.floor((t - ty.t0) * ty.cps)));
          if (n !== ty.last) {
            ty.chars.forEach((c, i) => (c.style.opacity = i < n ? "1" : "0"));
            if (n < len) ty.chars[n].before(ty.caret); else ty.chars[len - 1].after(ty.caret);
            ty.last = n;
          }
          ty.caret.style.opacity = t >= ty.t0 && t < ty.t0 + len / ty.cps ? "1" : "0";
        });

        // ---- scene 1 (0-9.5): Dec 20, Sue sets her out-of-office and talks it through
        initTyper("h1", 0.4, 24);
        tl.fromTo("#sue", { opacity: 0, y: 50 }, { opacity: 1, y: 0, duration: 0.7, ease: "back.out(1.8)" }, 0.8);
        fadeUp("#setc", 1.4, 24);
        initTyper("setc-tx", 2.2, __CPS__);               // the reply types, ends about 4.6
        fadeUp("#talk1", 2.0, 24);
        initTyper("t1", 2.6, __CPS__);
        initTyper("t2", 4.0, __CPS__);
        initTyper("t3", 6.0, __CPS__);
        tl.fromTo("#tog", { backgroundColor: "#0c322c" }, { backgroundColor: "#30ba78", duration: 0.35, ease: "power2.out" }, 5.0);
        tl.fromTo("#tog-k", { x: 0, backgroundColor: "#bababa" }, { x: 32, backgroundColor: "#ffffff", duration: 0.35, ease: "power2.out" }, 5.0);
        tl.fromTo("#tog-off", { opacity: 1 }, { opacity: 0, duration: 0.2, immediateRender: false }, 5.0);
        tl.fromTo("#tog-on", { opacity: 0 }, { opacity: 1, duration: 0.3 }, 5.1);
        fadeUp("#chip", 7.2, 12);
        tl.fromTo("#sue", { opacity: 1 }, { opacity: 0.35, duration: 0.8, ease: "power2.inOut", immediateRender: false }, 8.0);
        ["#h1", "#setc", "#talk1"].forEach((sel) => fadeOut(sel, 9.0));

        // ---- scene 2 (9.8-17): Dec 24, Sue is away; Jo's mail arrives, the automatic reply points to Liz
        tl.fromTo("#hb", { opacity: 0 }, { opacity: 1, duration: 0.1 }, 9.8);
        initTyper("hb", 9.8, 24);
        fadeUp("#mailj", 10.8, 24);
        fadeUp("#mailr", 12.4, 24);
        tl.fromTo("#sent", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.45, ease: "back.out(2)" }, 12.9);
        tl.fromTo("#liz-pop", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.7, ease: "back.out(1.8)" }, 13.3);
        ["#hb", "#mailj", "#mailr", "#liz-pop", "#chip"].forEach((sel) => fadeOut(sel, 16.2));
        tl.to("#sue", { opacity: 0, duration: 0.5, ease: "power2.in" }, 16.2);

        // ---- scene 3 (16.8-27.6): the chat
        tl.fromTo("#h2", { opacity: 0 }, { opacity: 1, duration: 0.1 }, 16.8);
        initTyper("h2", 16.8, 24);
        const CH = __CH__;
        CH.forEach((m) => { initTyper(m.id + "-tx", m.t + 0.35, __CPS__); fadeUp("#" + m.id, m.t, 18); });
        const by = Object.fromEntries(CH.map((m) => [m.id, m]));
        fadeUp("#btn", by.c2.end + 0.4, 12);
        tl.fromTo("#cursor", { opacity: 0, x: __CX__ + 260, y: __CY__ + 90 }, { opacity: 1, x: __CX__, y: __CY__, duration: 1.0, ease: "power2.inOut" }, by.c2.end + 1.6);
        tl.fromTo("#btn", { scale: 1 }, { scale: 0.93, duration: 0.12, yoyo: true, repeat: 1, ease: "power1.inOut", immediateRender: false }, by.c2.end + 2.9);
        tl.fromTo("#btn-a", { opacity: 1 }, { opacity: 0, duration: 0.2, immediateRender: false }, by.c2.end + 3.0);
        tl.fromTo("#btn-b", { opacity: 0 }, { opacity: 1, duration: 0.3 }, by.c2.end + 3.0);
        tl.fromTo("#cursor", { opacity: 1 }, { opacity: 0, duration: 0.4, immediateRender: false }, by.c2.end + 3.5);
        fadeOut("#h2", 27.6); fadeOut("#win", 27.6);

        // ---- scene 4 (28.1-34.6): Dec 24, 15:05, Sue gets Jo's thank-you on her phone and smiles
        tl.fromTo("#h3", { opacity: 0 }, { opacity: 1, duration: 0.1 }, 28.1);
        initTyper("h3", 28.1, 24);
        tl.fromTo("#sue", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.7, ease: "back.out(1.8)", immediateRender: false }, 28.4);
        fadeUp("#mailt", 29.0, 24);
        tl.fromTo("#newp", { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.45, ease: "back.out(2)" }, 29.5);
        fadeUp("#talk2", 29.9, 24);
        initTyper("u1", 30.4, __CPS__);
        initTyper("u2", 31.7, __CPS__);
        ["#h3", "#mailt", "#talk2", "#sue", "#newp"].forEach((sel) => fadeOut(sel, 34.6));

        // ---- end card
        tl.fromTo("#xfloor", { opacity: 0 }, { opacity: 0.09, duration: 1.0, ease: "power2.out" }, 0.2);
        tl.fromTo("#tree", { opacity: 0 }, { opacity: 1, duration: 1.0, ease: "power2.out" }, 0.4);   // the tree is there from the start, full size
        [0, 1, 2].forEach((i) => fadeUp("#gift" + i, __END__ + 0.5 + 0.4 * i, 20));
        tl.fromTo("#gifts", { opacity: 0 }, { opacity: 1, duration: 0.01 }, __END__ + 0.4);
        fadeUp("#e-h1", __END__ + 0.6);
        fadeUp("#e-h2", __END__ + 1.6);
        fadeUp("#e-sub", __END__ + 3.0);
        fadeUp("#e-cta", __END__ + 3.8, 14);
        tl.fromTo("#e-sue", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.7, ease: "back.out(1.8)" }, __END__ + 4.6);
        fadeUp("#e-sue-cap", __END__ + 5.0, 12);
        tl.fromTo("#e-liz", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.7, ease: "back.out(1.8)" }, __END__ + 5.4);
        fadeUp("#e-liz-cap", __END__ + 5.8, 12);

        // snow flurry and tree lights: pure functions of t
        const LA = by.c2.end + 0.2, LB = by.c2.end + 3.2, LC = by.c3.end + 0.2, LD = __END__ + 0.4;
        const LT = [LA, LA, LA, LA, LA, LB, LB, LB, LB, LB, LC, LC, LC, LD, LD];
        const NF = 110, flakes = Array.from({ length: NF }, (_, i) => $("sn" + i));
        function render(t) {
          const wind = 150 * (1 - Math.cos(0.35 * t)) + 36 * Math.sin(0.9 * t + 1) - 36 * Math.sin(1);
          flakes.forEach((f, i) => {
            const d = (i * 7) % 3, k = [0.45, 0.8, 1.25][d];
            const x0 = (i * 211) % 1920, y0 = (i * 397) % 1100, sp = [26, 44, 70][d] + ((i * 17) % 14), sw = (10 + ((i * 7) % 18)) * k;
            f.setAttribute("cx", ((((x0 + wind * k + sw * Math.sin(0.9 * t + i * 1.3) + 40) % 1960) + 1960) % 1960 - 20).toFixed(1));
            f.setAttribute("cy", ((((y0 + sp * t + 9 * Math.sin(1.7 * t + i)) % 1100) + 1100) % 1100 - 20).toFixed(1));
          });
          for (let i = 0; i < LT.length; i++) {
            const on = t >= LT[i], k = clamp01((t - LT[i]) / 0.5), tw = 0.75 + 0.25 * Math.sin(2.2 * t + i * 1.7);
            $("lc" + i).setAttribute("fill", on ? (i % 2 ? "#ffffff" : "#90ebcd") : "#01564a");
            $("lg" + i).setAttribute("opacity", (on ? 0.34 * tw * k : 0).toFixed(3));
          }
          // the tree stays full size the whole film; the mail cards in the right column are drawn on top of it
          $("star").setAttribute("opacity", (t >= LD ? 1 : 0.35).toFixed(2));
          $("star-glow").setAttribute("opacity", (t >= LD ? 0.22 * (0.8 + 0.2 * Math.sin(2.2 * t)) * clamp01((t - LD) / 0.6) : 0).toFixed(3));
          runTypers(t);
        }
        const proxy = { t: 0 };
        tl.fromTo(proxy, { t: 0 }, { t: __LEN__, duration: __LEN__, ease: "none", onUpdate: () => render(proxy.t) }, 0);
        render(0);
        window.__timelines = window.__timelines || {};
        window.__timelines["main"] = tl;
      })();
'''
STORY=34.7; END=35.2; LEN=46.0
BODY=BODY.replace("__SUE__",SUE)
subs={"__LEN__":"46","__STORY__":str(STORY),"__END__":str(END),"__ENDD__":str(LEN-END),"__CPS__":str(CPS),"__CH__":json.dumps([dict(id=m["id"],t=m["t"],end=round(m["end"],3)) for m in CH]),"__CX__":str(btn_x),"__CY__":str(btn_y),"__LIZY__":str(LIZY)}
for k,v in subs.items():
    BODY=BODY.replace(k,v); JS=JS.replace(k,v)
html='<!doctype html>\n<html lang="en">\n  <head>\n    <meta charset="UTF-8" />\n    <meta name="viewport" content="width=1920, height=1080" />\n    <title>Out of office</title>\n    <script src="assets/vendor/gsap.min.js"></script>\n    <style>'+CSS+'    </style>\n  </head>\n  <body>'+BODY+'    <script>'+JS+'    </script>\n  </body>\n</html>\n'
open("/Users/jerp/src/suse-tmm/hyperframe/liz-out-of-office/index.html","w").write(html)
for m in CH: print(m["id"],m["t"],round(m["end"],2),m["top"],m["h"])
print("mail heights",hJ,hR,hT,"btn",btn_x,btn_y)
