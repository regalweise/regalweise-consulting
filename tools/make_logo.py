"""Redraws the RegalWeise Consulting logo as clean vector SVG.
Outputs logo.svg (emblem + wordmark), logo-emblem.svg (emblem only) and PNG renders."""
import math, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import cairosvg

NAVY, NAVY2 = "#1B2442", "#243058"
GOLD, GOLD_L, GOLD_D = "#D9A23A", "#F0C766", "#B9822A"
GOLD_TXT = "#A06A14"  # darker gold for the small CONSULTING lettering, readable at small sizes
WHITE = "#FFFFFF"
OUT = sys.argv[1] if len(sys.argv) > 1 else "."

def text_path(txt, font_file, size, x, y, tracking=0.0, anchor="middle"):
    """Return (svg path d, width) for txt set in font_file at size, baseline y."""
    f = TTFont(font_file); gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f["head"].unitsPerEm
    s = size / upm; hmtx = f["hmtx"]
    names = [cmap[ord(c)] for c in txt]
    adv = [hmtx[n][0] * s for n in names]
    width = sum(adv) + tracking * (len(txt) - 1)
    cx = x - width / 2 if anchor == "middle" else x
    d = []
    for n, a in zip(names, adv):
        pen = SVGPathPen(gs)
        gs[n].draw(TransformPen(pen, (s, 0, 0, -s, cx, y)))
        d.append(pen.getCommands()); cx += a + tracking
    return " ".join(d), width

def pt(cx, cy, r, deg):
    a = math.radians(deg); return cx + r * math.cos(a), cy + r * math.sin(a)

def tri(cx, cy, r, start):
    return [pt(cx, cy, r, start + k * 120) for k in range(3)]

def poly(points): return "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in points) + " Z"

def inter(p1, p2, p3, p4):
    (x1, y1), (x2, y2), (x3, y3), (x4, y4) = p1, p2, p3, p4
    den = (x1 - x2) * (y3 - y4) - (y1 - y2) * (x3 - x4)
    if abs(den) < 1e-9: return (1e9, 1e9)
    t = ((x1 - x3) * (y3 - y4) - (y1 - y3) * (x3 - x4)) / den
    return x1 + t * (x2 - x1), y1 + t * (y2 - y1)

def emblem(cx, cy):
    g = []
    R = 150
    up, dn = tri(cx, cy, R, -90), tri(cx, cy, R, 90)
    # gold sparkle dots in a halo
    import random; rnd = random.Random(7)
    dots = []
    for i in range(70):
        ang = rnd.uniform(0, 360); rr = rnd.uniform(108, 150)
        if -125 < ang - 360 * (ang > 180) < -55: continue  # keep the top clear for the wings
        x, y = pt(cx, cy, rr, ang); dots.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rnd.uniform(1.2, 2.6):.1f}" fill="{GOLD}" opacity="{rnd.uniform(.55, 1):.2f}"/>')
    g += dots
    g.append(f'<g transform="translate({cx - 170},{cy - 40}) scale(1.05)">' + brain(0, 0) + "</g>")
    g.append(f'<g transform="translate({cx + 126},{cy - 90}) scale(1.05)">' + chart(0, 0) + "</g>")
    # navy disc with gold ring
    g.append(f'<circle cx="{cx}" cy="{cy}" r="110" fill="{NAVY}"/>')
    g.append(f'<circle cx="{cx}" cy="{cy}" r="116" fill="none" stroke="{GOLD}" stroke-width="3"/>')
    # lotus on a gold bar
    g.append(lotus(cx, cy + 20, 1.55))
    # interlaced hexagram: band = navy outer stroke + white inner stroke + gold centre line
    def band(points, extra=""):
        d = poly(points)
        return (f'<path d="{d}" fill="none" stroke="{NAVY}" stroke-width="21" stroke-linejoin="miter" {extra}/>'
                f'<path d="{d}" fill="none" stroke="{WHITE}" stroke-width="13" stroke-linejoin="miter" {extra}/>'
                f'<path d="{d}" fill="none" stroke="{GOLD}" stroke-width="1.6" stroke-linejoin="miter" {extra}/>')
    g.append(band(dn)); g.append(band(up))
    # crossings: alternate over/under around the inner hexagon
    pts = []
    for i in range(3):
        for j in range(3):
            a, b = up[i], up[(i + 1) % 3]; c, d = dn[j], dn[(j + 1) % 3]
            p = inter(a, b, c, d)
            if math.hypot(p[0] - cx, p[1] - cy) < R * 0.75: pts.append(p)
    pts.sort(key=lambda p: math.atan2(p[1] - cy, p[0] - cx))
    clips = []
    for k, (x, y) in enumerate(pts):
        if k % 2 == 0:
            clips.append(f'<clipPath id="x{k}"><circle cx="{x:.2f}" cy="{y:.2f}" r="16"/></clipPath>')
            g.append(band(dn, f'clip-path="url(#x{k})"'))
    # wings / crown flourish above the top point
    tx, ty = up[0]
    def crescent(a0, a1):
        o = [pt(cx, cy, 126 + 7*math.sin(math.pi*(k/20)), a0 + (a1-a0)*k/20) for k in range(21)]
        n = [pt(cx, cy, 122, a1 - (a1-a0)*k/20) for k in range(21)]
        return f'<path d="{poly(o + n)}" fill="{GOLD}"/>'
    g.append(crescent(-146, -106)); g.append(crescent(-74, -34))
    for ang in (-138, -122, -58, -42):
        x, y = pt(cx, cy, 146, ang); g.append(star4(x, y, 4.5))
    g.append(star4(tx, ty - 22, 7))
    # brain (left) and growth chart (right)
    return "\n".join(g), "\n".join(clips)

def star4(x, y, r):
    return (f'<path d="M{x:.1f},{y - r:.1f} Q{x:.1f},{y:.1f} {x + r:.1f},{y:.1f} Q{x:.1f},{y:.1f} {x:.1f},{y + r:.1f} '
            f'Q{x:.1f},{y:.1f} {x - r:.1f},{y:.1f} Q{x:.1f},{y:.1f} {x:.1f},{y - r:.1f} Z" fill="{GOLD_L}"/>')

def lotus(cx, cy, k=1.0):
    def petal(angle, length, width, fill):
        return (f'<path d="M0,0 C{-width:.1f},{-length*0.35:.1f} {-width*0.55:.1f},{-length*0.85:.1f} 0,{-length:.1f} '
                f'C{width*0.55:.1f},{-length*0.85:.1f} {width:.1f},{-length*0.35:.1f} 0,0 Z" fill="{fill}" '
                f'transform="translate({cx},{cy}) rotate({angle}) scale({k})"/>')
    p = [petal(a, l, w, f) for a, l, w, f in ((-62, 30, 11, GOLD_D), (62, 30, 11, GOLD_D), (-32, 40, 14, GOLD), (32, 40, 14, GOLD), (0, 50, 16, GOLD_L))]
    base = f'<rect x="{cx - 40*k:.1f}" y="{cy + 3}" width="{80*k:.1f}" height="6" rx="3" fill="{GOLD}"/>'
    vein = f'<path d="M{cx},{cy - 6} L{cx},{cy - 40*k:.1f}" stroke="{GOLD_D}" stroke-width="1.6" opacity=".6"/>'
    return "\n".join(p) + vein + base

def brain(x, y):
    # stylised brain: two lobes with folds, plus circuit traces trailing left
    s = [f'<g transform="translate({x},{y})">',
         f'<path d="M0,-30 C-20,-34 -36,-20 -34,-2 C-44,8 -38,30 -18,32 C-10,40 6,40 10,30 L10,-26 C8,-32 4,-32 0,-30 Z" fill="{GOLD}"/>',
         f'<path d="M14,-30 C34,-34 48,-18 44,0 C52,12 42,32 24,32 C18,38 14,36 14,30 Z" fill="{GOLD_L}"/>',
         f'<g fill="none" stroke="{GOLD_D}" stroke-width="2" stroke-linecap="round" opacity=".8">'
         f'<path d="M-22,-16 C-12,-20 -4,-12 -10,-4"/><path d="M-28,8 C-18,2 -6,10 -12,18"/><path d="M28,-16 C20,-8 32,0 26,8"/><path d="M34,18 C26,14 22,22 18,26"/></g>']
    for i, (dx, dy) in enumerate(((-50, -18), (-58, -4), (-54, 12), (-64, 22), (-70, -10), (-76, 6))):
        s.append(f'<path d="M-34,{dy/2:.0f} L{dx},{dy}" stroke="{GOLD}" stroke-width="1.4" opacity=".75"/>'
                 f'<circle cx="{dx}" cy="{dy}" r="2.6" fill="{GOLD}"/>')
    s.append("</g>")
    return "".join(s)

def chart(x, y):
    bars = "".join(f'<rect x="{x + i*15}" y="{y + 52 - h}" width="10" height="{h}" rx="1.5" fill="{GOLD if i % 2 else GOLD_L}"/>' for i, h in enumerate((16, 26, 36, 48)))
    arrow = (f'<path d="M{x - 6},{y + 30} L{x + 14},{y + 16} L{x + 28},{y + 20} L{x + 58},{y - 6}" fill="none" stroke="{GOLD_D}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
             f'<path d="M{x + 60},{y - 8} l-14,1 l9,10 z" fill="{GOLD_D}"/>')
    doc = (f'<rect x="{x + 4}" y="{y + 62}" width="44" height="30" rx="3" fill="none" stroke="{GOLD}" stroke-width="2"/>'
           f'<path d="M{x + 10},{y + 71} h18 M{x + 10},{y + 78} h14 M{x + 10},{y + 85} h18" stroke="{GOLD}" stroke-width="1.8"/>'
           f'<path d="M{x + 32},{y + 76} l4,5 l8,-10" fill="none" stroke="{GOLD_D}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>')
    return bars + arrow + doc

def wordmark(cx, y):
    big = "/home/claude/fonts/cinzel700.ttf"
    # "RegalWeise": Cinzel's lowercase are small capitals, matching the original lettering
    d, w = text_path("RegalWeise", big, 70, cx, y, tracking=1)
    d2, w2 = text_path("CONSULTING", "/home/claude/fonts/cinzel700.ttf", 22, cx, y + 40, tracking=7)
    line = (f'<path d="M{cx - w2/2 - 70:.1f},{y + 33} h52 M{cx + w2/2 + 18:.1f},{y + 33} h52" stroke="{GOLD}" stroke-width="2"/>')
    return f'<path d="{d}" fill="{NAVY}"/><path d="{d2}" fill="{GOLD_TXT}"/>{line}', w

def tight_viewbox(inner, vb):
    """Render once and return a viewBox hugging the drawn pixels (2 px margin)."""
    import io
    from PIL import Image
    x0, y0, w, h = vb; scale = 2
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0} {y0} {w} {h}" width="{w*scale}" height="{h*scale}">{inner}</svg>'
    im = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode()))).getchannel("A")
    bx0, by0, bx1, by1 = im.point(lambda a: 255 if a > 8 else 0).getbbox()
    m = 2
    return (x0 + bx0/scale - m, y0 + by0/scale - m, (bx1 - bx0)/scale + 2*m, (by1 - by0)/scale + 2*m)

def build():
    body, clips = emblem(300, 210)
    defs = f"<defs>{clips}</defs>"
    emb = defs + body
    ex, ey, ew, eh = tight_viewbox(emb, (0, 0, 600, 420))
    wm, _ = wordmark(300, 470)
    full_inner = emb + wm
    fx, fy, fw, fh = tight_viewbox(full_inner, (0, 0, 600, 560))
    svgs = {
        "logo.svg": f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{fx:.1f} {fy:.1f} {fw:.1f} {fh:.1f}" role="img" aria-label="RegalWeise Consulting">{full_inner}</svg>',
        "logo-emblem.svg": f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{ex:.1f} {ey:.1f} {ew:.1f} {eh:.1f}" role="img" aria-label="RegalWeise Consulting">{emb}</svg>',
    }
    # horizontal lockup: emblem left, two-line name right
    H = 200; k = H / eh
    d1, w1 = text_path("RegalWeise", "/home/claude/fonts/cinzel700.ttf", 84, 0, 0, tracking=1, anchor="start")
    d2, w2 = text_path("CONSULTING", "/home/claude/fonts/cinzel700.ttf", 30, 0, 0, tracking=10, anchor="start")
    tx = ew * k + 26
    name = (f'<g transform="translate({tx:.1f},112)"><path d="{d1}" fill="{NAVY}"/></g>'
            f'<g transform="translate({tx + (w1 - w2)/2:.1f},164)"><path d="{d2}" fill="{GOLD_TXT}"/></g>'
            f'<path d="M{tx:.1f},151 h{(w1 - w2)/2 - 14:.1f} M{tx + (w1 + w2)/2 + 14:.1f},151 h{(w1 - w2)/2 - 14:.1f}" stroke="{GOLD}" stroke-width="2.4"/>')
    hor_inner = f'<g transform="scale({k:.4f}) translate({-ex:.1f},{-ey:.1f})">{emb}</g>{name}'
    hw = tx + w1 + 6
    svgs["logo-horizontal.svg"] = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {hw:.1f} {H}" role="img" aria-label="RegalWeise Consulting">{hor_inner}</svg>'
    side = max(ew, eh) + 24
    svgs["favicon.svg"] = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{ex + ew/2 - side/2:.1f} {ey + eh/2 - side/2:.1f} {side:.1f} {side:.1f}">'
                           f'<rect x="{ex + ew/2 - side/2:.1f}" y="{ey + eh/2 - side/2:.1f}" width="{side:.1f}" height="{side:.1f}" fill="#FBF7EE"/>{emb}</svg>')
    for n, svg in svgs.items():
        open(f"{OUT}/{n}", "w").write(svg)
    cairosvg.svg2png(bytestring=svgs["logo.svg"].encode(), write_to=f"{OUT}/logo.png", output_width=1200)
    cairosvg.svg2png(bytestring=svgs["logo-emblem.svg"].encode(), write_to=f"{OUT}/logo-emblem.png", output_width=960)
    cairosvg.svg2png(bytestring=svgs["logo-horizontal.svg"].encode(), write_to=f"{OUT}/logo-horizontal.png", output_height=240)
    cairosvg.svg2png(bytestring=svgs["favicon.svg"].encode(), write_to=f"{OUT}/favicon.png", output_width=192)

build()
print("done")
