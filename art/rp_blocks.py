import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from art import *

OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/rp_blocks'
os.makedirs(OUT, exist_ok=True)
STEEL = '#8a8f9a'; DARKSTEEL = '#5c616c'; RED = '#d8322e'; CYAN = '#46dcf0'


def save(c, name):
    c.finish().save(f'{OUT}/{name}.png')


def casing(col=STEEL, seed=1, inner=True, rivets=True):
    c = Canvas()
    c.shape(rect(0, 0, 31, 31), col, 'bevel', bevel=2.5, noise=0.035, seed=seed, spec=0.5)
    if inner:
        c.shape(rect(3, 3, 28, 28), col, 'flat', noise=0.03, seed=seed + 1, outline=False)
        c.shade(rect(3, 3, 28, 3) | rect(3, 3, 3, 28), 0.72)        # recess shadow top/left
        c.shade(rect(3, 28, 28, 28) | rect(28, 3, 28, 28), 1.12)
    if rivets:
        for x, y in ((1.8, 1.8), (30.2, 1.8), (1.8, 30.2), (30.2, 30.2)):
            c.shape(circle(x, y, 1.2), '#c3c7cf', 'dome', outline=False, spec=1.2, inner_outline=False)
    return c


def screen(c, x0, y0, x1, y1, col='#12161c'):
    c.shape(rect(x0 - 1, y0 - 1, x1 + 1, y1 + 1, r=1), '#30343c', 'bevel', bevel=1.2, outline=False)
    c.shape(rect(x0, y0, x1, y1), col, 'flat', outline=False)
    # scanline sheen
    c.shade(rect(x0, y0, x1, y0 + (y1 - y0) // 3), 1.25)


def vents(c, x0, y0, x1, y1, n, horizontal=True):
    if horizontal:
        h = (y1 - y0 + 1) / n
        for i in range(n):
            y = y0 + i * h
            c.shape(rect(x0, y, x1, y + h * 0.45), '#20242a', 'flat', outline=False)
            c.shade(rect(x0, y + h * 0.5, x1, y + h * 0.6), 1.2)
    else:
        w = (x1 - x0 + 1) / n
        for i in range(n):
            x = x0 + i * w
            c.shape(rect(x, y0, x + w * 0.45, y1), '#20242a', 'flat', outline=False)


# ---------------------------------------------------------------- generic
c = casing(seed=2); vents(c, 8, 9, 23, 22, 5); save(c, 'side')
c = casing(DARKSTEEL, seed=3)
for y in range(6, 27, 4):
    for x in range(6, 27, 4):
        c.shape(rect(x, y, x + 1, y + 1), '#15181d', 'flat', outline=False)
save(c, 'bottom')
c = casing('#565b66', seed=4)
c.shape(circle(16, 16, 9), '#3a3e47', 'bevel', bevel=2, outline=False)
for a in range(0, 360, 45):
    import math
    x = 16 + 5.5 * math.cos(math.radians(a)); y = 16 + 5.5 * math.sin(math.radians(a))
    c.shape(circle(x, y, 1.6), '#1a1d22', 'flat', outline=False)
save(c, 'gen_bottom')

# ---------------------------------------------------------------- charger
c = casing(seed=5); screen(c, 9, 7, 22, 24)
m = poly([(17, 9), (11, 17), (15, 17), (13, 23), (20, 14), (16, 14), (18, 9)])
c.shape(m, '#ffd23a', 'bevel', bevel=1.2, outline=False)
save(c, 'charger_side')
c = casing(seed=6)
c.shape(rect(7, 7, 24, 24, r=3), '#3a3e47', 'bevel', bevel=2, outline=False)
c.shape(rect(10, 10, 21, 21, r=2), CYAN, 'dome', emissive=True, outline=False)
for x, y in ((8, 8), (23, 8), (8, 23), (23, 23)):
    c.shape(circle(x + .5, y + .5, 1), RED, 'dome', emissive=True, outline=False)
save(c, 'charger_top')

# ---------------------------------------------------------------- crusher
c = casing(seed=7); screen(c, 7, 8, 24, 21)
for i in range(5):
    x = 8 + i * 3.4
    c.shape(poly([(x, 9), (x + 3.4, 9), (x + 1.7, 13.5)]), '#b5bac4', 'bevel', bevel=1, outline=False)
    c.shape(poly([(x, 20.5), (x + 3.4, 20.5), (x + 1.7, 16)]), '#b5bac4', 'bevel', bevel=1, outline=False)
c.shape(rect(12, 24, 19, 25), RED, 'flat', emissive=True, outline=False)
save(c, 'crusher_side')
c = casing(seed=8)
c.shape(rect(5, 5, 26, 26, r=2), '#25282e', 'bevel', bevel=1.5, outline=False)
for y in (8, 14, 20):
    c.shape(rect(6, y, 25, y + 3, r=1.5), '#9ea3ad', 'cylh', outline=False, spec=1.0)
    for x in range(7, 25, 3):
        c.shape(rect(x, y + 1, x + 1, y + 2), '#5b606b', 'flat', outline=False, inner_outline=False)
save(c, 'crusher_top')

# ---------------------------------------------------------------- geothermal
c = casing('#5a5560', seed=9); screen(c, 8, 7, 23, 24, col='#1b0f0c')
zig = line(9, 20, 13, 12, 2) | line(13, 12, 16, 19, 2) | line(16, 19, 19, 10, 2) | line(19, 10, 22, 17, 2)
c.shape(zig, '#ff8a2a', 'flat', emissive=True, outline=False)
c.shape(rect(9, 22, 22, 23), '#ff5a1a', 'flat', emissive=True, outline=False)
save(c, 'geo_side')
c = casing('#5a5560', seed=10)
c.shape(circle(16, 16, 10), '#2a1612', 'bevel', bevel=1.5, outline=False)
c.shape(circle(16, 16, 7.5), '#ff7a1a', 'dome', emissive=True, outline=False)
c.shape(circle(16, 16, 3.5), '#ffd860', 'dome', emissive=True, outline=False, inner_outline=False)
for a in (30, 150, 270):
    x = 16 + 9 * math.cos(math.radians(a)); y = 16 + 9 * math.sin(math.radians(a))
    c.shape(line(16, 16, x, y, 2.4), '#3a3e47', 'bevel', bevel=1, outline=False)
save(c, 'geo_top')

# ---------------------------------------------------------------- incubator (glass + plants)
def glass_window(c, x0, y0, x1, y1):
    c.shape(rect(x0 - 1, y0 - 1, x1 + 1, y1 + 1, r=1), '#3a3e47', 'bevel', bevel=1.2, outline=False)
    c.shape(rect(x0, y0, x1, y1), '#9fd8e6', 'flat', outline=False)
    c.shade(rect(x0, y0, x1, y1), 0.55)
c = casing('#7a8a7a', seed=11); glass_window(c, 6, 6, 25, 25)
c.shape(rect(6, 21, 25, 25), '#6b4a2a', 'bevel', bevel=1, noise=0.08, seed=3, outline=False)
for x, h in ((9, 9), (14, 12), (19, 8), (23, 10)):
    c.shape(line(x, 21, x, 21 - h, 1.2), '#4caa3a', 'flat', outline=False)
    c.shape(ellipse(x - 1.5, 21 - h + 2, 1.8, 1.2) | ellipse(x + 1.5, 21 - h + 4, 1.8, 1.2), '#6cd04a', 'dome', outline=False)
c.tint(rect(6, 6, 25, 9), '#ffffff', 0.25)
save(c, 'incubator_side')
c = casing('#7a8a7a', seed=12); glass_window(c, 5, 5, 26, 26)
for y in range(8, 25, 6):
    for x in range(8, 25, 6):
        c.shape(ellipse(x + 1, y + 1, 1.6, 1.1), '#d8c070', 'dome', outline=False)
        c.shape(line(x + 1, y, x + 2, y - 1.5, 0.9), '#6cd04a', 'flat', outline=False, inner_outline=False)
c.tint(line(6, 12, 12, 6, 2), '#ffffff', 0.35)
save(c, 'incubator_top')

# ---------------------------------------------------------------- milk generator
c = casing('#c9ced6', seed=13)
c.shape(rect(9, 5, 22, 26, r=2), '#3a3e47', 'bevel', bevel=1.2, outline=False)
c.shape(rect(10, 6, 21, 25, r=1.5), '#9fb0c0', 'flat', outline=False)
c.shape(rect(10, 13, 21, 25, r=1.5), '#f4f6fa', 'cylv', outline=False, spec=0.8)
c.tint(rect(11, 7, 12, 24), '#ffffff', 0.5)
for y in (9, 15, 21):
    c.shape(rect(22, y, 24, y), '#3a3e47', 'flat', outline=False)
save(c, 'milk_side')
c = casing('#c9ced6', seed=14)
c.shape(circle(16, 16, 9), '#3a3e47', 'bevel', bevel=1.5, outline=False)
c.shape(circle(16, 16, 7), '#f4f6fa', 'dome', outline=False)
c.shape(circle(16, 16, 3), '#d8dde6', 'bevel', bevel=1, outline=False)
save(c, 'milk_top')
for name, seed in (('milk_still', 21), ('milk_flow', 22)):
    c = Canvas()
    c.shape(rect(0, 0, 31, 31), '#eef1f5', 'flat', noise=0.10, seed=seed, outline=False)
    rng = np.random.default_rng(seed)
    for _ in range(14):
        x, y = rng.integers(0, 32, 2)
        c.tint(ellipse(x, y, rng.uniform(2, 5), rng.uniform(1, 2)), '#ffffff', 0.5)
    c.save(f'{OUT}/{name}.png')

# ---------------------------------------------------------------- repairer
c = casing(seed=15); screen(c, 6, 8, 25, 23)
anvil = rect(9, 11, 22, 13, r=1) | poly([(9, 11), (6, 11), (9, 14)]) | rect(13, 14, 18, 17) | rect(10, 18, 21, 20, r=1)
c.shape(anvil, '#8a8f9a', 'bevel', bevel=1.2, spec=1.0, outline=False)
c.shape(poly([(20, 6), (24, 10), (23, 11), (19, 7)]) | line(21, 9, 17, 13, 1.4), '#c99a5a', 'bevel', bevel=1, outline=False)
save(c, 'repairer_side')
c = casing(seed=16)
c.shape(rect(7, 7, 24, 24, r=2), '#3a3e47', 'bevel', bevel=2, outline=False)
c.shape(poly([(16, 9), (23, 16), (16, 23), (9, 16)]), RED, 'bevel', bevel=3, gloss=1, spec=1.3, outline=False)
save(c, 'repairer_top')

# ---------------------------------------------------------------- bio generator
c = casing('#7d8a74', seed=17)
c.shape(rect(8, 5, 23, 26, r=2), '#3a3e47', 'bevel', bevel=1.2, outline=False)
c.shape(rect(9, 6, 22, 25, r=1.5), '#253a22', 'flat', outline=False)
c.shape(rect(9, 12, 22, 25, r=1.5), '#58c24a', 'cylv', outline=False, spec=0.9)
for x, y in ((12, 16), (17, 20), (14, 22), (19, 15)):
    c.shape(circle(x, y, 1), '#b6f08a', 'dome', emissive=True, outline=False, inner_outline=False)
save(c, 'bio_side')
c = casing('#7d8a74', seed=18)
c.shape(rect(5, 5, 26, 26, r=2), '#2a2418', 'bevel', bevel=1.5, outline=False)
rng = np.random.default_rng(5)
for _ in range(22):
    x, y = rng.uniform(7, 25, 2)
    c.shape(ellipse(x, y, rng.uniform(1, 2.2), rng.uniform(0.8, 1.6)), ['#6cb04a', '#c8a050', '#4a8a3a'][rng.integers(0, 3)], 'dome', outline=False)
for i in range(6, 27, 4):
    c.shape(rect(5, i, 26, i), '#5c616c', 'flat', outline=False, inner_outline=False)
save(c, 'bio_top')

# ---------------------------------------------------------------- RF tanks (tier colours)
TIERS = {'small': '#8a8f9a', 'medium': '#d4a83a', 'large': '#3ec8d8'}
for t, col in TIERS.items():
    c = casing(col, seed=30 + len(t))
    c.shape(rect(11, 4, 20, 27, r=2), '#25282e', 'bevel', bevel=1.2, outline=False)
    lvl = {'small': 15, 'medium': 11, 'large': 7}[t]
    c.shape(rect(12, lvl, 19, 26, r=1.5), RED, 'cylv', outline=False, spec=0.9)
    c.shape(rect(12, 5, 19, lvl - 1), '#3a1414', 'flat', outline=False)
    for y in range(8, 27, 4):
        c.shape(rect(20, y, 22, y), '#25282e', 'flat', outline=False, inner_outline=False)
    save(c, f'tank_side_{t}')
    c = casing(col, seed=40 + len(t))
    c.shape(circle(16, 16, 9), '#25282e', 'bevel', bevel=1.5, outline=False)
    c.shape(circle(16, 16, 6.5), RED, 'dome', emissive=True, outline=False)
    c.shape(circle(16, 16, 2.5), '#ffb0a0', 'dome', emissive=True, outline=False, inner_outline=False)
    save(c, f'tank_top_{t}')

# ---------------------------------------------------------------- solar panel tops
SOLAR = {'basic': ('#8a8f9a', '#2c4fa8'), 'advanced': ('#d4a83a', '#4a2c90'), 'ultimate': ('#3ec8d8', '#111a2c')}
for t, (frame, cell) in SOLAR.items():
    c = Canvas()
    c.shape(rect(0, 0, 31, 31), frame, 'bevel', bevel=2, noise=0.03, seed=7, spec=0.6)
    for gy in range(3):
        for gx in range(3):
            x0, y0 = 3 + gx * 9, 3 + gy * 9
            c.shape(rect(x0, y0, x0 + 7, y0 + 7), cell, 'bevel', bevel=1.2, gloss=1, spec=1.3, outline=False)
            c.shape(rect(x0 + 3.5, y0, x0 + 4, y0 + 7) | rect(x0, y0 + 3.5, x0 + 7, y0 + 4), '#7f9ad8' if t != 'ultimate' else '#3ec8d8', 'flat', outline=False, inner_outline=False)
            c.tint(line(x0 + 1, y0 + 3, x0 + 3, y0 + 1, 1), '#ffffff', 0.45)
    save(c, f'top_{t}')

# ---------------------------------------------------------------- wind generator
c = casing('#c9ced6', seed=50); vents(c, 6, 6, 25, 25, 6)
c.shape(rect(13, 26, 18, 27), RED, 'flat', emissive=True, outline=False)
save(c, 'wind_side')
c = casing('#c9ced6', seed=51)
c.shape(circle(16, 16, 12), '#30343c', 'bevel', bevel=1.5, outline=False)
for a in (0, 90, 180, 270):
    r = math.radians(a)
    p1 = (16 + 2 * math.cos(r + 0.6), 16 + 2 * math.sin(r + 0.6))
    p2 = (16 + 11 * math.cos(r + 0.25), 16 + 11 * math.sin(r + 0.25))
    p3 = (16 + 11 * math.cos(r - 0.25), 16 + 11 * math.sin(r - 0.25))
    p4 = (16 + 2 * math.cos(r - 0.6), 16 + 2 * math.sin(r - 0.6))
    c.shape(poly([p1, p2, p3, p4]), '#e8ebf0', 'bevel', bevel=1.5, outline=False, spec=1.0)
c.shape(circle(16, 16, 3), RED, 'dome', outline=False, spec=1.2)
save(c, 'wind_top')

# ---------------------------------------------------------------- modification table
c = casing(seed=31)
c.shape(rect(4, 4, 27, 27, r=2), '#2c5a34', 'bevel', bevel=1.5, outline=False, noise=0.03, seed=32)       # work mat
for x in (6, 10, 14):                                                                                    # traces
    c.shape(rect(x, 6, x + 0.6, 14), '#7fbf5a', 'flat', outline=False, inner_outline=False)
c.shape(rect(6, 14, 14.6, 14.6), '#7fbf5a', 'flat', outline=False, inner_outline=False)
for i, col in enumerate(('#e8483c', '#e8d23c', '#46dcf0', '#9a5cf0')):                                  # 4 chips
    x = 7 + i * 5.5
    c.shape(rect(x, 18, x + 3.6, 22.6, r=0.5), '#1f2228', 'bevel', bevel=0.8, outline=False)
    c.shape(rect(x + 1, 19.5, x + 2.6, 21), col, 'flat', emissive=True, outline=False, inner_outline=False)
c.shape(line(19, 6, 26, 15, 1.8), '#c9ccd4', 'cylv', spec=1.2)                                           # tweezers
c.shape(line(21, 5, 27, 13, 1.8), '#a8adb8', 'cylv', spec=1.2)
save(c, 'mod_table_top')
c = casing(seed=33)
for i in range(4):
    x = 5 + i * 6
    c.shape(rect(x, 9, x + 4, 14), '#20242a', 'bevel', bevel=1, outline=False)                          # chip bays
    c.shape(rect(x + 1, 10.5, x + 3, 12.5), ('#e8483c', '#e8d23c', '#46dcf0', '#9a5cf0')[i], 'flat', emissive=True, outline=False, inner_outline=False)
c.shape(rect(5, 18, 26, 20), RED, 'bevel', bevel=1)
vents(c, 7, 22, 24, 26, 2)
save(c, 'mod_table_side')
print('done')
