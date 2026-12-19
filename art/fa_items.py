import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from art import *

OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/fa_items'
os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(7)


def save(c, name):
    c.finish().save(f'{OUT}/{name}.png')


def speckle(c, mask, colors, n, size=(0.6, 1.0), seed=1, style='dome'):
    r = np.random.default_rng(seed)
    ys, xs = np.where(mask)
    for _ in range(n):
        i = r.integers(0, len(xs))
        x, y = xs[i] + .5, ys[i] + .5
        rad = r.uniform(*size)
        c.shape(circle(x, y, rad) & mask, colors[r.integers(0, len(colors))], style, outline=False, inner_outline=False)


def bowl(c, col='#9e2a22', inner='#3a1410'):
    body = ellipse(16, 18, 13, 10) & (YY >= 18)
    c.shape(body, col, 'dome', spec=1.0, gloss=0.5)
    c.shape(rect(11, 27, 20, 28, r=1), '#6e1c16', 'bevel', bevel=1)          # foot
    c.shape(rect(4, 17, 27, 18), '#c9483a', 'flat', outline=False)            # rim highlight
    c.shape(rect(6, 21, 25, 21) & body, '#e8c060', 'flat', outline=False, inner_outline=False)  # gold line


def rice_mound(c, top=8):
    m = ellipse(16, 18, 12, 18 - top) & (YY < 18)
    c.shape(m, '#f4f2ea', 'dome', spec=0.4)
    speckle(c, m, ['#ffffff', '#dedad0'], 55, (0.5, 0.8), seed=2, style='flat')
    return m


def gohan():
    c = Canvas(); rice_mound(c, 7); bowl(c); save(c, 'gohan')


def natto_gohan():
    c = Canvas(); m = rice_mound(c, 7)
    top = ellipse(16, 14, 8, 4)
    speckle(c, top, ['#9a6020', '#7a4818', '#b07830'], 18, (1.0, 1.4), seed=4)
    for x, y in ((12, 12), (18, 13), (15, 11)):
        c.shape(line(x, y, x + 1.5, y - 1, 1.1), '#5cbf3a', 'flat', outline=False, inner_outline=False)
    c.tint(line(10, 14, 20, 12, 0.8), '#f0e8c8', 0.6)   # sticky strings
    bowl(c); save(c, 'natto_gohan')


def miso_soup():
    c = Canvas()
    bowl(c, '#2a2a2e', '#111')
    c.shape(ellipse(16, 17, 11, 3.2), '#b07a3e', 'flat', outline=False)
    c.tint(ellipse(14, 16.5, 6, 1.4), '#d8a868', 0.5)
    for x in (10, 17):
        c.shape(rect(x, 16, x + 2, 17), '#f4f0e0', 'bevel', bevel=1, outline=False)
    for x, y in ((13, 18), (21, 16.5), (8, 17)):
        c.shape(circle(x, y, 0.9), '#5cbf3a', 'flat', outline=False, inner_outline=False)
    c.shape(line(5, 17, 27, 17, 1.0) & ~ellipse(16, 17, 10.5, 2.8), '#4a4a50', 'flat', outline=False, inner_outline=False)
    save(c, 'miso_soup')


def cheese():
    c = Canvas()
    top = poly([(4, 14), (21, 6), (28, 12)])
    front = poly([(4, 14), (28, 12), (28, 24), (4, 26)])
    c.shape(front, '#f2c440', 'bevel', bevel=1.5, spec=0.6)
    c.shape(top, '#ffe07a', 'flat')
    for x, y, r in ((10, 19, 2), (18, 21, 1.5), (23, 16, 1.6), (14, 24, 1.1), (25, 21, 1)):
        c.shape(circle(x, y, r), '#c48a1a', 'bevel', bevel=1, outline=False)
    c.shape(ellipse(16, 10.5, 2, 1), '#d8a42a', 'flat', outline=False, inner_outline=False)
    save(c, 'cheese')


def butter():
    c = Canvas()
    c.shape(ellipse(16, 22, 14, 6), '#e8ecf2', 'dome', spec=0.6)                      # plate
    c.shape(ellipse(16, 22, 10, 3.6), '#d6dbe3', 'flat', outline=False)
    c.shape(poly([(7, 13), (21, 9), (26, 12), (26, 19), (12, 23), (7, 20)]), '#f7dc6a', 'bevel', bevel=2, spec=0.7)
    c.shape(poly([(7, 13), (21, 9), (26, 12), (12, 16)]), '#fff0a0', 'flat', outline=False)
    c.shade(poly([(12, 16), (26, 12), (26, 19), (12, 23)]), 0.88)
    c.shape(line(17, 13.5, 19, 19.5, 0.9), '#d8b84a', 'flat', outline=False, inner_outline=False)
    save(c, 'butter')


def bread_slice(c):
    crust = rect(4, 6, 27, 27, r=6) | ellipse(9, 8, 6, 5) | ellipse(22, 8, 6, 5)
    c.shape(crust, '#b8702e', 'bevel', bevel=2, spec=0.6)
    crumb = rect(6, 9, 25, 25, r=4) | ellipse(10, 10, 4, 3.4) | ellipse(21, 10, 4, 3.4)
    c.shape(crumb, '#f0d6a0', 'flat', outline=False, noise=0.05, seed=3)
    speckle(c, crumb, ['#e0c088', '#f8e6bc'], 25, (0.4, 0.7), seed=5, style='flat')
    return crumb


def butter_bread():
    c = Canvas(); bread_slice(c)
    c.shape(poly([(11, 13), (20, 12), (21, 19), (12, 20)]), '#ffe46a', 'bevel', bevel=1.5, spec=0.9, outline=False)
    c.tint(ellipse(16, 21, 6, 2), '#fff090', 0.5)
    save(c, 'butter_bread')


def pizza():
    c = Canvas()
    c.shape(circle(16, 16, 14), '#c8823a', 'bevel', bevel=2.2, spec=0.5)
    sauce = circle(16, 16, 11.5)
    c.shape(sauce, '#d8442a', 'flat', outline=False)
    ch = circle(16, 16, 11) & ~(circle(7, 13, 2) | circle(24, 20, 1.6) | circle(15, 26, 1.8))
    c.shape(ch, '#ffd860', 'flat', outline=False, noise=0.06, seed=4)
    for x, y in ((11, 10), (20, 9), (22, 17), (12, 19), (17, 22), (16, 14)):
        c.shape(circle(x, y, 2.2), '#b8282a', 'dome', outline=False, spec=0.8)
    for x, y in ((14, 9), (9, 16), (21, 23), (19, 13)):
        c.shape(ellipse(x, y, 1.6, 1), '#3c9a3a', 'dome', outline=False)
    for a in range(0, 180, 60):
        dx, dy = 13 * math.cos(math.radians(a)), 13 * math.sin(math.radians(a))
        c.shade(line(16 - dx, 16 - dy, 16 + dx, 16 + dy, 0.8), 0.75)
    save(c, 'pizza')


def natto():
    c = Canvas()
    c.shape(rect(3, 9, 28, 26, r=2), '#f2f2ee', 'bevel', bevel=2, spec=0.5)
    c.shape(rect(6, 12, 25, 23, r=1), '#d8d8d0', 'flat', outline=False)
    beans = rect(6, 12, 25, 23, r=1)
    speckle(c, beans, ['#a8682a', '#8a5420', '#c08038'], 34, (1.2, 1.6), seed=8)
    for i in range(4):
        x = 8 + i * 5
        c.tint(line(x, 13, x + 3, 22, 0.7), '#f4ecd0', 0.55)
    c.shape(rect(10, 4, 21, 8, r=1), '#e8e0c8', 'bevel', bevel=1)   # lid tab / sauce pack
    c.shape(rect(12, 5, 19, 7), '#c8302a', 'flat', outline=False)
    save(c, 'natto')


def soy_sauce():
    c = Canvas()
    body = rect(9, 11, 22, 28, r=3) | ellipse(15.5, 11, 6.5, 3)
    c.shape(body, '#3a1a10', 'cylv', gloss=1, spec=1.2)
    c.shape(rect(13, 4, 18, 9, r=1), '#2a120a', 'cylv')
    c.shape(rect(12, 2, 19, 5, r=1), '#d8322e', 'cylv', spec=1.0)
    c.shape(rect(10, 16, 21, 23, r=1), '#f2ecd8', 'flat', outline=False)
    c.shape(rect(13, 17, 18, 22), '#c8302a', 'flat', outline=False, inner_outline=False)
    c.tint(rect(11, 12, 11, 26), '#ffffff', 0.35)
    save(c, 'soy_sauce')


def miso():
    c = Canvas()
    tub = rect(5, 11, 26, 27, r=2)
    c.shape(tub, '#a8763c', 'cylv', noise=0.05, seed=2)
    for y in (13, 24):
        c.shape(rect(5, y, 26, y + 1), '#6b4420', 'cylv', outline=False)
    c.shape(ellipse(15.5, 11, 10.5, 3.5), '#8a5426', 'flat', outline=False)
    paste = ellipse(15.5, 10.5, 9, 2.8) | ellipse(15.5, 9, 5, 2.5)
    c.shape(paste, '#b8782e', 'dome', outline=False, noise=0.05, seed=4)
    save(c, 'miso')


def sashimi():
    c = Canvas()
    c.shape(ellipse(16, 22, 14, 6), '#e8ecf2', 'dome', spec=0.5)                     # plate
    c.shape(poly([(4, 20), (10, 12), (17, 14), (12, 22)]), '#4fae3e', 'dome', spec=0.4)   # shiso leaf
    c.shape(ellipse(24, 20, 4, 2.5), '#f4f4f0', 'dome', outline=False)                # daikon
    for i, col in enumerate(('#e2404a', '#f27a52', '#e2404a', '#f27a52')):
        x = 8 + i * 5
        m = poly([(x - 3, 20), (x + 2, 9), (x + 8, 10), (x + 4, 21)])
        c.shape(m, col, 'dome', gloss=0.8, spec=1.1)
        for k in (0.35, 0.7):
            c.tint(line(x - 3 + 5 * k + 0.5, 20 - 11 * k, x + 4 + 4 * k - 0.5, 21 - 11 * k, 0.6), '#ffffff', 0.45)
    save(c, 'sashimi')


def sushi():
    c = Canvas()
    for ox in (0, 11):
        rice = rect(4 + ox, 17, 16 + ox, 25, r=3)
        c.shape(rice, '#f4f2ea', 'dome', spec=0.3)
        speckle(c, rice, ['#ffffff', '#dad6cc'], 14, (0.5, 0.7), seed=ox + 1, style='flat')
        fish = rect(3 + ox, 12, 17 + ox, 18, r=3)
        c.shape(fish, '#f47a44', 'dome', gloss=0.8, spec=1.1)
        for k in range(3):
            c.tint(line(6 + ox + k * 4, 13, 8 + ox + k * 4, 17, 0.8), '#ffd0b0', 0.6)
    save(c, 'sushi')


def strawberry():
    c = Canvas()
    berry = poly([(5, 12), (10, 8), (22, 8), (27, 12), (25, 20), (18, 28), (14, 28), (7, 20)])
    c.shape(berry, '#e2242c', 'dome', gloss=0.8, spec=1.2)
    for y in range(12, 27, 3):
        for x in range(8 + (y % 2) * 2, 26, 4):
            if berry[y, x]:
                c.shape(ellipse(x + .5, y + .5, 0.6, 0.9), '#ffe27a', 'flat', outline=False, inner_outline=False)
    leaves = poly([(9, 9), (12, 4), (14, 8), (16, 3), (18, 8), (21, 4), (23, 9), (16, 11)])
    c.shape(leaves, '#3caa3a', 'bevel', bevel=1.2)
    c.shape(rect(15, 1, 16, 4), '#2a7a2a', 'flat')
    save(c, 'strawberry')


def tomato():
    c = Canvas()
    c.shape(ellipse(16, 18, 12.5, 11), '#e2342a', 'dome', gloss=1, spec=1.3)
    for a in range(0, 360, 72):
        x, y = 16 + 6 * math.cos(math.radians(a)), 9 + 3 * math.sin(math.radians(a))
        c.shape(line(16, 9, x, y, 1.8), '#3caa3a', 'flat')
    c.shape(rect(15, 4, 16, 8), '#2a7a2a', 'flat')
    c.shade(line(16, 10, 16, 26, 0.8), 0.85)
    save(c, 'tomato')


def corn_ear(c, kernel='#f6c834', husk=True, burnt=False):
    if husk:
        c.shape(poly([(9, 30), (6, 18), (10, 9), (14, 24)]), '#6cb04a', 'dome')
        c.shape(poly([(23, 30), (26, 18), (22, 9), (18, 24)]), '#5a9a3c', 'dome')
    ear = ellipse(16, 15, 6, 12)
    c.shape(ear, kernel, 'cylv', spec=0.6)
    for y in range(5, 27, 2):
        for x in range(11 + (y % 4 == 1), 22, 2):
            if ear[y, x]:
                c.shape(pix([(x, y)]), '#fff0a0' if not burnt else '#f0c060', 'flat', outline=False, inner_outline=False)
    if burnt:
        r = np.random.default_rng(3)
        for _ in range(12):
            x, y = r.integers(11, 21), r.integers(5, 26)
            c.shape(ellipse(x, y, 1.2, 0.8) & ear, '#5a3010', 'flat', outline=False, inner_outline=False)
    if husk:
        c.shape(poly([(12, 30), (14, 22), (17, 22), (20, 30)]), '#4a8a34', 'dome')


def corn():
    c = Canvas(); corn_ear(c); save(c, 'corn')


def grilled_corn():
    c = Canvas()
    c.shape(line(16, 24, 16, 31, 2.2), '#c8a060', 'cylv')
    corn_ear(c, '#e8a83a', husk=False, burnt=True)
    save(c, 'grilled_corn')


def seeds(name, cols, n, size, seed, pile=False):
    c = Canvas()
    r = np.random.default_rng(seed)
    pts = []
    tries = 0
    while len(pts) < n and tries < 20000:
        tries += 1
        x, y = r.uniform(5, 27), r.uniform(8, 27)
        if (x - 16) ** 2 / 121 + (y - 18) ** 2 / 81 > 1:
            continue
        if all((x - a) ** 2 + (y - b) ** 2 > (size[1] * 2.05) ** 2 for a, b in pts):
            pts.append((x, y))
    pts.sort(key=lambda p: p[1])
    for x, y in pts:
        rx = r.uniform(*size); ry = rx * r.uniform(0.7, 0.9)
        c.shape(ellipse(x, y, rx, ry), cols[r.integers(0, len(cols))], 'dome', spec=0.8)
    save(c, name)


def rice():
    c = Canvas()
    r = np.random.default_rng(11)
    pile = ellipse(16, 20, 12, 8)
    c.shape(pile, '#ece8da', 'dome', spec=0.3)
    for _ in range(70):
        x, y = r.uniform(5, 27), r.uniform(12, 28)
        if pile[int(y), int(x)]:
            a = r.uniform(0, math.pi)
            c.shape(line(x - math.cos(a), y - math.sin(a), x + math.cos(a), y + math.sin(a), 1.1) & pile, ['#ffffff', '#f4f0e4', '#d8d2c0'][r.integers(0, 3)], 'flat', outline=False, inner_outline=False)
    save(c, 'rice')


def rice_seedling():
    c = Canvas()
    c.shape(ellipse(16, 26, 9, 4), '#6b4a2a', 'dome', noise=0.08, seed=3)
    for x0, top, col in ((12, 5, '#5cbf3a'), (15, 3, '#4aa83a'), (18, 6, '#6cd04a'), (21, 8, '#4aa83a'), (10, 9, '#6cd04a')):
        c.shape(line(16, 25, x0, top, 1.6), col, 'cylv', spec=0.5)
    c.shape(rect(12, 20, 20, 21), '#c8b070', 'flat')   # straw tie
    save(c, 'rice_seedling')


def fertilizer():
    c = Canvas()
    sack = poly([(8, 8), (24, 8), (27, 26), (22, 29), (10, 29), (5, 26)])
    c.shape(sack, '#b8925a', 'dome', noise=0.07, seed=5)
    c.shape(poly([(10, 4), (22, 4), (24, 9), (8, 9)]), '#a07c48', 'bevel', bevel=1.2)
    c.shape(rect(9, 8, 23, 9), '#6b4a2a', 'flat')
    leaf = poly([(11, 23), (11, 17), (15, 13), (22, 12), (21, 18), (16, 22)])
    c.shape(leaf, '#4cb83e', 'dome')
    c.shape(line(12, 22, 20, 14, 0.9), '#2a7a2a', 'flat', outline=False, inner_outline=False)
    save(c, 'fertilizer')


def can(name, full):
    c = Canvas()
    body = rect(6, 7, 25, 28, r=2)
    c.shape(body, '#c83a32' if full else '#8a8f9a', 'bevel', bevel=2.5, spec=0.9)
    c.shape(rect(9, 3, 17, 7, r=1) & ~rect(11, 4, 15, 6), '#3a3e47', 'bevel', bevel=1)   # handle
    c.shape(rect(20, 3, 24, 7, r=1), '#3a3e47', 'cylv')                                    # spout
    c.shade(line(9, 10, 22, 25, 1.4) | line(22, 10, 9, 25, 1.4), 0.78)
    if full:
        c.shape(rect(10, 13, 21, 22, r=1.5), '#f2e8c8', 'flat', outline=False)
        drop = circle(15.5, 19, 2.6) | poly([(15.5, 13.5), (13.2, 18), (17.8, 18)])
        c.shape(drop, '#a8d830', 'dome', outline=False)
    else:
        c.shape(rect(10, 13, 21, 22, r=1.5), '#6e7380', 'bevel', bevel=1, outline=False)
    save(c, name)


def plow():
    c = Canvas()
    c.shape(rect(3, 6, 28, 10, r=1), '#c8302c', 'cylh', spec=1.0)          # beam
    for x in (6, 13, 20):
        c.shape(rect(x + 1, 10, x + 3, 18), '#3a3e47', 'cylv')
        c.shape(poly([(x - 1, 18), (x + 6, 18), (x + 4, 27), (x + 1, 25)]), '#b8bdc8', 'bevel', bevel=1.5, gloss=1, spec=1.3)
    save(c, 'plow')


def seeder():
    c = Canvas()
    c.shape(poly([(4, 5), (27, 5), (24, 16), (7, 16)]), '#2f6ad8', 'bevel', bevel=2, spec=0.9)
    c.shape(rect(4, 5, 27, 7), '#4a86f0', 'flat', outline=False)
    c.shape(rect(9, 9, 22, 12, r=1), '#e8c050', 'flat', outline=False)
    for x in (7, 12, 17, 22):
        c.shape(rect(x, 16, x + 2, 25), '#3a3e47', 'cylv')
        c.shape(circle(x + 1.5, 27, 1.5), '#c8a050', 'dome', spec=0.9)
    save(c, 'seeder')


def harvester():
    c = Canvas()
    c.shape(rect(3, 8, 28, 22, r=2), '#e0b030', 'bevel', bevel=2, spec=0.9)
    c.shape(circle(16, 15, 6), '#c8302c', 'bevel', bevel=1.5, outline=False)
    for a in range(0, 360, 45):
        x, y = 16 + 5.5 * math.cos(math.radians(a)), 15 + 5.5 * math.sin(math.radians(a))
        c.shape(line(16, 15, x, y, 1.2), '#7a1a18', 'flat', outline=False, inner_outline=False)
    c.shape(circle(16, 15, 1.6), '#3a3e47', 'dome', outline=False)
    for x in range(4, 28, 3):
        c.shape(poly([(x, 22), (x + 2, 22), (x + 1, 28)]), '#b8bdc8', 'bevel', bevel=1, spec=1.0)
    save(c, 'harvester')


def spreader():
    c = Canvas()
    c.shape(poly([(5, 4), (26, 4), (21, 15), (10, 15)]), '#3caa3a', 'bevel', bevel=2, spec=0.8)
    c.shape(rect(5, 4, 26, 6), '#5cd04a', 'flat', outline=False)
    c.shape(rect(14, 15, 17, 20), '#3a3e47', 'cylv')
    c.shape(ellipse(15.5, 22, 10, 3), '#b8bdc8', 'dome', spec=1.2)
    for a in (0, 60, 120):
        dx, dy = 9 * math.cos(math.radians(a)), 2.6 * math.sin(math.radians(a))
        c.shape(line(15.5 - dx, 22 - dy, 15.5 + dx, 22 + dy, 1), '#6e7380', 'flat', outline=False, inner_outline=False)
    r = np.random.default_rng(4)
    for _ in range(8):
        c.shape(circle(r.uniform(4, 28), r.uniform(25, 30), 0.8), '#f0e8d8', 'flat', outline=False)
    save(c, 'spreader')


def tractor():
    c = Canvas()
    c.shape(rect(10, 4, 20, 13, r=1) & ~rect(12, 6, 18, 11), '#3a3e47', 'bevel', bevel=1)    # cab frame
    c.shape(rect(12, 6, 18, 11), '#9fd8e6', 'flat', outline=False)
    c.tint(line(12, 10, 16, 6, 1), '#ffffff', 0.5)
    c.shape(rect(5, 13, 25, 20, r=2) | rect(18, 11, 28, 18, r=1), '#d8322e', 'bevel', bevel=2, spec=1.0)   # body + hood
    c.shape(rect(24, 6, 25, 11), '#3a3e47', 'cylv')                                              # exhaust
    for x in range(20, 27, 2):
        c.shape(rect(x, 13, x, 16), '#8a1c18', 'flat', outline=False, inner_outline=False)
    c.shape(circle(9, 23, 7), '#26282c', 'bevel', bevel=2.5)                                    # rear wheel
    c.shape(circle(9, 23, 3.2), '#e0b030', 'dome', outline=False, spec=1.0)
    c.shape(circle(24, 25, 4.5), '#26282c', 'bevel', bevel=2)                                   # front wheel
    c.shape(circle(24, 25, 2), '#e0b030', 'dome', outline=False, spec=1.0)
    for a in range(0, 360, 30):
        x, y = 9 + 6.3 * math.cos(math.radians(a)), 23 + 6.3 * math.sin(math.radians(a))
        c.shape(circle(x, y, 0.7), '#4a4e56', 'flat', outline=False, inner_outline=False)
    save(c, 'tractor')


gohan(); natto_gohan(); miso_soup(); cheese(); butter(); butter_bread(); pizza(); natto(); soy_sauce(); miso()
sashimi(); sushi(); strawberry(); tomato(); corn(); grilled_corn(); rice(); rice_seedling(); fertilizer()
can('can_empty', False); can('can_biofuel', True); plow(); seeder(); harvester(); spreader(); tractor()
def pile(name, pts, shape_fn, cols, seed):
    c = Canvas()
    r = np.random.default_rng(seed)
    for i, (x, y) in enumerate(sorted(pts, key=lambda p: p[1])):
        c.shape(shape_fn(x, y, r), cols[i % len(cols)], 'dome', spec=0.9)
    save(c, name)


PTS7 = [(10, 13), (17, 11), (23, 14), (8, 20), (15, 18), (22, 21), (14, 25)]
PTS9 = [(9, 10), (16, 8), (23, 11), (7, 17), (14, 15), (21, 17), (10, 23), (17, 22), (24, 24)]
pile('corn_seeds', PTS9, lambda x, y, r: rect(x - 2, y - 2.5, x + 2, y + 2, r=1.8), ['#f6c834', '#e8b028', '#ffd84a'], 1)
pile('tomato_seeds', PTS9, lambda x, y, r: ellipse(x, y, 2.4, 1.8) | circle(x - 1.8, y, 1.2), ['#eadfae', '#d8c890', '#f2e8bc'], 2)
pile('soybean', PTS7, lambda x, y, r: ellipse(x, y, 3.8, 3.1), ['#e6d498', '#d8c47e', '#eadca8'], 3)
pile('roasted_soybean', PTS7, lambda x, y, r: ellipse(x, y, 3.8, 3.1), ['#9a5a24', '#7a4418', '#b06a2c'], 4)
print('done')
