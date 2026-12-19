"""Small 32x32 pixel-art renderer: shapes -> height field -> lit, palette-quantised pixels.

Light comes from the top-left. Each layer has a base colour; a 7-step hue-shifted ramp is built
from it (cool dark shadows, warm light highlights). Shapes are drawn in order (later on top).
"""
import colorsys
import math
import numpy as np
from PIL import Image

N = 32
W = H = 32
YY, XX = np.mgrid[0:N, 0:N].astype(float) + 0.5


def set_size(w, h):
    """Change the canvas size used by shapes and new canvases."""
    global W, H, XX, YY
    W, H = w, h
    YY, XX = np.mgrid[0:h, 0:w].astype(float) + 0.5
LIGHT = np.array([-0.55, -0.65, 0.75])
LIGHT = LIGHT / np.linalg.norm(LIGHT)


# ---------------------------------------------------------------- colour
def hexc(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def ramp(base, steps=7, spread=1.0):
    """Hue-shifted ramp dark -> light around base (base sits at index steps//2)."""
    r, g, b = [c / 255 for c in base]
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    out = []
    mid = steps // 2
    for i in range(steps):
        t = (i - mid) / mid * spread  # -1 .. 1
        if t < 0:   # shadow: darker, a bit more saturated, hue towards blue/purple
            hh = h + (0.66 - h) * 0.10 * -t if s > 0.08 else h
            ss = min(1, s * (1 + 0.25 * -t))
            vv = v * (1 + 0.55 * t)
        else:       # light: brighter, less saturated, hue towards yellow
            hh = h + (0.14 - h) * 0.08 * t if s > 0.08 else h
            ss = s * (1 - 0.35 * t)
            vv = v + (1 - v) * 0.75 * t
        rr, gg, bb = colorsys.hsv_to_rgb(hh % 1, max(0, min(1, ss)), max(0, min(1, vv)))
        out.append((int(rr * 255), int(gg * 255), int(bb * 255)))
    return out


# ---------------------------------------------------------------- shapes (boolean masks)
def ellipse(cx, cy, rx, ry):
    return ((XX - cx) / rx) ** 2 + ((YY - cy) / ry) ** 2 <= 1.0


def circle(cx, cy, r):
    return ellipse(cx, cy, r, r)


def rect(x0, y0, x1, y1, r=0):
    """Inclusive pixel rect [x0..x1]x[y0..y1] with optional rounded corners."""
    m = (XX >= x0) & (XX <= x1 + 1) & (YY >= y0) & (YY <= y1 + 1)
    if r > 0:
        cx = np.clip(XX, x0 + r, x1 + 1 - r)
        cy = np.clip(YY, y0 + r, y1 + 1 - r)
        m &= (XX - cx) ** 2 + (YY - cy) ** 2 <= r * r
    return m


def poly(pts):
    """Polygon (pixel-centre test), points in pixel coordinates."""
    x, y = XX, YY
    inside = np.zeros(XX.shape, bool)
    n = len(pts)
    for i in range(n):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % n]
        cond = ((y1 > y) != (y2 > y))
        xin = (x2 - x1) * (y - y1) / ((y2 - y1) if y2 != y1 else 1e-9) + x1
        inside ^= cond & (x < xin)
    return inside


def line(x0, y0, x1, y1, w=1.5):
    dx, dy = x1 - x0, y1 - y0
    L2 = dx * dx + dy * dy or 1e-9
    t = np.clip(((XX - x0) * dx + (YY - y0) * dy) / L2, 0, 1)
    px, py = x0 + t * dx, y0 + t * dy
    return (XX - px) ** 2 + (YY - py) ** 2 <= (w / 2) ** 2


def ring(cx, cy, r0, r1):
    d = (XX - cx) ** 2 + (YY - cy) ** 2
    return (d <= r1 * r1) & (d >= r0 * r0)


def pix(points):
    m = np.zeros(XX.shape, bool)
    for x, y in points:
        if 0 <= x < W and 0 <= y < H:
            m[y, x] = True
    return m


# ---------------------------------------------------------------- distance / height
def dist_in(mask):
    """Chamfer distance (pixels) from each inside pixel to the nearest outside pixel."""
    INF = 1e9
    d = np.where(mask, INF, 0.0)
    pad = np.pad(d, 1, constant_values=0.0)
    a, b = 1.0, 1.4142
    H, W = pad.shape
    for y in range(1, H - 1):
        for x in range(1, W - 1):
            if pad[y, x] > 0:
                pad[y, x] = min(pad[y, x], pad[y, x - 1] + a, pad[y - 1, x] + a, pad[y - 1, x - 1] + b, pad[y - 1, x + 1] + b)
    for y in range(H - 2, 0, -1):
        for x in range(W - 2, 0, -1):
            if pad[y, x] > 0:
                pad[y, x] = min(pad[y, x], pad[y, x + 1] + a, pad[y + 1, x] + a, pad[y + 1, x + 1] + b, pad[y + 1, x - 1] + b)
    return pad[1:-1, 1:-1]


def height(mask, style, bevel=2.5):
    d = dist_in(mask)
    if style == 'dome':
        m = max(1.0, d.max())
        return np.sqrt(np.clip(d / m, 0, 1)) * m * 0.9
    if style == 'bevel':
        return np.minimum(d, bevel)
    if style == 'cylv':   # cylinder with vertical axis (shaded across x)
        xs = np.where(mask.any(0))[0]
        if len(xs) == 0:
            return d * 0
        c, r = (xs.min() + xs.max() + 1) / 2, (xs.max() + 1 - xs.min()) / 2
        return np.sqrt(np.clip(1 - ((XX - c) / r) ** 2, 0, 1)) * r
    if style == 'cylh':
        ys = np.where(mask.any(1))[0]
        if len(ys) == 0:
            return d * 0
        c, r = (ys.min() + ys.max() + 1) / 2, (ys.max() + 1 - ys.min()) / 2
        return np.sqrt(np.clip(1 - ((YY - c) / r) ** 2, 0, 1)) * r
    return np.minimum(d, 1.0)   # flat (tiny edge bevel)


def normals(h, mask):
    hp = np.where(mask, h, 0)
    gx = np.zeros_like(hp)
    gy = np.zeros_like(hp)
    gx[:, 1:-1] = (hp[:, 2:] - hp[:, :-2]) / 2
    gy[1:-1, :] = (hp[2:, :] - hp[:-2, :]) / 2
    gx[:, 0] = hp[:, 1] - hp[:, 0]
    gx[:, -1] = hp[:, -1] - hp[:, -2]
    gy[0, :] = hp[1, :] - hp[0, :]
    gy[-1, :] = hp[-1, :] - hp[-2, :]
    n = np.dstack([-gx, -gy, np.ones_like(hp)])
    return n / np.linalg.norm(n, axis=2, keepdims=True)


# ---------------------------------------------------------------- canvas
class Canvas:
    def __init__(self, bg=None, size=N):
        self.rgba = np.zeros((H, W, 4), np.uint8)
        if bg is not None:
            self.rgba[:, :] = list(bg) + [255]
        self.alpha_mask = np.zeros((H, W), bool) if bg is None else np.ones((H, W), bool)
        self.owner = -np.ones((H, W), int)   # layer index per pixel, for outlines
        self.layers = []

    def shape(self, mask, color, style='bevel', bevel=2.0, noise=0.0, seed=0, outline=True, contrast=1.0,
              emissive=False, spec=0.6, steps=7, inner_outline=True, gloss=0.0, light=None, bias=0.0):
        """Draw a lit shape. color: (r,g,b) or hex string."""
        if isinstance(color, str):
            color = hexc(color)
        mask = mask.copy()
        if not mask.any():
            return self
        rp = ramp(color, steps)
        if emissive:
            idx = np.full((H, W), steps - 2)
            hgt = height(mask, 'dome')
            idx = np.where(hgt > hgt.max() * 0.55, steps - 1, idx)
        else:
            h = height(mask, style, bevel)
            n = normals(h * contrast, mask)
            L = LIGHT if light is None else light
            diff = np.clip((n * L).sum(2), 0, 1)
            # specular (half vector with view (0,0,1))
            hv = L + np.array([0, 0, 1.0])
            hv /= np.linalg.norm(hv)
            sp = np.clip((n * hv).sum(2), 0, 1) ** (18 if gloss == 0 else 40)
            val = 0.15 + bias + 0.95 * diff + spec * sp * (1 + gloss)
            if noise > 0:
                rng = np.random.default_rng(seed)
                val = val + rng.normal(0, noise, (H, W))
            # ordered dither (2x2 bayer) for smoother ramps
            bayer = np.array([[0, 2], [3, 1]]) / 4 - 0.375
            val = val + np.tile(bayer, (H // 2, W // 2)) * 0.14
            idx = np.clip(np.round(val * (steps - 1) - 0.4), 0, steps - 1).astype(int)
        cols = np.array(rp)[idx]
        self.rgba[mask, :3] = cols[mask]
        self.rgba[mask, 3] = 255
        li = len(self.layers)
        self.layers.append(dict(mask=mask, ramp=rp, outline=outline, inner=inner_outline))
        self.owner[mask] = li
        self.alpha_mask |= mask
        return self

    def flat(self, mask, color, alpha=255):
        if isinstance(color, str):
            color = hexc(color)
        self.rgba[mask, :3] = color
        self.rgba[mask, 3] = alpha
        self.alpha_mask |= mask
        return self

    def tint(self, mask, color, k=0.5):
        if isinstance(color, str):
            color = hexc(color)
        m = mask & self.alpha_mask
        c = self.rgba[m, :3].astype(float)
        self.rgba[m, :3] = (c * (1 - k) + np.array(color) * k).astype(np.uint8)
        return self

    def shade(self, mask, f):
        m = mask & self.alpha_mask
        c = self.rgba[m, :3].astype(float) * f
        self.rgba[m, :3] = np.clip(c, 0, 255).astype(np.uint8)
        return self

    def finish(self, outline_color=None, selout=True):
        """Outer outline: darkest ramp tone of the owning layer (selective outline)."""
        a = self.alpha_mask
        out = self.rgba.copy()
        Hh, Ww = a.shape
        for y in range(Hh):
            for x in range(Ww):
                if not a[y, x]:
                    continue
                li = self.owner[y, x]
                edge_out = False
                edge_in = False
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    xx, yy = x + dx, y + dy
                    if not (0 <= xx < Ww and 0 <= yy < Hh) or not a[yy, xx]:
                        edge_out = True
                    elif li >= 0 and self.owner[yy, xx] != li and self.owner[yy, xx] < li:
                        edge_in = True
                if li < 0:
                    continue
                L = self.layers[li]
                if edge_out and L['outline']:
                    c = np.array(L['ramp'][0]) * 0.55 if outline_color is None else np.array(outline_color)
                    if selout and (dx_light(x, y, a)):
                        c = np.array(L['ramp'][0]) * 0.8
                    out[y, x, :3] = c.astype(np.uint8)
                elif edge_in and L['inner']:
                    out[y, x, :3] = (np.array(L['ramp'][1]) * 0.85).astype(np.uint8)
        self.rgba = out
        return self

    def image(self):
        return Image.fromarray(self.rgba, 'RGBA')

    def save(self, path):
        self.image().save(path)


def dx_light(x, y, a):
    """True if the transparent neighbour is on the lit (top/left) side -> softer outline."""
    Hh, Ww = a.shape
    up = y - 1 < 0 or not a[y - 1, x]
    left = x - 1 < 0 or not a[y, x - 1]
    down = y + 1 >= Hh or not a[y + 1, x]
    right = x + 1 >= Ww or not a[y, x + 1]
    return (up or left) and not (down or right)


def sheet(paths, out, scale=4, cols=8, bg=(96, 96, 104)):
    ims = [Image.open(p).convert('RGBA') for p in paths]
    S = N * scale + 8
    rows = (len(ims) + cols - 1) // cols
    sh = Image.new('RGBA', (cols * S, rows * S), bg + (255,))
    for i, im in enumerate(ims):
        im = im.resize((im.width * scale, im.height * scale), Image.NEAREST)
        sh.paste(im, ((i % cols) * S + 4, (i // cols) * S + 4), im)
    sh.save(out)
