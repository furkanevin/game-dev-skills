#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Turn screenshots into maps that show what the eye overlooks. Needs Pillow and numpy.
  picture_maps.py motion a.png b.png [c.png ...] --out motion.png   same camera, frames about 1 s apart
  picture_maps.py look view.png --out look.png                      where the eye probably lands first
  picture_maps.py tone view.png --out tone.png                      light steps, warm and cool, one-hue veil
  picture_maps.py compare target.png result.png --out diff.png      concept or old picture against new one
Every map is written beside its source picture. Numbers are printed as JSON. Maps ask questions, they do not judge beauty."""
import argparse, json, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

def load(p, size=None):
    im = Image.open(p).convert('RGB')
    if size and im.size != size: im = im.resize(size, Image.LANCZOS)
    return im
def arr(im): return np.asarray(im, np.float32) / 255
def lum(a):
    l = np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4) @ np.array([.2126, .7152, .0722], np.float32)
    return np.where(l > .008856, 1.16 * np.cbrt(l) - .16, 9.033 * l)          # perceived lightness 0..1
def opp(a):                                                                     # red-green, yellow-blue
    return np.stack([a[..., 0] - a[..., 1], (a[..., 0] + a[..., 1]) / 2 - a[..., 2]], -1)
def blur(x, r):
    lo, hi = float(x.min()), float(x.max()); k = 255 / max(hi - lo, 1e-6)
    return np.asarray(Image.fromarray(((x - lo) * k).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), np.float32) / k + lo
def heat(x):
    x = np.clip(x, 0, 1)[..., None]
    s = np.array([[.02, .02, .10], [.10, .20, .60], [.10, .70, .55], [.98, .80, .15], [1, .20, .10]], np.float32)
    i = np.clip((x * 4).astype(int), 0, 3); f = x * 4 - i
    return s[i[..., 0]] * (1 - f) + s[i[..., 0] + 1] * f
def img(a): return Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
def sheet(parts, out):
    w, h = parts[0][1].size; k = min(1, 900 / w); w, h = int(w * k), int(h * k); n = len(parts); c = 2 if n > 1 else 1
    s = Image.new('RGB', (c * w, -(-n // c) * (h + 20)), (18, 18, 18)); d = ImageDraw.Draw(s)
    for i, (t, im) in enumerate(parts):
        x, y = i % c * w, i // c * (h + 20); d.text((x + 6, y + 4), t, fill=(235, 235, 235)); s.paste(im.resize((w, h)), (x, y + 20))
    s.save(out)
def grid(x, n=(4, 6)): return [[round(float(b.mean()), 3) for b in np.array_split(r, n[1], 1)] for r in np.array_split(x, n[0], 0)]

def motion(ps, out):
    ims = [load(ps[0])]; ims += [load(p, ims[0].size) for p in ps[1:]]; A = [arr(i) for i in ims]
    d = np.max([np.abs(b - a).max(-1) for a, b in zip(A, A[1:])], 0); mv = d > .03
    sheet([('first frame', ims[0]), ('movement (blue none, red strong)', img(heat(d * 4) * .8 + lum(A[0])[..., None] * .2))], out)
    g = grid(mv.astype(np.float32))
    return dict(moving_share=round(float(mv.mean()), 4), moving_share_by_cell=g, still_cells=int(sum(v < .002 for r in g for v in r)), cells=24)

def look(p, out):
    im = load(p); a = arr(im); w, h = im.size; k = 320 / max(w, h); sm = im.resize((max(1, int(w * k)), max(1, int(h * k))), Image.LANCZOS); b = arr(sm)
    ch = [lum(b), *np.moveaxis(opp(b), -1, 0)]; s = 0
    for c, wt in zip(ch, (1, .8, .8)):
        for r1, r2 in ((2, 10), (5, 25), (10, 45)): s = s + wt * np.abs(blur(c, r1) - blur(c, r2))
    s = blur(s, 5); s = (s - s.min()) / max(float(np.ptp(s)), 1e-6)
    t, pts = s.copy(), []; H, W = s.shape; yy, xx = np.mgrid[:H, :W]
    for _ in range(4):
        y, x = np.unravel_index(t.argmax(), t.shape); pts.append(dict(x=round(x / W, 3), y=round(y / H, 3), strength=round(float(t[y, x]), 2)))
        t = t * (1 - np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / (2 * 28 ** 2)))
    m = im.copy(); d = ImageDraw.Draw(m); r = w // 40
    for i, q in enumerate(pts):
        X, Y = q['x'] * w, q['y'] * h; d.ellipse([X - r, Y - r, X + r, Y + r], outline=(255, 60, 40), width=max(2, w // 400)); d.text((X + r + 3, Y - 6), str(i + 1), fill=(255, 255, 255))
    sheet([('likely stops 1-4', m), ('attention', img(heat(arr(Image.fromarray((s * 255).astype(np.uint8)).resize((w, h)).convert('RGB'))[..., 0]))),
           ('squint', im.filter(ImageFilter.GaussianBlur(w / 60))), ('thumbnail 160 px', im.resize((160, max(1, 160 * h // w))).resize((w, h), Image.NEAREST))], out)
    return dict(stops=pts)

def tone(p, out):
    im = load(p); a = arr(im); L = lum(a); o = opp(a); sat = a.max(-1) - a.min(-1); col = sat > .06
    steps = np.digitize(L, [.12, .35, .65, .88]); pal = np.array([.03, .22, .48, .76, 1.], np.float32)
    wc = np.clip(o[..., 1] * .8 + o[..., 0] * .5, -.5, .5) * 2; W = np.zeros_like(a) + (L * .35)[..., None]
    W[..., 0] += np.clip(wc, 0, 1); W[..., 1] += np.clip(wc, 0, 1) * .45; W[..., 2] += np.clip(-wc, 0, 1)
    hsv = np.asarray(im.convert('HSV'), np.float32); h = hsv[..., 0] / 255 * 2 * np.pi; ws = sat * col
    z = (ws * np.exp(1j * h)).sum() / max(float(ws.sum()), 1e-6); veil = abs(z); hue = float(np.degrees(np.angle(z)) % 360)
    off = np.abs(np.angle(np.exp(1j * (h - np.angle(z))))) > np.radians(40)
    H = np.where((col & off)[..., None], a, L[..., None] * np.array([.55, .55, .55], np.float32))
    sheet([('picture', im), ('five light steps', img(np.repeat(pal[steps][..., None], 3, -1))), ('warm orange, cool blue', img(W)), ('only colours that leave the main hue', img(H))], out)
    n = [round(float((steps == i).mean()), 3) for i in range(5)]
    return dict(light_steps_black_to_white=dict(zip(['black', 'dark', 'middle', 'light', 'white'], n)), warm_share=round(float((wc > .12).mean()), 3), cool_share=round(float((wc < -.12).mean()), 3),
                main_hue_degrees=round(hue), one_hue_strength=round(float(veil), 2), share_leaving_main_hue=round(float((col & off).mean()), 3))

def compare(p, q, out):
    x = load(p); y = load(q, x.size); a, b = arr(x), arr(y); r = max(2, x.size[0] // 160)
    la, lb = blur(lum(a), r), blur(lum(b), r); dl = lb - la; oa = np.stack([blur(c, r) for c in np.moveaxis(opp(a), -1, 0)], -1); ob = np.stack([blur(c, r) for c in np.moveaxis(opp(b), -1, 0)], -1)
    dc = np.sqrt(((ob - oa) ** 2).sum(-1)); D = np.full(a.shape, .5, np.float32); D[..., 0] += dl * 1.5; D[..., 2] -= dl * 1.5
    ed = lambda l: np.hypot(*np.gradient(blur(l, 1.5))) ; e = lambda l: np.clip(ed(l) * 12, 0, 1)
    O = np.stack([e(lum(a)), e(lum(b)), e(lum(b))], -1)
    sheet([('target', x), ('result', y), ('edges: red only target, cyan only result, white both', img(O)), ('light: orange result brighter, blue darker', img(D)), ('colour difference', img(heat(dc * 3)))], out)
    return dict(mean_light_difference=round(float(dl.mean()), 3), light_difference_by_cell=grid(dl), colour_difference_by_cell=grid(dc))

def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('map', choices=['motion', 'look', 'tone', 'compare']); a.add_argument('pictures', nargs='+'); a.add_argument('--out', default='map.png'); v = a.parse_args()
    n = len(v.pictures); need = dict(motion=(2, 99), look=(1, 1), tone=(1, 1), compare=(2, 2))[v.map]
    if not need[0] <= n <= need[1]: sys.exit(f'{v.map} needs {need[0]}{"" if need[0] == need[1] else " or more"} pictures')
    r = motion(v.pictures, v.out) if v.map == 'motion' else look(v.pictures[0], v.out) if v.map == 'look' else tone(v.pictures[0], v.out) if v.map == 'tone' else compare(*v.pictures, v.out)
    print(json.dumps(r, indent=1))
if __name__ == '__main__': main()
