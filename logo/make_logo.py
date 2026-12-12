#!/usr/bin/env python
"""Draw the ecal-goes-brrr logo in the style of the SRO AI emblem (dark ground, gold tiles, cream network nodes).

Left to right, the way the reconstruction reads an event:
  half of the hybrid calorimeter seen face on (fine lead-tungstate crystals around the beam hole, coarser lead-glass
  blocks outside; two showers light up their blocks) -> the network (nodes and links) -> two showers as cones of
  triangles -> two photons (wavy lines, gamma) that meet at the pi0 they came from.

  uv run --with fonttools --with cairosvg python logo/make_logo.py
writes logo/emblem.svg (wide, transparent), logo/logo.svg (square, dark, with the name), logo/favicon.svg and the
PNGs logo-512.png, logo-192.png, emblem-960.png, favicon-64.png. Text is drawn as outlines (Fira Sans), so the SVGs
need no font.
"""
import math
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
FONT_DIR = Path("/usr/share/fonts/TTF")

BG = "#0A0906"
CREAM = "#F3EBD3"
NODE = "#FCF0D2"
LINK = "#8C7B55"
GOLD = "#E8B72F"
SHADES = ["#4A3A14", "#5E4818", "#6B5420", "#8A6418", "#A8761A", "#C38A1C", "#DDA425", "#F0BF34", "#FFD34D"]

rng = random.Random(7)
COL_X = [244, 334, 426, 516]          # network columns; the first one lies over the calorimeter's right edge
APEX_X, BASE_X = 576.0, 772.0         # the two showers start at APEX_X and end where the photons leave
CONES = [(214.0, 86.0), (392.0, 82.0)]   # (centre y, half height at the base)
VARIANT = "C"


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
    cols = [(COL_X[0], [118, 186, 252, 318, 386, 452]), (COL_X[1], [150, 222, 300, 372, 444]),
            (COL_X[2], [120, 196, 262, 336, 410, 482]), (COL_X[3], [176, 252, 348, 424])]
    nodes = []
    for k, (x, ys) in enumerate(cols):
        for y in ys:
            nodes.append((x + rng.uniform(-10, 10), y + rng.uniform(-9, 9), rng.choice([7, 8, 9, 10, 12]), k))
    links = []
    for a in nodes:
        for b in nodes:
            if b[3] == a[3] + 1 and abs(b[1] - a[1]) < 95 and rng.random() < 0.78:
                links.append((a, b))
            if b[3] == a[3] and 0 < b[1] - a[1] < 80 and rng.random() < 0.35:
                links.append((a, b))
    linked = {id(n) for ab in links for n in ab}
    for a in nodes:   # every node gets at least one link: to the nearest node of the next (or previous) column
        if id(a) not in linked:
            others = [b for b in nodes if b[3] == (a[3] + 1 if a[3] < 3 else a[3] - 1)]
            links.append((a, min(others, key=lambda b: abs(b[1] - a[1]))))
    return nodes, links


# ---- showers and physics -----------------------------------------------------------------------------------------------
def _shade(t):
    """Gold shade for an energy fraction t in [0, 1]."""
    return SHADES[min(8, max(2, round(2 + 6 * t)))]


def _area(tri):
    (x1, y1), (x2, y2), (x3, y3) = tri
    return abs((x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1)) / 2


def sierpinski(cy, h, crng):
    """Variant A: the shower cone as a Sierpinski triangle, deeper where the shower is dense (along its axis)."""
    apex, top, bot = (APEX_X, cy), (BASE_X, cy - h), (BASE_X, cy + h)
    out = []

    def mid(p, q):
        return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)

    def rec(a, b, c, lvl):
        cx_, cy_ = (a[0] + b[0] + c[0]) / 3, (a[1] + b[1] + c[1]) / 3
        stop = lvl >= 4 or (lvl >= 3 and (abs(cy_ - cy) > 0.45 * h or crng.random() < 0.3))
        if lvl >= 2 and crng.random() < 0.08:
            stop = True
        if stop:
            f = (cx_ - APEX_X) / (BASE_X - APEX_X)
            out.append(((a, b, c), _shade(0.25 + 0.75 * f + crng.uniform(-0.12, 0.12))))
            return
        ab, bc, ca = mid(a, b), mid(b, c), mid(c, a)
        rec(a, ab, ca, lvl + 1)
        rec(ab, b, bc, lvl + 1)
        rec(ca, bc, c, lvl + 1)
    rec(apex, top, bot, 0)
    return out


def burst(cy, h, crng):
    """Variant B: a burst of crystal shards - pointed triangles of growing size flying out of the cone's apex along
    its rays, packed without overlap, the largest and brightest on the axis and far out."""
    R = BASE_X - APEX_X
    half = math.atan2(h, R)
    out = [(((APEX_X, cy), (APEX_X + 0.2 * R, cy - 0.2 * h), (APEX_X + 0.2 * R, cy + 0.2 * h)), _shade(0.35))]
    placed = []

    def inside(q):
        return APEX_X + 0.16 * R <= q[0] <= BASE_X + 2 and abs(q[1] - cy) <= (q[0] - APEX_X) / R * h + 2
    for _ in range(3000):
        r = R * (0.22 + 0.78 * crng.random() ** 0.7)
        a = crng.uniform(-half, half)
        size = (9 + 30 * r / R) * crng.uniform(0.75, 1.15)
        ln, w = size * crng.uniform(1.3, 1.9), size * crng.uniform(0.6, 0.9)
        ux, uy = math.cos(a), math.sin(a)
        c = (APEX_X + r * ux, cy + r * uy)
        tri = ((c[0] - ux * ln / 2 - uy * w / 2, c[1] - uy * ln / 2 + ux * w / 2),
               (c[0] + ux * ln / 2, c[1] + uy * ln / 2),
               (c[0] - ux * ln / 2 + uy * w / 2, c[1] - uy * ln / 2 - ux * w / 2))
        if not all(inside(q) for q in tri):
            continue
        if any(math.hypot(c[0] - q[0], c[1] - q[1]) < 0.42 * (size + qs) for q, qs in placed):
            continue
        placed.append((c, size))
        core = 1 - abs(a) / half
        out.append((tri, _shade(0.15 + 0.45 * core + 0.45 * r / R + crng.uniform(-0.1, 0.1))))
    return out


def lowpoly(cy, h, crng):
    """Variant C: the cone as a low-poly crystal - triangles split again and again where the shower is dense, with
    the split points moved along each edge, so the sizes vary and the bright core is cut finest."""
    apex, top, bot = (APEX_X, cy), (BASE_X, cy - h), (BASE_X, cy + h)
    out = []

    def split(p, q):
        key = tuple(sorted([(round(p[0], 2), round(p[1], 2)), (round(q[0], 2), round(q[1], 2))]))
        t = random.Random(hash(key)).uniform(0.36, 0.64)
        if key[0] != (round(p[0], 2), round(p[1], 2)):
            t = 1 - t
        return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)

    def energy(c):
        d = abs(c[1] - cy) / h
        f = (c[0] - APEX_X) / (BASE_X - APEX_X)
        return math.exp(-d / 0.32) * (0.45 + 0.55 * f)

    def rec(a, b, c, lvl):
        cen = ((a[0] + b[0] + c[0]) / 3, (a[1] + b[1] + c[1]) / 3)
        e = energy(cen)
        want = 2 + (e > 0.3)
        if lvl >= want or (lvl >= 2 and crng.random() < 0.15):
            out.append(((a, b, c), _shade(0.25 + 0.85 * e + crng.uniform(-0.12, 0.12))))
            return
        ab, bc, ca = split(a, b), split(b, c), split(c, a)
        for t in ((a, ab, ca), (ab, b, bc), (ca, bc, c), (ab, bc, ca)):
            rec(*t, lvl + 1)
    rec(apex, top, bot, 0)
    return out


CLUSTERS = {"A": sierpinski, "B": burst, "C": lowpoly}


def wavy(x0, y0, x1, y1, waves=5, amp=7.0, steps=120):
    L = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    pts = []
    for s in range(steps + 1):
        t = s / steps
        off = amp * math.sin(2 * math.pi * waves * t) * min(1.0, 6 * t, 6 * (1 - t))
        pts.append((x0 + ux * L * t - uy * off, y0 + uy * L * t + ux * off))
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)


def emblem_body(variant=VARIANT):
    global rng
    rng = random.Random(7)
    g = []
    g.append('<defs><pattern id="dots" width="7" height="7" patternUnits="userSpaceOnUse">'
             '<circle cx="3.5" cy="3.5" r="1.5" fill="#000" fill-opacity="0.22"/></pattern>'
             '<pattern id="dots-big" width="9" height="9" patternUnits="userSpaceOnUse">'
             '<circle cx="4.5" cy="4.5" r="2" fill="#000" fill-opacity="0.2"/></pattern></defs>')
    blocks = calorimeter()
    # links from the brightest blocks into the first column of the network
    nodes, links = network()
    first = [n for n in nodes if n[3] == 0]
    hot = sorted(blocks, key=lambda b: b[3], reverse=True)[:7]
    feed = []
    for b in hot:
        xc, yc = b[0] + b[2] / 2, b[1] + b[2] / 2
        tgt = min(first, key=lambda n: abs(n[1] - yc))
        feed.append(((xc, yc), tgt))
    # calorimeter
    g.append('<g id="calorimeter">')
    for x, y, s, col, kind in blocks:
        gap = 2.2 if kind == "glass" else 1.4
        g.append(f'<rect x="{x + gap / 2:.1f}" y="{y + gap / 2:.1f}" width="{s - gap:.1f}" height="{s - gap:.1f}" rx="{1.6 if kind == "glass" else 0.9}" fill="{col}"/>')
        if kind == "glass":
            g.append(f'<rect x="{x + gap / 2:.1f}" y="{y + gap / 2:.1f}" width="{s - gap:.1f}" height="{s - gap:.1f}" rx="1.6" fill="url(#dots)"/>')
    g.append('</g>')
    # the beam passes through the hole on the beam line (the cut of the half calorimeter)
    g.append(f'<circle cx="300" cy="300" r="6" fill="none" stroke="{CREAM}" stroke-width="2"/><circle cx="300" cy="300" r="2" fill="{CREAM}"/>')
    # network: a dark casing under every link and node, so it reads over the blocks
    link_paths = [((sx, sy), (n[0], n[1]), 2.6) for (sx, sy), n in feed] + [((a[0], a[1]), (b[0], b[1]), 4.2) for a, b in links]
    last = [n for n in nodes if n[3] == 3]
    for cy, _ in CONES:
        link_paths += [((n[0], n[1]), (APEX_X, cy), 4.2) for n in last if abs(n[1] - cy) < 110]
    g.append(f'<g id="network-casing" stroke="{BG}" stroke-linecap="round" stroke-opacity="0.85" fill="none">')
    for (x1, y1), (x2, y2), w in link_paths:
        g.append(f'<path d="M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}" stroke-width="{w + 5:.1f}"/>')
    g.append(f'</g><g id="network" stroke="{LINK}" stroke-linecap="round" fill="none">')
    for (x1, y1), (x2, y2), w in link_paths:
        g.append(f'<path d="M{x1:.1f},{y1:.1f} L{x2:.1f},{y2:.1f}" stroke-width="{w}"/>')
    g.append(f'</g><g id="nodes">')
    for x, y, r, _ in nodes:
        g.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r + 3}" fill="{BG}" fill-opacity="0.85"/>')
    for x, y, r, _ in nodes:
        g.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{NODE}" stroke="#B9A77A" stroke-width="1"/>')
    g.append('</g>')
    # showers: two clusters of triangles fed by the last column
    crng = random.Random(11)
    g.append(f'<g id="showers" stroke="{BG}" stroke-linejoin="round">')
    for cy, h in CONES:
        for tri, col in CLUSTERS[variant](cy, h, crng):
            d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in tri) + " Z"
            a = _area(tri)
            sw = 1.6 if a > 600 else 1.1 if a > 120 else 0.7
            g.append(f'<path d="{d}" fill="{col}" stroke-width="{sw}"/>')
            if a > 600:
                g.append(f'<path d="{d}" fill="url(#dots-big)" stroke="none"/>')
    g.append('</g>')
    # physics: two photons (wavy lines) meet at the pi0 vertex
    vx, vy = 884, 300
    g.append(f'<g id="physics" fill="none" stroke="{GOLD}" stroke-width="3.4" stroke-linecap="round">')
    g.append(f'<path d="{wavy(780, 216, vx, vy)}"/>')
    g.append(f'<path d="{wavy(780, 392, vx, vy)}"/>')
    g.append('</g>')
    g.append(f'<circle cx="{vx}" cy="{vy}" r="7.5" fill="{CREAM}"/>')
    gam1, _ = text_path("γ", 812, 222, 46, "FiraSans-MediumItalic.ttf")
    gam2, _ = text_path("γ", 812, 418, 46, "FiraSans-MediumItalic.ttf")
    pi, wpi = text_path("π", 898, 282, 52, "FiraSans-MediumItalic.ttf")
    zero, _ = text_path("0", 898 + wpi + 2, 254, 28, "FiraSans-Medium.ttf")
    g.append(f'<path d="{gam1}" fill="{CREAM}"/><path d="{gam2}" fill="{CREAM}"/>')
    g.append(f'<path d="{pi}" fill="{CREAM}"/><path d="{zero}" fill="{CREAM}"/>')
    return "\n".join(g)


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--variant", default=VARIANT, choices=sorted(CLUSTERS))
    ap.add_argument("--out", type=Path, default=Path(__file__).resolve().parent)
    args = ap.parse_args()
    OUT = args.out
    OUT.mkdir(parents=True, exist_ok=True)
    body = emblem_body(args.variant)
    title = "<title>ecal goes brrr: calorimeter hits, an attention network, showers, photons and the pi0 they came from</title>"
    emblem = f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="600" viewBox="0 0 960 600">{title}\n{body}\n</svg>\n'
    (OUT / "emblem.svg").write_text(emblem)

    # square logo: the emblem above the name, on the dark ground with a soft gold glow (as the SRO AI logo)
    _, wa = text_path("ECAL GOES ", 0, 0, 44, "FiraSans-SemiBold.ttf", spacing=5)
    _, wb = text_path("BRRR", 0, 0, 44, "FiraSans-SemiBold.ttf", spacing=5)
    x0 = 256 - (wa + 5 + wb) / 2
    a, _ = text_path("ECAL GOES ", x0, 432, 44, "FiraSans-SemiBold.ttf", spacing=5)
    b, _ = text_path("BRRR", x0 + wa + 5, 432, 44, "FiraSans-SemiBold.ttf", spacing=5)
    s = 488 / 960
    logo = (f'<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512">{title}\n'
            '<defs><radialGradient id="glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="#E8B72F" stop-opacity="0.16"/>'
            '<stop offset="1" stop-color="#E8B72F" stop-opacity="0"/></radialGradient></defs>'
            f'<rect width="512" height="512" fill="{BG}"/><ellipse cx="256" cy="200" rx="250" ry="170" fill="url(#glow)"/>'
            f'<g transform="translate(12,52) scale({s:.5f})">{body}</g>'
            f'<path d="{a}" fill="{CREAM}"/><path d="{b}" fill="{GOLD}"/>\n</svg>\n')
    (OUT / "logo.svg").write_text(logo)

    # favicon: the calorimeter half and the first nodes, square, dark
    fav = (f'<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="20 20 560 560">'
           f'<rect x="20" y="20" width="560" height="560" rx="70" fill="{BG}"/>{body}</svg>\n')
    (OUT / "favicon.svg").write_text(fav)

    import cairosvg
    cairosvg.svg2png(url=str(OUT / "logo.svg"), write_to=str(OUT / "logo-512.png"), output_width=512, output_height=512)
    cairosvg.svg2png(url=str(OUT / "logo.svg"), write_to=str(OUT / "logo-192.png"), output_width=192, output_height=192)
    cairosvg.svg2png(url=str(OUT / "emblem.svg"), write_to=str(OUT / "emblem-960.png"), output_width=960, output_height=600)
    cairosvg.svg2png(url=str(OUT / "favicon.svg"), write_to=str(OUT / "favicon-64.png"), output_width=64, output_height=64)
    print("wrote emblem.svg, logo.svg, favicon.svg and their PNGs in", OUT)


if __name__ == "__main__":
    main()
