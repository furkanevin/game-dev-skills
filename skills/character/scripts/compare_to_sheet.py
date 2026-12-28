#!/usr/bin/env python3
"""Measure a render against a drawing of the same view and lay one over the other.

python compare_to_sheet.py drawing.png render.png --out check/front
    [--ref-box x0,y0,x1,y1] [--render-box x0,y0,x1,y1]   crop one view out of a sheet (pixels)
    [--points points.json]                              named landmarks in both pictures
    [--bands 12] [--tolerance 0.01]

Both pictures need one plain background (or transparency) and the same view, pose and lens
(orthographic is best). The two outlines are scaled to the same height, bottom on bottom, centred
on the middle of the outline, or on the landmark named "centre" when points.json has one.

points.json: {"eye_L": {"ref": [412, 217], "render": [530, 291]}, ...}, pixels of the uncropped pictures.

Writes <out>.jpg (drawing | render | outlines over the drawing | difference map) and <out>.json.
Prints widths by height and landmark offsets as fractions of total height, largest first.
Needs Python 3 with Pillow and numpy.
"""
import argparse, json, os
import numpy as np
from PIL import Image, ImageDraw

a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
a.add_argument('drawing'); a.add_argument('render'); a.add_argument('--out', default='compare')
a.add_argument('--ref-box'); a.add_argument('--render-box'); a.add_argument('--points')
a.add_argument('--bands', type=int, default=12); a.add_argument('--tolerance', type=float, default=.01)
A = a.parse_args(); H = 900


def load(path, box):
    im = Image.open(path).convert('RGBA'); x0 = y0 = 0
    if box:
        b = [int(v) for v in box.split(',')]; im = im.crop(b); x0, y0 = b[:2]
    q = np.asarray(im).astype(float); alpha = q[..., 3]
    if alpha.min() < 128: mask = alpha > 128
    else:
        rgb = q[..., :3]; edge = np.concatenate([rgb[:4].reshape(-1, 3), rgb[:, :4].reshape(-1, 3), rgb[:, -4:].reshape(-1, 3)])
        bg = np.median(edge, 0); noise = np.percentile(np.abs(edge - bg).max(1), 95); mask = np.abs(rgb - bg).max(2) > max(24, noise * 1.6)
    rows = np.nonzero(mask.sum(1) > max(2, mask.shape[1] * .004))[0]
    if len(rows) < 20: raise SystemExit(f'{path}: no figure found. Use a plain background or a box.')
    cols = np.nonzero(mask[rows[0]:rows[-1] + 1].sum(0) > 2)[0]
    if rows[0] == 0 or cols[0] == 0 or cols[-1] == mask.shape[1] - 1: print(f'WARNING {path}: figure touches the picture edge; the crop or background is wrong.')
    return im, mask, (rows[0], rows[-1] + 1, cols[0], cols[-1] + 1), (x0, y0)


def place(item, centre):
    im, mask, (t, b, l, r), off = item; s = H / (b - t); cx = centre - off[0] if centre is not None else (l + r) / 2
    W = int(H * 1.5); size = (round(im.width * s), round(im.height * s)); at = (round(W / 2 - cx * s), round(40 - t * s))
    pic = Image.new('RGB', (W, H + 80), (235, 235, 235)); small = im.resize(size, Image.LANCZOS); pic.paste(small, at, small)
    m = Image.new('L', (W, H + 80)); m.paste(Image.fromarray((mask * 255).astype('uint8')).resize(size), at)
    return pic, np.asarray(m) > 128, lambda p: (((p[0] - off[0]) - cx) / (b - t), (b - (p[1] - off[1])) / (b - t))


pts = json.load(open(A.points, encoding='utf-8')) if A.points else {}
c = pts.get('centre'); R = place(load(A.drawing, A.ref_box), c and c['ref'][0]); M = place(load(A.render, A.render_box), c and c['render'][0])
W = R[0].width; rows = []
for i in range(A.bands):
    h = 1 - (i + .5) / A.bands; y = int(40 + (1 - h) * H); v = []
    for m in (R[1], M[1]):
        x = np.nonzero(m[y - 2:y + 3].any(0))[0]; v.append(((x[0] - W / 2) / H, (x[-1] - W / 2) / H) if len(x) else (0., 0.))
    (l0, r0), (l1, r1) = v; rows.append(dict(height=round(h, 3), ref_width=round(r0 - l0, 3), render_width=round(r1 - l1, 3), left=round(l1 - l0, 3), right=round(r1 - r0, 3)))
marks = []
for n, p in pts.items():
    if n == 'centre': continue
    p0, p1 = R[2](p['ref']), M[2](p['render']); marks.append(dict(name=n, sideways=round(p1[0] - p0[0], 3), up=round(p1[1] - p0[1], 3)))
marks.sort(key=lambda m: -max(abs(m['sideways']), abs(m['up'])))
edge = lambda m: m & ~(np.roll(m, 2, 0) & np.roll(m, -2, 0) & np.roll(m, 2, 1) & np.roll(m, -2, 1))
over = np.asarray(R[0]).copy(); over[edge(R[1])] = (0, 120, 255); over[edge(M[1])] = (255, 40, 40)
gray = lambda im: np.asarray(im.convert('L')).astype(float); d = np.abs(gray(R[0]) - gray(M[0])); d[~(R[1] | M[1])] = 0
heat = np.stack([np.clip(d * 3, 0, 255), np.clip(d * 1.2, 0, 255), np.where(R[1] ^ M[1], 255, 30)], 2).astype('uint8')
sheet = Image.new('RGB', (W * 4, H + 80))
for k, im in enumerate((R[0], M[0], Image.fromarray(over), Image.fromarray(heat))): sheet.paste(im, (W * k, 0))
draw = ImageDraw.Draw(sheet)
for k, t in enumerate(('drawing', 'render', 'blue = drawing, red = render', 'bright = tone differs, blue = only one has it')): draw.text((W * k + 12, 10), t, fill=(200, 30, 30))
os.makedirs(os.path.dirname(os.path.abspath(A.out)), exist_ok=True); sheet.save(A.out + '.jpg', quality=90)
iou = (R[1] & M[1]).sum() / (R[1] | M[1]).sum()
json.dump(dict(outline_overlap=round(float(iou), 3), rows=rows, landmarks=marks), open(A.out + '.json', 'w'), indent=1)
print(f'Outline overlap {iou:.3f}. All numbers are fractions of total height; minus = render is further left / lower.')
print('height  ref width  render width  left edge  right edge')
for r in sorted(rows, key=lambda r: -max(abs(r['left']), abs(r['right']))):
    print(f"{r['height']:.2f}    {r['ref_width']:.3f}      {r['render_width']:.3f}         {r['left']:+.3f}     {r['right']:+.3f}" + ('   <-- over tolerance' if max(abs(r['left']), abs(r['right'])) > A.tolerance else ''))
for m in marks: print(f"landmark {m['name']}: sideways {m['sideways']:+.3f}, up {m['up']:+.3f}" + ('   <-- over tolerance' if max(abs(m['sideways']), abs(m['up'])) > A.tolerance else ''))
