"""Flat 32x32 face textures for vanilla-like blocks + isometric icons; better resource item icons."""
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from art import *
from iso import cube

OUT = sys.argv[1]      # icon output dir (van)
FACES = '/tmp/vfaces'
os.makedirs(OUT, exist_ok=True); os.makedirs(FACES, exist_ok=True)


def face(name, c):
    c.save(f'{FACES}/{name}.png')
    return c.image()


def base(col, seed, noise=0.05, bevel=1.5):
    c = Canvas()
    c.shape(rect(0, 0, 31, 31), col, 'bevel', bevel=bevel, noise=noise, seed=seed, outline=False, spec=0.4)
    return c


F = {}
# ---- storage blocks: metal plates with beveled border and inner panel
def storage(name, col, seed, deco=None):
    c = base(col, seed, 0.03, 2.5)
    c.shape(rect(4, 4, 27, 27), col, 'bevel', bevel=2, outline=False, bias=0.05, gloss=0.5, spec=1.0)
    if deco:
        deco(c)
    F[name] = face(name, c)


storage('ironblock', '#d4d7dc', 1, lambda c: [c.shade(rect(4, y, 27, y), 0.8) for y in (12, 20)])
storage('goldblock', '#f4c93c', 2, lambda c: (c.tint(line(7, 12, 12, 7, 1.5), '#fff6c0', 0.8), c.tint(line(16, 24, 24, 16, 1.2), '#fff6c0', 0.5)))
def dia_deco(c):
    for p in ([(16, 6), (24, 16), (16, 26), (8, 16)],):
        c.shape(poly(p), '#7ff2ee', 'bevel', bevel=3, gloss=1, spec=1.4, outline=False)
    c.tint(line(11, 15, 15, 10, 1.2), '#ffffff', 0.8)
storage('diablock', '#4ad6d0', 3, dia_deco)
def rs_deco(c):
    for x0, y0, x1, y1 in ((6, 10, 14, 10), (14, 10, 14, 20), (14, 20, 25, 20), (20, 6, 20, 14), (8, 24, 18, 24)):
        c.shape(line(x0 + .5, y0 + .5, x1 + .5, y1 + .5, 1.5), '#7a120c', 'flat', outline=False, inner_outline=False)
    for x, y in ((14, 10), (14, 20), (20, 14), (8, 24)):
        c.shape(circle(x + .5, y + .5, 1.6), '#ff6a50', 'dome', emissive=True, outline=False, inner_outline=False)
storage('rsblock', '#c8261c', 4, rs_deco)
c = base('#24182f', 5, 0.08); [c.tint(line(x, y, x + 6, y + 3, 1.3), '#6a4aa0', 0.55) for x, y in ((3, 6), (14, 16), (19, 4), (6, 22), (22, 25))]; F['obsidian'] = face('obsidian', c)
c = base('#8a5a32', 6, 0.10); r = np.random.default_rng(6)
for _ in range(18): c.tint(circle(r.uniform(0, 32), r.uniform(0, 32), r.uniform(0.6, 1.4)), ['#5a3818', '#b07a48'][r.integers(0, 2)], 0.6)
F['dirt'] = face('dirt', c)
c = base('#ecece6', 7, 0.06)
for y in range(3, 32, 6): c.shade(line(0, y, 32, y + 2, 1.2), 0.9)
F['wool'] = face('wool', c)
c = Canvas()
for i in range(4):
    c.shape(rect(0, i * 8, 31, i * 8 + 7), '#b8834a', 'bevel', bevel=1.2, noise=0.07, seed=10 + i, outline=False)
    c.shade(rect((i % 2) * 16, i * 8, (i % 2) * 16, i * 8 + 7), 0.6)
F['planks'] = face('planks', c)
c = base('#d8b840', 8, 0.08)
for x in range(1, 32, 3): c.shade(line(x, 0, x, 31, 0.8), 0.85)
for y in (6, 24): c.shape(rect(0, y, 31, y + 2), '#8a6a1e', 'bevel', bevel=1, outline=False)
F['hay_side'] = face('hay_side', c)
c = base('#d8b840', 9, 0.1)
for rr in (4, 8, 12): c.shade(ring(16, 16, rr, rr + 1), 0.82)
F['hay_top'] = face('hay_top', c)
c = Canvas(); c.shape(rect(0, 0, 31, 31), '#c8eaf2', 'flat', outline=False, bias=0)
c.rgba[..., 3] = 90
c.flat(rect(0, 0, 31, 1) | rect(0, 30, 31, 31) | rect(0, 0, 1, 31) | rect(30, 0, 31, 31), '#e8f6fa')
c.flat(line(5, 12, 12, 5, 1.6) | line(18, 27, 27, 18, 1.4), '#ffffff')
F['glass'] = face('glass', c)
# stone-like machine blocks
def stone(seed):
    c = base('#8a8a8a', seed, 0.09)
    r = np.random.default_rng(seed)
    for _ in range(10): c.tint(rect(*(lambda x, y: (x, y, x + r.integers(2, 6), y + 1))(r.integers(0, 28), r.integers(0, 30))), '#6a6a6a', 0.5)
    return c
c = stone(20); c.shape(rect(0, 0, 31, 3), '#6a6a6a', 'flat', outline=False); F['furnace_side'] = face('furnace_side', c)
c = stone(21); c.shape(rect(8, 14, 23, 25, r=1), '#2a2a2a', 'bevel', bevel=1.5, outline=False)
c.shape(rect(10, 19, 21, 24), '#f08a20', 'flat', emissive=True, outline=False); c.shape(rect(9, 6, 22, 9), '#5a5a5a', 'flat', outline=False)
F['furnace_front'] = face('furnace_front', c)
c = stone(22); F['furnace_top'] = face('furnace_top', c)
c = stone(23); c.shape(circle(16, 15, 6), '#2a2a2a', 'bevel', bevel=1.5, outline=False); F['dispenser_front'] = face('dispenser_front', c)
c = Canvas(); c.shape(rect(0, 0, 31, 31), '#c8a060', 'bevel', bevel=2, noise=0.06, seed=24, outline=False)
c.shape(rect(10, 10, 21, 21), '#9a9a9a', 'bevel', bevel=1.5, outline=False); F['piston_top'] = face('piston_top', c)
c = stone(25); c.shape(rect(0, 0, 31, 7), '#c8a060', 'bevel', bevel=1.5, noise=0.06, seed=26, outline=False)
c.shape(rect(13, 7, 18, 20), '#b8834a', 'bevel', bevel=1, outline=False); F['piston_side'] = face('piston_side', c)
# chest
c = Canvas(); c.shape(rect(0, 0, 31, 31), '#a8702e', 'bevel', bevel=2, noise=0.06, seed=27, outline=False)
c.shape(rect(0, 11, 31, 12), '#5a3a14', 'flat', outline=False); c.shape(rect(14, 9, 17, 15, r=1), '#c9ccd4', 'bevel', bevel=1, spec=1.2, outline=False)
F['chest_front'] = face('chest_front', c)
c = Canvas(); c.shape(rect(0, 0, 31, 31), '#a8702e', 'bevel', bevel=2, noise=0.06, seed=28, outline=False); c.shape(rect(0, 11, 31, 12), '#5a3a14', 'flat', outline=False)
F['chest_side'] = face('chest_side', c)
c = Canvas(); c.shape(rect(0, 0, 31, 31), '#b07a34', 'bevel', bevel=2, noise=0.06, seed=29, outline=False); F['chest_top'] = face('chest_top', c)
# pumpkin
c = Canvas(); c.shape(rect(0, 0, 31, 31), '#e0841e', 'bevel', bevel=1.5, noise=0.05, seed=30, outline=False)
for x in (5, 11, 20, 26): c.shade(rect(x, 0, x, 31), 0.78)
F['pumpkin_side'] = face('pumpkin_side', c)
c = Canvas(); c.shape(rect(0, 0, 31, 31), '#e0841e', 'bevel', bevel=1.5, noise=0.05, seed=31, outline=False)
for rr in (6, 11): c.shade(ring(16, 16, rr, rr + 1), 0.8)
c.shape(rect(14, 14, 17, 17), '#5a7a2a', 'bevel', bevel=1, outline=False); F['pumpkin_top'] = face('pumpkin_top', c)
# daylight sensor
c = Canvas(); c.shape(rect(0, 0, 31, 31), '#d8d0b8', 'bevel', bevel=1.5, outline=False)
for x in range(2, 30, 7):
    c.shape(rect(x, 6, x + 5, 25), '#2a4a7a', 'bevel', bevel=1, gloss=1, spec=1.2, outline=False)
F['daylight_top'] = face('daylight_top', c)
c = Canvas(); c.shape(rect(0, 0, 31, 31), '#b8834a', 'bevel', bevel=1.5, noise=0.06, seed=32, outline=False); F['daylight_side'] = face('daylight_side', c)

# crafting table
c = Canvas(); c.shape(rect(0, 0, 31, 31), '#b07a42', 'bevel', bevel=1.5, noise=0.06, seed=41, outline=False)
for x in (10, 21):
    c.shape(rect(x, 0, x + 0.8, 31), '#6a4418', 'flat', outline=False, inner_outline=False)
for y in (10, 21):
    c.shape(rect(0, y, 31, y + 0.8), '#6a4418', 'flat', outline=False, inner_outline=False)
c.shape(rect(0, 0, 31, 1) | rect(0, 30, 31, 31) | rect(0, 0, 1, 31) | rect(30, 0, 31, 31), '#5a3a18', 'flat', outline=False)
F['workbench_top'] = face('workbench_top', c)
c = Canvas(); c.shape(rect(0, 0, 31, 31), '#9a6a34', 'bevel', bevel=1.5, noise=0.06, seed=42, outline=False)
c.shape(rect(0, 0, 31, 4), '#c08a50', 'bevel', bevel=1, outline=False)
c.shape(rect(5, 10, 11, 24), '#5a5f6b', 'bevel', bevel=1, outline=False)
c.shape(rect(18, 10, 26, 14), '#8a8f9a', 'bevel', bevel=1, outline=False)
c.shape(rect(21, 14, 23, 25), '#6a4418', 'flat', outline=False)
F['workbench_side'] = face('workbench_side', c)

ICONS = {
    'ironblock': ('ironblock', 'ironblock'), 'goldblock': ('goldblock', 'goldblock'), 'diablock': ('diablock', 'diablock'),
    'rsblock': ('rsblock', 'rsblock'), 'obsidian': ('obsidian', 'obsidian'), 'dirt': ('dirt', 'dirt'), 'wool': ('wool', 'wool'),
    'planks': ('planks', 'planks'), 'hay': ('hay_top', 'hay_side'), 'glass': ('glass', 'glass'),
    'furnace': ('furnace_top', ('furnace_front', 'furnace_side')), 'dispenser': ('furnace_top', ('dispenser_front', 'furnace_side')),
    'piston': ('piston_top', 'piston_side'), 'chest': ('chest_top', ('chest_front', 'chest_side')),
    'pumpkin': ('pumpkin_top', 'pumpkin_side'), 'workbench': ('workbench_top', 'workbench_side'),
}
for n, (t, s) in ICONS.items():
    l, r = (s, s) if isinstance(s, str) else s
    cube(F[t], F[l], F[r]).save(f'{OUT}/{n}.png')
cube(F['daylight_top'], F['daylight_side'], height=6 / 16).save(f'{OUT}/daylight.png')


# ---- resource items (recognisable shapes)
def save(c, n): c.finish().save(f'{OUT}/{n}.png')
c = Canvas()   # diamond: classic brilliant gem
c.shape(poly([(9, 6), (23, 6), (29, 13), (16, 28), (3, 13)]), '#3fd8d2', 'bevel', bevel=4, gloss=1, spec=1.3)
c.shape(poly([(9, 6), (23, 6), (20, 13), (12, 13)]), '#9af6f2', 'flat', outline=False)
c.shape(poly([(12, 13), (20, 13), (16, 26)]), '#2ab8b4', 'flat', outline=False)
c.tint(line(10, 9, 14, 7, 1.2), '#ffffff', 0.9)
save(c, 'dia')
c = Canvas()   # emerald: tall hexagon
c.shape(poly([(16, 3), (24, 9), (24, 23), (16, 29), (8, 23), (8, 9)]), '#2ec060', 'bevel', bevel=4, gloss=1, spec=1.3)
c.shape(poly([(16, 9), (20, 12), (20, 20), (16, 23), (12, 20), (12, 12)]), '#7aeca0', 'flat', outline=False)
c.tint(line(11, 10, 15, 6, 1.2), '#ffffff', 0.8)
save(c, 'emerald')
c = Canvas()   # redstone dust: glowing red heap
r = np.random.default_rng(3)
c.shape(ellipse(16, 20, 12, 7), '#c41c14', 'dome', spec=0.8)
for _ in range(30):
    x, y = r.uniform(6, 26), r.uniform(14, 26)
    c.shape(circle(x, y, r.uniform(0.6, 1.2)) & ellipse(16, 20, 11, 6), ['#ff4a30', '#8a0c08', '#ff8060'][r.integers(0, 3)], 'flat', outline=False, inner_outline=False)
save(c, 'redstone')
c = Canvas()   # lapis lazuli: deep blue chunk with gold flecks
c.shape(poly([(6, 12), (13, 5), (24, 7), (28, 17), (21, 27), (9, 25), (4, 19)]), '#1e3ea8', 'bevel', bevel=3, noise=0.06, seed=4, spec=1.0)
for x, y in ((12, 11), (19, 15), (14, 20), (22, 22), (9, 17)):
    c.shape(circle(x, y, 0.9), '#f2c83a', 'flat', emissive=True, outline=False, inner_outline=False)
save(c, 'lapis')
print('ok')
