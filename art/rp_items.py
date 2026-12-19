import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from art import *

OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/rp_items'
os.makedirs(OUT, exist_ok=True)

STEEL = '#8c919c'; DARK = '#454953'; RED = '#d8322e'; CYAN = '#46dcf0'; GOLD = '#e4b23a'


def save(c, name):
    c.finish().save(f'{OUT}/{name}.png')


# ------------------------------------------------------------ emblems (drawn around cx, cy, size s ~ 1)
def flame(c, cx, cy, s=1.0, col1='#ff7a1a', col2='#ffd84a'):
    outer = poly([(cx, cy - 8 * s), (cx + 3 * s, cy - 3 * s), (cx + 6 * s, cy - 5 * s), (cx + 6 * s, cy + 2 * s),
                  (cx + 4 * s, cy + 6 * s), (cx - 4 * s, cy + 6 * s), (cx - 6 * s, cy + 2 * s), (cx - 4 * s, cy - 3 * s), (cx - 2 * s, cy - 1 * s)])
    c.shape(outer, col1, 'dome', spec=0.3)
    inner = poly([(cx, cy - 2 * s), (cx + 3 * s, cy + 2 * s), (cx + 2 * s, cy + 5 * s), (cx - 2 * s, cy + 5 * s), (cx - 3 * s, cy + 2 * s)])
    c.shape(inner, col2, 'dome', emissive=True, outline=False, inner_outline=False)


def bolt(c, cx, cy, s=1.0, col='#ffe24a'):
    m = poly([(cx + 1 * s, cy - 8 * s), (cx - 5 * s, cy + 1 * s), (cx - 0.5 * s, cy + 1 * s), (cx - 2 * s, cy + 8 * s),
              (cx + 5 * s, cy - 1.5 * s), (cx + 0.5 * s, cy - 1.5 * s), (cx + 3 * s, cy - 8 * s)])
    c.shape(m, col, 'bevel', bevel=1.5, spec=0.8)


def leaf(c, cx, cy, s=1.0, col='#56c450'):
    m = poly([(cx - 6 * s, cy + 6 * s), (cx - 6 * s, cy - 1 * s), (cx - 2 * s, cy - 6 * s), (cx + 6 * s, cy - 7 * s),
              (cx + 5 * s, cy + 1 * s), (cx + 1 * s, cy + 5 * s)])
    c.shape(m, col, 'dome')
    c.shape(line(cx - 5 * s, cy + 5 * s, cx + 4 * s, cy - 5 * s, 1.2), '#2f7d34', 'flat', outline=False, inner_outline=False)


def battery(c, cx, cy, s=1.0, col='#46dcf0'):
    c.shape(rect(cx - 2 * s, cy - 8 * s, cx + 1 * s, cy - 7 * s), '#b8bcc6', 'bevel', bevel=1)
    c.shape(rect(cx - 5 * s, cy - 6 * s, cx + 4 * s, cy + 7 * s, r=1.5), '#5a5f6b', 'bevel', bevel=1.5)
    c.shape(rect(cx - 3 * s, cy - 1 * s, cx + 2 * s, cy + 5 * s), col, 'flat', emissive=True, outline=False)
    c.shape(rect(cx - 3 * s, cy - 4 * s, cx + 2 * s, cy - 3 * s), col, 'flat', emissive=True, outline=False)


def shield(c, cx, cy, s=1.0, col='#4f86e8', rim='#d4d8e2'):
    outer = poly([(cx - 7 * s, cy - 7 * s), (cx + 7 * s, cy - 7 * s), (cx + 7 * s, cy + 0 * s), (cx + 4 * s, cy + 5 * s), (cx, cy + 8 * s),
                  (cx - 4 * s, cy + 5 * s), (cx - 7 * s, cy)])
    c.shape(outer, rim, 'bevel', bevel=2)
    inner = poly([(cx - 5 * s, cy - 5 * s), (cx + 5 * s, cy - 5 * s), (cx + 5 * s, cy - 0.5 * s), (cx + 3 * s, cy + 3.5 * s), (cx, cy + 6 * s),
                  (cx - 3 * s, cy + 3.5 * s), (cx - 5 * s, cy - 0.5 * s)])
    c.shape(inner, col, 'dome', outline=False)


def blade(c, cx, cy, s=1.0, col='#e8eaf0'):
    m = poly([(cx + 7 * s, cy - 7 * s), (cx + 5 * s, cy - 1 * s), (cx - 2 * s, cy + 6 * s), (cx - 6 * s, cy + 2 * s), (cx + 1 * s, cy - 5 * s)])
    c.shape(m, col, 'bevel', bevel=1.5, gloss=1)
    c.shape(line(cx - 5 * s, cy + 1 * s, cx - 1 * s, cy + 5 * s, 2.2), '#c8402e', 'bevel', bevel=1)
    c.shape(line(cx - 4 * s, cy + 4 * s, cx - 7 * s, cy + 7 * s, 2.2), '#6b4a2a', 'cylv')


# ------------------------------------------------------------ chips
def chip(name, board, emblem):
    c = Canvas()
    for i in range(4):   # gold pins left/right
        y = 9 + i * 4.5
        c.shape(rect(3, y, 6, y + 1.5), GOLD, 'bevel', bevel=1, spec=1.2)
        c.shape(rect(25, y, 28, y + 1.5), GOLD, 'bevel', bevel=1, spec=1.2)
    c.shape(rect(6, 5, 25, 26, r=2.5), board, 'bevel', bevel=2.5, noise=0.04, seed=3)
    # traces
    for x0, y0, x1, y1 in ((8, 8, 12, 8), (8, 23, 13, 23), (20, 8, 23, 8), (19, 23, 23, 23)):
        c.shape(line(x0 + .5, y0 + .5, x1 + .5, y1 + .5, 1), '#d8c070', 'flat', outline=False, inner_outline=False)
    c.shape(rect(8, 8, 23, 23, r=1.5), '#1f2228', 'bevel', bevel=1.5, outline=False)
    emblem(c, 15.8, 15.8, 0.92)
    save(c, name)


chip('chip_fire', '#2f6b3a', lambda c, x, y, s: flame(c, x, y, s))
chip('chip_stun', '#3d3a78', lambda c, x, y, s: bolt(c, x, y, s))
chip('chip_power', '#7a2d2d', lambda c, x, y, s: blade(c, x, y, s))
chip('chip_efficiency', '#2f6b5a', lambda c, x, y, s: leaf(c, x, y, s))
chip('chip_capacity', '#2c4f73', lambda c, x, y, s: battery(c, x, y, s * 0.95))
chip('chip_defense', '#4a5160', lambda c, x, y, s: shield(c, x, y, s))
def fireproof(c, x, y, s):
    shield(c, x, y, s, col='#e86a2a', rim='#d4d8e2')
    c.shape(poly([(x, y - 3.5), (x + 2.5, y + 0.5), (x + 1.5, y + 3.5), (x - 1.5, y + 3.5), (x - 2.5, y + 0.5)]), '#ffe070', 'dome', emissive=True, outline=False, inner_outline=False)
chip('chip_fireproof', '#6b4a2a', fireproof)


# ------------------------------------------------------------ upgrades (machine modules)
def module(name, accent, emblem):
    c = Canvas()
    c.shape(rect(4, 7, 27, 25, r=2), '#6e7380', 'bevel', bevel=2.5, noise=0.03, seed=5)
    c.shape(rect(4, 7, 27, 10, r=1), accent, 'bevel', bevel=1.2, outline=False)
    c.shape(rect(7, 13, 24, 23, r=1.5), '#262930', 'bevel', bevel=1.2, outline=False)
    for x in (6, 25):
        c.shape(circle(x + .5, 22.5, 1.2), '#c9ccd4', 'dome', outline=False, spec=1.2)
    emblem(c)
    save(c, name)


def chevrons(c):
    for dx in (0, 5):
        c.shape(poly([(10 + dx, 14), (14 + dx, 14), (18 + dx, 18), (14 + dx, 22), (10 + dx, 22), (14 + dx, 18)]), '#ffd23a', 'bevel', bevel=1.2, outline=False)


def coin_down(c):
    c.shape(circle(12.5, 18, 4.2), '#ffd23a', 'dome', outline=False, spec=1.2)
    c.shape(rect(11, 17.5, 13, 18.5), '#9a6a10', 'flat', outline=False, inner_outline=False)
    c.shape(poly([(17, 17), (23, 17), (20, 22.5)]) | rect(19, 14, 21, 17), '#5cd25a', 'bevel', bevel=1.2, outline=False)


module('upgrade_speed', '#e0b030', chevrons)
module('upgrade_cost', '#4cb050', coin_down)


# ------------------------------------------------------------ weapons and gear
def sword():
    c = Canvas()
    glow = poly([(28, 2), (27, 8), (12, 22), (9, 19), (23, 4)])
    c.shape(glow, '#8ff4ff', 'bevel', bevel=2, emissive=False, gloss=1, spec=1.0)
    core = poly([(27, 3.5), (26, 7), (12.5, 20.5), (10.5, 18.5), (24, 5)])
    c.shape(core, '#e8fdff', 'flat', emissive=True, outline=False, inner_outline=False)
    c.shape(line(6, 16, 15, 25, 3.2), '#c8302c', 'cylh', spec=0.8)    # guard
    c.shape(line(9.5, 19.5, 11.5, 21.5, 2.4), '#46dcf0', 'dome', emissive=True, outline=False)
    c.shape(line(9, 22, 4, 27, 3.0), '#3b3f48', 'cylv')                 # grip
    for t in (0.25, 0.55, 0.85):
        x, y = 9 - 5 * t, 22 + 5 * t
        c.shape(circle(x, y, 0.9), '#6c717c', 'flat', outline=False, inner_outline=False)
    c.shape(circle(3.5, 27.5, 2), '#9aa0ab', 'dome', spec=1.0)
    save(c, 'rf_sword')


def gun():
    c = Canvas()
    c.shape(rect(3, 10, 24, 17, r=2), '#7b808c', 'bevel', bevel=2.5, noise=0.03, seed=7)       # body
    c.shape(rect(22, 11, 29, 14, r=1), '#4a4e58', 'cylh', spec=1.0)                            # barrel
    c.shape(rect(28, 10, 29, 15), '#2a2d33', 'bevel', bevel=1)                                 # muzzle
    c.shape(rect(5, 8, 17, 10, r=1), '#c8302c', 'bevel', bevel=1.2)                            # top rail
    c.shape(rect(8, 12, 18, 15, r=1), '#1f2228', 'flat', outline=False)                       # cell slot
    c.shape(rect(9, 13, 17, 14), '#46dcf0', 'flat', emissive=True, outline=False, inner_outline=False)
    c.shape(poly([(6, 17), (12, 17), (11, 26), (5, 26), (4, 24)]), '#3b3f48', 'bevel', bevel=2)  # grip
    c.shape(rect(12, 17, 15, 19, r=1), '#3b3f48', 'bevel', bevel=1)                            # trigger guard
    for y in (20, 22, 24):
        c.shape(line(6, y + .5, 10, y + .5, 0.9), '#2a2d33', 'flat', outline=False, inner_outline=False)
    save(c, 'rf_gun')


def jetpack():
    c = Canvas()
    for x0 in (5, 18):
        c.shape(rect(x0, 5, x0 + 8, 22, r=4), '#8c919c', 'cylv', spec=1.0)
        c.shape(rect(x0 + 1, 8, x0 + 7, 9), '#c8302c', 'flat', outline=False)
        c.shape(rect(x0 + 1, 22, x0 + 7, 24, r=1), '#3b3f48', 'cylv')
        flame(c, x0 + 4.5, 27.5, 0.45)
    c.shape(rect(13, 8, 18, 19, r=1), '#4a4e58', 'bevel', bevel=1.5)
    c.shape(rect(14, 10, 17, 15), '#46dcf0', 'flat', emissive=True, outline=False)
    save(c, 'rf_jetpack')


def eshield():
    c = Canvas()
    c.shape(circle(16, 16, 13), '#8c919c', 'bevel', bevel=2.5, spec=1.0)
    c.shape(circle(16, 16, 10.5), '#2b6fb8', 'dome', outline=False)
    hexes = [(16, 16), (16, 10), (16, 22), (11, 13), (21, 13), (11, 19), (21, 19)]
    for hx, hy in hexes:
        m = poly([(hx - 2.2, hy), (hx - 1.1, hy - 2), (hx + 1.1, hy - 2), (hx + 2.2, hy), (hx + 1.1, hy + 2), (hx - 1.1, hy + 2)])
        c.shape(m & circle(16, 16, 10), '#7fe8ff', 'flat', emissive=True, outline=False, inner_outline=True)
    c.shape(circle(16, 16, 2.6), '#e8fdff', 'dome', emissive=True, outline=False)
    save(c, 'energy_shield')


def helmet():
    c = Canvas()
    shell = ellipse(16, 15, 12, 11) & (YY < 24)
    c.shape(shell, STEEL, 'dome', noise=0.03, seed=2, spec=1.0)
    c.shape(rect(4, 20, 9, 26, r=1.5) | rect(22, 20, 27, 26, r=1.5), '#6e7380', 'bevel', bevel=1.5)   # cheek guards
    c.shape(rect(7, 13, 24, 18, r=2), '#1d2027', 'bevel', bevel=1)                                   # visor frame
    c.shape(rect(8, 14, 23, 17, r=1.5), CYAN, 'cylh', gloss=1, spec=1.2, outline=False)             # visor
    c.shape(rect(12, 4, 19, 6, r=1) , RED, 'bevel', bevel=1, outline=False)                          # crest
    c.shape(line(15.5, 6, 15.5, 12, 1.6), RED, 'flat', outline=False)
    save(c, 'rf_helmet')


def chest():
    c = Canvas()
    body = poly([(3, 6), (10, 4), (13, 7), (19, 7), (22, 4), (29, 6), (28, 13), (24, 13), (24, 28), (8, 28), (8, 13), (4, 13)])
    c.shape(body, STEEL, 'bevel', bevel=3, noise=0.03, seed=4, spec=0.9)
    c.shape(poly([(3, 6), (10, 4), (11, 11), (4, 13)]), '#6e7380', 'bevel', bevel=1.5)            # shoulder pads
    c.shape(poly([(29, 6), (22, 4), (21, 11), (28, 13)]), '#6e7380', 'bevel', bevel=1.5)
    c.shape(rect(9, 21, 23, 22), RED, 'flat', outline=False)
    c.shape(circle(16, 14, 4.2), '#2a2d33', 'bevel', bevel=1.2, outline=False)
    c.shape(circle(16, 14, 2.8), CYAN, 'dome', emissive=True, outline=False)
    for y in (24, 26):
        c.shape(rect(11, y, 20, y), '#5b606b', 'flat', outline=False, inner_outline=False)
    save(c, 'rf_chestplate')


def leggings():
    c = Canvas()
    m = rect(7, 4, 24, 10, r=1) | rect(7, 9, 14, 28, r=1) | rect(17, 9, 24, 28, r=1)
    c.shape(m, STEEL, 'bevel', bevel=2.5, noise=0.03, seed=6, spec=0.9)
    c.shape(rect(7, 4, 24, 6, r=1), RED, 'bevel', bevel=1, outline=False)
    c.shape(rect(14, 5, 17, 6), GOLD, 'bevel', bevel=1, outline=False, spec=1.2)
    for x0 in (8, 18):
        c.shape(rect(x0, 15, x0 + 5, 18, r=1.5), '#6e7380', 'dome', outline=False)              # knee pads
        c.shape(rect(x0 + 1, 21, x0 + 4, 26), CYAN, 'flat', emissive=True, outline=False)
    save(c, 'rf_leggings')


def boots():
    c = Canvas()
    for x0 in (3, 17):
        m = rect(x0 + 2, 8, x0 + 8, 22, r=1) | rect(x0, 19, x0 + 11, 25, r=2)
        c.shape(m, STEEL, 'bevel', bevel=2.5, noise=0.03, seed=x0, spec=0.9)
        c.shape(rect(x0, 25, x0 + 11, 27, r=1), '#3b3f48', 'bevel', bevel=1)                    # sole
        c.shape(rect(x0 + 2, 12, x0 + 8, 13), RED, 'flat', outline=False)
        c.shape(rect(x0 + 8, 21, x0 + 10, 23), CYAN, 'flat', emissive=True, outline=False)
    save(c, 'rf_boots')


def kit(name, frame, gem, star=False):
    c = Canvas()
    c.shape(rect(4, 4, 27, 27, r=3), frame, 'bevel', bevel=3, spec=1.1, noise=0.02, seed=1)
    c.shape(rect(8, 8, 23, 23, r=2), '#1f2228', 'bevel', bevel=1.5, outline=False)
    g = poly([(16, 9.5), (22, 15.5), (16, 22), (10, 15.5)])
    c.shape(g, gem, 'bevel', bevel=3, gloss=1, spec=1.4, outline=False)
    if star:
        c.shape(pix([(16, 15), (15, 16), (17, 16), (16, 17), (16, 16)]), '#ffffff', 'flat', emissive=True, outline=False, inner_outline=False)
    lv = 2 if not star else 3
    for i in range(lv):   # level pips
        c.shape(rect(6 + i * 4, 24.5, 8 + i * 4, 25.5), '#ff5a4a', 'flat', emissive=True, outline=False, inner_outline=False)
    save(c, name)



def rifle():
    c = Canvas()
    c.shape(poly([(1, 15), (9, 14), (10, 19), (3, 22), (1, 21)]), '#5a3e2a', 'bevel', bevel=2, noise=0.05, seed=3)   # stock
    c.shape(rect(8, 13, 21, 18, r=1.5), '#666b77', 'bevel', bevel=2, noise=0.03, seed=8)                            # receiver
    c.shape(rect(20, 14, 31, 16), '#4a4e58', 'cylh', spec=1.0)                                                      # long barrel
    c.shape(rect(29, 13, 31, 17), '#2a2d33', 'bevel', bevel=1)                                                      # muzzle
    c.shape(rect(10, 9, 20, 12, r=1.5), '#2f333b', 'cylh', spec=1.2)                                                # scope
    c.shape(circle(19.5, 10.5, 1.4), '#7fe8ff', 'dome', emissive=True, outline=False)                               # lens
    c.shape(rect(12, 12, 13, 13) | rect(17, 12, 18, 13), '#2a2d33', 'flat', outline=False)
    c.shape(rect(11, 15.5, 18, 15.9), CYAN, 'flat', emissive=True, outline=False, inner_outline=False)                  # energy cell
    c.shape(poly([(12, 18), (15, 18), (14, 23), (11, 23)]), '#3b3f48', 'bevel', bevel=1.5)                           # grip
    c.shape(rect(15, 18, 18, 20, r=1), '#3b3f48', 'bevel', bevel=1)
    c.shape(rect(21, 17, 26, 18), RED, 'bevel', bevel=0.8)                                                          # red stripe
    save(c, 'rf_rifle')


def railgun():
    c = Canvas()
    c.shape(rect(2, 12, 16, 21, r=2), '#5f6470', 'bevel', bevel=2.5, noise=0.03, seed=11)                           # body
    for y0 in (11, 19):
        c.shape(rect(13, y0, 31, y0 + 2.5), '#d89a3a', 'cylh', spec=1.2)                                            # copper rails
    c.shape(rect(15, 13.5, 30, 18.5), '#16323a', 'flat', outline=False)                                             # gap
    c.shape(rect(15, 15, 30, 17), '#8ff4ff', 'flat', emissive=True, outline=False, inner_outline=False)              # charge
    for x in (17, 21, 25):
        c.shape(rect(x, 10.5, x + 1.6, 21.5), '#3b3f48', 'bevel', bevel=0.8)                                       # rail clamps
    c.shape(rect(4, 14, 12, 16), CYAN, 'flat', emissive=True, outline=False, inner_outline=False)
    c.shape(circle(8, 18.5, 1.6), '#e8fdff', 'dome', emissive=True, outline=False)
    c.shape(poly([(4, 21), (9, 21), (8, 27), (3, 27)]), '#3b3f48', 'bevel', bevel=1.5)                               # grip
    c.shape(rect(1, 13, 3, 20, r=1), RED, 'bevel', bevel=1)                                                         # back cap
    save(c, 'rf_railgun')


def assault():
    c = Canvas()
    c.shape(poly([(1, 13), (6, 13), (7, 18), (2, 20), (1, 19)]), '#3b3f48', 'bevel', bevel=1.5)                     # stock
    c.shape(rect(6, 12, 19, 18, r=1.5), '#6f7480', 'bevel', bevel=2, noise=0.03, seed=5)                            # receiver
    c.shape(rect(18, 12.5, 26, 17.5, r=1), '#4a4e58', 'bevel', bevel=1.5)                                           # handguard
    for x in (19.5, 21.5, 23.5):
        c.shape(rect(x, 13.5, x + 1, 16.5), '#2a2d33', 'flat', outline=False, inner_outline=False)
    c.shape(rect(25, 14, 30, 16), '#3a3e47', 'cylh', spec=1.0)                                                      # barrel
    c.shape(rect(29, 13.5, 31, 16.5), '#2a2d33', 'bevel', bevel=1)
    c.shape(rect(8, 10, 17, 12, r=0.8), RED, 'bevel', bevel=1)                                                      # top rail
    c.shape(poly([(12, 17.5), (16.5, 17.5), (17.5, 26), (13, 26.5)]), '#3b3f48', 'bevel', bevel=1.5)                   # magazine
    c.shape(rect(14.5, 21, 14.9, 23), CYAN, 'flat', emissive=True, outline=False, inner_outline=False)
    c.shape(poly([(7, 18), (10, 18), (9, 23), (6, 23)]), '#3b3f48', 'bevel', bevel=1.5)                              # grip
    save(c, 'rf_assault_rifle')


def lance():
    c = Canvas()
    tip = poly([(30.5, 1.5), (19.5, 21.5), (10.5, 12.5)])                                                          # cone (diagonal)
    c.shape(tip, '#c9d3e0', 'cylh', spec=1.3, noise=0.02, seed=2)
    for a, b in ((0.35, 0.55), (0.6, 0.78)):                                                                       # grooves
        x0, y0 = 30.5 + (19.5 - 30.5) * a, 1.5 + (21.5 - 1.5) * a
        x1, y1 = 30.5 + (10.5 - 30.5) * b, 1.5 + (12.5 - 1.5) * b
        c.shape(line(x0, y0, x1, y1, 0.9), '#46dcf0', 'flat', emissive=True, outline=False, inner_outline=False)
    c.shape(circle(15, 17, 4.6), '#c8302c', 'dome', spec=0.9)                                                       # vamplate
    c.shape(circle(15, 17, 2), CYAN, 'dome', emissive=True, outline=False)
    c.shape(line(12, 20, 3, 29, 3.0), '#3b3f48', 'cylv')                                                            # grip
    for t in (0.3, 0.6):
        x, y = 12 - 9 * t, 20 + 9 * t
        c.shape(circle(x, y, 1.0), GOLD, 'flat', outline=False, inner_outline=False)
    c.shape(circle(2.5, 29.5, 1.8), '#9aa0ab', 'dome', spec=1.0)
    save(c, 'rf_lance')


def chip_remover():
    c = Canvas()
    c.shape(rect(18, 3, 28, 13, r=1.5), '#2f7a3a', 'bevel', bevel=1.5)                     # chip board
    for x in (19, 22, 25):
        c.shape(rect(x, 1, x + 1, 3) | rect(x, 13, x + 1, 15), GOLD, 'flat', outline=False)  # pins
    c.shape(rect(20, 5, 26, 11, r=1), '#1f2228', 'flat', outline=False)
    c.shape(rect(21.5, 6.5, 24.5, 9.5), CYAN, 'flat', emissive=True, outline=False, inner_outline=False)
    c.shape(line(16, 16, 6, 26, 2.6), '#b8bec9', 'cylv', spec=1.1)                          # tweezer arm 1
    c.shape(line(19, 14, 10, 28, 2.6), '#9aa0ab', 'cylv', spec=1.1)                         # tweezer arm 2
    c.shape(line(16, 16, 19, 13, 1.6), '#d8dde6', 'flat', outline=False)
    c.shape(circle(7, 27, 3.2), RED, 'dome', spec=0.9)                                      # grip
    save(c, 'chip_remover')

chip_remover()
rifle(); railgun(); assault(); lance()
sword(); gun(); jetpack(); eshield(); helmet(); chest(); leggings(); boots()
kit('rf_armor_kit_2', '#e4b23a', '#6fe8f0')
kit('rf_armor_kit_3', '#58c068', '#f2f2ff', star=True)
print('done')
