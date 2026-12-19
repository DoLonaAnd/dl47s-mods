"""Generic look-alike icons for the vanilla ingredients used in recipes (original drawings)."""
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from art import *

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)


def save(c, n):
    c.finish().save(f'{OUT}/{n}.png')


def ingot(n, col):
    c = Canvas()
    top = poly([(9, 9), (25, 9), (29, 15), (5, 15)])
    front = rect(4, 15, 29, 23, r=1)
    c.shape(front, col, 'bevel', bevel=2, gloss=1, spec=1.2, bias=-0.1)
    c.shape(top, col, 'bevel', bevel=1.5, gloss=1, spec=1.4, bias=0.15)
    c.tint(line(10, 11, 22, 11, 1), '#ffffff', 0.5)
    save(c, n)


def block(n, col, pattern=None, seed=1):
    c = Canvas()
    c.shape(rect(3, 3, 28, 28, r=1), col, 'bevel', bevel=3, noise=0.04, seed=seed, spec=1.0, gloss=0.5)
    if pattern:
        pattern(c)
    save(c, n)


def gem(n, col, shape='dia'):
    c = Canvas()
    if shape == 'dia':
        m = poly([(16, 4), (27, 13), (16, 28), (5, 13)])
    else:
        m = poly([(11, 4), (21, 4), (26, 10), (26, 22), (21, 28), (11, 28), (6, 22), (6, 10)])
    c.shape(m, col, 'bevel', bevel=4, gloss=1, spec=1.5)
    c.tint(line(10, 12, 15, 7, 1.5), '#ffffff', 0.7)
    save(c, n)


def dust(n, col, seed):
    c = Canvas()
    r = np.random.default_rng(seed)
    pile = ellipse(16, 19, 11, 7)
    c.shape(pile, col, 'dome', spec=0.6)
    for _ in range(26):
        x, y = r.uniform(6, 26), r.uniform(13, 25)
        if pile[int(y), int(x)]:
            c.shape(circle(x, y, r.uniform(0.6, 1.1)), col, 'dome', outline=False, inner_outline=False, bias=r.uniform(-0.2, 0.3))
    save(c, n)


ingot('iron', '#c9ccd2'); ingot('gold', '#f2c83a')
gem('dia', '#5ee6e0'); gem('emerald', '#3ccf6a', 'emerald')
dust('redstone', '#d22a20', 1); dust('blaze', '#f8b030', 2); dust('bonemeal', '#efece2', 3)
block('ironblock', '#d0d3d8', lambda c: [c.shade(rect(3, y, 28, y), 0.8) for y in (11, 19)])
block('goldblock', '#f2c83a', lambda c: [c.shade(rect(3, y, 28, y), 0.82) for y in (11, 19)])
block('diablock', '#5ee6e0', lambda c: c.shade(rect(8, 8, 23, 23) & ~rect(10, 10, 21, 21), 0.8))
block('rsblock', '#c8281e', lambda c: [c.tint(circle(x, y, 1.2), '#ff8070', 0.6) for x, y in ((9, 9), (20, 12), (12, 20), (23, 22), (16, 15))])
block('obsidian', '#2a1f3c', lambda c: [c.tint(line(x, y, x + 5, y + 3, 1.2), '#7a5ab0', 0.5) for x, y in ((6, 8), (15, 18), (18, 6), (7, 21))], seed=4)
block('dirt', '#8a5c34', lambda c: [c.tint(circle(x, y, 1), '#5a3a1e', 0.6) for x, y in ((8, 9), (19, 7), (24, 17), (11, 20), (17, 24), (6, 15))], seed=5)
block('lapis', '#2848b8', lambda c: [c.tint(rect(x, y, x + 2, y + 1), '#9ab8ff', 0.6) for x, y in ((7, 8), (18, 10), (11, 18), (21, 21))], seed=6)
block('wool', '#ecece6', lambda c: [c.shade(line(5, y, 26, y + 3, 1), 0.88) for y in (8, 14, 20)], seed=7)
block('planks', '#b8834a', lambda c: [c.shade(rect(3, y, 28, y), 0.7) for y in (9, 16, 22)], seed=8)
block('hay', '#d8b840', lambda c: [c.shade(rect(3, y, 28, y + 1), 0.7) for y in (9, 20)], seed=9)
block('glass', '#bfe6ee', lambda c: (c.shade(rect(6, 6, 25, 25), 0.88), c.tint(line(8, 14, 14, 8, 1.4), '#ffffff', 0.8), c.tint(line(16, 24, 24, 16, 1.2), '#ffffff', 0.6)), seed=10)

# daylight sensor
c = Canvas()
c.shape(rect(3, 14, 28, 25, r=1), '#b8834a', 'bevel', bevel=2)
c.shape(rect(5, 13, 26, 16), '#e8e0c8', 'bevel', bevel=1, outline=False)
for x in (7, 13, 19):
    c.shape(rect(x, 13, x + 4, 15), '#2a4a7a', 'flat', outline=False)
save(c, 'daylight')

# furnace / dispenser / piston / chest / hopper / cauldron / anvil
c = Canvas(); c.shape(rect(3, 3, 28, 28, r=1), '#8a8a8a', 'bevel', bevel=3, noise=0.06, seed=2)
c.shape(rect(9, 15, 22, 24, r=1), '#2a2a2a', 'bevel', bevel=1.5, outline=False)
c.shape(rect(11, 19, 20, 23), '#f08a20', 'flat', emissive=True, outline=False); save(c, 'furnace')
c = Canvas(); c.shape(rect(3, 3, 28, 28, r=1), '#8a8a8a', 'bevel', bevel=3, noise=0.06, seed=3)
c.shape(circle(16, 16, 5), '#2a2a2a', 'bevel', bevel=1.5, outline=False); save(c, 'dispenser')
c = Canvas(); c.shape(rect(3, 10, 28, 28, r=1), '#8a8a8a', 'bevel', bevel=3, noise=0.06, seed=4)
c.shape(rect(3, 3, 28, 10, r=1), '#c8a060', 'bevel', bevel=2); c.shape(rect(14, 10, 17, 18), '#b8834a', 'bevel', bevel=1); save(c, 'piston')
c = Canvas(); c.shape(rect(3, 6, 28, 27, r=2), '#a8702e', 'bevel', bevel=2.5, noise=0.05, seed=5)
c.shape(rect(3, 13, 28, 14), '#6a4418', 'flat', outline=False); c.shape(rect(14, 12, 17, 16, r=1), '#c9ccd4', 'bevel', bevel=1, spec=1.2); save(c, 'chest')
c = Canvas(); c.shape(poly([(3, 6), (28, 6), (28, 14), (21, 18), (19, 26), (12, 26), (10, 18), (3, 14)]), '#5a5a5e', 'bevel', bevel=2, spec=0.9)
c.shape(rect(6, 7, 25, 10), '#2a2a2e', 'flat', outline=False); save(c, 'hopper')
c = Canvas(); c.shape(rect(4, 7, 27, 27, r=2) & ~rect(7, 7, 24, 23), '#4a4a50', 'bevel', bevel=2, spec=0.8)
c.shape(rect(7, 10, 24, 23), '#2a2a2e', 'flat', outline=False); save(c, 'cauldron')
c = Canvas(); c.shape(rect(4, 7, 27, 12, r=1) | rect(12, 12, 19, 19) | rect(7, 19, 24, 25, r=1), '#5a5a60', 'bevel', bevel=2, spec=0.9); save(c, 'anvil')

# tools / misc
c = Canvas(); c.shape(line(6, 27, 24, 5, 3.2), '#9a6a34', 'cylv'); save(c, 'stick')
c = Canvas(); c.shape(line(7, 27, 21, 9, 3), '#9a6a34', 'cylv'); c.shape(poly([(13, 4), (26, 4), (27, 9), (21, 12), (14, 9)]), '#c9ccd2', 'bevel', bevel=1.5, spec=1.2); save(c, 'hoe')
c = Canvas(); c.shape(poly([(26, 4), (28, 6), (14, 20), (12, 18)]), '#d8dce2', 'bevel', bevel=1.5, gloss=1, spec=1.2)
c.shape(line(9, 17, 15, 23, 2.4), '#5a5a60', 'bevel', bevel=1); c.shape(line(12, 20, 6, 26, 2.2), '#7a5028', 'cylv'); save(c, 'sword')
c = Canvas(); c.shape(rect(4, 10, 27, 20, r=2) & ~rect(7, 10, 24, 15), '#8a8f9a', 'bevel', bevel=2, spec=1.0)
for x in (9, 22): c.shape(circle(x, 23, 3), '#3a3e47', 'bevel', bevel=1.5)
save(c, 'minecart')
c = Canvas(); c.shape(circle(16, 16, 11), '#f2c83a', 'bevel', bevel=2.5, spec=1.2); c.shape(circle(16, 16, 8), '#f4f0e4', 'dome', outline=False)
c.shape(line(16, 16, 16, 10, 1.4) | line(16, 16, 20, 18, 1.2), '#3a3e47', 'flat', outline=False); save(c, 'clock')


def bucket(n, fill):
    c = Canvas(); m = poly([(6, 9), (26, 9), (23, 27), (9, 27)])
    c.shape(m, '#c9ccd2', 'cylv', spec=1.1)
    c.shape(ring(16, 9, 9, 11) & (YY < 9), '#8a8f9a', 'flat')
    c.shape(ellipse(16, 9, 9.5, 2.5), fill or '#3a3e47', 'flat', outline=False)
    save(c, n)


bucket('bucket', None); bucket('milk', '#f6f6f2'); bucket('water', '#3a6ad8')
c = Canvas(); c.shape(rect(13, 4, 18, 9), '#c8e8f0', 'cylv'); c.shape(circle(15.5, 19, 9), '#c8e8f0', 'dome', gloss=1, spec=1.4)
c.shade(circle(15.5, 19, 6.5), 0.92); save(c, 'bottle')
c = Canvas(); c.shape(ellipse(16, 18, 12, 9) & (YY >= 15), '#9a6a34', 'dome'); c.shape(ellipse(16, 15, 12, 3), '#5a3a1e', 'flat'); save(c, 'bowl')
c = Canvas(); c.shape(ellipse(16, 17, 13, 7), '#c8843a', 'dome', spec=0.8)
for x in (10, 16, 22): c.shade(line(x - 2, 13, x + 2, 21, 1), 0.75)
save(c, 'bread')
c = Canvas()
for dx in (-4, 0, 4):
    c.shape(line(16 + dx, 28, 16 + dx * 1.5, 8, 1.3), '#c8a040', 'flat')
    for k in range(4): c.shape(ellipse(16 + dx * 1.5 - 1 + (k % 2) * 2, 8 + k * 2.5, 1.4, 1.8), '#e0bc50', 'dome', outline=False)
save(c, 'wheat')
c = Canvas(); c.shape(ellipse(14, 16, 10, 6), '#d8a070', 'dome', spec=0.8); c.shape(poly([(23, 16), (29, 10), (29, 22)]), '#c88a5a', 'bevel', bevel=1.5)
c.shape(circle(9, 14, 1.2), '#1a1a1a', 'flat', outline=False); save(c, 'fish')
c = Canvas(); c.shape(ellipse(16, 18, 12, 10), '#e8902a', 'dome', spec=0.7)
for x in (11, 16, 21): c.shade(line(x, 9, x, 27, 1), 0.85)
c.shape(rect(15, 5, 17, 9), '#5a7a2a', 'flat'); save(c, 'pumpkin')
c = Canvas(); c.shape(poly([(8, 8), (20, 6), (26, 14), (22, 26), (10, 24), (6, 16)]), '#7a8a4a', 'dome', noise=0.1, seed=3)
c.tint(circle(13, 13, 2), '#a8301e', 0.6); save(c, 'flesh')
c = Canvas(); c.shape(circle(16, 16, 9), '#6a2a2a', 'dome', spec=0.6); c.shape(circle(16, 16, 4), '#d84a3a', 'dome', outline=False)
for a in range(0, 360, 60):
    c.shape(circle(16 + 6 * math.cos(math.radians(a)), 16 + 6 * math.sin(math.radians(a)), 1.3), '#d8b8a0', 'flat', outline=False)
save(c, 'spider')
c = Canvas(); c.shape(line(9, 26, 23, 6, 3.4), '#f8b030', 'cylv', spec=1.2); save(c, 'rod')
c = Canvas(); c.shape(circle(16, 17, 10), '#d8641e', 'dome', gloss=1, spec=1.3); c.tint(circle(13, 14, 3), '#ffd040', 0.6); save(c, 'magma')
c = Canvas()
pts = [(16 + (12 if i % 2 == 0 else 5) * math.cos(math.radians(-90 + i * 36)), 16 + (12 if i % 2 == 0 else 5) * math.sin(math.radians(-90 + i * 36))) for i in range(10)]
c.shape(poly(pts), '#f2f0ff', 'bevel', bevel=3, gloss=1, spec=1.4); save(c, 'star')
c = Canvas()
c.shape(line(16, 28, 16, 14, 2), '#6a4a2a', 'cylv')
c.shape(ellipse(16, 11, 7, 6) | ellipse(11, 15, 4, 3.5) | ellipse(21, 15, 4, 3.5), '#4caa3a', 'dome'); save(c, 'sapling')
print('ok')

# shears
c = Canvas()
c.shape(poly([(4, 5), (8, 4), (19, 17), (16, 19)]), '#d0d4dc', 'bevel', bevel=1.5, spec=1.2)
c.shape(poly([(27, 5), (24, 4), (13, 17), (16, 19)]), '#b8bcc6', 'bevel', bevel=1.5, spec=1.2)
c.shape(circle(10.5, 23.5, 4.5) & ~circle(10.5, 23.5, 2.2), '#c8302c', 'dome')
c.shape(circle(21.5, 23.5, 4.5) & ~circle(21.5, 23.5, 2.2), '#c8302c', 'dome')
c.shape(circle(16, 18, 1.3), '#5a5a60', 'flat', outline=False)
save(c, 'shears')

