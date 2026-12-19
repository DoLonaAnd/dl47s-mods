import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from art import *
STEEL = '#8a8f9a'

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


