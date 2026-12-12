#!/usr/bin/env python
"""Draw the ecal-goes-brrr logo in the style of the SRO AI emblem (dark ground, gold tiles, cream network nodes).

Left to right, the way the reconstruction reads an event:
  half of the hybrid calorimeter seen face on (fine lead-tungstate crystals around the beam hole, coarser lead-glass
  blocks outside; two showers light up their blocks) -> a regular layered network (6, 5, 4 nodes; two layers over the
  calorimeter, links and nodes cased in faint dark so they read over the blocks) -> two reconstructed clusters, each
  seven hexagons of equal triangles shaded as cubes (light top, mid left, dark right), with a few stray cells -> two photons
  (wavy lines, gamma) that meet at the pi0 they came from. The layout is packed in x so the drawing nearly fills a
  square.

  uv run --no-project --with fonttools --with cairosvg python logo/make_logo.py [--out DIR]
writes emblem.svg (wide, transparent), logo.svg (square, dark, with the name), favicon.svg (a cut-down emblem for
16-64 px: big blocks, three nodes, one cluster) and the PNGs logo-512.png, logo-192.png, emblem-960.png,
favicon-64.png into logo/ (or DIR). Text is drawn as outlines from the Fira Sans files in logo/fonts/ (SIL Open Font
License, fonts/OFL.txt), so the SVGs need no font. The site uses copies: site/public/favicon.svg,
site/public/logo-512.png and site/src/assets/logo.svg.
"""
import math
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
FONT_DIR = Path(__file__).resolve().parent / "fonts"   # Fira Sans, SIL OFL 1.1 (fonts/OFL.txt), from google/fonts

BG = "#0A0906"
CREAM = "#F3EBD3"
NODE = "#FCF0D2"
LINK = "#8C7B55"
GOLD = "#E8B72F"
SHADES = ["#4A3A14", "#5E4818", "#6B5420", "#8A6418", "#A8761A", "#C38A1C", "#DDA425", "#F0BF34", "#FFD34D"]

rng = random.Random(7)
# the layout is packed in x so the emblem nearly fills a square: the network's first layer lies over the
# calorimeter's crystal insert, the clusters follow close behind it, the photons are short
NET_X = [210.0, 276.0, 342.0]         # network layers, left to right: two over the calorimeter
NET_N = [6, 5, 4]                     # nodes per layer: hits in, fewer and fewer, two per cluster out
NET_DY = 64.0                         # spacing of the nodes in a layer
NODE_R = 9.0
CUBE_A = 28.0                         # side of the clusters' triangles
CLUSTER_SHAPE, CLUSTER_ROUGH = "flower", 0.0   # see cubes()
CLUSTER_GAP = 7.0                     # space between the last layer's nodes and the clusters
CLUSTER_X = NET_X[-1] + NODE_R + CLUSTER_GAP + 2.6 * CUBE_A   # cluster centres: the leftmost cube almost touches the nodes
CLUSTERS = [(CLUSTER_X, 204.0), (CLUSTER_X, 396.0)]   # centres of the two reconstructed clusters
VY = 300.0                            # the pi0 vertex height; its x follows the clusters


def mix(c1, c2, t):
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x + (y - x) * t):02X}" for x, y in zip(a, b))


# ---- text as outlines -----------------------------------------------------------------------------------------------
def text_path(text, x, y, size, font_file, spacing=0.0, anchor="start"):
    """SVG path data of `text` set in `font_file` with its baseline at y, starting (or centred) at x."""
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    from fontTools.ttLib import TTFont
    font = TTFont(str(FONT_DIR / font_file))
    gs, cmap = font.getGlyphSet(), font.getBestCmap()
    scale = size / font["head"].unitsPerEm
    names = [cmap[ord(ch)] for ch in text]
    width = sum(gs[n].width * scale for n in names) + spacing * (len(names) - 1)
    pen_x = x - (width / 2 if anchor == "middle" else width if anchor == "end" else 0)
    parts = []
    for n in names:
        svg = SVGPathPen(gs)
        gs[n].draw(TransformPen(svg, (scale, 0, 0, -scale, pen_x, y)))
        parts.append(svg.getCommands())
        pen_x += gs[n].width * scale + spacing
    return " ".join(parts), width


# ---- the calorimeter half ---------------------------------------------------------------------------------------------
def calorimeter(cx=300.0, cy=300.0, radius=268.0, glass=22.0, insert=110.0, hole=44.0):
    """Blocks of the left half: (x, y, size, colour). The grid has a block corner on the beam line."""
    showers = [((112.0, 172.0), 30.0, 1.25), ((238.0, 368.0), 16.0, 1.3), ((214.0, 240.0), 10.0, 0.8)]

    def lit(x, y, base):
        e = sum(a * math.exp(-math.hypot(x - sx, y - sy) / lam) for (sx, sy), lam, a in showers)
        return mix(base, SHADES[-1], min(1.0, 1.35 * e))

    out = []
    n = int(radius // glass) + 1
    for i in range(-n, 0):                      # glass columns left of the beam line
        for j in range(-n, n):
            x0, y0 = cx + i * glass, cy + j * glass
            xc, yc = x0 + glass / 2, y0 + glass / 2
            if math.hypot(xc - cx, yc - cy) > radius:
                continue
            if abs(xc - cx) < insert and abs(yc - cy) < insert:
                continue                        # the crystal insert takes this place
            base = SHADES[rng.choice([0, 0, 0, 1, 1])]
            out.append((x0, y0, glass, lit(xc, yc, base), "glass"))
    c = glass / 2                               # crystals: half the pitch of the glass
    m = int(insert // c)
    for i in range(-m, 0):
        for j in range(-m, m):
            x0, y0 = cx + i * c, cy + j * c
            xc, yc = x0 + c / 2, y0 + c / 2
            if abs(xc - cx) < hole / 2 + 0.1 and abs(yc - cy) < hole / 2 + 0.1:
                continue                        # the beam hole
            base = SHADES[rng.choice([3, 4, 4, 5])]
            out.append((x0, y0, c, lit(xc, yc, base), "crystal"))
    return out


# ---- the network -------------------------------------------------------------------------------------------------------
def network():
    """A regular layered network: nodes evenly spaced in each layer, each linked to its two nearest nodes in
    the next layer, so the links make a regular lattice of diamonds."""
    nodes = [[(x, VY + (i - (n - 1) / 2) * NET_DY) for i in range(n)] for x, n in zip(NET_X, NET_N)]
    links = [(a, b) for k in range(len(nodes) - 1) for a in nodes[k] for b in nodes[k + 1] if abs(a[1] - b[1]) < NET_DY]
    return nodes, links


# ---- clusters and physics ----------------------------------------------------------------------------------------------
def _triangle(x, y, size, rot):
    return tuple((x + size * math.cos(rot + q), y + size * math.sin(rot + q)) for q in (0, 2 * math.pi / 3, 4 * math.pi / 3))


def cubes(cx, cy, crng, a=CUBE_A, shape=None, rough=None):
    """A reconstructed cluster built from equal triangles of side a on one triangle grid. The grid is cut into
    hexagons of six triangles, each shaded as a cube seen from a corner - light top, mid left, dark right - the centre
    one a little brighter. shape "flower" keeps the seven whole hexagons around the centre; shape "rim" keeps every
    triangle inside an uneven rim (rough sets how uneven), so the rim cuts through cubes; triangles left hanging by
    a corner only are dropped. Returns (triangle, colour)."""
    shape, rough = shape or CLUSTER_SHAPE, CLUSTER_ROUGH if rough is None else rough
    w, hrow = math.sqrt(3) * a, 1.5 * a              # hexagon pitch and row spacing (pointy-top hexagons)
    ph2, ph3 = crng.uniform(0, 2 * math.pi), crng.uniform(0, 2 * math.pi)
    keep = []
    for row in range(-4, 5):
        for col in range(-4, 5):
            hx, hy = cx + (col + (row % 2) / 2) * w, cy + row * hrow
            dh = math.hypot(hx - cx, hy - cy)
            v = [(hx + a * math.cos(math.radians(-90 + 60 * k)), hy + a * math.sin(math.radians(-90 + 60 * k))) for k in range(6)]
            e = 1.0 if dh < 0.1 * w else 0.5
            for k in range(6):
                tri = ((hx, hy), v[k], v[(k + 1) % 6])
                mx, my = sum(q[0] for q in tri) / 3, sum(q[1] for q in tri) / 3
                th = math.atan2(my - cy, mx - cx)
                if shape == "flower":
                    inside = dh < 1.05 * w
                else:
                    rim = 2.35 * a * (1 + rough * (0.6 * math.sin(2 * th + ph2) + 0.4 * math.sin(3 * th + ph3)))
                    inside = math.hypot(mx - cx, my - cy) < rim + crng.uniform(-0.5, 0.5) * a * rough * 2
                if inside:
                    face = 0 if k in (5, 0) else 1 if k in (3, 4) else 2     # top, left, right face of the cube
                    tone = (6.6 + 1.6 * e, 4.4 + 1.2 * e, 2.4 + 1.0 * e)[face]
                    keep.append((tri, SHADES[min(8, round(tone))]))
    edges = {}
    for n, (tri, _) in enumerate(keep):
        for q in range(3):
            key = tuple(sorted([(round(tri[q][0], 1), round(tri[q][1], 1)), (round(tri[(q + 1) % 3][0], 1), round(tri[(q + 1) % 3][1], 1))]))
            edges.setdefault(key, []).append(n)
    joined = {n for ns in edges.values() if len(ns) > 1 for n in ns}
    return [t for n, t in enumerate(keep) if n in joined]


def strays(tris, cx, cy, crng, a=CUBE_A, n=2, side=0):
    """A few lone triangles of about the grid's size scattered near a cluster like stray hits, each turned its own
    way, apart from each other and from the cluster; above it for side -1, below it for side +1."""
    out, tries = [], 0
    reach = max(math.hypot(q[0] - cx, q[1] - cy) for tri, _ in tris for q in tri)
    while len(out) < n and tries < 2000:
        tries += 1
        th = crng.uniform(0.8, 2.3) * (side or crng.choice([-1, 1]))
        r = reach + crng.uniform(0.5, 1.5) * a
        x, y = cx + r * math.cos(th), cy + r * math.sin(th)
        size = a * crng.uniform(0.45, 0.6)                # circumradius; a grid cell has 0.58 a
        if any(math.hypot(x - q[0], y - q[1]) < size + 0.5 * a for tri, _ in tris for q in tri):
            continue
        if any(math.hypot(x - ox, y - oy) < 2.2 * a for ox, oy in ((sum(q[0] for q in t) / 3, sum(q[1] for q in t) / 3) for t, _ in out)):
            continue
        rot = crng.uniform(0, 2 * math.pi)
        out.append((tuple((x + size * math.cos(rot + q), y + size * math.sin(rot + q)) for q in (0, 2.094, 4.189)),
                    SHADES[crng.choice([3, 4, 5])]))
    return out


def clear_of(tris, nodes, gap):
    """How far to move the triangles in x so that the nearest node is gap away from them (beyond its radius)."""
    def dist(px, py, s):
        best = 1e9
        for tri, _ in tris:
            for q in range(3):
                (x1, y1), (x2, y2) = tri[q], tri[(q + 1) % 3]
                x1, x2 = x1 + s, x2 + s
                dx, dy = x2 - x1, y2 - y1
                t = max(0.0, min(1.0, ((px - x1) * dx + (py - y1) * dy) / (dx * dx + dy * dy)))
                best = min(best, math.hypot(px - x1 - t * dx, py - y1 - t * dy))
        return best
    lo, hi = -150.0, 150.0
    for _ in range(40):
        mid = (lo + hi) / 2
        if min(dist(x, y, mid) for x, y in nodes) < NODE_R + gap:
            lo = mid
        else:
            hi = mid
    return hi


def shifted(tris, dx):
    return [(tuple((x + dx, y) for x, y in tri), col) for tri, col in tris]


def right_edge(tris, cy, band):
    """The x where a cluster's triangles end on the line y = cy (within band), so the photon starts at its edge."""
    return max(q[0] for tri, _ in tris for q in tri if abs(q[1] - cy) < band)


def cluster_paths(tris, seam=1.0):
    """SVG paths of a cluster's triangles, parted by dark seams, the larger ones dotted like the glass blocks."""
    out = []
    for tri, col in tris:
        d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in tri) + " Z"
        out.append(f'<path d="{d}" fill="{col}" stroke="{BG}" stroke-width="{seam}"/>')
        if abs((tri[1][0] - tri[0][0]) * (tri[2][1] - tri[0][1]) - (tri[2][0] - tri[0][0]) * (tri[1][1] - tri[0][1])) > 300:
            out.append(f'<path d="{d}" fill="url(#dots-big)"/>')
    return out


def wavy(x0, y0, x1, y1, waves=5, amp=7.0, steps=120):
    L = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    pts = []
    for s in range(steps + 1):
        t = s / steps
        off = amp * math.sin(2 * math.pi * waves * t) * min(1.0, 6 * t, 6 * (1 - t))
        pts.append((x0 + ux * L * t - uy * off, y0 + uy * L * t + ux * off))
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)


def emblem_body():
    """The emblem drawing on a 600-high canvas; returns the SVG body and the x where the drawing ends."""
    global rng
    rng = random.Random(7)
    g = ['<defs><pattern id="dots" width="7" height="7" patternUnits="userSpaceOnUse">'
         '<circle cx="3.5" cy="3.5" r="1.5" fill="#000" fill-opacity="0.22"/></pattern>'
         '<pattern id="dots-big" width="9" height="9" patternUnits="userSpaceOnUse">'
         '<circle cx="4.5" cy="4.5" r="2" fill="#000" fill-opacity="0.2"/></pattern></defs>']
    blocks = calorimeter()
    nodes, links = network()
    # calorimeter
    g.append('<g id="calorimeter">')
    for x, y, s, col, kind in blocks:
        gap = 2.2 if kind == "glass" else 1.4
        g.append(f'<rect x="{x + gap / 2:.1f}" y="{y + gap / 2:.1f}" width="{s - gap:.1f}" height="{s - gap:.1f}" rx="{1.6 if kind == "glass" else 0.9}" fill="{col}"/>')
        if kind == "glass":
            g.append(f'<rect x="{x + gap / 2:.1f}" y="{y + gap / 2:.1f}" width="{s - gap:.1f}" height="{s - gap:.1f}" rx="1.6" fill="url(#dots)"/>')
    g.append('</g>')
    g.append(f'<circle cx="300" cy="300" r="6" fill="none" stroke="{CREAM}" stroke-width="2"/><circle cx="300" cy="300" r="2" fill="{CREAM}"/>')
    # network: a faint dark casing under links and nodes, so it reads over the blocks
    paths = [(a, b, 3.6) for a, b in links]
    g.append(f'<g id="network-casing" stroke="{BG}" stroke-linecap="round" stroke-opacity="0.7" fill="none">')
    g += [f'<path d="M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}" stroke-width="{w + 2.6:.1f}"/>' for a, b, w in paths]
    g.append(f'</g><g id="network" stroke="{LINK}" stroke-linecap="round" fill="none">')
    g += [f'<path d="M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}" stroke-width="{w}"/>' for a, b, w in paths]
    g.append('</g><g id="nodes">')
    flat = [n for layer in nodes for n in layer]
    g += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{NODE_R + 1.8}" fill="{BG}" fill-opacity="0.7"/>' for x, y in flat]
    g += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{NODE_R}" fill="{NODE}" stroke="#B9A77A" stroke-width="1"/>' for x, y in flat]
    g.append('</g>')
    # the two reconstructed clusters
    crng = random.Random(11)
    g.append('<g id="clusters" stroke-linejoin="round">')
    starts = []
    for cx, cy in CLUSTERS:
        cl = cubes(cx, cy, crng)
        dx = clear_of(cl, nodes[-1], CLUSTER_GAP)       # slide it until it is just clear of the last layer
        loose = strays(cl, cx, cy, crng, side=-1 if cy < VY else 1)
        cl, loose = shifted(cl, dx), shifted(loose, dx)
        starts.append((right_edge(cl, cy, 0.6 * CUBE_A) + 6, cy))
        g += cluster_paths(cl + loose)
    g.append('</g>')
    # physics: two photons (wavy lines) meet at the pi0 vertex
    gx = max(x for x, _ in starts)              # the photons start here; the labels sit above and below
    vx, vy = gx + 96, VY
    g.append(f'<g id="physics" fill="none" stroke="{GOLD}" stroke-width="3.4" stroke-linecap="round">')
    for sx, sy in starts:
        g.append(f'<path d="{wavy(sx, sy, vx, vy)}"/>')
    g.append('</g>')
    g.append(f'<circle cx="{vx}" cy="{vy}" r="7.5" fill="{CREAM}"/>')
    gam1, _ = text_path("γ", gx + 24, CLUSTERS[0][1] + 8, 46, "FiraSans-MediumItalic.ttf")
    gam2, _ = text_path("γ", gx + 24, CLUSTERS[1][1] + 26, 46, "FiraSans-MediumItalic.ttf")
    pi, wpi = text_path("π", vx + 14, 282, 52, "FiraSans-MediumItalic.ttf")
    zero, wz = text_path("0", vx + 14 + wpi + 2, 254, 28, "FiraSans-Medium.ttf")
    g.append(f'<path d="{gam1}" fill="{CREAM}"/><path d="{gam2}" fill="{CREAM}"/>')
    g.append(f'<path d="{pi}" fill="{CREAM}"/><path d="{zero}" fill="{CREAM}"/>')
    return "\n".join(g), vx + 14 + wpi + 2 + wz


def favicon():
    """The emblem cut down for 16-64 px: a half calorimeter of big blocks, three nodes and one cluster."""
    g = ['<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">',
         '<title>ecal goes brrr</title>', f'<rect width="64" height="64" rx="11" fill="{BG}"/>']
    cx, cy, R, pitch = 33.0, 32.0, 26.0, 6.5
    for i in range(-5, 0):
        for j in range(-5, 5):
            x0, y0 = cx + i * pitch, cy + j * pitch
            if math.hypot(x0 + pitch / 2 - cx, y0 + pitch / 2 - cy) > R:
                continue
            e = math.exp(-math.hypot(x0 + pitch / 2 - 16, y0 + pitch / 2 - 22) / 8)
            col = mix(SHADES[3], SHADES[-1], min(1.0, 1.5 * e))
            g.append(f'<rect x="{x0 + 0.6:.1f}" y="{y0 + 0.6:.1f}" width="{pitch - 1.2:.1f}" height="{pitch - 1.2:.1f}" rx="0.8" fill="{col}"/>')
    nodes = [(24.0, 19.0), (24.0, 45.0), (35.0, 32.0)]
    links = [(nodes[0], nodes[2]), (nodes[1], nodes[2]), (nodes[0], nodes[1])]
    for w, col in ((5.2, BG), (2.2, LINK)):
        for (xa, ya), (xb, yb) in links:
            g.append(f'<path d="M{xa},{ya} L{xb},{yb}" stroke="{col}" stroke-width="{w}" stroke-linecap="round"/>')
    for r, col in ((4.6, BG), (3.1, NODE)):
        for x, y in nodes:
            g.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/>')
    cl = cubes(50.5, 32.0, random.Random(5), a=4.8)
    g.extend(p for p in cluster_paths(cl, seam=0.5) if "dots-big" not in p)
    g.append('</svg>\n')
    return "\n".join(g)


def main():
    global CLUSTER_SHAPE, CLUSTER_ROUGH
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=Path(__file__).resolve().parent)
    ap.add_argument("--shape", default=None)
    ap.add_argument("--rough", type=float, default=None)
    args = ap.parse_args()
    CLUSTER_SHAPE = args.shape or CLUSTER_SHAPE
    CLUSTER_ROUGH = CLUSTER_ROUGH if args.rough is None else args.rough
    OUT = args.out
    OUT.mkdir(parents=True, exist_ok=True)
    body, xr = emblem_body()
    wem = math.ceil(xr + 28)                    # the emblem's width: the drawing ends at xr
    title = "<title>ecal goes brrr: calorimeter hits, an attention network, showers, photons and the pi0 they came from</title>"
    emblem = f'<svg xmlns="http://www.w3.org/2000/svg" width="{wem}" height="600" viewBox="0 0 {wem} 600">{title}\n{body}\n</svg>\n'
    (OUT / "emblem.svg").write_text(emblem)

    # square logo: the emblem above the name, on the dark ground with a soft gold glow (as the SRO AI logo). The
    # drawing spans x 32..xr and y 32..568; it is scaled to the width of the square or to 340 px high, centred
    s = min(472 / (xr - 32), 340 / 536)
    tx, ty = 256 - (32 + xr) / 2 * s, 30 - 32 * s
    base = 30 + 536 * s + 66                    # the name's baseline
    _, wa = text_path("ECAL GOES ", 0, 0, 44, "FiraSans-SemiBold.ttf", spacing=5)
    _, wb = text_path("BRRR", 0, 0, 44, "FiraSans-SemiBold.ttf", spacing=5)
    x0 = 256 - (wa + 5 + wb) / 2
    a, _ = text_path("ECAL GOES ", x0, base, 44, "FiraSans-SemiBold.ttf", spacing=5)
    b, _ = text_path("BRRR", x0 + wa + 5, base, 44, "FiraSans-SemiBold.ttf", spacing=5)
    logo = (f'<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512">{title}\n'
            '<defs><radialGradient id="glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#E8B72F" stop-opacity="0.16"/>'
            '<stop offset="1" stop-color="#E8B72F" stop-opacity="0"/></radialGradient></defs>'
            f'<rect width="512" height="512" fill="{BG}"/><ellipse cx="256" cy="{30 + 268 * s:.0f}" rx="250" ry="190" fill="url(#glow)"/>'
            f'<g transform="translate({tx:.2f},{ty:.2f}) scale({s:.5f})">{body}</g>'
            f'<path d="{a}" fill="{CREAM}"/><path d="{b}" fill="{GOLD}"/>\n</svg>\n')
    (OUT / "logo.svg").write_text(logo)

    (OUT / "favicon.svg").write_text(favicon())

    import cairosvg
    cairosvg.svg2png(url=str(OUT / "logo.svg"), write_to=str(OUT / "logo-512.png"), output_width=512, output_height=512)
    cairosvg.svg2png(url=str(OUT / "logo.svg"), write_to=str(OUT / "logo-192.png"), output_width=192, output_height=192)
    cairosvg.svg2png(url=str(OUT / "emblem.svg"), write_to=str(OUT / "emblem-960.png"), output_width=960, output_height=round(600 * 960 / wem))
    cairosvg.svg2png(url=str(OUT / "favicon.svg"), write_to=str(OUT / "favicon-64.png"), output_width=64, output_height=64)
    print("wrote emblem.svg, logo.svg, favicon.svg and their PNGs in", OUT)


if __name__ == "__main__":
    main()
