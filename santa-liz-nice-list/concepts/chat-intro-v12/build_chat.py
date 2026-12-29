import json
LIGHTS=[(1650,420),(1622,500),(1680,520),(1620,580),(1690,600),(1580,680),(1650,660),(1720,690),(1560,760),(1650,780),(1740,760),(1500,880),(1600,900),(1700,890),(1800,880)]
lights="".join(f'<g id="lt{i}"><circle id="lg{i}" cx="{x}" cy="{y}" r="17" fill="#90ebcd" opacity="0"/><circle id="lc{i}" cx="{x}" cy="{y}" r="8" fill="#01564a" stroke="#0c322c" stroke-width="2"/></g>' for i,(x,y) in enumerate(LIGHTS))
NF=110
def depth(i): return (i*7)%3   # 0 far, 1 mid, 2 near
snow="".join(f'<circle id="sn{i}" r="{[1.0,1.6,2.3][depth(i)]}" fill="#fff" opacity="{[0.30,0.45,0.65][depth(i)]}"/>' for i in range(NF))

# ---- intro landscape (world coordinates; the camera zooms about the monitor F)
FX,FY=1100,545
BASE=590
def tree(x,yb,h):
    w=h*0.55
    t1=f'<path d="M{x} {yb-h} L{x+w*0.42:.1f} {yb-h*0.52:.1f} L{x-w*0.42:.1f} {yb-h*0.52:.1f} Z" fill="#025937"/>'
    t2=f'<path d="M{x} {yb-h*0.78:.1f} L{x+w*0.58:.1f} {yb-h*0.30:.1f} L{x-w*0.58:.1f} {yb-h*0.30:.1f} Z" fill="#025937"/>'
    t3=f'<path d="M{x} {yb-h*0.55:.1f} L{x+w*0.5:.1f} {yb:.1f} L{x-w*0.5:.1f} {yb:.1f} Z" fill="#30ba78" opacity="0.55"/>'
    cap=f'<path d="M{x} {yb-h} L{x+w*0.14:.1f} {yb-h*0.86:.1f} L{x-w*0.14:.1f} {yb-h*0.86:.1f} Z" fill="#ffffff" opacity="0.9"/>'
    return t1+t2+t3+cap
TREES=[(900,590,40),(940,592,34),(1300,592,38),(1350,590,44),(820,600,56),(1420,600,60),(1500,612,80),(720,618,90),(1580,630,110),(640,640,120),(1720,665,150),(480,672,170),(1880,705,200),(330,725,230),(2030,770,260),(150,800,300)]
trees="".join(tree(*t) for t in TREES)
DASH=[(575,585),(600,620),(640,670),(720,770),(850,940),(1060,1200),(1300,1400)]
def hw(y): return 0.5+(y-BASE)*0.012
dashes="".join(f'<polygon points="{1100-hw(a):.1f},{a} {1100+hw(a):.1f},{a} {1100+hw(b):.1f},{b} {1100-hw(b):.1f},{b}" fill="#90ebcd" opacity="0.85"/>' for a,b in DASH)
import random
rnd=random.Random(7)
stars="".join(f'<circle cx="{rnd.randint(20,1900)}" cy="{rnd.randint(20,480)}" r="{rnd.choice([1.2,1.6,2.0])}" fill="#fff" opacity="{rnd.choice([0.5,0.7,0.9])}"/>' for _ in range(46))
LAND=f'''
          <g id="sky">{stars}<circle cx="1230" cy="250" r="54" fill="#e9f7f2" opacity="0.92"/><circle cx="1252" cy="238" r="50" fill="#0c322c"/></g>
          <g id="cam">
            <path d="M-400 575 C 100 520 500 560 800 548 S 1400 520 1700 552 S 2300 540 2800 565 L2800 640 L-400 640 Z" fill="#025937"/>
            <path d="M-400 610 C 300 575 700 605 1000 588 S 1700 572 2800 596 L2800 660 L-400 660 Z" fill="#01564a"/>
            <rect x="-400" y="{BASE}" width="3200" height="900" fill="#ffffff" fill-opacity="0.22"/>
            <polygon points="1090,{BASE} 1110,{BASE} 2040,1400 160,1400" fill="#0c322c"/>
            {dashes}
            {trees}
            <g id="cabin" opacity="0">
              <circle cx="1100" cy="{BASE-45}" r="70" fill="#90ebcd" opacity="0.08"/>
              <rect x="1160" y="{BASE-152}" width="12" height="40" fill="#025937"/>
              <rect x="1020" y="{BASE-92}" width="160" height="92" fill="#30ba78"/>
              <g stroke="#025937" stroke-width="1.4" opacity="0.9"><line x1="1020" y1="{BASE-70}" x2="1180" y2="{BASE-70}"/><line x1="1020" y1="{BASE-48}" x2="1180" y2="{BASE-48}"/><line x1="1020" y1="{BASE-26}" x2="1180" y2="{BASE-26}"/></g>
              <path d="M1002 {BASE-90} L1100 {BASE-146} L1198 {BASE-90} Z" fill="#0c322c"/>
              <path d="M1002 {BASE-90} L1100 {BASE-146} L1198 {BASE-90} L1190 {BASE-90} L1100 {BASE-138} L1010 {BASE-90} Z" fill="#ffffff" opacity="0.92"/>
              <rect x="1034" y="{BASE-44}" width="20" height="44" rx="2" fill="#025937"/>
              <rect x="1070" y="{BASE-65}" width="60" height="40" rx="3" fill="#90ebcd"/>
              <rect x="1070" y="{BASE-65}" width="60" height="40" rx="3" fill="none" stroke="#ffffff" stroke-width="2.4"/>
              <rect x="1074" y="{BASE-36}" width="52" height="3.5" fill="#025937"/>
              <rect x="1090" y="{FY-6.5}" width="20" height="13" rx="1.5" fill="#01564a"/>
              <rect id="screen" x="1092" y="{FY-4.5}" width="16" height="9" fill="#0c322c"/>
              <rect x="1097" y="{FY+6.5}" width="6" height="4" fill="#01564a"/>
              <g id="santa-back" transform="translate(4 -0.8)">
                <rect x="1071" y="{BASE-47}" width="24" height="20" rx="7" fill="#01564a"/>
                <path d="M1072 {BASE-27} C1072 {BASE-41} 1077 {BASE-45} 1083 {BASE-45} C1089 {BASE-45} 1094 {BASE-41} 1094 {BASE-27} Z" fill="#025937" stroke="#0c322c" stroke-width="0.5"/>
                <line x1="1072.6" y1="{BASE-33}" x2="1093.4" y2="{BASE-33}" stroke="#0c322c" stroke-width="1.2"/>
                <ellipse cx="1083" cy="{BASE-46.8}" rx="5.8" ry="5.2" fill="#bababa" stroke="#01564a" stroke-width="0.5"/>
                <path d="M1077.6 {BASE-49} C1077 {BASE-58} 1089 {BASE-58} 1088.4 {BASE-49} Z" fill="#025937" stroke="#0c322c" stroke-width="0.5"/>
                <rect x="1077" y="{BASE-50.4}" width="12" height="3" rx="1.5" fill="#ffffff" stroke="#01564a" stroke-width="0.4"/>
                <path d="M1086 {BASE-55.5} Q1091 {BASE-57} 1091.6 {BASE-52.5}" fill="none" stroke="#025937" stroke-width="1.6" stroke-linecap="round"/>
                <circle cx="1091.8" cy="{BASE-51.2}" r="1.9" fill="#ffffff" stroke="#01564a" stroke-width="0.4"/>
              </g>
              <g id="smoke"><circle id="sm0" r="3" fill="#ffffff"/><circle id="sm1" r="3" fill="#ffffff"/><circle id="sm2" r="3" fill="#ffffff"/><circle id="sm3" r="3" fill="#ffffff"/></g>
            </g>
            <g id="marker">
              <rect x="1493" y="760" width="14" height="76" fill="#bababa"/>
              <rect x="1330" y="620" width="340" height="140" rx="14" fill="#ffffff" stroke="#bababa" stroke-width="4"/>
              <text x="1500" y="679" text-anchor="middle" font-family="SUSE, sans-serif" font-weight="500" font-size="46" fill="#0c322c">North Pole</text>
              <text x="1500" y="735" text-anchor="middle" font-family="SUSE Mono, ui-monospace, monospace" font-weight="500" font-size="40" fill="#0c322c">3 miles</text>
            </g>
          </g>
'''

# ---- avatars (72 px, viewBox -36..36)
RING='<circle r="35" fill="#01564a" stroke="#90ebcd" stroke-width="2"/>'
def av(inner, extra=""): return f'<svg class="av" viewBox="-36 -36 72 72" width="72" height="72" xmlns="http://www.w3.org/2000/svg">{RING}{inner}</svg>'
AV={
 "santa": av('<path d="M-26 24.9 C-26 8 -14 5 0 5 C14 5 26 8 26 24.9 A36 36 0 0 1 -26 24.9 Z" fill="#30ba78"/><ellipse cx="0" cy="-8" rx="12" ry="13" fill="#90ebcd"/><path d="M-13 -5 C-15 16 15 16 13 -5 C8 3 -8 3 -13 -5 Z" fill="#ffffff"/><circle cx="-4.2" cy="-10" r="1.4" fill="#0c322c"/><circle cx="4.2" cy="-10" r="1.4" fill="#0c322c"/><path d="M-14 -17 C-14 -35 14 -35 14 -17 Z" fill="#30ba78"/><rect x="-16" y="-20" width="32" height="7" rx="3.5" fill="#ffffff"/><circle cx="13" cy="-31" r="4.5" fill="#ffffff"/>'),
 "rancher": av('<rect x="-17" y="-17" width="14" height="14" rx="3" fill="#90ebcd"/><rect x="3" y="-17" width="14" height="14" rx="3" fill="#90ebcd"/><rect x="-17" y="3" width="14" height="14" rx="3" fill="#90ebcd"/><rect x="3" y="3" width="14" height="14" rx="3" fill="none" stroke="#90ebcd" stroke-width="3"/>'),
 "obs": av('<path d="M-20 0 C-10 -15 10 -15 20 0 C10 15 -10 15 -20 0 Z" fill="none" stroke="#90ebcd" stroke-width="3.5" stroke-linejoin="round"/><circle r="6" fill="#90ebcd"/>'),
 "sec": av('<path d="M0 -20 L16 -13 L16 3 C16 13 8 19 0 22 C-8 19 -16 13 -16 3 L-16 -13 Z" fill="none" stroke="#90ebcd" stroke-width="3.5" stroke-linejoin="round"/><path d="M-6 1 L-1 7 L8 -5" fill="none" stroke="#90ebcd" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>'),
 "app": av('<rect x="-19" y="-15" width="38" height="30" rx="5" fill="none" stroke="#90ebcd" stroke-width="3.5"/><rect x="-19" y="-15" width="38" height="9" rx="4" fill="#90ebcd"/><rect x="-8" y="3" width="16" height="6" rx="3" fill="#90ebcd"/>'),
}
LIZAV='<div class="av liz"><img src="assets/logos/liz-icon.svg" alt="Liz" /></div>'

# ---- messages: id, who, label, lines, start time, pill (kind, appear offset) ; lines are exact (no wrapping)
M=[
 dict(id="m1", who="santa", label="Santa", lines=["Liz, make a list of what's naughty and nice."], t=1.8),
 dict(id="m2", who="liz", label="Liz", lines=["I'll make a plan and ask each crew member:","1. Rancher agent: clusters and workloads","2. Observability agent: alerts","3. Security agent: vulnerable workloads"], t=4.0),
 dict(id="m3", who="rancher", label="Rancher agent", lines=["Clusters and workloads are healthy."], t=8.8, pill="ok"),
 dict(id="m4", who="obs", label="Observability agent", lines=["No alerts right now."], t=10.6, pill="ok"),
 dict(id="m5", who="sec", label="Security agent", lines=["Found an nginx pod in the 'gift-distribution'","namespace that is vulnerable to nginx2root."], t=12.4, pill="bad"),
 dict(id="m6", who="liz", label="Liz", lines=["Asking the SUSE Application Collection","agent for a secured nginx image."], t=15.8),
 dict(id="m7", who="app", label="SUSE Application Collection agent", lines=["There is a hardened nginx image in","SUSE Application Collection."], t=19.2),
 dict(id="m8", who="liz", label="Liz", lines=["Shall I switch the nginx pod to","the hardened version?"], t=22.4, button=True),
 dict(id="m9", who="liz", label="Liz", lines=["Switched the nginx pod to the hardened version."], t=27.2),
 dict(id="m10", who="sec", label="Security agent", lines=["The nginx pod is nice now.","Checked again: nice."], t=29.2, pill="recheck"),
 dict(id="m11", who="liz", label="Liz", lines=["Checked twice. Nice list complete."], t=32.8),
]
CPS=42
D=6.6
GAP=24; WIN_H=815; TOP0=30
tops=[]; y=TOP0
for m in M:
    h=86+46*len(m["lines"])+(84 if m.get("button") else 0)
    m["t"]=round(m["t"]+D,2)
    m["h"]=h; m["top"]=y; y+=h+GAP
    m["end"]=m["t"]+0.35+sum(len(l) for l in m["lines"])/CPS
    m["scroll"]=max(0,m["top"]+h-(WIN_H-10))
html_msgs=""
for m in M:
    side="r" if m["who"]=="santa" else "l"
    avatar=AV.get(m["who"]) if m["who"]!="liz" else LIZAV
    IND=56 if m["who"] not in ("liz","santa") else 0
    IND=56 if m["who"] not in ("liz","santa") else 0
    textw=max(len(l) for l in m["lines"])*16.6+56
    labw=len(m["label"])*17.4+56
    pw={"ok":110,"bad":160,"recheck":160}.get(m.get("pill"),0)
    w=int(max(textw+24, labw+(pw+48 if pw else 0), 300 if m.get("button") else 0))
    left=(1160-72-16-w) if side=="r" else 88+IND
    avleft=1088 if side=="r" else IND
    cls="bub santa" if side=="r" else ("bub liz" if m["who"]=="liz" else "bub crew")
    lines="".join(f'<span class="ln">{l}</span>' for l in m["lines"])
    pill=""
    if m.get("pill")=="ok": pill=f'<span class="pv ok mono" id="{m["id"]}-ok">nice</span>'
    if m.get("pill")=="bad": pill=f'<span class="pv bad mono" id="{m["id"]}-bad">naughty</span>'
    if m.get("pill")=="recheck": pill=f'<span class="pv bad mono" id="{m["id"]}-bad">naughty</span><span class="pv ok mono" id="{m["id"]}-ok">nice</span>'
    btn=f'<span class="btn mono" id="btn"><span id="btn-a">Approve</span><span id="btn-b">Approved</span></span>' if m.get("button") else ""
    html_msgs+=f'''
          <div class="msg" id="{m["id"]}" style="top:{m["top"]}px;height:{m["h"]}px;opacity:0">
            <div class="avw" style="left:{avleft}px">{avatar}</div>
            <div class="{cls}" style="left:{left}px;width:{w}px;height:{m["h"]}px"><span class="lab mono">{m["label"]}</span>{pill}<div class="tx" id="{m["id"]}-tx">{lines}</div>{btn}</div>
          </div>'''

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
      #win { position: absolute; left: 72px; top: 190px; width: 1160px; height: 815px; overflow: hidden; -webkit-mask-image: linear-gradient(to bottom, transparent 0, #000 36px); mask-image: linear-gradient(to bottom, transparent 0, #000 36px); }
      #chat { position: absolute; left: 0; top: 0; width: 1160px; height: 2200px; }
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
      .ln { display: block; white-space: nowrap; }
      .pv { position: absolute; right: 24px; top: 14px; height: 44px; padding: 0 20px; border-radius: 22px; font-size: 29px; line-height: 44px; color: var(--pine); opacity: 0; }
      .pv.ok { background: var(--jungle); }
      .pv.bad { background: var(--persimmon); }
      .pv.chk { background: transparent; color: var(--fog6); padding: 0; }
      .btn { position: absolute; left: 25px; bottom: 18px; width: 240px; height: 62px; border-radius: 31px; background: var(--mint); color: var(--pine); font-size: 31px; line-height: 62px; text-align: center; opacity: 0; }
      .btn > span { position: absolute; left: 0; top: 0; width: 100%; }
      #btn-b { opacity: 0; }
      #cursor { position: absolute; left: 0; top: 0; width: 56px; height: 56px; opacity: 0; }
      .end-h { font-size: 112px; font-weight: 500; line-height: 1.04; letter-spacing: -0.015em; }
      .end-sub { font-size: 52px; font-weight: 400; line-height: 1.22; color: var(--mint); }
'''
BODY=f'''
    <div id="root" data-composition-id="main" data-start="0" data-duration="__LEN__" data-width="1920" data-height="1080">

      <section id="intro" class="clip" data-start="0" data-duration="8.6" data-track-index="1" data-layout-allow-overflow data-layout-allow-overlap>
        <svg id="land-svg" class="svg-full" width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg">{LAND}</svg>
      </section>

      <section id="snow-clip" class="clip" data-start="0" data-duration="__LEN__" data-track-index="1" data-layout-allow-overlap data-layout-allow-overflow>
        <svg class="svg-full" width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg">{snow}</svg>
      </section>

      <section id="tree-clip" class="clip" data-start="0" data-duration="__LEN__" data-track-index="2">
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

      <section id="story" class="clip" data-start="0" data-duration="__STORY__" data-track-index="3">
        <div class="block step-label" id="h1">Somewhere on the North Pole...</div>
        <div class="block step-label" id="h1b" style="opacity:0">Somewhere on the North Pole...</div>
        <div id="win" data-layout-allow-overflow><div id="chat" data-layout-allow-overflow>{html_msgs}
        </div></div>
        <svg id="cursor" viewBox="0 0 56 56" xmlns="http://www.w3.org/2000/svg" data-layout-ignore><path d="M10 6 L10 44 L21 34 L29 50 L36 47 L28 31 L43 31 Z" fill="#ffffff" stroke="#0c322c" stroke-width="3" stroke-linejoin="round"/></svg>
      </section>

      <section id="end" class="clip" data-hold data-start="__END__" data-duration="__ENDD__" data-track-index="3">
        <div class="block end-h" id="e-h1" style="top: 300px; width: 1300px">Happy holidays</div>
        <div class="block end-h" id="e-h2" style="top: 428px; width: 1300px">from Liz and the crew.</div>
        <div class="block end-sub" id="e-sub" style="top: 610px; width: 1300px">Make the list. Check it twice. Approve once.</div>
        <img id="e-liz" src="assets/logos/liz-extension-icon.svg" alt="Liz" style="position:absolute; left:72px; top:770px; width:200px; height:200px" />
        <div id="e-cap" class="mono" style="position:absolute; left:296px; top:850px; font-size:40px; color: var(--mint)">Liz</div>
      </section>

      <section id="logo-clip" class="clip" data-start="0" data-duration="__LEN__" data-track-index="4">
        <img class="logo" id="logo" src="assets/SUSE_Logo-hor_L_Green-White-neg_sRGB.svg" alt="SUSE" />
      </section>
    </div>
'''
m8=[m for m in M if m["id"]=="m8"][0]
STORY_END=43.6; END=44.1; LEN=54.0
BTN_S=m8["scroll"]
btn_x=88+25+120   # bubble left + padding + half button (relative to window x)
btn_abs_x=72+btn_x
btn_abs_y=190+(m8["top"]+m8["h"]-18-31)-BTN_S
JS='''
      (function () {
        const tl = gsap.timeline({ paused: true });
        const $ = (id) => document.getElementById(id);
        const clamp01 = (x) => (x < 0 ? 0 : x > 1 ? 1 : x);
        const fadeUp = (sel, at, dist) => tl.fromTo(sel, { opacity: 0, y: dist == null ? 28 : dist }, { opacity: 1, y: 0, duration: 0.6, ease: "power3.out" }, at);
        const fadeOut = (sel, at) => tl.fromTo(sel, { opacity: 1 }, { opacity: 0, duration: 0.5, ease: "power2.in", immediateRender: false }, at);

        // typewriter: the header at 24 characters/s, chat messages at __CPS__ characters/s, mint caret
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
        initTyper("h1", 0.6, 24);

        const MSG = __MSG__;
        // the chat window scrolls up as new messages arrive
        let lastS = 0;
        MSG.forEach((m, i) => {
          initTyper(m.id + "-tx", m.t + 0.35, __CPS__);
          fadeUp("#" + m.id, m.t, 18);
          if (m.scroll !== lastS) { tl.fromTo("#chat", { y: -lastS }, { y: -m.scroll, duration: 0.7, ease: "power2.inOut", immediateRender: false }, m.t - 0.1); lastS = m.scroll; }
        });
        tl.set("#chat", { y: 0 }, 0);
        // a message that has scrolled out of the window is faded out for good (nothing hidden stays on the timeline)
        MSG.forEach((m, i) => {
          const j = MSG.findIndex((n) => n.scroll >= m.top + m.h - 10);
          if (j > i) fadeOut("#" + m.id, MSG[j].t + 0.6);
        });

        // pills appear when the message has been typed
        const pill = (sel, at) => tl.fromTo(sel, { opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.45, ease: "back.out(2)" }, at);
        const byId = Object.fromEntries(MSG.map((m) => [m.id, m]));
        pill("#m3-ok", byId.m3.end + 0.1);
        pill("#m4-ok", byId.m4.end + 0.1);
        pill("#m5-bad", byId.m5.end + 0.1);
        // the naughty item goes to nice, and is checked again
        pill("#m10-bad", byId.m10.t + 0.3);
        tl.fromTo("#m10-bad", { opacity: 1 }, { opacity: 0, duration: 0.25, immediateRender: false }, byId.m10.t + 1.4);
        pill("#m10-ok", byId.m10.t + 1.5);

        // Liz asks, a person clicks Approve
        fadeUp("#btn", byId.m8.end + 0.4, 12);
        tl.fromTo("#cursor", { opacity: 0, x: __CX__ + 260, y: __CY__ + 90 }, { opacity: 1, x: __CX__, y: __CY__, duration: 1.0, ease: "power2.inOut" }, byId.m8.end + 1.6);
        tl.fromTo("#btn", { scale: 1 }, { scale: 0.93, duration: 0.12, yoyo: true, repeat: 1, ease: "power1.inOut", immediateRender: false }, byId.m8.end + 2.9);
        tl.fromTo("#btn-a", { opacity: 1 }, { opacity: 0, duration: 0.2, immediateRender: false }, byId.m8.end + 3.0);
        tl.fromTo("#btn-b", { opacity: 0 }, { opacity: 1, duration: 0.3 }, byId.m8.end + 3.0);
        tl.fromTo("#cursor", { opacity: 1 }, { opacity: 0, duration: 0.4, immediateRender: false }, byId.m8.end + 3.5);

        // tree, gifts, end card
        tl.fromTo("#tree", { opacity: 0 }, { opacity: 1, duration: 1.0, ease: "power2.out" }, 8.0);
        // intro: the landscape fades in, the cabin appears in the distance, the whole intro fades out when the screen fills the frame
        tl.fromTo("#intro", { opacity: 0 }, { opacity: 1, duration: 0.8, ease: "power2.out" }, 0);
        fadeOut("#h1", 4.6);
        // the corner logo steps out while the bright cabin wall and window fill the frame
        fadeOut("#logo", 4.8);
        tl.fromTo("#logo", { opacity: 0 }, { opacity: 1, duration: 0.5, ease: "power2.out", immediateRender: false }, 8.0);
        fadeUp("#h1b", 8.0, 14);
        tl.fromTo("#cabin", { opacity: 0 }, { opacity: 1, duration: 1.2, ease: "power2.out" }, 1.4);
        tl.fromTo("#sky", { opacity: 1 }, { opacity: 0, duration: 2.0, ease: "power1.in", immediateRender: false }, 3.6);
        tl.fromTo("#intro", { opacity: 1 }, { opacity: 0, duration: 0.5, ease: "power2.in", immediateRender: false }, 8.0);
        [0, 1, 2].forEach((i) => fadeUp("#gift" + i, __GIFT__ + 0.4 * i, 20));
        tl.fromTo("#gifts", { opacity: 0 }, { opacity: 1, duration: 0.01 }, __GIFT__ - 0.1);
        fadeOut("#story", __STORYEND__ - 0.6);
        fadeUp("#e-h1", __END__ + 0.6);
        fadeUp("#e-h2", __END__ + 1.6);
        fadeUp("#e-sub", __END__ + 3.2);
        tl.fromTo("#e-liz", { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.7, ease: "back.out(1.8)" }, __END__ + 4.4);
        fadeUp("#e-cap", __END__ + 4.8, 12);

        // snow and tree lights: pure functions of t
        const LTm3 = byId.m3.end + 0.1, LTm4 = byId.m4.end + 0.1, LTm10 = byId.m10.t + 1.5, LTall = byId.m11.end;
        const LT = [LTm3, LTm3, LTm3, LTm3, LTm3, LTm4, LTm4, LTm4, LTm4, LTm4, LTm10, LTm10, LTm10, LTall, LTall];
        const NF = 110, flakes = Array.from({ length: NF }, (_, i) => $("sn" + i));
        function render(t) {
          // a gusting wind (integral of a sum of slow sines) pushes the flakes sideways; near flakes drift further and fall faster
          const wind = 150 * (1 - Math.cos(0.35 * t)) / 0.35 * 0.35 + 36 * Math.sin(0.9 * t + 1) - 36 * Math.sin(1);
          flakes.forEach((f, i) => {
            const d = (i * 7) % 3, k = [0.45, 0.8, 1.25][d];
            const x0 = (i * 211) % 1920, y0 = (i * 397) % 1100, sp = [26, 44, 70][d] + ((i * 17) % 14), sw = (10 + ((i * 7) % 18)) * k;
            const x = (((x0 + wind * k + sw * Math.sin(0.9 * t + i * 1.3) + 40) % 1960) + 1960) % 1960 - 20;
            const y = ((y0 + sp * t + 9 * Math.sin(1.7 * t + i)) % 1100 + 1100) % 1100 - 20;
            f.setAttribute("cx", x.toFixed(1)); f.setAttribute("cy", y.toFixed(1));
          });
          for (let i = 0; i < LT.length; i++) {
            const on = t >= LT[i], k = clamp01((t - LT[i]) / 0.5), tw = 0.75 + 0.25 * Math.sin(2.2 * t + i * 1.7);
            $("lc" + i).setAttribute("fill", on ? (i % 2 ? "#ffffff" : "#90ebcd") : "#01564a");
            $("lg" + i).setAttribute("opacity", (on ? 0.34 * tw * k : 0).toFixed(3));
          }
          $("star").setAttribute("opacity", (t >= LTall ? 1 : 0.35).toFixed(2));
          $("star-glow").setAttribute("opacity", (t >= LTall ? 0.22 * (0.8 + 0.2 * Math.sin(2.2 * t)) * clamp01((t - LTall) / 0.6) : 0).toFixed(3));
          // camera: zooms toward the monitor in the cabin window (screen 16x9 world units, fills the frame at 8.4 s)
          if (t < 8.7) {
            const u = t / 7.6, s0 = Math.exp(Math.log(132) * Math.pow(u, 2.4));
            $("cam").setAttribute("transform", "translate(960 540) scale(" + s0.toFixed(4) + ") translate(-__FX__ -__FY__)");
            for (let i = 0; i < 4; i++) {
              const ph = ((t * 0.45 + i / 4) % 1), c = $("sm" + i);
              c.setAttribute("cx", (1166 + 7 * Math.sin(2 * ph + i) + ph * 14).toFixed(2));
              c.setAttribute("cy", (__BASE__ - 154 - ph * 46).toFixed(2));
              c.setAttribute("r", (3 + ph * 6).toFixed(2));
              c.setAttribute("opacity", (0.5 * (1 - ph) * Math.min(1, ph * 6)).toFixed(3));
            }
          }
          runTypers(t);
        }
        const proxy = { t: 0 };
        tl.fromTo(proxy, { t: 0 }, { t: __LEN__, duration: __LEN__, ease: "none", onUpdate: () => render(proxy.t) }, 0);
        render(0);
        window.__timelines = window.__timelines || {};
        window.__timelines["main"] = tl;
      })();
'''
msgjs=json.dumps([dict(id=m["id"],t=m["t"],end=round(m["end"],3),scroll=m["scroll"],top=m["top"],h=m["h"]) for m in M])
GIFT=round([m for m in M if m["id"]=="m11"][0]["end"]+0.2,2)
subs={"__LEN__":str(LEN).rstrip("0").rstrip("."),"__STORY__":"43.6","__END__":str(END),"__ENDD__":str(LEN-END),"__CPS__":str(CPS),"__MSG__":msgjs,"__CX__":str(btn_abs_x),"__CY__":str(btn_abs_y),"__GIFT__":str(GIFT),"__STORYEND__":str(STORY_END),"__FX__":str(FX),"__FY__":str(FY),"__BASE__":str(BASE)}
for k,v in subs.items():
    BODY=BODY.replace(k,v); JS=JS.replace(k,v)
html='<!doctype html>\n<html lang="en">\n  <head>\n    <meta charset="UTF-8" />\n    <meta name="viewport" content="width=1920, height=1080" />\n    <title>Liz checks the list</title>\n    <script src="assets/vendor/gsap.min.js"></script>\n    <style>'+CSS+'    </style>\n  </head>\n  <body>'+BODY+'    <script>'+JS+'    </script>\n  </body>\n</html>\n'
open("/Users/jerp/src/suse-tmm/hyperframe/santa-liz-nice-list/index.html","w").write(html)
for m in M: print(m["id"],m["t"],round(m["end"],2),"top",m["top"],"h",m["h"],"scroll",m["scroll"])
print("btn",btn_abs_x,btn_abs_y,"gift",GIFT)
