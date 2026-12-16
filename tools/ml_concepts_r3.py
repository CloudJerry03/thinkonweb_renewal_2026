"""MANUSCRIPT LINK round-3: the two directions picked by the client, on the exact thinkonweb grid
(band y 68..188, x 36..220, 52-unit bars, 16-unit gaps, 52-unit dots). Filled geometry only."""
import math, os
from shapely.geometry import LineString, Point, Polygon
from shapely.ops import unary_union
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'brand', 'explorations', 'ml-r3')
os.makedirs(OUT, exist_ok=True)
RES = 48

def path_of(g):
    polys = [g] if isinstance(g, Polygon) else list(g.geoms)
    out = []
    for p in polys:
        for r in [p.exterior, *p.interiors]:
            c = list(r.coords)[:-1]
            out.append('M' + ' L'.join(f'{x:.2f} {y:.2f}' for x, y in c) + 'Z')
    return ' '.join(out)

def bar(x0, x1, y, h=52):
    return LineString([(x0 + h / 2, y), (x1 - h / 2, y)]).buffer(h / 2, resolution=RES)

def arc(cx, cy, r, a0, a1, n=64):
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]

DEFS = ('<defs><linearGradient id="g" gradientUnits="userSpaceOnUse" x1="36" y1="188" x2="220" y2="68">'
        '<stop offset="0" stop-color="#2747F0"/><stop offset="1" stop-color="#3FA8FF"/></linearGradient>'
        '<linearGradient id="d" gradientUnits="userSpaceOnUse" x1="36" y1="188" x2="220" y2="136">'
        '<stop offset="0" stop-color="#3B8BFF"/><stop offset="1" stop-color="#5CC6FF"/></linearGradient></defs>')

def write(name, parts, title):
    grad = any(f.startswith('url') for _, f in parts)
    body = (DEFS if grad else '') + ''.join(f'<path fill="{f}" fill-rule="evenodd" d="{path_of(g)}"/>' for g, f in parts)
    with open(os.path.join(OUT, name), 'w') as fh:
        fh.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256"><title>{title}</title>{body}</svg>\n')

# D - "Link": a manuscript line above two full stops joined by a link (node - link - node)
top = bar(36, 220, 94)
d1, d2 = Point(62, 162).buffer(26, resolution=RES), Point(194, 162).buffer(26, resolution=RES)
link = bar(62, 194, 162, 16)
nodes = unary_union([d1, d2, link])
write('d-link.svg', [(unary_union([top, nodes]), '#000')], 'D link')
write('d-link-color.svg', [(top, 'url(#g)'), (link, 'url(#g)'), (d1, 'url(#d)'), (d2, 'url(#d)')], 'D link')

# B - "Continue": one manuscript line that wraps onto the next line and ends in a full stop
pts = [(62, 94), (160, 94)] + arc(160, 128, 34, -90, 90)[1:] + [(130, 162)]
line = LineString(pts).buffer(26, resolution=RES, cap_style='round', join_style='round')
dot = Point(62, 162).buffer(26, resolution=RES)
write('b-continue.svg', [(unary_union([line, dot]), '#000')], 'B continue')
write('b-continue-color.svg', [(line, 'url(#g)'), (dot, 'url(#d)')], 'B continue')
print('ok')
