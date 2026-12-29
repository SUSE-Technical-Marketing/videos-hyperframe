"""Write shared/lib/gallery.html: every reusable part on the dark canvas, to browse before using one.
Run: python3 shared/lib/gallery.py   (open gallery.html in a browser)"""
import pathlib, re, sys
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from suse_parts import inline, snow, landscape

def lit(svg):  # show the tree with its lights on
    svg = re.sub(r'(id="xlg\d+"[^>]*?)opacity="0"', r'\1opacity="0.34"', svg)
    return re.sub(r'(id="xlc(\d+)"[^>]*?)fill="#01564a"', lambda m: m.group(1) + 'fill="' + ('#ffffff' if int(m.group(2)) % 2 else '#90ebcd') + '"', svg)

def card(title, w, h, vb, body, note):
    return (f'<figure><svg width="{w}" height="{h}" viewBox="{vb}" xmlns="http://www.w3.org/2000/svg">{body}</svg>'
            f'<figcaption><b>{title}</b><br>{note}</figcaption></figure>')

parts = [
    card("santa.svg", 220, 220, "-38 -38 76 76", inline("santa"), "inline('santa')"),
    card("mrs-santa.svg", 220, 220, "-38 -38 76 76", inline("mrs-santa"), "inline('mrs-santa')"),
    card("jar.svg", 200, 260, "-80 -205 160 210", inline("jar") + '<text x="0" y="-86" text-anchor="middle" font-family="SUSE Mono, monospace" font-weight="500" font-size="28" fill="#fff">flour</text>', "inline('jar', prefix='j0-'); the film adds the label text"),
    card("counter.svg", 560, 230, "-290 -225 580 229", inline("counter"), "inline('counter'), origin bottom centre"),
    card("workshop-site.svg", 280, 230, "-124 -200 248 202", inline("workshop-site"), "inline('workshop-site', prefix='d0-')"),
    card("workshop-cloud.svg", 300, 160, "-140 -130 280 132", inline("workshop-cloud"), "inline('workshop-cloud', prefix='d1-')"),
    card("workshop-edge.svg", 240, 230, "-100 -198 200 200", inline("workshop-edge"), "inline('workshop-edge', prefix='d2-')"),
    card("reindeer.svg", 220, 220, "-38 -38 76 76", inline("reindeer"), "inline('reindeer', prefix='r0-'); recolour r0-nose / r0-nose-glow"),
    card("helper.svg", 220, 220, "-38 -38 76 76", inline("helper"), "inline('helper')"),
    card("box.svg", 240, 210, "-100 -176 200 178", inline("box"), "inline('box')"),
    card("conveyor.svg", 560, 60, "0 0 1220 84", inline("conveyor"), "inline('conveyor'), origin top-left"),
    card("snowglobe.svg", 260, 300, "-200 -200 400 470", inline("snowglobe"), "inline('snowglobe')"),
    card("guard.svg", 200, 330, "-70 -266 140 268", inline("guard"), "inline('guard', prefix='g-', hide=['hand'])"),
    card("barrier.svg", 100, 250, "-30 -152 60 154", inline("barrier"), "inline('barrier', prefix='br-')"),
    card("gate.svg", 100, 330, "-30 -190 60 380", inline("gate"), "inline('gate')"),
    card("depot.svg", 260, 215, "-120 -192 240 194", inline("depot"), "inline('depot', prefix='d0-')"),
    card("depot-cloud.svg", 260, 230, "-120 -212 240 214", inline("depot-cloud"), "inline('depot-cloud', prefix='d1-')"),
    card("depot-edge.svg", 260, 220, "-120 -202 240 204", inline("depot-edge"), "inline('depot-edge', prefix='d2-')"),
    card("board.svg", 560, 90, "0 0 1090 140", inline("board"), "inline('board', prefix='b-')"),
    card("plate.svg", 300, 100, "-100 -60 200 64", inline("plate"), "inline('plate'), stands on the ground line"),
    card("sleigh.svg", 560, 260, "0 0 720 310", inline("sleigh"), "inline('sleigh', wrap_id=..., transform=...)"),
    card("tree.svg + gifts.svg + floor.svg", 560, 420, "-280 -720 560 800",
         '<g transform="translate(-280 -12)" opacity="0.09">' + inline("floor") + '</g>' + lit(inline("tree", prefix="x")) + inline("gifts", prefix="x"),
         "tree axis at the origin, lights lit; gifts and floor share the ground line"),
    card("verify-panel.svg", 520, 446, "0 0 800 685", inline("verify-panel", prefix="s9-"), "inline('verify-panel', prefix='s9-')"),
    card("snow(n)", 360, 220, "0 0 360 220", "".join(f'<circle cx="{(i*53)%360}" cy="{(i*37)%220}" r="{[1,1.6,2.3][(i*7)%3]*1.6}" fill="#fff" opacity="{[.3,.45,.65][(i*7)%3]}"/>' for i in range(110)),
         "generator: scenery.snow(n), ids sn0..; positions are set by the film"),
    card("landscape()", 560, 210, "0 780 1920 300", landscape(), "generator: scenery.landscape(), ids ls1..ls3"),
]
html = f'''<!doctype html><html><head><meta charset="utf-8"><title>SUSE film parts</title><style>
@font-face {{ font-family: "SUSE"; src: url("../brand/fonts/SUSE-wght.ttf"); font-weight: 100 800; }}
@font-face {{ font-family: "SUSE Mono"; src: url("../brand/fonts/SUSEMono-wght.ttf"); font-weight: 100 800; }}
body {{ background: #0c322c; color: #bababa; font-family: SUSE, sans-serif; margin: 32px; }}
h1 {{ color: #fff; font-weight: 500; }} main {{ display: flex; flex-wrap: wrap; gap: 28px; }}
figure {{ margin: 0; background: #0c322c; border: 1px solid #2f6b5e; border-radius: 16px; padding: 16px; }}
figcaption {{ font: 500 14px "SUSE Mono", monospace; color: #90ebcd; margin-top: 10px; max-width: 520px; }}
</style></head><body><h1>SUSE film parts</h1><main>{"".join(parts)}</main></body></html>'''
(HERE / "gallery.html").write_text(html)
print("wrote", HERE / "gallery.html")
