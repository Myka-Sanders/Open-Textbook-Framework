#!/usr/bin/env python3
"""Generate the low-poly triangle texture used behind every review banner.

Procedurally generated pattern: a grid of points, each grid cell split 
along a random diagonal, and every triangle filled with its own linear 
gradient over a base colour. Fixed seed, so the output is reproducible.

usage: python3 tools/lowpoly.py [hexcolour] [out.png]     (hexcolour: PBaccent from book/colours.tex)
"""
import sys, numpy as np
from PIL import Image

def lowpoly(base="9ED0E6", W=2600, H=800, cols=16, rows=5, seed=1879,
            dark=0.22, light=0.40, mono=False):
    rng = np.random.default_rng(seed)
    base = np.array([int(base[i:i+2], 16) for i in (0, 2, 4)], float)
    if mono: base = np.full(3, 235.0)
    xs = np.linspace(-0.04, 1.04, cols + 1) * W
    ys = np.linspace(-0.08, 1.08, rows + 1) * H
    dx, dy = xs[1] - xs[0], ys[1] - ys[0]
    P = np.zeros((rows + 1, cols + 1, 2))
    for j in range(rows + 1):
        for i in range(cols + 1):
            P[j, i] = (xs[i] + rng.uniform(-.38, .38) * dx,
                       ys[j] + rng.uniform(-.38, .38) * dy)
    tris = []
    for j in range(rows):
        for i in range(cols):
            a, b, c, d = P[j, i], P[j, i+1], P[j+1, i+1], P[j+1, i]
            if rng.random() < .5: tris += [(a, b, c), (a, c, d)]
            else:                 tris += [(a, b, d), (b, c, d)]
    img = np.zeros((H, W, 3))
    yy, xx = np.mgrid[0:H, 0:W].astype(float)
    for t in tris:
        (x1, y1), (x2, y2), (x3, y3) = t
        x0, x9 = int(max(0, min(x1, x2, x3))), int(min(W, max(x1, x2, x3)) + 1)
        y0, y9 = int(max(0, min(y1, y2, y3))), int(min(H, max(y1, y2, y3)) + 1)
        if x0 >= x9 or y0 >= y9: continue
        X, Y = xx[y0:y9, x0:x9], yy[y0:y9, x0:x9]
        den = (y2 - y3) * (x1 - x3) + (x3 - x2) * (y1 - y3)
        l1 = ((y2 - y3) * (X - x3) + (x3 - x2) * (Y - y3)) / den
        l2 = ((y3 - y1) * (X - x3) + (x1 - x3) * (Y - y3)) / den
        m = (l1 >= -1e-9) & (l2 >= -1e-9) & (1 - l1 - l2 >= -1e-9)
        if not m.any(): continue
        # gradient along a random direction across the triangle
        th = rng.uniform(0, 2 * np.pi); u = np.cos(th) * X + np.sin(th) * Y
        u = (u - u[m].min()) / max(1e-9, np.ptp(u[m]))
        v0 = rng.uniform(-dark, light); v1 = v0 + rng.uniform(-.18, .18)
        v = v0 + (v1 - v0) * u
        col = np.where(v[..., None] >= 0,
                       base + (255 - base) * v[..., None],
                       base * (1 + v[..., None]))
        img[y0:y9, x0:x9][m] = col[m]
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))

if __name__ == "__main__":
    hexc = sys.argv[1] if len(sys.argv) > 1 else "9ED0E6"
    out = sys.argv[2] if len(sys.argv) > 2 else "figures/headers/review-lowpoly.png"
    lowpoly(hexc).save(out, optimize=True)
    print("wrote", out)
