"""Inline a reusable .svg file into a film's index.html at build time.

Why inline: GSAP must reach the elements inside (a light, a report row), fonts must come from
the page, and the film stays one self-contained index.html (no fetches, no <img>).
"""
import pathlib, re

SVG_DIR = pathlib.Path(__file__).resolve().parents[1] / "svg"


def _attrs(**kw):
    return "".join(f' {k.replace("_", "-")}="{v}"' for k, v in kw.items() if v is not None)


def inline(name, prefix="", wrap_id=None, transform=None, opacity=None, hide=(), cls=None):
    """Return the contents of svg/<name>.svg as markup, ready to place inside a film <svg>.

    prefix     prepended to every id in the file (no separator is added), and to url(#..) / href="#.."
               references, so two instances never clash. "x" + "lc0" -> "xlc0".
    wrap_id    wrap the art in <g id=wrap_id> (with transform / opacity / class if given); else no wrapper
               unless transform/opacity is given.
    hide       ids (unprefixed) that start at opacity 0, for parts the timeline reveals.
    """
    text = (SVG_DIR / f"{name}.svg").read_text()
    text = re.sub(r"<\?xml[^>]*\?>|<!--.*?-->|<(title|desc|metadata)\b.*?</\1>", "", text, flags=re.S)
    m = re.search(r"<svg\b[^>]*>(.*)</svg>", text, flags=re.S)
    if not m:
        raise ValueError(f"{name}.svg: no <svg> element")
    body = "".join(l.strip() for l in m.group(1).splitlines() if l.strip())

    ids = re.findall(r'\bid="([^"]+)"', body)
    for h in hide:
        if h not in ids:
            raise ValueError(f"{name}.svg has no id {h!r} to hide (ids: {ids})")
        body = re.sub(rf'(\bid="{re.escape(h)}")', r'\1 opacity="0"', body, count=1)
    if prefix:
        for i in sorted(set(ids), key=len, reverse=True):
            body = body.replace(f'id="{i}"', f'id="{prefix}{i}"')
            body = body.replace(f"url(#{i})", f"url(#{prefix}{i})").replace(f'href="#{i}"', f'href="#{prefix}{i}"')
    if wrap_id or transform or opacity is not None or cls:
        body = f"<g{_attrs(id=wrap_id, transform=transform, opacity=opacity, **{'class': cls})}>{body}</g>"
    return body
