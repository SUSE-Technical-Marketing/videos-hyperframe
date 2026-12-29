"""Generated scenery: parts whose count or geometry is computed, so they are code, not .svg files."""
import math

LW = 1920            # period of the landscape: it tiles seamlessly because every sine has an integer frequency over LW
LAND_SPEED = {"ls1": 10, "ls2": 22, "ls3": 44}   # px/s for the three layers (far to near); the film's render(t) uses these


def snow(n=110):
    """n snowflake <circle>s with ids sn0..sn{n-1}; three depths (size and opacity). The film moves them in render(t)."""
    d = lambda i: (i * 7) % 3
    return "".join(f'<circle id="sn{i}" r="{[1.0, 1.6, 2.3][d(i)]}" fill="#fff" opacity="{[0.30, 0.45, 0.65][d(i)]}"/>' for i in range(n))


def _hill_y(x, base, comps):
    return base - sum(a * math.sin(2 * math.pi * f * x / LW + ph) for a, f, ph in comps)


def _layer(lid, base, comps, opacity, trees):
    pts = [(x, _hill_y(x, base, comps)) for x in range(0, LW + 1, 24)]
    d = "M" + " L".join(f"{x} {y:.1f}" for x, y in pts) + f" L{LW} 1080 L0 1080 Z"
    t = ""
    for tx, th in trees:
        ty = _hill_y(tx, base, comps) + 6
        t += (f'<path d="M{tx} {ty-th:.1f} L{tx+th*0.36:.1f} {ty-th*0.35:.1f} L{tx+th*0.2:.1f} {ty-th*0.35:.1f} L{tx+th*0.46:.1f} {ty:.1f} '
              f'L{tx-th*0.46:.1f} {ty:.1f} L{tx-th*0.2:.1f} {ty-th*0.35:.1f} L{tx-th*0.36:.1f} {ty-th*0.35:.1f} Z" fill="#025937" opacity="0.55"/>')
    one = f'<path d="{d}" fill="#ffffff" opacity="{opacity}"/>' + t
    return f'<g id="{lid}"><g>{one}</g><g transform="translate({LW} 0)">{one}</g></g>'


def landscape():
    """Three dimmed snowy hill layers with pines (ids ls1 far, ls2, ls3 near), each drawn twice side by side for seamless scrolling.
    The film scrolls them by LAND_SPEED and wraps with mod 1920."""
    return (_layer("ls1", 770, [(26, 2, 0.5), (14, 5, 1.7)], 0.04, [(210, 40), (640, 34), (1010, 44), (1480, 36), (1790, 40)])
            + _layer("ls2", 862, [(34, 2, 2.2), (16, 4, 0.3)], 0.06, [(120, 62), (420, 54), (760, 70), (1130, 58), (1450, 66), (1760, 56)])
            + _layer("ls3", 962, [(40, 3, 1.0), (18, 7, 2.4)], 0.085, [(90, 96), (360, 80), (690, 104), (980, 84), (1290, 100), (1640, 90)]))
