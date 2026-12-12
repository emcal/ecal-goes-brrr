"""Draw the four diagrams of the page "Networks" (src/content/docs/networks.mdx) and the one of the page "ILRECO"
(src/content/docs/ilreco.md, ilreco-steps.svg) into src/diagrams/.

The SVGs use the classes of the explainer diagrams in src/styles/sroai.css, so light and dark mode reach them:
box (plain step), boxnet (learned, purple), boxrule (fixed rule, brown), crys / glas (crystal and lead-glass blocks),
hitn (a hit), lbl / sm / b (text). Positions are illustrative, not to scale unless a caption says so.

  python3 site/scripts/networks-diagrams.py
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "src" / "diagrams"


def svg(name, w, h, label, body):
    marker = (f'<defs><marker id="ar-{name}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
              f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" class="fillfg"/></marker></defs>')
    text = (f'<svg viewBox="0 0 {w} {h}" role="img" aria-label="{label}" xmlns="http://www.w3.org/2000/svg">'
            + marker + "".join(body) + "</svg>\n")
    (OUT / f"{name}.svg").write_text(text)


def box(x, y, w, h, cls, title, sub=None, sub2=None):
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" class="{cls}"/>']
    lines = [s for s in (sub, sub2) if s]
    ty = y + h / 2 - 9 * len(lines) + 5
    out.append(f'<text x="{x + w / 2}" y="{ty}" text-anchor="middle" class="lbl b">{title}</text>')
    for i, s in enumerate(lines):
        out.append(f'<text x="{x + w / 2}" y="{ty + 18 * (i + 1)}" text-anchor="middle" class="sm">{s}</text>')
    return out


def arrow(name, x1, y1, x2, y2, cls="strokefg", dash=False):
    d = ' stroke-dasharray="4 3"' if dash else ""
    return [f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="{cls}"{d} marker-end="url(#ar-{name})"/>']


def text(x, y, s, cls="sm", anchor="middle"):
    return [f'<text x="{x}" y="{y}" text-anchor="{anchor}" class="{cls}">{s}</text>']


# 1. The design every network shares --------------------------------------------------------------------------------
def core():
    n, W, b = "networks-core", 640, []
    cx, bw = 320, 560
    x0 = cx - bw / 2
    y = 8
    steps = [
        ("box", "hits of one event", "every block with energy, crystals and lead glass in one list"),
        ("box", "6 numbers per hit", "x, y, ln E, is crystal, is glass, block size"),
        ("boxnet", "embedding: 6 → 64 numbers per hit", "picture network: + a 7 × 7 picture of the hit's neighbourhood"),
        ("boxnet", "3 attention layers over all hits (4 heads)", "every hit reads every other hit; picture network: + a learned distance term"),
    ]
    for cls, t, s in steps:
        b += box(x0, y, bw, 52, cls, t, s)
        b += arrow(n, cx, y + 52, cx, y + 72)
        y += 74
    # three answer heads
    heads = [("stitched", "51 shares per hit", "49 cells of its 7 × 7 window,", "no shower, centre outside"),
             ("one-detector, picture", "a share per centre hit", "any hit within 25 cm,", "no shower"),
             ("peeling", "one photon per step", "part of each hit's energy left,", "new shower or not")]
    hw, gap = 176, 16
    for i, (who, t, s1, s2) in enumerate(heads):
        hx = x0 + i * (hw + gap)
        b += text(hx + hw / 2, y + 12, who, "sm b")
        b += box(hx, y + 18, hw, 62, "boxnet", t, s1, s2)
        b += arrow(n, hx + hw / 2, y + 80, hx + hw / 2, y + 102)
    y += 104
    b += box(x0, y, bw, 52, "boxrule", "assembly: add up energy × share per centre",
             "a centre that collects at least 0.05 GeV is a shower")
    b += arrow(n, cx, y + 52, cx, y + 72)
    y += 74
    hw2 = (bw - gap) / 2
    b += box(x0, y, hw2, 52, "boxrule", "stitched: calibration table", "energy scale fitted on simulation")
    b += box(x0 + hw2 + gap, y, hw2, 52, "boxnet", "others: the shower head", "a small network: energy, position, errors")
    y += 52
    b += arrow(n, x0 + hw2 / 2, y, cx - 20, y + 20)
    b += arrow(n, x0 + hw2 + gap + hw2 / 2, y, cx + 20, y + 20)
    y += 22
    b += box(x0, y, bw, 40, "box", "photons: energy, position, time")
    y += 48
    # legend
    b += [f'<rect x="{x0}" y="{y}" width="16" height="12" rx="3" class="boxnet"/>']
    b += text(x0 + 22, y + 10, "learned (fitted in training)", "sm", "start")
    b += [f'<rect x="{x0 + 230}" y="{y}" width="16" height="12" rx="3" class="boxrule"/>']
    b += text(x0 + 252, y + 10, "fixed rule, written by hand", "sm", "start")
    svg(n, W, y + 20, "The design all networks share: hits, embedding, attention, one of three answer heads, assembly, "
        "calibration or shower head, photons.", b)


# 2. The three answer forms -----------------------------------------------------------------------------------------
def answers():
    n, W, H, b = "networks-answers", 660, 330, []
    # panel A: stitched window
    b += text(105, 18, "stitched: a window of cells", "lbl b")
    s, gx, gy = 26, 14, 40
    for r in range(7):
        for c in range(7):
            b += [f'<rect x="{gx + c * s}" y="{gy + r * s}" width="{s - 2}" height="{s - 2}" rx="2" class="crys"/>']
    hx, hy = gx + 3 * s + (s - 2) / 2, gy + 3 * s + (s - 2) / 2
    for (c, r) in [(1, 2), (4, 3)]:
        b += [f'<rect x="{gx + c * s}" y="{gy + r * s}" width="{s - 2}" height="{s - 2}" rx="2" class="hitbox"/>']
        b += arrow(n, hx, hy, gx + c * s + (s - 2) / 2, gy + r * s + (s - 2) / 2, "strokeacc")
    b += [f'<circle cx="{hx}" cy="{hy}" r="5" class="hitn"/>']
    b += text(105, gy + 7 * s + 18, "the hit (dot) splits its energy over")
    b += text(105, gy + 7 * s + 34, "the 49 cells of its own detector,")
    b += text(105, gy + 7 * s + 50, "plus &quot;no shower&quot; and &quot;centre outside&quot;")
    # panel B: pointer to centre hits
    ox = 230
    b += text(ox + 105, 18, "one-detector: point at hits", "lbl b")
    cxp, cyp = ox + 105, 132
    b += [f'<circle cx="{cxp}" cy="{cyp}" r="86" class="miss"/>']
    b += text(cxp, cyp - 92, "25 cm reach")
    pts = [(-50, -30), (40, -46), (58, 22), (-20, 48), (-62, 30), (10, -10), (22, 60), (-36, -62)]
    for dx, dy in pts:
        b += [f'<circle cx="{cxp + dx}" cy="{cyp + dy}" r="4" class="hitc"/>']
    me = (cxp - 20, cyp + 8)
    for dx, dy in [(40, -46), (58, 22)]:
        b += arrow(n, me[0], me[1], cxp + dx - 4, cyp + dy + 3, "strokeacc")
        b += [f'<circle cx="{cxp + dx}" cy="{cyp + dy}" r="8" class="hitbox"/>']
    b += [f'<circle cx="{me[0]}" cy="{me[1]}" r="5" class="hitn"/>']
    b += text(cxp, gy + 7 * s + 18, "the hit names other hits as the centres")
    b += text(cxp, gy + 7 * s + 34, "of its showers, crystal or glass alike,")
    b += text(cxp, gy + 7 * s + 50, "plus &quot;no shower&quot;")
    # panel C: peeling bars
    ox = 455
    b += text(ox + 100, 18, "peeling: one photon at a time", "lbl b")
    bars = [0.9, 0.55, 0.3, 0.75, 0.2]
    take = [[0.6, 0.45, 0.25, 0.0, 0.0], [0.0, 0.0, 0.0, 0.7, 0.15]]
    bw, bh = 22, 40
    for step in range(3):
        y0 = 44 + step * 64
        b += text(ox, y0 + bh - 2, f"{step + 1}", "sm b", "start")
        for i, e in enumerate(bars):
            left = e - sum(t[i] for t in take[:step])
            x = ox + 16 + i * (bw + 8)
            b += [f'<rect x="{x}" y="{y0 + bh * (1 - e)}" width="{bw}" height="{bh * e}" class="miss"/>']
            if left > 1e-6:
                b += [f'<rect x="{x}" y="{y0 + bh * (1 - left)}" width="{bw}" height="{bh * left}" class="hitc"/>']
            if step < 2 and take[step][i] > 0:
                b += [f'<rect x="{x}" y="{y0 + bh * (1 - left)}" width="{bw}" height="{bh * take[step][i]}" class="fillacc" opacity="0.55"/>']
        anchor = max(range(5), key=lambda i: bars[i] - sum(t[i] for t in take[:step]))
        if step < 2:
            b += text(ox + 16 + anchor * (bw + 8) + bw / 2, y0 - 4, "anchor", "sm b")
    b += text(ox + 100, gy + 7 * s + 18, "the brightest hit left names a photon;")
    b += text(ox + 100, gy + 7 * s + 34, "every hit gives it part of its energy")
    b += text(ox + 100, gy + 7 * s + 50, "left (purple); the rest goes on")
    svg(n, W, H, "Three answer forms: a window of candidate cells, pointers to centre hits within 25 cm, "
        "and peeling one photon per step.", b)


# 3. Picture and distance term --------------------------------------------------------------------------------------
def picture():
    n, W, H, b = "networks-picture", 640, 310, []
    b += text(150, 18, "a picture of each hit's neighbourhood", "lbl b")
    # blocks: crystals left (2.09 cm), glass right (4 cm); scale 14 px per cm
    k, x0, y0 = 14, 20, 40
    for r in range(8):
        for c in range(5):
            b += [f'<rect x="{x0 + c * 2.09 * k}" y="{y0 + r * 2.09 * k}" width="{2.09 * k - 1}" height="{2.09 * k - 1}" class="crys"/>']
    gx0 = x0 + 5 * 2.09 * k + 2
    for r in range(4):
        for c in range(2):
            b += [f'<rect x="{gx0 + c * 4 * k}" y="{y0 + r * 4 * k + 5}" width="{4 * k - 1}" height="{4 * k - 1}" class="glas"/>']
    # the hit and its 7 x 7 patch of 2 cm bins centred on its block
    hc, hr = 4, 4
    hx = x0 + hc * 2.09 * k + 2.09 * k / 2
    hy = y0 + hr * 2.09 * k + 2.09 * k / 2
    px, py = hx - 7 * k, hy - 7 * k
    for i in range(8):
        b += [f'<line x1="{px + i * 2 * k}" y1="{py}" x2="{px + i * 2 * k}" y2="{py + 14 * k}" class="strokeacc" stroke-width="0.8"/>']
        b += [f'<line x1="{px}" y1="{py + i * 2 * k}" x2="{px + 14 * k}" y2="{py + i * 2 * k}" class="strokeacc" stroke-width="0.8"/>']
    b += [f'<rect x="{px}" y="{py}" width="{14 * k}" height="{14 * k}" class="hitbox" fill="none"/>']
    b += [f'<circle cx="{hx}" cy="{hy}" r="5" class="hitn"/>']
    b += text(150, 300, "7 × 7 bins of 2 cm: energy, block cover, block size")
    # right: attention with a distance term
    ox = 360
    b += text(ox + 135, 18, "attention with a distance term", "lbl b")
    ix, iy, jx, jy = ox + 50, 150, ox + 220, 90
    b += [f'<circle cx="{ix}" cy="{iy}" r="7" class="hitn"/>', f'<circle cx="{jx}" cy="{jy}" r="7" class="hitc"/>']
    b += text(ix, iy + 24, "hit i", "sm b")
    b += text(jx, jy - 14, "hit j", "sm b")
    b += arrow(n, ix + 8, iy - 3, jx - 9, jy + 3, "strokeacc")
    b += [f'<line x1="{ix}" y1="{iy}" x2="{jx}" y2="{iy}" class="miss"/>',
          f'<line x1="{jx}" y1="{iy}" x2="{jx}" y2="{jy}" class="miss"/>']
    b += text((ix + jx) / 2, iy + 16, "dx")
    b += text(jx + 18, (iy + jy) / 2 + 4, "dy")
    b += box(ox, 200, 270, 62, "boxnet", "score(i, j) = q·k + b(dx, dy, d, ln d)",
             "b: a small learned function of the offset,", "one per layer and attention head")
    svg(n, W, H, "Left: a 7 by 7 picture of 2 cm bins around a hit's block, over crystals and glass. Right: attention "
        "between two hits gets a learned term of their offset.", b)


# 4. The shower head ------------------------------------------------------------------------------------------------
def head():
    n, W, b = "networks-head", 640, []
    b += box(20, 8, 600, 52, "boxrule", "one assembled shower", "its hits, the energy each gave to it, block properties")
    b += arrow(n, 320, 60, 320, 80)
    b += box(20, 82, 600, 52, "boxnet", "per hit: a small network", "the same for every hit of the shower")
    b += arrow(n, 320, 134, 320, 154)
    b += box(20, 156, 600, 52, "boxnet", "pool over the hits", "weighted by each hit's share of the shower energy, and the maximum")
    b += arrow(n, 320, 208, 320, 228)
    b += box(20, 230, 600, 52, "boxnet", "photon: energy = S × learned factor, position = centroid + learned shift",
             "and an error for each of the three")
    svg(n, W, 290, "The shower head: an assembled shower's hits go through one small network each, are pooled, and give "
        "the photon's energy, position and their errors.", b)


# 5. ILRECO's steps -------------------------------------------------------------------------------------------------
def ilreco():
    n, b, y = "ilreco-steps", [], 8
    steps = [("box", "hits of one detector", "crystals and lead glass are clustered separately"),
             ("boxrule", "islands", "groups of touching blocks (sides or corners), no energy threshold"),
             ("boxrule", "peaks", "a block with no higher neighbour, above a seed threshold that grows with the island energy"),
             ("boxrule", "energy sharing (islands with several peaks)", "blocks split between peaks by the shower profile, 6 iterations"),
             ("boxrule", "fit of each shower", "position from the profile by the smallest χ², energy corrected for what leaks"),
             ("box", "showers: energy, position, χ² per degree of freedom", None)]
    for i, (cls, t, sub) in enumerate(steps):
        b += box(20, y, 600, 52 if sub else 40, cls, t, sub)
        h = 52 if sub else 40
        if i < len(steps) - 1:
            b += arrow(n, 320, y + h, 320, y + h + 20)
        y += h + 22
    svg(n, 640, y - 10, "ILRECO's steps: islands of touching blocks, peaks, energy sharing by the shower profile, a fit "
        "of each shower.", b)


if __name__ == "__main__":
    core(); answers(); picture(); head(); ilreco()
    print("wrote", ", ".join(p.name for p in sorted(OUT.glob("*.svg")) if p.stem.startswith(("networks-", "ilreco-"))))
