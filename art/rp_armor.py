import sys, os
sys.path.insert(0, os.path.dirname(__file__))
import art
from art import *

OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/rp_armor'
os.makedirs(OUT, exist_ok=True)
S = 2  # 64x32 layout drawn at 128x64
STEEL = '#70757f'; MID = '#585d68'; DARK = '#3a3e47'; RED = '#d8322e'; CYAN = '#46dcf0'


def faces(u, v, w, h, d):
    f = {'top': (u + d, v, w, d), 'bottom': (u + d + w, v, w, d), 'right': (u, v + d, d, h),
         'front': (u + d, v + d, w, h), 'left': (u + d + w, v + d, d, h), 'back': (u + d + w + d, v + d, w, h)}
    return {k: (x * S, y * S, ww * S, hh * S) for k, (x, y, ww, hh) in f.items()}


def R(f, x0=0, y0=0, x1=None, y1=None, r=0):
    """Rect inside face f, in face-local pixels (at 2x)."""
    x, y, w, h = f
    x1 = w - 1 if x1 is None else x1
    y1 = h - 1 if y1 is None else y1
    return rect(x + x0, y + y0, x + x1, y + y1, r)


def plate(c, f, col=STEEL, rows=None, seed=0):
    x, y, w, h = f
    y0, y1 = (0, h - 1) if rows is None else rows
    c.shape(R(f, 0, y0, w - 1, y1), col, 'bevel', bevel=2.2, noise=0.04, seed=seed, spec=0.7, bias=-0.2)


def layer1():
    set_size(128, 64)
    c = Canvas()
    # ---- helmet
    hf = faces(0, 0, 8, 8, 8)
    for i, (k, f) in enumerate(hf.items()):
        plate(c, f, STEEL, seed=i)
    fr = hf['front']
    c.shape(R(fr, 1, 6, 14, 10, r=1), '#1d2027', 'bevel', bevel=1, outline=False)
    c.shape(R(fr, 2, 7, 13, 9), CYAN, 'cylh', gloss=1, spec=1.2, outline=False)
    c.shape(R(fr, 6, 0, 9, 4), RED, 'bevel', bevel=1, outline=False)
    c.shape(R(fr, 3, 12, 12, 15, r=1), MID, 'bevel', bevel=1.2, outline=False)          # chin guard
    for k in ('left', 'right'):
        f = hf[k]
        c.shape(R(f, 6, 6, 9, 9, r=1), RED, 'dome', outline=False)
        c.shape(R(f, 7, 7, 8, 8), '#ff9a8a', 'flat', emissive=True, outline=False, inner_outline=False)
    c.shape(R(hf['top'], 6, 0, 9, 15), RED, 'bevel', bevel=1, outline=False)              # crest
    c.shape(R(hf['back'], 6, 0, 9, 9), RED, 'bevel', bevel=1, outline=False)
    for k in ('left', 'right', 'back'):
        c.shade(R(hf[k], 0, 11, None, 11), 0.6)
    # ---- chestplate (body)
    bf = faces(16, 16, 8, 12, 4)
    for i, k in enumerate(('front', 'back', 'left', 'right', 'top')):
        plate(c, bf[k], STEEL, rows=(0, 19) if k != 'top' else None, seed=10 + i)
    f = bf['front']
    c.shape(R(f, 0, 0, 15, 3), MID, 'bevel', bevel=1.2, outline=False)
    c.shape(circle(f[0] + 8, f[1] + 8, 4.5), '#2a2d33', 'bevel', bevel=1.2, outline=False)
    c.shape(circle(f[0] + 8, f[1] + 8, 3), CYAN, 'dome', emissive=True, outline=False)
    c.shape(R(f, 0, 15, 15, 16), RED, 'flat', outline=False)
    for yy in (4, 19):
        c.shade(R(f, 0, yy, None, yy), 0.6)
    for k in ('left', 'right'):
        c.shade(R(bf[k], 0, 15, None, 16), 0.75)
        c.shade(R(bf[k], 3, 2, 4, 12), 0.7)
    f = bf['back']
    for x0 in (2, 9):
        c.shape(R(f, x0, 3, x0 + 4, 13, r=1), '#2a2d33', 'flat', outline=False)
        for yy in range(4, 13, 2):
            c.shape(R(f, x0, yy, x0 + 4, yy), '#555a64', 'flat', outline=False, inner_outline=False)
    c.shape(R(f, 0, 15, 15, 16), RED, 'flat', outline=False)
    # ---- arms (shoulder pads + upper sleeve)
    af = faces(40, 16, 4, 12, 4)
    for i, k in enumerate(('front', 'back', 'left', 'right', 'top')):
        plate(c, af[k], MID if k == 'top' else STEEL, rows=(0, 11) if k != 'top' else None, seed=20 + i)
    for k in ('front', 'back', 'left', 'right'):
        c.shape(R(af[k], 0, 8, None, 9), RED, 'flat', outline=False)
    # ---- boots (lower legs)
    lf = faces(0, 16, 4, 12, 4)
    for i, k in enumerate(('front', 'back', 'left', 'right')):
        plate(c, lf[k], STEEL, rows=(13, 23), seed=30 + i)
        c.shape(R(lf[k], 0, 15, None, 16), RED, 'flat', outline=False)
        c.shape(R(lf[k], 0, 21, None, 23), DARK, 'bevel', bevel=1, outline=False)
    plate(c, lf['bottom'], DARK, seed=35)
    c.shape(R(lf['front'], 2, 18, 5, 19), CYAN, 'flat', emissive=True, outline=False)
    return c


def layer2():
    set_size(128, 64)
    c = Canvas()
    bf = faces(16, 16, 8, 12, 4)
    for i, k in enumerate(('front', 'back', 'left', 'right')):
        plate(c, bf[k], MID, rows=(16, 23), seed=40 + i)
        c.shape(R(bf[k], 0, 17, None, 18), RED, 'flat', outline=False)
    c.shape(R(bf['front'], 6, 19, 9, 22, r=1), '#e4b23a', 'bevel', bevel=1, spec=1.2, outline=False)   # buckle
    lf = faces(0, 16, 4, 12, 4)
    for i, k in enumerate(('front', 'back', 'left', 'right')):
        plate(c, lf[k], STEEL, rows=(0, 19), seed=50 + i)
    for k in ('front', 'left', 'right'):
        f = lf[k]
        c.shape(R(f, 1, 9, 6, 13, r=1.5), MID, 'dome', outline=False)                 # knee pad
        c.shape(R(f, 0, 3, 1, 8) if k != 'left' else R(f, 6, 3, 7, 8), RED, 'flat', outline=False)
    c.shape(R(lf['front'], 3, 15, 4, 18), CYAN, 'flat', emissive=True, outline=False)
    return c


def jetpack():
    set_size(128, 64)
    c = Canvas()
    bf = faces(16, 16, 8, 12, 4)
    # straps on front / sides
    f = bf['front']
    for x0 in (2, 11):
        c.shape(R(f, x0, 0, x0 + 2, 23), '#3a3027', 'bevel', bevel=1, noise=0.05, seed=x0)
    c.shape(R(f, 1, 9, 14, 11), '#3a3027', 'bevel', bevel=1)
    c.shape(R(f, 6, 8, 9, 12, r=1), '#c9ccd4', 'bevel', bevel=1, spec=1.2, outline=False)
    c.shape(R(f, 7, 9, 8, 11), CYAN, 'flat', emissive=True, outline=False)
    for k in ('left', 'right'):
        c.shape(R(bf[k], 2, 0, 5, 23), '#3a3027', 'bevel', bevel=1)
    c.shape(R(bf['top'], 2, 0, 4, 7) | R(bf['top'], 11, 0, 13, 7), '#3a3027', 'bevel', bevel=1)
    # tanks on the back
    f = bf['back']
    plate(c, f, MID, seed=60)
    for x0 in (1, 9):
        c.shape(R(f, x0, 1, x0 + 5, 21, r=2.5), STEEL, 'cylv', spec=1.1)
        c.shape(R(f, x0, 4, x0 + 5, 5), RED, 'flat', outline=False)
        c.shape(R(f, x0 + 1, 18, x0 + 4, 21), DARK, 'cylv', outline=False)
    c.shape(R(f, 7, 8, 8, 15), CYAN, 'flat', emissive=True, outline=False)
    return c


layer1().finish().save(f'{OUT}/rf_armor_layer_1.png')
layer2().finish().save(f'{OUT}/rf_armor_layer_2.png')
jetpack().finish().save(f'{OUT}/jetpack_layer_1.png')
set_size(32, 32)
print('done')

# chestplate with built-in jetpack: jetpack drawn over the armor layer
from PIL import Image as _I
_a = _I.open(f'{OUT}/rf_armor_layer_1.png').convert('RGBA')
_j = _I.open(f'{OUT}/jetpack_layer_1.png').convert('RGBA')
_I.alpha_composite(_a, _j).save(f'{OUT}/rf_armor_jet_layer_1.png')
