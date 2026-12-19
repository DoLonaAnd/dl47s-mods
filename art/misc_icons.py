import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from art import *
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
def save(c, n): c.finish().save(f'{OUT}/{n}.png')
# anchor points: anchor
c = Canvas()
c.shape(ring(16, 6.5, 2, 4), '#c9ccd4', 'dome', spec=1.2)
c.shape(rect(14.5, 9, 17, 25), '#8a8f9a', 'cylv', spec=1.1)
c.shape(rect(9, 12, 23, 14, r=1), '#8a8f9a', 'cylh', spec=1.1)
arc = ring(16, 17, 9, 11.5) & (YY > 19)
c.shape(arc, '#8a8f9a', 'bevel', bevel=1.5, spec=1.1)
c.shape(poly([(4, 18), (9, 22), (5, 25)]) | poly([(28, 18), (23, 22), (27, 25)]), '#8a8f9a', 'bevel', bevel=1)
c.shape(circle(25, 7, 4), '#d8322e', 'dome', spec=1.0)
c.shape(circle(25, 7, 1.5), '#ffe0d0', 'flat', outline=False, inner_outline=False)
save(c, 'anchorpoints')
# mega stacks: stacked crates + big number
c = Canvas()
for i, (x, y) in enumerate(((5, 17), (16, 17), (10.5, 7))):
    c.shape(rect(x, y, x + 10, y + 10, r=1), '#b8803c', 'bevel', bevel=2, noise=0.05, seed=i)
    c.shape(line(x + 1, y + 1, x + 9, y + 9, 1.2) | line(x + 9, y + 1, x + 1, y + 9, 1.2), '#7a5028', 'flat', outline=False, inner_outline=False)
c.shape(rect(18, 2, 30, 9, r=2), '#d8322e', 'bevel', bevel=1.5, spec=0.8)
c.shape(pix([(20, 4), (20, 5), (20, 6), (20, 7), (22, 4), (23, 4), (24, 4), (24, 5), (23, 6), (22, 7), (23, 7), (24, 7), (26, 5), (27, 4), (28, 5), (27, 6), (26, 7), (28, 7)]), '#ffffff', 'flat', outline=False, inner_outline=False)
save(c, 'megastacks')
# gui scale plus: window with magnifier
c = Canvas()
c.shape(rect(2, 4, 24, 22, r=2), '#c6c6c6', 'bevel', bevel=2, spec=0.6)
c.shape(rect(2, 4, 24, 7, r=1), '#4a86e8', 'bevel', bevel=1, outline=False)
for y in (10, 13, 16):
    c.shape(rect(5, y, 19, y + 1), '#8b8b8b', 'flat', outline=False)
c.shape(ring(21, 20, 4.5, 7), '#3a3e47', 'bevel', bevel=1.5, spec=1.0)
c.shape(circle(21, 20, 4.5), '#bfe8ff', 'flat', outline=False)
c.tint(line(18.5, 19, 20, 17.5, 1), '#ffffff', 0.7)
c.shape(line(26, 25, 30, 29, 3), '#6b4a2a', 'cylv')
save(c, 'guiscaleplus')
# player locator: compass with players
c = Canvas()
c.shape(circle(16, 16, 13), '#c9a050', 'bevel', bevel=2.2, spec=1.0)
c.shape(circle(16, 16, 10.5), '#f4f0e4', 'dome', outline=False)
c.shape(poly([(16, 6), (18.5, 16), (13.5, 16)]), '#d8322e', 'bevel', bevel=1, outline=False)
c.shape(poly([(16, 26), (18.5, 16), (13.5, 16)]), '#3a3e47', 'bevel', bevel=1, outline=False)
c.shape(circle(16, 16, 1.5), '#c9a050', 'dome', outline=False)
for x, y, col in ((9, 11, '#46a0f0'), (23, 20, '#5cbf3a'), (22, 9, '#e4b23a')):
    c.shape(circle(x, y, 1.6), col, 'dome', outline=False)
save(c, 'playerlocator')
print('ok')
