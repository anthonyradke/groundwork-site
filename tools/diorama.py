"""Draws the page's isometric block (a made-up street, not a real place) as diorama.svg.

python3 tools/diorama.py > diorama.svg
"""
import math
import random

random.seed(7)
C, S = math.cos(math.radians(30)), math.sin(math.radians(30))
U = 34  # px per unit
OX, OY = 470, 170


BOX = [1e9, 1e9, -1e9, -1e9]


def p(x, y, z=0.0):
    a, b = OX + (x - y) * C * U, OY + (x + y) * S * U - z * U
    BOX[0], BOX[1], BOX[2], BOX[3] = min(BOX[0], a), min(BOX[1], b), max(BOX[2], a), max(BOX[3], b)
    return (a, b)


def poly(pts, fill, extra=""):
    d = " ".join(f"{a:.1f},{b:.1f}" for a, b in (p(*q) for q in pts))
    return f'<polygon points="{d}" fill="{fill}"{extra}/>'


W, D = 14.0, 10.0
out = []

# ground slab with soil layers (the mark's palette)
layers = [(0.0, -0.18, "#5E8A5F", "#4F7752"), (-0.18, -0.55, "#8FB08A", "#7E9E79"),
          (-0.55, -0.95, "#C9D8B6", "#B7C7A3"), (-0.95, -1.3, "#96A192", "#879383"),
          (-1.3, -1.75, "#7E967C", "#6F876D")]
for top, bot, right, left in layers:
    out.append(poly([(W, 0, top), (W, D, top), (W, D, bot), (W, 0, bot)], right))  # +x face
    out.append(poly([(0, D, top), (W, D, top), (W, D, bot), (0, D, bot)], left))  # +y face
out.append(poly([(0, 0), (W, 0), (W, D), (0, D)], "#A9C49A"))  # lawn top

# street through the middle (along x) and a side street (along y)
out.append(poly([(0, 4.4), (W, 4.4), (W, 5.6), (0, 5.6)], "#D9D6CF"))
out.append(poly([(9.4, 0), (10.6, 0), (10.6, D), (9.4, D)], "#D9D6CF"))
for x in [i * 0.9 + 0.3 for i in range(10)]:
    if 9.2 < x < 10.8:
        continue
    out.append(poly([(x, 4.97), (x + 0.45, 4.97), (x + 0.45, 5.03), (x, 5.03)], "#FFFFFF", ' opacity="0.9"'))
# sidewalks
for y0 in (4.15, 5.6):
    out.append(poly([(0, y0), (9.4, y0), (9.4, y0 + 0.25), (0, y0 + 0.25)], "#ECE9E2"))

items = []  # (depth, svg)

WALLS = [("#F1E6D3", "#E0D2BA"), ("#E9DCC8", "#D6C6AD"), ("#F4EDE1", "#E2D8C8"), ("#E6D5BD", "#D2BFA2")]
ROOFS = [("#8C8C94", "#74747C"), ("#9A8D82", "#7F7369"), ("#7D8A8E", "#66737A")]
TARGET = (3, 0)


def house(x0, y0, w, d, h, rh, wall, roof, gold=False):
    s = []
    wr, wl = wall
    rr, rl = roof
    # walls: +x face and +y face
    s.append(poly([(x0 + w, y0, 0), (x0 + w, y0 + d, 0), (x0 + w, y0 + d, h), (x0 + w, y0, h)], wr))
    s.append(poly([(x0, y0 + d, 0), (x0 + w, y0 + d, 0), (x0 + w, y0 + d, h), (x0, y0 + d, h)], wl))
    # windows and door on the +y face
    for i in range(int(w / 0.55)):
        wx = x0 + 0.25 + i * 0.55
        if wx + 0.25 > x0 + w - 0.15:
            break
        s.append(poly([(wx, y0 + d, h * 0.42), (wx + 0.24, y0 + d, h * 0.42), (wx + 0.24, y0 + d, h * 0.72),
                       (wx, y0 + d, h * 0.72)], "#5B6B7A", ' opacity="0.55"'))
    ym = y0 + d / 2
    # gable roof, ridge along x
    s.append(poly([(x0 - 0.05, y0 - 0.08, h), (x0 + w + 0.05, y0 - 0.08, h), (x0 + w + 0.05, ym, h + rh),
                   (x0 - 0.05, ym, h + rh)], rl))
    s.append(poly([(x0 - 0.05, ym, h + rh), (x0 + w + 0.05, ym, h + rh), (x0 + w + 0.05, y0 + d + 0.08, h),
                   (x0 - 0.05, y0 + d + 0.08, h)], rr))
    s.append(poly([(x0 + w, y0, h), (x0 + w, y0 + d, h), (x0 + w, ym, h + rh)], wr))
    return "".join(s)


def tree(x, y, r):
    bx, by = p(x, y, 0)
    tx, ty = p(x, y, 0.55 + r)
    g = random.choice(["#4F7752", "#5E8A5F", "#406849"])
    return (f'<ellipse cx="{bx + 5:.1f}" cy="{by + 2:.1f}" rx="{r * U * 0.9:.1f}" ry="{r * U * 0.45:.1f}" fill="#000" opacity="0.08"/>'
            f'<line x1="{bx:.1f}" y1="{by:.1f}" x2="{bx:.1f}" y2="{ty:.1f}" stroke="#6B5A47" stroke-width="2.4"/>'
            f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="{r * U:.1f}" fill="{g}"/>'
            f'<circle cx="{tx - r * U * 0.3:.1f}" cy="{ty - r * U * 0.3:.1f}" r="{r * U * 0.45:.1f}" fill="#fff" opacity="0.13"/>')


lots_x = [0.6, 2.85, 5.1, 7.35, 11.0]
for row, (y0, back) in enumerate([(2.4, 0.6), (6.1, 8.6)]):
    for i, x0 in enumerate(lots_x):
        w = random.choice([1.35, 1.5, 1.6])
        d = random.choice([1.2, 1.3])
        h = random.choice([0.62, 0.7, 0.8])
        gold = (i, row) == TARGET
        x = x0 + (0 if i < 4 else 0.4)
        yy = y0 if row == 0 else y0 + 0.2
        if gold:
            lot = [(x - 0.45, yy - 1.9), (x + w + 0.45, yy - 1.9), (x + w + 0.45, yy + d + 0.35), (x - 0.45, yy + d + 0.35)]
            items.append((0, poly(lot, "#F5B83D",  ' fill-opacity="0.28" stroke="#E7A21A" stroke-width="2.6" stroke-linejoin="round"')))
        items.append((x + w + yy + d, house(x, yy, w, d, h, 0.42,
                                            WALLS[(i + row) % 4], ROOFS[(i * 2 + row) % 3], gold)))
        if gold:
            px, py = p(x + w / 2, yy + d / 2, h + 1.6)
            bx, by = p(x + w / 2, yy + d / 2, h + 0.55)
            items.append((99, f'<line x1="{px:.1f}" y1="{py:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="#E7A21A" stroke-width="2"/>'
                              f'<circle cx="{px:.1f}" cy="{py:.1f}" r="11" fill="#F5B83D" stroke="#fff" stroke-width="3.5"/>'))
        for _ in range(2):
            tx = x + random.uniform(-0.2, w + 0.2)
            ty = back + random.uniform(-0.3, 0.5) if row == 0 else back + random.uniform(-0.2, 0.4)
            r = random.uniform(0.32, 0.5)
            items.append((tx + ty, tree(tx, ty, r)))
# street trees
for x in [1.9, 4.2, 6.4, 8.6, 12.2, 13.3]:
    for y in (3.95, 6.0):
        if random.random() < 0.6:
            items.append((x + y, tree(x, y, random.uniform(0.26, 0.34))))

items.sort(key=lambda t: t[0])
out += [s for _, s in items]

# the sun's path for the day, and the sun
a, b = p(-1.5, 9.0, 5.8), p(13.5, -2.0, 5.8)
mx, my = (a[0] + b[0]) / 2, min(a[1], b[1]) - 75
out.insert(0, f'<path d="M{a[0]:.1f},{a[1]:.1f} Q{mx:.1f},{my:.1f} {b[0]:.1f},{b[1]:.1f}" fill="none" '
              f'stroke="var(--sun-path)" stroke-width="2" stroke-dasharray="2 9" stroke-linecap="round"/>')
t = 0.32
sx = (1 - t) ** 2 * a[0] + 2 * (1 - t) * t * mx + t * t * b[0]
sy = (1 - t) ** 2 * a[1] + 2 * (1 - t) * t * my + t * t * b[1]
out.insert(1, f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="26" fill="#F5B83D" opacity="0.18"/>'
              f'<circle cx="{sx:.1f}" cy="{sy:.1f}" r="13" fill="#F5B83D"/>')

p(0, 0)
pad = 12
x0, y0 = min(BOX[0], sx - 26) - pad, min(BOX[1], sy - 26, my + (a[1] - my) / 2) - pad
vb = f"{x0:.0f} {y0:.0f} {BOX[2] - x0 + pad:.0f} {BOX[3] - y0 + pad:.0f}"
print(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" role="img" '
      'aria-label="An illustrated toy model of a city block, one house outlined in gold, the sun\'s path above">'
      + "".join(out) + "</svg>")
