# SUSE film parts: catalog

Two kinds of part, one rule: **reusable art is an `.svg` file; anything whose count or geometry is computed is a generator.**
Browse them all: `python3 shared/lib/gallery.py`, then open `shared/lib/gallery.html`.

## Use in a generator

```python
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3] / "shared" / "lib"))   # adjust the depth
from suse_parts import inline, snow, landscape, LAND_SPEED

SANTA = inline("santa")                                            # place inside your own <svg>/<g>
TREE  = inline("tree", prefix="x", wrap_id="tree", opacity=0)      # ids xlc0.., xstar..; wrapper #tree starts hidden
```

`inline(name, prefix="", wrap_id=None, transform=None, opacity=None, hide=(), cls=None)`

- The file is inlined at build time (GSAP must reach inside, fonts come from the page, the film stays one `index.html`).
- `prefix` is prepended to every id (no separator) and to `url(#..)` / `href="#.."`: use it to avoid clashes and to keep a film's existing ids.
- `hide` lists ids (unprefixed) that start at `opacity="0"`.
- Put placement on the wrapper (`transform`), never animate `x/y/scale` on an element that carries its own `transform` attribute.
- Hex colours are literal (the house palette in `../CLAUDE.md`); a palette change is a search and replace in `svg/`.

## Art (`svg/*.svg`)

| File | Origin / size | Ids it exposes | Notes |
|---|---|---|---|
| `santa.svg` | centre of the disc, r 36 (viewBox -38 -38 76 76) | none | Same construction as Sue and Liz. Scale it (2.4 in the film column, 170 px on the end card). |
| `mrs-santa.svg` | centre of the disc, r 36 (viewBox -38 -38 76 76) | none | Green cardigan, white apron bib, white bun, round glasses. Same size and construction as Santa. |
| `reindeer.svg` | centre of the disc, r 36 (viewBox -38 -38 76 76) | `eyes`, `eyes-closed` (hidden), `mouth` (hidden), `nose`, `nose-glow` | Reindeer headshot, same construction as Santa. Nose is green (healthy); the film recolours it. Use `prefix` per instance. |
| `jar.svg` | bottom centre, 150 wide x 200 tall | `lid`, `body` (class `jf`: tween its fill, for example to green), `label` (blank plate; the film adds 28 px mono text, baseline y -86) | Use `prefix` per jar (`j0-`, `p1-`). |
| `counter.svg` | bottom centre of the counter, 560 x 80, bowl and spoon on the right | none | |
| `plate.svg` | bottom centre, 200 wide | none | Plate with three cookies; stands on the ground line. |
| `helper.svg` | centre of the disc, r 36 (viewBox -38 -38 76 76) | none | "Jingle", a small robot elf: white head, green hat. Same construction as Santa. |
| `box.svg` | bottom centre, 200 x 176 | `lid` (lid, ribbon and bow; lift and fade it) | Gift-wrapped box, green paper, white ribbon and bow. |
| `conveyor.svg` (unused for now) | top-left, 1220 x 84; belt surface at y 0 | `dash` (stripes; animate stroke-dashoffset) | |
| `snowglobe.svg` | centre of the glass, r 190; base below | `glass` | Draw over the character inside it. |
| `guard.svg` | bottom centre (feet), 140 x 266 | `head` (nod with y, shake with x), `armR` (resting right arm; hide it while `hand` is up), `hand` (raised palm on its own arm, starts hidden) | Nutcracker soldier guard; the film puts the NVIDIA OpenShell logo over the chest, unchanged. |
| `barrier.svg` | bottom centre of the socket, 60 x 152 | `bar` (lift by tweening y about -150), `bc` | Candy-cane barrier post. Together with `guard.svg` it replaces `gate.svg`. |
| `gate.svg` | centre of the wall, 60 x 380 | `doorA` (upper, y -80), `doorB` (lower, y +80) | Guard wall; the film adds the OpenShell logo at the centre. |
| `workshop-site.svg` | bottom centre, 248 x 200 | `body`, `roof`, `lamp`, `l0 l1 l2` (list lines, width 64) | On-site workshop: factory hall, sawtooth roof, two chimneys. |
| `workshop-cloud.svg` | bottom centre, 280 x 130 | `body` (the cloud), `lamp`, `l0 l1 l2` (width 56); no roof | Cloud workshop: the cloud is the workshop. |
| `workshop-edge.svg` | bottom centre, 200 x 198 | `body`, `roof`, `lamp`, `l0 l1 l2` (width 40) | Edge workshop: hut on skids with a roof-mounted dish. The three `workshop-*` share ids, so one film routine drives all of them. The older `depot*.svg` are the first attempt and can be removed once the film settles. |
| `depot.svg` | bottom centre, 240 x 190 | `roof`, `body`, `lamp` (status light), `l0 l1 l2` (packing-list lines, width 56 = complete) | A small workshop; stands for one cluster. Use `prefix` per depot (`d0-`). Colours (fog grey, persimmon, green) are tweened by the film. |
| `depot-cloud.svg` | bottom centre of the cloud, 240 x 210 | same ids as `depot.svg` (list lines width 40) | A workshop on a cloud (cloud-hosted cluster). |
| `depot-edge.svg` | bottom centre, 240 x 200 | same ids as `depot.svg` (list lines width 42) | A small cabin with an antenna (an edge site). |
| `board.svg` | top-left, 1090 x 140 | `bp`, `s0..s5` (status lights), `send`, `send-bg` ("Roll out" button) | The "SUSE Rancher Prime" control board. |
| `sleigh.svg` | local, about 700 x 310 | `sack-o` (hidden persimmon outline over the sack); class `sf` marks fills a film can tween (for example to green) | Film places it, e.g. `translate(940 520) scale(0.85)`. |
| `tree.svg` | tree axis on the ground line (trunk base) | `star`, `star-glow`, `lc0..14` (bulbs), `lg0..14` (glows, start at 0) | Timing and twinkle belong to the film. 15 lights, fixed. |
| `gifts.svg` | same origin as the tree (they stand around it) | `g0` green, `g1` dark with mint ribbon, `g2` mint | |
| `floor.svg` | left edge on the ground line, 1920 wide | none | White; the film sets opacity (about 0.09). |
| `verify-panel.svg` | top-left of the panel, 800 x 685 | `pa` (frame, title, progress track), `prog` (grows width 0 to 736), `pr0..pr3` (rows), `seal` (signature strip) | The "checkmark report" as an ingredient label (wording B: Who made it? / What's in it? / Anything nasty? / Does it matter? / Not tampered with). The wording is plain-language with the technical terms underneath; the Application Collection claims are unchanged. |

## Generators (`suse_parts/scenery.py`)

| Function | Returns | Ids |
|---|---|---|
| `snow(n=110)` | n flake circles, three depths | `sn0..sn{n-1}` (the film's `render(t)` moves them) |
| `landscape()` | three dimmed snowy hill layers with pines, each drawn twice for seamless scrolling | `ls1` (far), `ls2`, `ls3` (near); scroll speeds in `LAND_SPEED` |

## Adding a part

1. Draw or paste it as `svg/<name>.svg` in local coordinates, ids short and stable, no editor metadata, and a one-line comment on the origin and the ids.
2. Add it to `gallery.py` and to the table above.
3. Switch the film's generator to `inline(...)`, regenerate, and compare snapshots before and after (they should match).
