"""Builds assets/hero.svg and hero-mobile.svg.
Needs: pip install fonttools ; npm i @fontsource/space-grotesk@5.1.0
Run:   python scripts/build_hero.py
"""
import math
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "node_modules/@fontsource/space-grotesk/files"
CYAN, VIOLET, BG, WHITE, GREY = "#00E5FF", "#8B5CF6", "#050505", "#F4F4F5", "#9CA3AF"

# Edit these lines to change the text, then re-run.
NAME = "Brij Patel"
LINE1 = "Machine learning, built end to end:"
LINE2 = "data, models, APIs and interfaces."

def text(s, x, y, size, weight, fill):
    """Text as vector paths, so it looks the same on every device."""
    font = TTFont(FONTS / f"space-grotesk-latin-{weight}-normal.woff")
    glyphs, cmap = font.getGlyphSet(), font.getBestCmap()
    scale = size / font["head"].unitsPerEm
    out, pen_x = [], 0
    for ch in s:
        g = cmap[ord(ch)]
        pen = SVGPathPen(glyphs)
        glyphs[g].draw(pen)
        out.append(f'<path transform="translate({pen_x},0)" d="{pen.getCommands()}"/>')
        pen_x += glyphs[g].width
    return f'<g fill="{fill}" transform="translate({x},{y}) scale({scale:.5f},{-scale:.5f})">{"".join(out)}</g>'

N, FRAMES, SECONDS = 56, 36, 32
pts = []
for i in range(N):  # evenly spread points on a sphere
    y = 1 - 2 * (i + .5) / N
    r, a = math.sqrt(1 - y * y), i * math.pi * (3 - math.sqrt(5))
    pts.append((r * math.cos(a), y, r * math.sin(a)))
edges = sorted({tuple(sorted((i, j))) for i in range(N)
                for j in sorted(range(N), key=lambda k: math.dist(pts[i], pts[k]))[1:5]})

def project(p, turn, cx, cy, R):
    x, y, z = p
    x, z = x*math.cos(turn) + z*math.sin(turn), -x*math.sin(turn) + z*math.cos(turn)
    t = .38  # tilt towards the viewer
    y, z = y*math.cos(t) - z*math.sin(t), y*math.sin(t) + z*math.cos(t)
    k = 3.2 / (3.2 - z)  # perspective
    return cx + x*R*k, cy + y*R*k, (z + 1) / 2

def anim(attr, values):
    return f'<animate attributeName="{attr}" dur="{SECONDS}s" repeatCount="indefinite" values="{";".join(values)}"/>'

def network(cx, cy, R):
    f = [[project(p, 2*math.pi*n/FRAMES, cx, cy, R) for p in pts] for n in range(FRAMES + 1)]
    def lines(es):
        return ["".join(f"M{fr[i][0]:.0f} {fr[i][1]:.0f}L{fr[j][0]:.0f} {fr[j][1]:.0f}" for i, j in es) for fr in f]
    all_d, live_d = lines(edges), lines(edges[::9])
    s = [f'<circle cx="{cx}" cy="{cy}" r="{R*1.45:.0f}" fill="url(#glow)"/>',
         f'<path fill="none" stroke="{CYAN}" stroke-opacity=".17" d="{all_d[0]}">{anim("d", all_d)}</path>',
         f'<path fill="none" stroke="{VIOLET}" stroke-width="2.2" stroke-linecap="round" stroke-dasharray="6 90" d="{live_d[0]}">{anim("d", live_d)}'
         '<animate attributeName="stroke-dashoffset" from="96" to="0" dur="2.4s" repeatCount="indefinite"/></path>']
    for i in range(N):
        xs = [f"{fr[i][0]:.0f}" for fr in f]
        ys = [f"{fr[i][1]:.0f}" for fr in f]
        rs = [f"{1.2 + 3*fr[i][2]:.1f}" for fr in f]
        op = [f"{.2 + .8*max(0, min(1, fr[i][2])):.2f}" for fr in f]
        col = VIOLET if i % 5 == 0 else CYAN
        s.append(f'<circle fill="{col}" cx="{xs[0]}" cy="{ys[0]}" r="{rs[0]}" opacity="{op[0]}">'
                 + anim("cx", xs) + anim("cy", ys) + anim("r", rs) + anim("opacity", op) + '</circle>')
    for rx, ry, rot, col, dur in ((1.38, .42, -18, CYAN, 9), (1.3, .5, 32, VIOLET, 13)):
        a, b = R*rx, R*ry
        d = f"M{cx-a:.0f} {cy}a{a:.0f} {b:.0f} 0 1 0 {2*a:.0f} 0a{a:.0f} {b:.0f} 0 1 0 {-2*a:.0f} 0"
        s.append(f'<g transform="rotate({rot} {cx} {cy})"><path d="{d}" fill="none" stroke="{col}" stroke-opacity=".28"/>'
                 f'<circle r="3.5" fill="{col}"><animateMotion dur="{dur}s" repeatCount="indefinite" path="{d}"/></circle></g>')
    return "".join(s)

def build(name, w, h, sphere, name_at, size, l1, l2, lsize):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{NAME}. {LINE1} {LINE2}">'
           f'<defs><radialGradient id="glow"><stop offset="0" stop-color="{VIOLET}" stop-opacity=".22"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/></radialGradient>'
           f'<pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#fff" stroke-opacity=".045"/></pattern>'
           f'<clipPath id="c"><rect width="{w}" height="{h}" rx="14"/></clipPath></defs>'
           f'<g clip-path="url(#c)"><rect width="{w}" height="{h}" fill="{BG}"/><rect width="{w}" height="{h}" fill="url(#grid)"/>'
           + network(*sphere) + text(NAME, *name_at, size, 700, WHITE)
           + text(LINE1, *l1, lsize, 500, GREY) + text(LINE2, *l2, lsize, 500, GREY) + '</g></svg>')
    (ROOT / "assets" / name).write_text(svg)

build("hero.svg", 1200, 440, (905, 220, 135), (72, 215), 92, (76, 278), (76, 312), 24)
build("hero-mobile.svg", 600, 640, (300, 230, 150), (46, 500), 100, (48, 558), (48, 595), 28)
