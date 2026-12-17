"""Build the MANUSCRIPT LINK sub-brand logo files (symbol masters, outlined wordmark, lockups).

Symbol "Continue": on the thinkonweb grid (52-unit bars, 16-unit gaps, 52-unit full stop) one manuscript
line wraps onto the next line and ends in the full stop. Output: brand/kit-ml/logo/. Needs shapely.
"""
import os, re
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = os.path.join(ROOT, 'fonts', 'pjs800.ttf')
PARENT = os.path.join(ROOT, 'brand', 'kit', 'logo')
OUT = os.path.join(ROOT, 'brand', 'kit-ml', 'logo')
os.makedirs(OUT, exist_ok=True)

BLUE, SKY, INK, GREY = '#2747F0', '#3FA8FF', '#0B1430', '#6B7591'
G1, G2 = '#2747F0', '#3FA8FF'          # bars / LINK gradient
D1, D2 = '#3B8BFF', '#5CC6FF'          # ring gradient
TRACK = 30                              # font units, caps need a little air (+3 %)

# ---------- symbol (256 grid; band y 68..188, x 36..220 - same box as the thinkonweb symbol) ----------
# "Continue": one manuscript line wraps onto the next line and ends in a full stop.
import math
from shapely.geometry import LineString, Point, Polygon

def _path(g):
    polys = [g] if isinstance(g, Polygon) else list(g.geoms)
    out = []
    for p in polys:
        for r in [p.exterior, *p.interiors]:
            c = list(r.coords)[:-1]
            out.append('M' + ' L'.join(f'{x:.2f} {y:.2f}' for x, y in c) + 'Z')
    return ' '.join(out)

def _arc(cx, cy, r, a0, a1, n=64):
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]

def _geom(small):
    if small:   # small-size cut: wider gap between the lines, bigger counter in the turn
        h, y1, y2, cx, x0, x_end, dot = 52, 84, 166, 161, 48, 126, (48, 166, 28)
    else:
        h, y1, y2, cx, x0, x_end, dot = 52, 94, 162, 160, 62, 130, (62, 162, 26)
    r = (y2 - y1) / 2
    pts = [(x0, y1), (cx, y1)] + _arc(cx, (y1 + y2) / 2, r, -90, 90)[1:] + [(x_end, y2)]
    line = LineString(pts).buffer(h / 2, resolution=48, cap_style='round', join_style='round')
    d = Point(dot[0], dot[1]).buffer(dot[2], resolution=48)
    return _path(line), _path(d)

_LINE, _DOT = _geom(False)
_LINE_S, _DOT_S = _geom(True)

def sym_shapes(line, dot, small=False):
    a, b = (_LINE_S, _DOT_S) if small else (_LINE, _DOT)
    return f'<path fill="{line}" d="{a}"/><path fill="{dot}" d="{b}"/>'

def grad_defs(p, x1, y1, x2, y2, rx1=36, ry1=188, rx2=88, ry2=136, light=False):
    a1, a2 = ('#D6E4FF', '#FFFFFF') if light else (G1, G2)
    b1, b2 = ('#4FB0FF', '#9ADBFF') if light else (D1, D2)
    return (f'<linearGradient id="{p}a" gradientUnits="userSpaceOnUse" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">'
            f'<stop offset="0" stop-color="{a1}"/><stop offset="1" stop-color="{a2}"/></linearGradient>'
            f'<linearGradient id="{p}r" gradientUnits="userSpaceOnUse" x1="{rx1}" y1="{ry1}" x2="{rx2}" y2="{ry2}">'
            f'<stop offset="0" stop-color="{b1}"/><stop offset="1" stop-color="{b2}"/></linearGradient>')

def svg(w, h, body, title, defs=''):
    d = f'<defs>{defs}</defs>' if defs else ''
    size = f'width="{w / 10:g}" height="{h / 10:g}"' if w > 1000 else f'width="{w:g}" height="{h:g}"'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:g} {h:g}" {size}>'
            f'<title>{title}</title>{d}{body}</svg>\n')

def write(name, text):
    with open(os.path.join(OUT, name), 'w') as f: f.write(text)

# ---------- outlined text ----------
font = TTFont(FONT); gs = font.getGlyphSet(); order = font.getGlyphOrder()
hbf = hb.Font(hb.Face(hb.Blob.from_file_path(FONT)))
CAP = 745

def shape(text, track=TRACK):
    buf = hb.Buffer(); buf.add_str(text); buf.guess_segment_properties()
    hb.shape(hbf, buf, {'kern': True, 'liga': False})
    out, x = [], 0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        g = order[info.codepoint]
        pen = SVGPathPen(gs); gs[g].draw(pen)
        bp = BoundsPen(gs); gs[g].draw(bp)
        out.append((x + pos.x_offset, pen.getCommands(), bp.bounds))
        x += pos.x_advance + track
    xs = [gx + b[0] for gx, c, b in out if b]; xe = [gx + b[2] for gx, c, b in out if b]
    x0 = min(xs)
    return [(gx - x0, c, b) for gx, c, b in out], max(xe) - x0

def text_group(glyphs, fill, tx, base, s):
    return ''.join(f'<path fill="{fill}" transform="translate({tx + gx * s:.2f} {base:.2f}) scale({s:.5f} {-s:.5f})" d="{c}"/>'
                   for gx, c, b in glyphs if c)

MAN, man_w = shape('MANUSCRIPT')
LNK, lnk_w = shape('LINK')
SP = 300                                   # word space for the one-line wordmark (font units)
BY, by_w = shape('by', track=0)

# ---------- palette per variant ----------
def paint(variant, lx0=None, lx1=None, sx=(36, 188, 220, 68), ring=(36, 188, 88, 136)):
    """returns defs, bars, ring, MANUSCRIPT fill, LINK fill"""
    if variant == 'color':
        d = grad_defs('m', *sx, *ring)
        if lx0 is not None:
            d += (f'<linearGradient id="ml" gradientUnits="userSpaceOnUse" x1="{lx0:.1f}" y1="0" x2="{lx1:.1f}" y2="0">'
                  f'<stop offset="0" stop-color="{G1}"/><stop offset="1" stop-color="{G2}"/></linearGradient>')
        return d, 'url(#ma)', 'url(#mr)', INK, 'url(#ml)'
    if variant == 'color-reversed':
        d = grad_defs('m', *sx, *ring, light=True)
        if lx0 is not None:
            d += (f'<linearGradient id="ml" gradientUnits="userSpaceOnUse" x1="{lx0:.1f}" y1="0" x2="{lx1:.1f}" y2="0">'
                  f'<stop offset="0" stop-color="#7FB8FF"/><stop offset="1" stop-color="#BFE3FF"/></linearGradient>')
        return d, 'url(#ma)', 'url(#mr)', '#FFFFFF', 'url(#ml)'
    if variant == 'flat':
        return '', BLUE, BLUE, INK, BLUE
    c = '#000000' if variant == 'black' else '#FFFFFF'
    return '', c, c, c, c

VARIANTS = ('color', 'color-reversed', 'flat', 'black', 'white')

# ---------- symbol masters ----------
T = 'MANUSCRIPT LINK'
write('manuscriptlink-symbol.svg', svg(256, 256, sym_shapes(BLUE, BLUE), f'{T} symbol'))
write('manuscriptlink-symbol-twotone.svg', svg(256, 256, sym_shapes(BLUE, SKY), f'{T} symbol (two-tone)'))
write('manuscriptlink-symbol-gradient.svg', svg(256, 256, sym_shapes('url(#ma)', 'url(#mr)'), f'{T} symbol (gradient)', grad_defs('m', 36, 188, 220, 68)))
write('manuscriptlink-symbol-small.svg', svg(256, 256, sym_shapes(BLUE, BLUE, small=True), f'{T} symbol (small-size cut)'))
write('manuscriptlink-symbol-small-gradient.svg', svg(256, 256, sym_shapes('url(#ma)', 'url(#mr)', small=True), f'{T} symbol small (gradient)',
      grad_defs('m', 20, 192, 228, 58, 20, 194, 76, 138)))

# ---------- lockups (font units; symbol grid scaled by s) ----------
RING = 52                                   # full-stop diameter in grid units = clear-space unit x

def lockup_compact(variant):
    """two lines (MANUSCRIPT / LINK) beside the symbol: cap tops/baselines align with the outer bars."""
    s = (CAP * 2.4) / 120                  # symbol band 120 grid units = two cap lines + 0.4 cap leading
    x = RING * s; gap = RING * s * 0.5
    sym_x = x - 36 * s; sym_y = x - 68 * s
    tx = x + 184 * s + gap
    base1 = x + CAP; base2 = x + 120 * s
    W = tx + max(man_w, lnk_w) + x; H = x + 120 * s + x
    d, bars, ring, inkc, linkc = paint(variant, tx, tx + lnk_w)
    body = (f'<g transform="translate({sym_x:.2f} {sym_y:.2f}) scale({s:.5f})">{sym_shapes(bars, ring)}</g>'
            + text_group(MAN, inkc, tx, base1, 1) + text_group(LNK, linkc, tx, base2, 1))
    return W, H, body, d

def lockup_horizontal(variant, endorse=False):
    """one line; symbol height = 1.6 x cap height, wordmark centred on the symbol."""
    s = (CAP * 1.3) / 120                  # symbol band = 1.3 x cap height
    x = RING * s; gap = RING * s * 0.8
    sym_x = x - 36 * s; sym_y = x - 68 * s
    tx = x + 184 * s + gap
    base = x + 60 * s + CAP / 2
    wm_w = man_w + SP + lnk_w
    W = tx + wm_w + x; H = x + 120 * s + x
    lx0 = tx + man_w + SP
    d, bars, ring, inkc, linkc = paint(variant, lx0, lx0 + lnk_w)
    body = (f'<g transform="translate({sym_x:.2f} {sym_y:.2f}) scale({s:.5f})">{sym_shapes(bars, ring)}</g>'
            + text_group(MAN, inkc, tx, base, 1) + text_group(LNK, linkc, lx0, base, 1))
    if endorse:
        body, H, d = add_endorsement(body, d, variant, tx + wm_w, H - x, x, H)
    return W, H, body, d

def lockup_stacked(variant):
    """symbol centred above the one-line wordmark; symbol width = 30 % of the wordmark."""
    wm_w = man_w + SP + lnk_w
    s = (wm_w * 0.34) / 184
    x = RING * s
    W = wm_w + 2 * x
    sym_x = W / 2 - 128 * s; sym_y = x - 68 * s
    base = x + 120 * s + RING * s * 0.9 + CAP
    H = base + x
    lx0 = x + man_w + SP
    d, bars, ring, inkc, linkc = paint(variant, lx0, lx0 + lnk_w)
    body = (f'<g transform="translate({sym_x:.2f} {sym_y:.2f}) scale({s:.5f})">{sym_shapes(bars, ring)}</g>'
            + text_group(MAN, inkc, x, base, 1) + text_group(LNK, linkc, lx0, base, 1))
    return W, H, body, d

def parent_inner(variant):
    """thinkonweb horizontal lockup content (without its clear-space), ids prefixed to avoid clashes."""
    pv = {'color': 'color', 'color-reversed': 'color-reversed', 'flat': 'flat', 'black': 'black', 'white': 'white'}[variant]
    src = open(os.path.join(PARENT, f'thinkonweb-horizontal-{pv}.svg')).read()
    vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', src).group(1).split()]
    inner = re.sub(r'^<svg[^>]*>|</svg>\s*$', '', src.strip())
    inner = re.sub(r'<title>.*?</title>', '', inner)
    inner = re.sub(r'id="(\w+)"', r'id="p\1"', inner)
    inner = re.sub(r'url\(#(\w+)\)', r'url(#p\1)', inner)
    defs = ''.join(re.findall(r'<defs>(.*?)</defs>', inner))
    inner = re.sub(r'<defs>.*?</defs>', '', inner)
    return vb, inner, defs

def add_endorsement(body, defs, variant, right, top_ref, x, H):
    """'by [thinkonweb]' right-aligned under the wordmark. thinkonweb lockup height = 1.0 cap."""
    vb, inner, pdefs = parent_inner(variant)
    pad = 328                                  # parent clear space (dot diameter, font units)
    ph = CAP * 0.62                             # visible parent height target
    ps = ph / (vb[3] - 2 * pad)
    pw = (vb[2] - 2 * pad) * ps
    gap_y = CAP * 0.5
    py = top_ref + gap_y
    px = right - pw
    byc = {'color': GREY, 'flat': GREY, 'color-reversed': '#9FB0DA'}.get(variant, '#000000' if variant == 'black' else '#FFFFFF')
    by_s = ps                                  # 'by' x-height = thinkonweb x-height
    by_base = py + 757 * ps                 # parent wordmark baseline
    body += text_group(BY, byc, px - by_w * by_s - CAP * 0.22, by_base, by_s)
    body += f'<g transform="translate({px - pad * ps:.2f} {py - pad * ps:.2f}) scale({ps:.5f})">{inner}</g>'
    newH = py + ph + x
    return body, newH, defs + pdefs

for v in VARIANTS:
    for kind, fn in (('compact', lockup_compact), ('horizontal', lockup_horizontal), ('stacked', lockup_stacked)):
        W, H, body, d = fn(v)
        write(f'manuscriptlink-{kind}-{v}.svg', svg(round(W), round(H), body, f'{T} logo ({kind}, {v})', d))
    W, H, body, d = lockup_horizontal(v, endorse=True)
    write(f'manuscriptlink-endorsed-{v}.svg', svg(round(W), round(H), body, f'{T} by thinkonweb ({v})', d))

# wordmark only
for v in VARIANTS:
    x = RING * (CAP * 1.3) / 120
    wm_w = man_w + SP + lnk_w
    lx0 = x + man_w + SP
    d, _, _, inkc, linkc = paint(v, lx0, lx0 + lnk_w)
    d = re.sub(r'<linearGradient id="m[ar]".*?</linearGradient>', '', d)
    W = wm_w + 2 * x; base = x + CAP; H = base + x
    write(f'manuscriptlink-wordmark-{v}.svg', svg(round(W), round(H), text_group(MAN, inkc, x, base, 1) + text_group(LNK, linkc, lx0, base, 1), f'{T} wordmark ({v})', d))

print('MANUSCRIPT', round(man_w), 'LINK', round(lnk_w), 'files', len(os.listdir(OUT)))
