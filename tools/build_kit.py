"""Build thinkonweb logo kit (symbol masters, outlined wordmark, lockups)."""
import os, sys
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.boundsPen import BoundsPen

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONT = os.path.join(ROOT, 'fonts', 'pjs800.ttf')
OUT = os.path.join(ROOT, 'brand', 'kit', 'logo')
BLUE, SKY, INK = '#2747F0', '#3FA8FF', '#0B1430'
G1, G2 = '#2747F0', '#3FA8FF'          # symbol / wordmark gradient
D1, D2 = '#3B8BFF', '#5CC6FF'          # dot gradient
TRACK = -12                              # font units (-1.2 %)

# ---------- symbol geometry (256 grid; band y 68..188, x 36..220; 16-unit gaps) ----------
def sym_shapes(bars, dot, small=False):
    if small:  # small-size cut: thicker bars, wider gaps (survives 16 px)
        return (f'<rect fill="{bars}" x="28" y="48" width="200" height="60" rx="30"/>'
                f'<rect fill="{bars}" x="28" y="140" width="112" height="60" rx="30"/>'
                f'<circle fill="{dot}" cx="198" cy="170" r="30"/>')
    return (f'<rect fill="{bars}" x="36" y="68" width="184" height="52" rx="26"/>'
            f'<rect fill="{bars}" x="36" y="136" width="116" height="52" rx="26"/>'
            f'<circle fill="{dot}" cx="194" cy="162" r="26"/>')

def grad_defs(pfx, x1, y1, x2, y2):
    return (f'<linearGradient id="{pfx}a" gradientUnits="userSpaceOnUse" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">'
            f'<stop offset="0" stop-color="{G1}"/><stop offset="1" stop-color="{G2}"/></linearGradient>'
            f'<linearGradient id="{pfx}d" gradientUnits="userSpaceOnUse" x1="168" y1="188" x2="220" y2="136">'
            f'<stop offset="0" stop-color="{D1}"/><stop offset="1" stop-color="{D2}"/></linearGradient>')

def svg(w, h, body, title, defs=''):
    d = f'<defs>{defs}</defs>' if defs else ''
    if w > 1000: return (f"<svg xmlns=\"http://www.w3.org/2000/svg\" viewBox=\"0 0 {w:g} {h:g}\" width=\"{w/10:g}\" height=\"{h/10:g}\"><title>{title}</title>" + (f"<defs>{defs}</defs>" if defs else "") + body + "</svg>\n")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:g} {h:g}" width="{w:g}" height="{h:g}">'
            f'<title>{title}</title>{d}{body}</svg>\n')

def write(name, text):
    with open(os.path.join(OUT, name), 'w') as f: f.write(text)

# ---------- wordmark outlines ----------
font = TTFont(FONT); gs = font.getGlyphSet()
blob = hb.Blob.from_file_path(FONT); face = hb.Face(blob); hbf = hb.Font(face)
buf = hb.Buffer(); buf.add_str('thinkonweb'); buf.guess_segment_properties()
hb.shape(hbf, buf, {'kern': True, 'liga': False})
order = font.getGlyphOrder()
glyphs, x = [], 0
for i, (info, pos) in enumerate(zip(buf.glyph_infos, buf.glyph_positions)):
    gname = order[info.codepoint]
    pen = SVGPathPen(gs); gs[gname].draw(pen)
    bp = BoundsPen(gs); gs[gname].draw(bp)
    glyphs.append((gname, x + pos.x_offset, pen.getCommands(), bp.bounds))
    x += pos.x_advance + (TRACK if i < len(buf.glyph_infos) - 1 else 0)
asc = max(b[3] for g, _, _, b in glyphs if g in ('t', 'h', 'k', 'b'))
xmin = glyphs[0][1] + glyphs[0][3][0]
xmax = max(gx + b[2] for _, gx, _, b in glyphs)
ymin = min(b[1] for *_, b in glyphs)
wm_w = xmax - xmin
ON = {4, 5}  # indices of o, n in "thinkonweb" -> t h i n k o n w e b  (o=5, n=6)
ON = {5, 6}

def wordmark_group(ink, on, tx, base, s):
    """glyph paths placed with baseline at y=base, left edge at tx, scale s (font units -> svg)."""
    parts = []
    for i, (g, gx, cmd, b) in enumerate(glyphs):
        if not cmd: continue
        fill = on if i in ON else ink
        parts.append(f'<path fill="{fill}" transform="translate({tx + (gx - xmin) * s:.2f} {base:.2f}) scale({s:.5f} {-s:.5f})" d="{cmd}"/>')
    return ''.join(parts)

def on_bounds(tx, base, s):
    xs = [tx + (gx - xmin + b[0]) * s for i, (g, gx, c, b) in enumerate(glyphs) if i in ON]
    xe = [tx + (gx - xmin + b[2]) * s for i, (g, gx, c, b) in enumerate(glyphs) if i in ON]
    return min(xs), max(xe)

# ---------- symbol masters ----------
T = 'thinkonweb'
write('thinkonweb-symbol.svg', svg(256, 256, sym_shapes(BLUE, BLUE), f'{T} symbol'))
write('thinkonweb-symbol-twotone.svg', svg(256, 256, sym_shapes(BLUE, SKY), f'{T} symbol (two-tone)'))
write('thinkonweb-symbol-gradient.svg', svg(256, 256, sym_shapes('url(#sa)', 'url(#sd)'), f'{T} symbol (gradient)', grad_defs('s', 36, 188, 220, 68)))
write('thinkonweb-symbol-small.svg', svg(256, 256, sym_shapes(BLUE, BLUE, small=True), f'{T} symbol (small-size cut)'))
write('thinkonweb-symbol-small-gradient.svg', svg(256, 256, sym_shapes('url(#sa)', 'url(#sd)', small=True), f'{T} symbol small (gradient)', grad_defs('s', 28, 200, 228, 48)))

# ---------- lockups ----------
FS = 1.0                    # work in font units directly
band = 120                  # symbol band height in grid units
s_sym = asc / band          # grid unit -> font units
dotD = 52 * s_sym           # clear-space / gap unit = dot diameter
def horizontal(variant):
    pad = dotD
    sw = 184 * s_sym
    gap = dotD * 0.9
    tx = pad + sw + gap
    base = pad + asc
    W = tx + wm_w + pad; H = base + max(-ymin, 0) + pad
    sym_t = f'translate({pad - 36 * s_sym:.2f} {base - 188 * s_sym:.2f}) scale({s_sym:.5f})'
    return W, H, base, tx, sym_t
def build_lockup(kind, variant):
    if kind == 'horizontal':
        W, H, base, tx, sym_t = horizontal(variant)
    else:  # stacked: symbol centred above wordmark, symbol width 46 % of wordmark
        pad = dotD; ss = (wm_w * 0.46) / 184; sh = 120 * ss
        W = wm_w + 2 * pad; tx = pad
        sym_top = pad; base = sym_top + sh + dotD * 1.1 + asc
        H = base + max(-ymin, 0) + pad
        sym_t = f'translate({W / 2 - 128 * ss:.2f} {sym_top - 68 * ss:.2f}) scale({ss:.5f})'
    defs = ''
    if variant == 'color':
        x0, x1 = on_bounds(tx, base, 1)
        defs = grad_defs('s', 36, 188, 220, 68) + (f'<linearGradient id="w" gradientUnits="userSpaceOnUse" x1="{x0:.1f}" y1="0" x2="{x1:.1f}" y2="0">'
                f'<stop offset="0" stop-color="{G1}"/><stop offset="1" stop-color="{G2}"/></linearGradient>')
        bars, dot, ink, on = 'url(#sa)', 'url(#sd)', INK, 'url(#w)'
    elif variant == 'color-reversed':
        x0, x1 = on_bounds(tx, base, 1)
        defs = (f'<linearGradient id="sa" gradientUnits="userSpaceOnUse" x1="36" y1="188" x2="220" y2="68"><stop offset="0" stop-color="#D6E4FF"/><stop offset="1" stop-color="#FFFFFF"/></linearGradient>'
                f'<linearGradient id="sd" gradientUnits="userSpaceOnUse" x1="168" y1="188" x2="220" y2="136"><stop offset="0" stop-color="#4FB0FF"/><stop offset="1" stop-color="#9ADBFF"/></linearGradient>'
                f'<linearGradient id="w" gradientUnits="userSpaceOnUse" x1="{x0:.1f}" y1="0" x2="{x1:.1f}" y2="0"><stop offset="0" stop-color="#7FB8FF"/><stop offset="1" stop-color="#BFE3FF"/></linearGradient>')
        bars, dot, ink, on = 'url(#sa)', 'url(#sd)', '#FFFFFF', 'url(#w)'
    elif variant == 'flat':
        bars, dot, ink, on = BLUE, BLUE, INK, BLUE
    elif variant == 'black':
        bars = dot = ink = on = '#000000'
    elif variant == 'white':
        bars = dot = ink = on = '#FFFFFF'
    body = f'<g transform="{sym_t}">{sym_shapes(bars, dot)}</g>' + wordmark_group(ink, on, tx, base, 1)
    name = f'thinkonweb-{kind}-{variant}.svg'
    write(name, svg(round(W), round(H), body, f'{T} logo ({kind}, {variant})', defs))
    return name, W, H
for kind in ('horizontal', 'stacked'):
    for v in ('color', 'color-reversed', 'flat', 'black', 'white'):
        print(build_lockup(kind, v))
# wordmark only
for v, ink, on in (('color', INK, 'url(#w)'), ('flat', INK, BLUE), ('black', '#000', '#000'), ('white', '#fff', '#fff')):
    pad = dotD; W = wm_w + 2 * pad; base = pad + asc; H = base + max(-ymin, 0) + pad
    defs = ''
    if v == 'color':
        x0, x1 = on_bounds(pad, base, 1)
        defs = f'<linearGradient id="w" gradientUnits="userSpaceOnUse" x1="{x0:.1f}" y1="0" x2="{x1:.1f}" y2="0"><stop offset="0" stop-color="{G1}"/><stop offset="1" stop-color="{G2}"/></linearGradient>'
    write(f'thinkonweb-wordmark-{v}.svg', svg(round(W), round(H), wordmark_group(ink, on, pad, base, 1), f'{T} wordmark ({v})', defs))
print('asc', asc, 'wordmark width', wm_w, 'dotD', round(dotD, 1))
