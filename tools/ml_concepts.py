"""MANUSCRIPT LINK round-2 concepts: clean filled geometry via shapely (no strokes)."""
import math, os
from shapely.geometry import LineString, Point, MultiPolygon, Polygon, box
from shapely.ops import unary_union
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'brand', 'explorations', 'ml-r2')
os.makedirs(OUT, exist_ok=True)
RES = 32

def path_of(geom):
    polys = [geom] if isinstance(geom, Polygon) else list(getattr(geom, 'geoms', []))
    d = []
    for p in polys:
        for ring in [p.exterior, *p.interiors]:
            c = list(ring.coords)
            d.append('M' + ' L'.join(f'{x:.2f} {y:.2f}' for x, y in c[:-1]) + 'Z')
    return ' '.join(d)

def capsule(x0, x1, y, h):
    return LineString([(x0 + h / 2, y), (x1 - h / 2, y)]).buffer(h / 2, resolution=RES)

def ring(x0, x1, y, h, t):
    return capsule(x0, x1, y, h).difference(LineString([(x0 + h / 2, y), (x1 - h / 2, y)]).buffer(h / 2 - t, resolution=RES))

def arc(cx, cy, r, a0, a1, n=48):
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]

def stroke(pts, w):
    return LineString(pts).buffer(w / 2, resolution=RES, cap_style='round', join_style='round')

def weave(a, b, gap):
    """a over b at the left crossing, b over a at the right crossing."""
    inter = a.intersection(b)
    parts = sorted(getattr(inter, 'geoms', [inter]), key=lambda g: g.centroid.x)
    print('crossings', len(parts), [tuple(round(v) for v in g.bounds) for g in parts])
    left, right = parts[0], parts[-1]
    b2 = b.difference(a.intersection(left.buffer(gap + 1)).buffer(gap, resolution=RES))
    a2 = a.difference(b.intersection(right.buffer(gap + 1)).buffer(gap, resolution=RES))
    return a2, b2

GRAD = ('<defs><linearGradient id="g" gradientUnits="userSpaceOnUse" x1="20" y1="200" x2="236" y2="56">'
        '<stop offset="0" stop-color="#2747F0"/><stop offset="1" stop-color="#3FA8FF"/></linearGradient>'
        '<linearGradient id="d" gradientUnits="userSpaceOnUse" x1="200" y1="190" x2="245" y2="140">'
        '<stop offset="0" stop-color="#3B8BFF"/><stop offset="1" stop-color="#5CC6FF"/></linearGradient></defs>')
def write(name, shapes, title):
    if any(f.startswith('url') for _, f in shapes):
        body = GRAD + ''.join(f'<path fill="{fill}" fill-rule="evenodd" d="{path_of(g)}"/>' for g, fill in shapes)
        with open(os.path.join(OUT, name), 'w') as f:
            f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256"><title>{title}</title>{body}</svg>\n')
        return
    body = ''.join(f'<path fill="{fill}" fill-rule="evenodd" d="{path_of(g)}"/>' for g, fill in shapes)
    with open(os.path.join(OUT, name), 'w') as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 256" width="256" height="256"><title>{title}</title>{body}</svg>\n')

K = '#000000'
# A: two manuscript lines that are chain links (rings), woven; full stop after the second line
A = ring(14, 158, 108, 80, 22)          # y 68..148, hole 90..126
B = ring(98, 242, 136, 80, 22)          # y 106..186: top edge (106..128) runs through A's hole
A, B = weave(A, B, 8)
write('a-linked-lines.svg', [(A, K), (B, K)], 'A linked lines')
write('a-linked-lines-color.svg', [(A, 'url(#g)'), (B, 'url(#g)')], 'A linked lines')
# A2: same + the full stop (dot) closing the chain
A_ = ring(10, 142, 110, 76, 21); B_ = ring(86, 206, 137, 76, 21)
A_, B_ = weave(A_, B_, 8)
DOT = Point(228, 156).buffer(19, resolution=RES)
write('a2-linked-lines-dot.svg', [(A_, K), (B_, K), (DOT, K)], 'A2 linked lines + dot')
write('a2-linked-lines-dot-color.svg', [(A_, 'url(#g)'), (B_, 'url(#g)'), (DOT, 'url(#d)')], 'A2 linked lines + dot')
# D: two full stops linked by a line (node - link - node) under a manuscript line
Dg = unary_union([capsule(36, 220, 96, 52), Point(62, 164).buffer(26, resolution=RES), Point(194, 164).buffer(26, resolution=RES), capsule(62, 194, 164, 18)])
write('d-linked-dots.svg', [(Dg, K)], 'D linked dots')
# B: one continuous line - a manuscript line that wraps to the next line and ends in a full stop
pts = [(56, 92), (166, 92)] + arc(166, 128, 36, -90, 90)[1:] + [(124, 164)]
Bline = stroke(pts, 40)
write('b-continuous-line.svg', [(Bline, K), (Point(62, 164).buffer(20, resolution=RES), K)], 'B continuous line')
# C: paper clip built from the rounded-bar language (holds the manuscript lines together)
pts = [(100, 124), (196, 124)] + arc(196, 108, 16, 90, -90)[1:] + [(64, 92)] + arc(64, 124, 32, -90, -270)[1:] + [(218, 156)]
Cclip = stroke(pts, 20)
write('c-paperclip.svg', [(Cclip, K)], 'C paper clip')
from shapely import affinity
CD = affinity.rotate(Cclip, -45, origin=(128, 128))
write('c2-paperclip-diag.svg', [(CD, K)], 'C2 paper clip diagonal')
write('c2-paperclip-diag-color.svg', [(CD, 'url(#g)')], 'C2 paper clip diagonal')
print('ok')
