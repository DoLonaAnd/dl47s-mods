import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from art import *
import rp_blocks_lib as L

OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/fa_blocks'
os.makedirs(OUT, exist_ok=True)


def save(c, name, outline=True):
    (c.finish() if outline else c).save(f'{OUT}/{name}.png')


def planks(col='#a8743c', seed=1):
    c = Canvas()
    for i in range(4):
        y0 = i * 8
        c.shape(rect(0, y0, 31, y0 + 7), col, 'bevel', bevel=1.5, noise=0.06, seed=seed + i, spec=0.3)
        r = np.random.default_rng(seed + i)
        for _ in range(3):
            x = r.uniform(2, 28)
            c.shade(line(x - 4, y0 + 3 + r.uniform(-1, 1), x + 4, y0 + 3 + r.uniform(-1, 1), 0.8), 0.82)
        c.shape(circle(2.5 + (i % 2) * 26, y0 + 4, 0.9), '#4a4e56', 'dome', outline=False, inner_outline=False)
    return c


# ---------------------------------------------------------------- liquid
for name, seed in (('biofuel_still', 3), ('biofuel_flow', 4)):
    c = Canvas()
    c.shape(rect(0, 0, 31, 31), '#c8b030', 'flat', noise=0.07, seed=seed, outline=False)
    r = np.random.default_rng(seed)
    for _ in range(16):
        x, y = r.uniform(0, 32, 2)
        c.tint(ellipse(x, y, r.uniform(2, 6), r.uniform(0.8, 1.6)), '#f0e070' if r.random() < 0.6 else '#8a9a20', 0.45)
    c.save(f'{OUT}/{name}.png')

# ---------------------------------------------------------------- feeder (wooden trough)
c = planks(seed=2)
c.shape(rect(3, 4, 28, 7, r=1), '#3a3e47', 'bevel', bevel=1)
c.shape(rect(4, 5, 27, 6), '#e0c060', 'flat', outline=False, noise=0.1, seed=3)
save(c, 'feeder_side')
c = planks('#8a5a2a', seed=5)
c.shape(rect(3, 3, 28, 28, r=2), '#4a3018', 'bevel', bevel=1.5, outline=False)
hay = rect(5, 5, 26, 26, r=2)
c.shape(hay, '#e0c050', 'dome', noise=0.08, seed=4, outline=False)
r = np.random.default_rng(9)
for _ in range(40):
    x, y = r.uniform(5, 27, 2); a = r.uniform(0, math.pi)
    c.shape(line(x, y, x + 3 * math.cos(a), y + 3 * math.sin(a), 0.8) & hay, ['#f8e080', '#b8902a', '#f0d060'][r.integers(0, 3)], 'flat', outline=False, inner_outline=False)
save(c, 'feeder_top')

# ---------------------------------------------------------------- butcher
c = L.casing('#7a7f8a', seed=60)
L.screen(c, 6, 6, 25, 20, col='#1a1d22')
cleaver = rect(9, 9, 20, 15, r=1) | poly([(20, 9), (22, 10), (22, 15), (20, 15)])
c.shape(cleaver, '#d8dde6', 'bevel', bevel=1.5, gloss=1, spec=1.3, outline=False)
c.shape(circle(11.5, 11, 0.9), '#5a5f6a', 'flat', outline=False, inner_outline=False)
c.shape(rect(21, 11, 25, 13, r=1), '#6b4a2a', 'cylh', outline=False)
c.shape(rect(3, 23, 28, 24), '#e4b23a', 'flat', outline=False)
c.shape(rect(6, 26, 9, 27), '#d8322e', 'flat', emissive=True, outline=False)
save(c, 'butcher_side')
c = L.casing('#7a7f8a', seed=61)
c.shape(rect(5, 5, 26, 26, r=1), '#1a1d22', 'bevel', bevel=1, outline=False)
for y in range(7, 25, 4):
    for x in range(7, 25, 4):
        c.shape(rect(x, y, x + 1, y + 1), '#5c616c', 'bevel', bevel=1, outline=False)
c.shape(rect(5, 26, 26, 26), '#e4b23a', 'flat', outline=False)
save(c, 'butcher_top')

# ---------------------------------------------------------------- refinery
c = L.casing('#8a9080', seed=62)
c.shape(rect(8, 4, 23, 27, r=3), '#30343c', 'bevel', bevel=1.2, outline=False)
c.shape(rect(9, 5, 22, 26, r=2.5), '#3a3a20', 'flat', outline=False)
c.shape(rect(9, 13, 22, 26, r=2.5), '#d8c030', 'cylv', outline=False, spec=1.0)
for x, y in ((12, 18), (17, 22), (19, 16), (14, 24)):
    c.shape(circle(x, y, 0.9), '#fff4a0', 'dome', emissive=True, outline=False, inner_outline=False)
c.tint(rect(10, 6, 10, 25), '#ffffff', 0.35)
for y in (9, 16, 23):
    c.shape(rect(23, y, 26, y + 1), '#3a3e47', 'flat', outline=False)
save(c, 'refinery_side')
c = L.casing('#8a9080', seed=63)
c.shape(circle(16, 16, 10), '#30343c', 'bevel', bevel=1.5, outline=False)
c.shape(circle(16, 16, 7.5), '#9aa0aa', 'dome', outline=False, spec=1.1)
for a in range(0, 360, 60):
    x, y = 16 + 5.2 * math.cos(math.radians(a)), 16 + 5.2 * math.sin(math.radians(a))
    c.shape(circle(x, y, 0.9), '#30343c', 'flat', outline=False, inner_outline=False)
c.shape(circle(16, 16, 2.2), '#d8c030', 'dome', outline=False)
save(c, 'refinery_top')

# ---------------------------------------------------------------- fuel station
c = Canvas()
c.shape(rect(0, 0, 31, 31), '#c8302c', 'bevel', bevel=2.5, noise=0.03, seed=64, spec=0.7)
c.shape(rect(5, 4, 26, 13, r=1), '#20242a', 'bevel', bevel=1.2, outline=False)
c.shape(rect(6, 5, 25, 12), '#1a3a2a', 'flat', outline=False)
c.shape(rect(7, 7, 20, 8), '#4ef08a', 'flat', emissive=True, outline=False)
c.shape(rect(7, 10, 15, 10), '#4ef08a', 'flat', emissive=True, outline=False)
c.shape(rect(5, 16, 14, 26, r=1), '#e8ecf2', 'bevel', bevel=1.2, outline=False)
bolt = poly([(11, 17), (7, 22), (9.5, 22), (8, 26), (12.5, 20.5), (10, 20.5), (12, 17)])
c.shape(bolt, '#ffd23a', 'bevel', bevel=1, outline=False)
c.shape(rect(19, 15, 25, 27, r=1.5), '#26282c', 'bevel', bevel=1.5, outline=False)       # nozzle holster
c.shape(rect(20, 16, 24, 21, r=1), '#e4b23a', 'bevel', bevel=1, outline=False)
c.shape(line(22, 21, 22, 27, 1.6), '#3a3e47', 'cylv', outline=False)
save(c, 'fuel_station_side')
c = Canvas()
c.shape(rect(0, 0, 31, 31), '#c8302c', 'bevel', bevel=2.5, noise=0.03, seed=65, spec=0.7)
c.shape(rect(6, 6, 25, 25, r=3), '#e8ecf2', 'bevel', bevel=2, outline=False)
c.shape(circle(16, 16, 5), '#e4b23a', 'dome', outline=False)
c.shape(poly([(16.5, 12), (13, 17), (15.5, 17), (14.5, 21), (19, 15.5), (16.5, 15.5), (18, 12)]), '#c8302c', 'flat', outline=False)
save(c, 'fuel_station_top')

# ---------------------------------------------------------------- silo (corrugated)
c = Canvas()
for x in range(0, 32, 4):
    c.shape(rect(x, 0, x + 3, 31), '#b8bec8', 'cylv', noise=0.04, seed=x, spec=0.8, outline=False)
c.shape(rect(0, 0, 31, 4), '#c8302c', 'bevel', bevel=1.5)
c.shape(rect(0, 27, 31, 31), '#8a8f9a', 'bevel', bevel=1.5)
c.shape(rect(10, 10, 21, 24, r=1), '#5c616c', 'bevel', bevel=1.5, outline=False)        # hatch
c.shape(rect(12, 12, 19, 18), '#3a3e47', 'flat', outline=False)
c.shape(rect(13, 13, 18, 17), '#e0c060', 'flat', outline=False)                        # fill gauge
c.shape(rect(18, 20, 19, 21), '#e8ecf2', 'dome', outline=False)
save(c, 'silo_side')
c = Canvas()
c.shape(rect(0, 0, 31, 31), '#8a8f9a', 'bevel', bevel=2, noise=0.04, seed=66)
c.shape(circle(16, 16, 13), '#b8bec8', 'dome', outline=False, spec=1.0)
for a in range(0, 360, 30):
    x, y = 16 + 12 * math.cos(math.radians(a)), 16 + 12 * math.sin(math.radians(a))
    c.shade(line(16, 16, x, y, 0.8), 0.82)
c.shape(circle(16, 16, 4), '#c8302c', 'dome', outline=False, spec=1.0)
save(c, 'silo_top')

# ---------------------------------------------------------------- sprinkler (model uses UV 4..12 of 16 -> 8..24)
c = Canvas()
c.shape(rect(0, 0, 31, 31), '#3a6ac8', 'bevel', bevel=1.5, noise=0.03, seed=67, spec=0.8)
c.shape(rect(8, 12, 23, 31), '#8a8f9a', 'cylv', spec=1.0, outline=False)
c.shape(rect(8, 12, 23, 14), '#3a6ac8', 'bevel', bevel=1, outline=False)
c.shape(rect(8, 22, 23, 23), '#5c616c', 'flat', outline=False)
for x in (12, 19):
    c.shape(circle(x, 18, 1.2), '#20242a', 'flat', outline=False)
save(c, 'sprinkler_side')
c = Canvas()
c.shape(rect(0, 0, 31, 31), '#8a8f9a', 'bevel', bevel=1.5, noise=0.03, seed=68)
c.shape(circle(16, 16, 7.5), '#3a6ac8', 'dome', outline=False, spec=1.0)
c.shape(circle(16, 16, 3.5), '#c9ccd4', 'dome', outline=False, spec=1.2)
for a in range(0, 360, 90):
    x, y = 16 + 6 * math.cos(math.radians(a + 45)), 16 + 6 * math.sin(math.radians(a + 45))
    c.shape(circle(x, y, 0.9), '#9fe0ff', 'flat', emissive=True, outline=False, inner_outline=False)
save(c, 'sprinkler_top')

# ---------------------------------------------------------------- scarecrow (cross model)
c = Canvas()
c.shape(rect(15, 14, 16, 31), '#7a5028', 'cylv')                                   # post
c.shape(rect(3, 15, 28, 16), '#7a5028', 'cylh')                                    # arms
c.shape(poly([(9, 14), (22, 14), (21, 25), (10, 25)]), '#3a6ac8', 'bevel', bevel=1.5, noise=0.05, seed=2)   # shirt
c.shape(rect(9, 17, 22, 18), '#c8302c', 'flat', outline=False)
for x in (3, 26):
    c.shape(rect(x, 14, x + 3, 17), '#e0c050', 'bevel', bevel=1)                   # straw hands
c.shape(circle(15.5, 9, 4.6), '#e8902a', 'dome', spec=0.6)                          # pumpkin head
c.shape(pix([(13, 8), (17, 8), (14, 11), (15, 11), (16, 11)]), '#3a1a08', 'flat', outline=False, inner_outline=False)
c.shape(rect(8, 4, 23, 5) | rect(11, 1, 20, 4, r=1), '#d8b850', 'bevel', bevel=1)   # hat
c.shape(rect(11, 3, 20, 3), '#c8302c', 'flat', outline=False)
save(c, 'scarecrow')


# ---------------------------------------------------------------- crops (cross models, 4 stages)
def leaf(c, x0, y0, x1, y1, w, col):
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    dx, dy = y1 - y0, -(x1 - x0)
    n = math.hypot(dx, dy) or 1
    dx, dy = dx / n * w, dy / n * w
    c.shape(poly([(x0, y0), (mx + dx, my + dy), (x1, y1), (mx - dx * 0.3, my - dy * 0.3)]), col, 'dome', spec=0.4)


def soil_fade(c):
    pass


def rice_stage(s):
    c = Canvas()
    h = [6, 12, 20, 24][s]
    r = np.random.default_rng(20 + s)
    for x in (4, 9, 14, 19, 24, 28):
        for k in range(3):
            xx = x + r.uniform(-1.5, 1.5)
            top = 31 - h * r.uniform(0.75, 1.0)
            c.shape(line(xx, 31, xx + r.uniform(-3, 3), top, 1.3), ['#5cbf3a', '#4aa83a', '#6cd04a'][k], 'cylv', outline=False)
    if s == 3:
        for x in (4, 9, 14, 19, 24, 28):
            xx = x + r.uniform(-1, 1)
            for k in range(5):
                c.shape(ellipse(xx + 1.2 * k, 7 + k * 1.6, 1.0, 1.4), '#e8c45a', 'dome', outline=False)
    if s == 2:
        for x in (6, 16, 26):
            c.shape(ellipse(x, 11, 1, 2), '#c8d870', 'dome', outline=False)
    return c


def corn_stage(s):
    c = Canvas()
    h = [7, 14, 24, 30][s]
    for x in (8, 23):
        c.shape(rect(x, 31 - h, x + 1.5, 31), '#4a9a34', 'cylv')
        for k in range(max(1, h // 6)):
            y = 30 - k * 6
            leaf(c, x + 1, y, x + 9 - (k % 2) * 17, y - 4, 3.0, '#5cbf3a' if k % 2 else '#6cd04a')
        if s == 3:
            c.shape(ellipse(x + 3.5, 15, 2.6, 5), '#f6c834', 'cylv', spec=0.7)
            c.shape(poly([(x + 1.5, 20), (x + 5.5, 20), (x + 4, 12)]), '#6cb04a', 'dome')
            c.shape(line(x + 0.7, 1, x + 0.7, 4, 1.2) | line(x + 0.7, 2, x - 2, 0.5, 0.9) | line(x + 0.7, 2, x + 3.5, 0.5, 0.9), '#d8b850', 'flat')
        elif s == 2:
            c.shape(line(x + 0.7, 31 - h, x + 0.7, 31 - h - 2, 1.0), '#c8d870', 'flat')
    return c


def tomato_stage(s):
    c = Canvas()
    h = [10, 16, 24, 28][s]
    if s >= 1:
        c.shape(rect(15, 31 - h - 1, 16, 31), '#a87a4a', 'cylv')       # stake
    for x0 in (8, 22) if s >= 1 else (16,):
        for k in range(max(1, h // 5)):
            y = 30 - k * 5
            leaf(c, x0, y, x0 + (6 if k % 2 else -6), y - 3, 2.8, '#4caa3a' if k % 2 else '#5cbf3a')
        c.shape(line(x0, 31, x0 + (1 if x0 < 16 else -1) * 2, 31 - h, 1.2), '#3a8a2a', 'flat', outline=False)
    if s == 2:
        for x, y in ((7, 18), (23, 14), (11, 10)):
            c.shape(circle(x, y, 1.8), '#7ac84a', 'dome', outline=False)
    if s == 3:
        for x, y in ((7, 18), (23, 14), (11, 9), (21, 22), (9, 25)):
            c.shape(circle(x, y, 2.6), '#e2342a', 'dome', gloss=1, spec=1.2)
            c.shape(pix([(int(x), int(y - 3))]), '#2a7a2a', 'flat', outline=False, inner_outline=False)
    return c


def soybean_stage(s):
    c = Canvas()
    h = [9, 13, 18, 20][s]
    def trifoliate(x, y, sc, col):
        for dx, dy in ((-3, 0), (3, 0), (0, -3.5)):
            c.shape(ellipse(x + dx * sc, y + dy * sc, 2.4 * sc, 1.7 * sc), col, 'dome', spec=0.4)
    for x in (7, 16, 25):
        c.shape(line(x, 31, x, 31 - h, 1.1), '#5a9a3a', 'flat', outline=False)
        n = max(1, h // 6)
        for k in range(n):
            trifoliate(x + (2 if k % 2 else -2), 31 - h + k * 6 + 2, 0.8 + 0.2 * (s > 1), ['#5cbf3a', '#4aa83a'][k % 2] if s < 3 else ['#a8a83a', '#8a9a34'][k % 2])
        if s == 3:
            for k in range(3):
                c.shape(ellipse(x + 3, 31 - h + 6 + k * 4, 1.2, 2.4), '#c8b060', 'dome', outline=True)
    return c


def strawberry_stage(s):
    c = Canvas()
    r = np.random.default_rng(40 + s)
    n = [4, 7, 10, 10][s]
    size = [2.2, 2.6, 2.9, 2.9][s]
    base = 31
    for i in range(n):
        x = 16 + r.uniform(-11, 11) * (0.6 if s == 0 else 1)
        y = base - r.uniform(3, [6, 12, 16, 16][s])
        c.shape(line(16, 31, x, y, 1), '#3a8a2a', 'flat', outline=False, inner_outline=False)
        for dx in (-1.5, 1.5, 0):
            c.shape(ellipse(x + dx * size * 0.6, y - (1.2 if dx == 0 else 0) * size * 0.6, size, size * 0.75), ['#4caa3a', '#5cbf3a', '#3c9a34'][i % 3], 'dome', spec=0.4)
    if s == 2:
        for _ in range(4):
            x, y = r.uniform(6, 26), r.uniform(18, 27)
            c.shape(circle(x, y, 1.6), '#ffffff', 'dome', outline=False)
            c.shape(pix([(int(x), int(y))]), '#f6c834', 'flat', outline=False, inner_outline=False)
        for _ in range(2):
            c.shape(ellipse(r.uniform(8, 24), r.uniform(22, 28), 1.4, 1.8), '#b8d860', 'dome')
    if s == 3:
        for _ in range(7):
            x, y = r.uniform(6, 26), r.uniform(17, 28)
            c.shape(poly([(x - 2, y - 1.5), (x + 2, y - 1.5), (x + 1.2, y + 1.6), (x, y + 2.6), (x - 1.2, y + 1.6)]), '#e2242c', 'dome', gloss=1, spec=1.2)
            c.shape(pix([(int(x - 1), int(y - 2)), (int(x), int(y - 2)), (int(x + 1), int(y - 2))]), '#3caa3a', 'flat', outline=False, inner_outline=False)
    return c


for s in range(4):
    save(rice_stage(s), f'rice_stage_{s}')
    save(corn_stage(s), f'corn_stage_{s}')
    save(tomato_stage(s), f'tomato_stage_{s}')
    save(soybean_stage(s), f'soybean_stage_{s}')
    save(strawberry_stage(s), f'strawberry_stage_{s}')
print('done')
