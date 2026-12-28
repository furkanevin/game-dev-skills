#!/usr/bin/env python3
"""Repair the usual leftovers of a texture bake: missed texels and normals that lean impossibly far.

python clean_bake.py --color color.png [--normal normal.png] [--marker 255,0,255] [--min-z 0.3] --out fixed

Before baking, fill every image with the marker colour (magenta by default; it must not exist on the
character) and bake with margin 0. Whatever is still marker colour was never hit.
 - used texel  = inside a UV island: any texel the bake hit, plus holes of marker colour fully enclosed by hit texels.
 - missed      = marker colour inside an island: filled from the nearest hit neighbours.
 - bad normal  = leaning more than about 70 degrees: blue channel below (min_z + 1) / 2 of full scale, that is 0.65 for 0.3, plus 2 texels around it:
                 filled from good neighbours and set back to length 1.
 - outside     = padded 16 texels outward, so mip levels do not pull the marker in.
Prints the counts and writes <out>/<name>.png and <out>/<name>_mask.png (white = changed inside an island).
Large white areas mean the bake is wrong (cage, overlap, flipped surface): fix that, do not paint over it.
An island that was missed completely looks like empty space here and stays marker colour, so it shows up in the
engine. Fill it with the median colour of its own part; never with black or with the nearest other part.
Holes open to the outside of an island cannot be told from empty space; they are padded, not counted.
Needs Python 3 with Pillow and numpy.
"""
import argparse, os
import numpy as np
from PIL import Image

a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
a.add_argument('--color', required=True); a.add_argument('--normal'); a.add_argument('--marker', default='255,0,255')
a.add_argument('--min-z', type=float, default=.3); a.add_argument('--out', default='fixed'); A = a.parse_args(); os.makedirs(A.out, exist_ok=True)
near8 = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]


def shift(m, dy, dx):
    r = np.zeros_like(m); h, w = m.shape[:2]
    r[max(dy, 0):h + min(dy, 0), max(dx, 0):w + min(dx, 0)] = m[max(-dy, 0):h + min(-dy, 0), max(-dx, 0):w + min(-dx, 0)]; return r


def grow(m, n):
    for _ in range(n): m = m | np.any([shift(m, *d) for d in near8], 0)
    return m


def fill(img, good, want, limit):
    img = img.copy(); good = good.copy()
    for _ in range(limit):
        todo = want & ~good
        if not todo.any(): break
        s = sum(shift(img * good[..., None], *d) for d in near8); c = sum(shift(good.astype(float), *d) for d in near8); hit = todo & (c > 0)
        if not hit.any(): break
        img[hit] = s[hit] / c[hit][:, None]; good |= hit
    if limit > 16 and (want & ~good).any(): print(f'WARNING: {int((want & ~good).sum())} texels were too far from good ones and stay unfilled.')
    return img


def outside(missed):
    """Marker texels connected to the picture border, spread along whole rows and columns at a time."""
    m = np.pad(missed, 1, constant_values=True); r = np.zeros_like(m); r[0] = r[-1] = True; r[:, 0] = r[:, -1] = True

    def along(m, r):
        run = np.cumsum(~m.ravel()) * 1 + np.repeat(np.arange(m.shape[0]), m.shape[1]) * (m.size + 1)
        _, run = np.unique(run, return_inverse=True); hit = np.zeros(run.max() + 1, bool); hit[run[(r & m).ravel()]] = True
        return hit[run].reshape(m.shape) & m
    while True:
        n = along(m, r); n = along(m.T, n.T).T
        if n.sum() == (r & m).sum(): return n[1:-1, 1:-1]
        r = n


load = lambda p: np.asarray(Image.open(p).convert('RGB')).astype(float)
def save(path, img, mask):
    n = os.path.splitext(os.path.basename(path))[0]; Image.fromarray(np.clip(img + .5, 0, 255).astype('uint8')).save(f'{A.out}/{n}.png'); Image.fromarray((mask * 255).astype('uint8')).save(f'{A.out}/{n}_mask.png')


mk = np.array([int(v) for v in A.marker.split(',')], float); col = load(A.color); missed = np.abs(col - mk).max(2) < 40
out = outside(missed); hole = missed & ~out; island = ~out
if missed.all(): raise SystemExit('The whole colour image is marker colour: the bake did not run.')
print(f'island texels {int(island.sum())}, missed inside islands {int(hole.sum())}')
save(A.color, fill(fill(col, ~missed, island, 400), island, grow(island, 16), 16), hole)
if A.normal:
    n = load(A.normal)
    if n.shape != col.shape: raise SystemExit('Colour and normal must have the same size.')
    low = island & ~hole & (n[..., 2] / 255 * 2 - 1 < A.min_z); bad = (grow(low, 2) & island) | hole
    v = fill(n / 255 * 2 - 1, island & ~bad, island, 400); v = v / np.maximum(np.linalg.norm(v, axis=2, keepdims=True), 1e-6)
    print(f'normals leaning too far {int(low.sum())}, replaced with border {int(bad.sum())}')
    save(A.normal, fill((v + 1) * 127.5, island, grow(island, 16), 16), bad)
