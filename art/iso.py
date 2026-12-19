"""Render a block as a Minecraft-inventory style isometric cube (top + left + right faces)."""
import numpy as np
from PIL import Image


def _face(out, tex, A, B, D, shade, uv=(0, 0, 1, 1)):
    """Fill parallelogram A (u=0,v=0), B (u=1), D (v=1) with texture (u,v in uv rect)."""
    t = np.asarray(tex.convert('RGBA')).astype(float)
    th, tw = t.shape[:2]
    H, W = out.shape[:2]
    A, B, D = map(np.array, (A, B, D))
    M = np.array([B - A, D - A]).T
    Minv = np.linalg.inv(M)
    ys, xs = np.mgrid[0:H, 0:W]
    P = np.stack([xs + 0.5 - A[0], ys + 0.5 - A[1]], -1) @ Minv.T
    u, v = P[..., 0], P[..., 1]
    m = (u >= 0) & (u < 1) & (v >= 0) & (v < 1)
    u0, v0, u1, v1 = uv
    tx = np.clip(((u0 + u * (u1 - u0)) * tw).astype(int), 0, tw - 1)
    ty = np.clip(((v0 + v * (v1 - v0)) * th).astype(int), 0, th - 1)
    px = t[ty, tx]
    px[..., :3] *= shade
    sel = m & (px[..., 3] > 0)
    out[sel] = px[sel]


def cube(top, left, right=None, size=64, height=1.0, side_uv=None, outline=True):
    """height: 0..1 (slabs). side_uv: (u0,v0,u1,v1) part of the side texture to use."""
    right = right or left
    out = np.zeros((size, size, 4))
    s = size / 64.0
    cx = 32 * s
    w = 29 * s          # half width
    hq = 14.5 * s       # half height of the top rhombus
    full = 30 * s       # side height for a full block
    hh = full * height
    top_y = 3 * s + (full - hh)
    T = (cx, top_y)                    # back corner of top
    Lc = (cx - w, top_y + hq)          # left corner
    F = (cx, top_y + 2 * hq)           # front corner
    Rc = (cx + w, top_y + hq)          # right corner
    suv = side_uv or (0, 1 - height, 1, 1)
    # sides first, top last
    _face(out, left, Lc, F, (Lc[0], Lc[1] + hh), 0.78, suv)
    _face(out, right, F, Rc, (F[0], F[1] + hh), 0.60, suv)
    _face(out, top, T, Rc, Lc, 1.0)
    img = Image.fromarray(np.clip(out, 0, 255).astype(np.uint8), 'RGBA')
    if outline:
        a = np.asarray(img)[..., 3] > 0
        o = np.asarray(img).copy()
        pad = np.pad(a, 1)
        edge = a & ~(pad[:-2, 1:-1] & pad[2:, 1:-1] & pad[1:-1, :-2] & pad[1:-1, 2:])
        o[edge, :3] = (o[edge, :3] * 0.45).astype(np.uint8)
        img = Image.fromarray(o, 'RGBA')
    return img


if __name__ == '__main__':
    import sys
    t = Image.open(sys.argv[1]); s = Image.open(sys.argv[2])
    cube(t, s).resize((256, 256), Image.NEAREST).save(sys.argv[3])
