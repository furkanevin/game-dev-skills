#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Measure, map and screen a captured game effect over time. Needs Pillow and NumPy.

Usage:
  python scripts/effect_check.py out/play [--before other/play] [--stills 8]
  python scripts/effect_check.py --frames folder --fps 60 [--without folder] [--loop 2.0] [--stills 8]

Outputs: strip.png, curves.png, when.png, how_long.png, path.png, layers.png (if layers),
danger.png (if danger masks), before_diff.png (if --before), report.md, report.json.
Produces questions, not verdicts. Does not judge beauty.
"""

import argparse
import json
import math
import re
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

# --- Thresholds (each explained in one line) ---
VIS_LUM_THRESH = 0.03          # Linear luminance delta above which a pixel counts as visibly changed (trial baseline).
VIS_LIGHTNESS_THRESH = 0.06    # Perceptual lightness (CIE L* 0..1) delta so changes on dark backgrounds are not missed.
VIS_COLOR_THRESH = 0.06        # Linear RGB Euclidean distance for equal-luminance chromatic tint changes.
STRONG_LUM_THRESH = 0.06       # Stronger linear luminance delta used for opaque/heavy occlusion checks.
FIRST_VISIBLE_AREA = 0.001     # Minimum changed screen fraction (0.1%) to count the effect as visibly started.
LATE_ONSET_MS = 60.0           # First-visible delay (ms) on non-loop, non-warning effects that may feel unresponsive.
DEAD_LAYER_AREA = 0.001        # Peak screen fraction below which a layer may contribute almost nothing.
DEAD_LAYER_LUM = 0.015         # 99.9th-percentile linear luminance delta below which a layer contributes almost nothing.
TARGET_OCCLUDE_SHARE = 0.35    # Share of a target mask covered at once to consider it heavily obscured.
TARGET_OCCLUDE_MS = 120.0      # Continuous occlusion duration (ms) above TARGET_OCCLUDE_SHARE that risks hiding a target.
TARGET_INTRUDE_UNION = 0.20    # Cumulative fraction of a protected target touched over time (catches thin rain/streaks).
TARGET_INTRUDE_MEAN = 0.015    # Minimum mean per-frame coverage required alongside cumulative intrusion to avoid single-spark noise.
DANGER_WARN_MIN_MS = 200.0     # Minimum warning lead time (ms) before danger activates (~simple human reaction time).
DANGER_MISSED_THRESH = 0.15    # Fraction of real dangerous area not visually indicated during active danger.
DANGER_EXTRA_THRESH = 0.35     # Fraction of indicated area that falls outside the real dangerous zone.
DANGER_STALE_MS = 150.0        # How long (ms) the danger perimeter/zone stays visibly lit after danger has ended.
DANGER_STALE_PERIM = 0.45      # Share of the former danger perimeter still visibly lit to count as a lingering live cue.
LOOP_SEAM_RATIO = 2.2          # Seam frame difference / median internal frame difference above which a loop jump is suspected.
LOOP_ACCEL_RATIO = 2.4         # Seam velocity jump / median internal velocity jump above which a motion snap is suspected.
LOOP_INTERNAL_JUMP_RATIO = 4.5 # Peak internal frame jump / median internal diff inside a loop catching off-seam resets.
LOOP_STUTTER_RATIO = 0.20      # Seam difference / median internal difference below which a duplicate/frozen seam is suspected.
REPEAT_CYCLE_RATIO = 0.15      # Ratio of shifted frame diff to typical internal diff below which an identical sub-cycle is flagged.
SYNC_CORR_THRESH = 0.92        # Zero-lag correlation between separated oscillating lobes suggesting identical in-step clones.
SYNC_MIN_REVERSALS = 2         # Minimum oscillation turns (reversals) per element so one-shot blasts/rings are excluded.
SYNC_MIN_REGIONS = 3           # Minimum separate connected regions of comparable size to test for in-step repeated elements.
SYNC_SIZE_RATIO = 0.30         # Minimum component area / largest component area to count as a comparable repeated element.
SYNC_ACTIVE_FRAC = 0.60        # Minimum fraction of active frames with separate comparable regions (excludes single connected objects).
SYNC_CONNECTED_SHARE = 0.70    # If one soft-threshold region holds >= 70% of pixels for most active frames, treat as one connected area.
POP_MAX_FRAMES = 3             # Maximum dropout duration (frames) to flag as a momentary pop (longer blinks belong to flash screen).
POP_DROP_RATIO = 0.25          # Area or brightness <= 25% of both flanking frames counts as a momentary dropout.
POP_SPIKE_RATIO = 1.55         # Single-frame area or brightness >= 1.55x the higher neighbour counts as a momentary spike.
POP_MIN_AREA_JUMP = 0.003      # Minimum absolute screen-fraction jump above neighbours for a whole-effect size spike.
POP_MIN_LUM_JUMP = 0.003       # Minimum absolute mean |dY| jump above neighbours for a whole-effect brightness spike.
POP_MIN_PEAK_LUM_JUMP = 0.12   # Minimum absolute peak |dY| jump above neighbours for a localized brightness spike.
RIGID_SPAN_PX = 28.0           # Minimum horizontal or vertical emitter travel (px) before testing for rigid layer parenting.
RIGID_MIN_HEIGHT_PX = 60.0     # Minimum vertical plume height (px) before testing upper-vs-lower rigid lockstep.
RIGID_CORR_THRESH = 0.94       # Zero-lag correlation between upper and lower halves of a tall moving plume indicating glued motion.
RIGID_AMP_RATIO = 0.85         # Upper-vs-lower horizontal amplitude ratio above which a plume moves rigidly instead of trailing.
WCAG_LUM_DELTA = 0.10          # WCAG 2.2 general flash minimum opposing relative luminance transition.
WCAG_DARK_MAX = 0.80           # WCAG 2.2 general flash requirement: darker state relative luminance must be below 0.80.
WCAG_RED_SAT = 0.80            # WCAG 2.2 saturated red ratio: linear R / (R + G + B) >= 0.80.
WCAG_RED_DELTA = 20.0          # WCAG 2.2 saturated red transition: change in max(0, R - G - B) * 320 >= 20.
WCAG_MAX_FLASHES_PER_S = 3.0   # WCAG 2.2 limit: more than 3 opposing flash pairs (> 6 transitions, i.e. >= 7) in any 1 s window.
WCAG_LOCAL_PIX_FRAC = 0.25     # WCAG 2.2 area rule: >= 25% of pixels in any local 10-degree visual-field block flashing at once.
WCAG_GRID = (5, 8)             # Local visual-field analysis grid (rows x cols; 2x2 blocks ~ 10% of screen = 10-degree field).
SIDEWAYS_SHIFT_CORR = 0.84     # Non-zero horizontal shift correlation on horizontal time slice suggesting sideways slide/swing.
SIDEWAYS_SHIFT_GAIN = 0.05     # Minimum correlation gain of sideways shift over zero-shift to flag travelling sideways wave.
RETURN_STATE_PEAK = 0.78       # Temporal autocorrelation secondary peak above which the shape returns to earlier states.
RETURN_STATE_REBOUND = 0.20    # Minimum rise above the preceding autocorrelation trough to confirm periodic return/swing.

# Precomputed exact W3C WCAG 2.2 sRGB -> linear LUT for 8-bit images
_U8 = np.arange(256, dtype=np.float32) / 255.0
SRGB_TO_LIN = np.where(_U8 <= 0.04045, _U8 / 12.92, ((_U8 + 0.055) / 1.055) ** 2.4).astype(np.float32)
LUM_WEIGHTS = np.array([0.2126, 0.7152, 0.0722], dtype=np.float32)
_Y4096 = np.linspace(0.0, 1.0, 4096, dtype=np.float32)
LUM_TO_LSTAR = np.where(_Y4096 > 0.008856, 1.16 * np.cbrt(_Y4096) - 0.16, 9.033 * _Y4096).astype(np.float32)


def get_font(size=13):
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


def lin_rgb(rgb_u8):
    return SRGB_TO_LIN[rgb_u8]


def lum_from_lin(lin):
    return lin[..., 0] * 0.2126 + lin[..., 1] * 0.7152 + lin[..., 2] * 0.0722


def lightness_from_lum(y):
    # Fast LUT CIE L* normalized to 0..1 for uniform dark/light change sensitivity
    idx = np.clip((y * 4095.0).astype(np.int32), 0, 4095)
    return LUM_TO_LSTAR[idx]


def encode_srgb_gray(y):
    u = np.where(y <= 0.0031308, 12.92 * y, 1.055 * np.maximum(y, 0.0) ** (1.0 / 2.4) - 0.055)
    g = np.clip(u * 255.0 + 0.5, 0, 255).astype(np.uint8)
    return np.repeat(g[..., None], 3, axis=-1)


def load_rgb(path):
    return np.asarray(Image.open(path).convert('RGB'), dtype=np.uint8)


def load_mask(path):
    im = Image.open(path)
    arr = np.asarray(im)
    if arr.ndim == 3:
        arr = arr[..., 0]
    return arr > 127


def ramp_color(t, stops):
    t = np.clip(t, 0.0, 1.0)
    n = len(stops) - 1
    scaled = t * n
    idx = np.clip(scaled.astype(np.int32), 0, n - 1)
    frac = (scaled - idx)[..., None]
    stops_arr = np.asarray(stops, dtype=np.float32)
    return stops_arr[idx] * (1.0 - frac) + stops_arr[idx + 1] * frac


TIMELINE_STOPS = [
    [0.08, 0.25, 0.85],  # early: royal blue
    [0.05, 0.78, 0.88],  # cyan
    [0.18, 0.85, 0.35],  # green
    [0.98, 0.88, 0.15],  # yellow
    [0.98, 0.45, 0.10],  # orange
    [0.92, 0.12, 0.22],  # late: red
]

DURATION_STOPS = [
    [0.05, 0.04, 0.14],
    [0.35, 0.10, 0.55],
    [0.82, 0.22, 0.42],
    [0.98, 0.55, 0.12],
    [1.00, 0.96, 0.55],
]


def fill_enclosed(mask_bool):
    """Fill enclosed holes inside a binary mask (e.g. hollow warning rings) using exact scanline exterior flood-fill."""
    if not mask_bool.any():
        return mask_bool.copy()
    ys, xs = np.where(mask_bool)
    y0, y1 = int(ys.min()), int(ys.max()) + 1
    x0, x1 = int(xs.min()), int(xs.max()) + 1
    sub = mask_bool[y0:y1, x0:x1]
    sh, sw = sub.shape
    H, W = sh + 2, sw + 2
    blk = bytearray(H * W)
    # Copy sub into 1-px padded interior
    sub_bytes = sub.astype(np.uint8).tobytes()
    for r in range(sh):
        off_dst = (r + 1) * W + 1
        off_src = r * sw
        blk[off_dst:off_dst + sw] = sub_bytes[off_src:off_src + sw]
    vis = bytearray(H * W)
    stack = [(0, 0)]
    while stack:
        y, x = stack.pop()
        row = y * W
        if vis[row + x] or blk[row + x]:
            continue
        lx = x
        while lx > 0 and not vis[row + lx - 1] and not blk[row + lx - 1]:
            lx -= 1
        rx = x
        while rx < W - 1 and not vis[row + rx + 1] and not blk[row + rx + 1]:
            rx += 1
        vis[row + lx:row + rx + 1] = b'\x01' * (rx - lx + 1)
        for ny in (y - 1, y + 1):
            if 0 <= ny < H:
                nrow = ny * W
                in_span = False
                for sx in range(lx, rx + 1):
                    if not vis[nrow + sx] and not blk[nrow + sx]:
                        if not in_span:
                            stack.append((ny, sx))
                            in_span = True
                    else:
                        in_span = False
    sub_filled = np.frombuffer(vis, dtype=np.uint8).reshape(H, W)[1:-1, 1:-1] == 0
    out = np.zeros_like(mask_bool)
    out[y0:y1, x0:x1] = sub_filled
    return out


def mask_perimeter(mask_bool, thickness=2):
    """Return a thin band around the outer/inner boundary of a binary mask."""
    if not mask_bool.any():
        return np.zeros_like(mask_bool)
    from PIL import ImageFilter
    u8 = (mask_bool.astype(np.uint8) * 255)
    im = Image.fromarray(u8, mode='L')
    k = 2 * thickness + 1
    dil = np.asarray(im.filter(ImageFilter.MaxFilter(k))) > 127
    ero = np.asarray(im.filter(ImageFilter.MinFilter(k))) > 127
    return dil & ~ero


def natural_sort_key(p):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r'(\d+)', p.name)]


def pearson_corr(a, b):
    a = np.asarray(a, dtype=np.float64)
    b = np.asarray(b, dtype=np.float64)
    if a.size < 4:
        return 0.0
    a = a - a.mean()
    b = b - b.mean()
    da = np.linalg.norm(a)
    db = np.linalg.norm(b)
    if da < 1e-9 or db < 1e-9:
        return 0.0
    return float(np.dot(a, b) / (da * db))


def best_lag_corr(a, b, max_lag=12):
    """Return (best_lag_frames, best_corr, zero_lag_corr) where positive lag means b trails a."""
    a = np.asarray(a, dtype=np.float64)
    b = np.asarray(b, dtype=np.float64)
    n = len(a)
    if n < 8:
        return 0, 0.0, 0.0
    r0 = pearson_corr(a, b)
    best_lag, best_r = 0, r0
    lim = min(max_lag, n // 4)
    for lag in range(-lim, lim + 1):
        if lag == 0:
            continue
        if lag > 0:
            r = pearson_corr(a[:-lag], b[lag:])
        else:
            r = pearson_corr(a[-lag:], b[:lag])
        if r > best_r + 1e-4:
            best_r = r
            best_lag = lag
    return best_lag, best_r, r0


def count_reversals(sig, min_amp_frac=0.12):
    """Count significant direction reversals in a 1D signal (filters tiny noise)."""
    s = np.asarray(sig, dtype=np.float64)
    ptp = float(np.ptp(s))
    if ptp < 1e-6:
        return 0
    thresh = ptp * min_amp_frac
    lo = hi = s[0]
    direction = 0
    revs = 0
    for v in s[1:]:
        if v < lo:
            lo = v
        if v > hi:
            hi = v
        if direction <= 0 and v - lo >= thresh:
            if direction == -1:
                revs += 1
            direction = 1
            hi = v
            lo = v
        elif direction >= 0 and hi - v >= thresh:
            if direction == 1:
                revs += 1
            direction = -1
            hi = v
            lo = v
    return revs


def connected_components_2d(mask_bool, min_px=6):
    """Return list of (area, cy, cx) for 8-connected components in a small 2D boolean mask."""
    h, w = mask_bool.shape
    if not mask_bool.any():
        return []
    m = mask_bool.tobytes()
    vis = bytearray(h * w)
    comps = []
    for start in np.flatnonzero(mask_bool).tolist():
        if vis[start]:
            continue
        vis[start] = 1
        stack = [start]
        cnt = 0
        sy = 0
        sx = 0
        while stack:
            idx = stack.pop()
            cnt += 1
            y, x = divmod(idx, w)
            sy += y
            sx += x
            y0 = y - 1 if y > 0 else 0
            y1 = y + 1 if y + 1 < h else h - 1
            x0 = x - 1 if x > 0 else 0
            x1 = x + 1 if x + 1 < w else w - 1
            for ny in range(y0, y1 + 1):
                row = ny * w
                for nx in range(x0, x1 + 1):
                    ni = row + nx
                    if m[ni] and not vis[ni]:
                        vis[ni] = 1
                        stack.append(ni)
        if cnt >= min_px:
            comps.append((cnt, sy / cnt, sx / cnt))
    comps.sort(key=lambda c: -c[0])
    return comps


def detect_in_step_elements(seq_small):
    """Check if a (T, H, W) change-strength sequence has >= 3 separate, similar elements oscillating in step."""
    n, sh, sw = seq_small.shape
    if n < 24:
        return None
    active_idxs = np.where(seq_small.max(axis=(1, 2)) > 0.06)[0]
    if active_idxs.size < 16:
        return None

    sample_pos = np.linspace(0, active_idxs.size - 1, min(active_idxs.size, 30), dtype=int)
    sample_idxs = active_idxs[sample_pos]

    thr_elem = 0.045
    thr_soft = 0.030
    max_elem_px = 0.15 * (sh * sw)
    sep_frames = []
    single_soft_count = 0

    for fi in sample_idxs:
        frame = seq_small[fi]
        soft_mask = frame > thr_soft
        soft_total = int(soft_mask.sum())
        if soft_total >= 12:
            soft_comps = connected_components_2d(soft_mask, min_px=6)
            if soft_comps and (soft_comps[0][0] / soft_total) >= SYNC_CONNECTED_SHARE:
                single_soft_count += 1

        comps = connected_components_2d(frame > thr_elem, min_px=6)
        if len(comps) >= SYNC_MIN_REGIONS:
            largest = comps[0][0]
            comparable = [c for c in comps if c[0] >= largest * SYNC_SIZE_RATIO]
            if len(comparable) >= SYNC_MIN_REGIONS and largest <= max_elem_px:
                sep_frames.append((int(fi), comparable, sum(c[0] for c in comparable)))

    # Reject single connected objects or light layers covering a connected area
    if single_soft_count / len(sample_idxs) >= SYNC_ACTIVE_FRAC:
        return None
    if len(sep_frames) / len(sample_idxs) < SYNC_ACTIVE_FRAC:
        return None

    # Pick representative frame with median total area and partition active union into Voronoi cells per element
    sep_frames.sort(key=lambda x: x[2])
    _, ref_comps, _ = sep_frames[len(sep_frames) // 2]
    ref_comps = ref_comps[:10]

    union_mask = seq_small.max(axis=0) > thr_elem
    if not union_mask.any():
        return None
    ys_u, xs_u = np.where(union_mask)
    cy_arr = np.array([c[1] for c in ref_comps], dtype=np.float32)
    cx_arr = np.array([c[2] for c in ref_comps], dtype=np.float32)
    nearest = np.argmin((ys_u[:, None] - cy_arr[None, :]) ** 2 + (xs_u[:, None] - cx_arr[None, :]) ** 2, axis=1)

    osc_sigs = []
    for k in range(len(ref_comps)):
        sel = (nearest == k)
        if int(sel.sum()) < 6:
            continue
        sig = seq_small[:, ys_u[sel], xs_u[sel]].mean(axis=1)
        ptp = float(np.ptp(sig))
        mx = float(sig.max())
        if ptp > 0.008 and mx > 1e-6 and (ptp / mx) >= 0.15 and count_reversals(sig) >= SYNC_MIN_REVERSALS:
            osc_sigs.append(sig)

    if len(osc_sigs) < SYNC_MIN_REGIONS:
        return None

    pair_corrs = [
        pearson_corr(osc_sigs[ia], osc_sigs[ib])
        for ia in range(len(osc_sigs)) for ib in range(ia + 1, len(osc_sigs))
    ]
    if not pair_corrs:
        return None
    return float(np.median(pair_corrs)), float(np.max(pair_corrs)), len(osc_sigs)


def detect_pop_or_spike(area_s, mdy_s, pdy_s, times_ms, vis_thr, min_area_jump, min_lum_jump, is_loop=False, danger_bounds=None):
    """Detect 1..3-frame interior dropouts (pops) and 1-frame size/brightness spikes, excluding sensible events."""
    n = len(area_s)
    vis_idx = np.where(area_s >= vis_thr)[0]
    if n < 5 or vis_idx.size < 5:
        return []
    fv, lv = int(vis_idx[0]), int(vis_idx[-1])
    peak_a = float(area_s.max())
    peak_m = float(mdy_s.max())
    active_a_min = max(vis_thr * 2.0, peak_a * 0.08)
    active_m_min = max(0.002, peak_m * 0.12)

    ds_i, de_i = danger_bounds if danger_bounds is not None else (None, None)

    def in_residue(idx):
        return de_i is not None and idx >= de_i

    def near_danger_start(idx):
        return ds_i is not None and abs(idx - ds_i) <= 1

    # 1. Momentary dropouts (1 to POP_MAX_FRAMES frames) in area, then brightness
    def find_drops(series, active_min, metric_name, allow_near_ds=False):
        runs = []
        s = 1
        while s < n - 1:
            if series[s - 1] >= active_min and series[s] <= POP_DROP_RATIO * series[s - 1]:
                e = s
                while e + 1 < n and series[e + 1] <= POP_DROP_RATIO * series[s - 1] and (e - s + 1) <= POP_MAX_FRAMES + 1:
                    e += 1
                k = e - s + 1
                if 1 <= k <= POP_MAX_FRAMES and e + 1 < n:
                    lo_side = float(min(series[s - 1], series[e + 1]))
                    hi_side = float(max(series[s - 1], series[e + 1]))
                    mx_in = float(series[s:e + 1].max())
                    mn_in = float(series[s:e + 1].min())
                    if lo_side >= active_min and lo_side >= 0.35 * hi_side and mx_in <= POP_DROP_RATIO * lo_side:
                        skip = in_residue(s)
                        if not skip and ds_i is not None and (s - 1 <= ds_i <= e + 1):
                            if not allow_near_ds or mn_in > vis_thr:
                                skip = True
                        if not skip:
                            base = 0.5 * float(series[s - 1] + series[e + 1])
                            runs.append({
                                'kind': 'dropout',
                                'metric': metric_name,
                                'start_frame': int(s),
                                'end_frame': int(e),
                                'frame_count': int(k),
                                'time_ms': round(float(times_ms[s]), 1),
                                'end_ms': round(float(times_ms[e]), 1),
                                'baseline': round(base, 5),
                                'value': round(mn_in, 5),
                                'ratio': round(mn_in / max(base, 1e-9), 4),
                                'drop_pct': round((1.0 - mn_in / max(base, 1e-9)) * 100.0, 1),
                            })
                s = e + 1
            else:
                s += 1
        # Suppress rapid periodic blink trains (handled by WCAG flash screen)
        if len(runs) >= 4:
            gaps = [runs[j + 1]['start_frame'] - runs[j]['end_frame'] - 1 for j in range(len(runs) - 1)]
            if float(np.median(gaps)) <= 5.0:
                return []
        return runs

    drops = find_drops(area_s, active_a_min, 'area', allow_near_ds=True)
    m_drops = find_drops(mdy_s, active_m_min, 'mean_dy', allow_near_ds=False)
    for md in m_drops:
        if not any(not (md['end_frame'] < d['start_frame'] - 1 or md['start_frame'] > d['end_frame'] + 1) for d in drops):
            drops.append(md)

    # 2. One-frame spikes of size or brightness (strictly 1 frame, interior, away from sensible events)
    spikes = []
    for i in range(1, n - 1):
        if not is_loop and (i <= fv + 1 or i >= lv - 1):
            continue
        if in_residue(i) or near_danger_start(i):
            continue
        if any(d['start_frame'] - 1 <= i <= d['end_frame'] + 1 for d in drops):
            continue

        # Size spike (area)
        lo_a = float(min(area_s[i - 1], area_s[i + 1]))
        hi_a = float(max(area_s[i - 1], area_s[i + 1]))
        avg_a = 0.5 * float(area_s[i - 1] + area_s[i + 1])
        if lo_a >= active_a_min and lo_a >= 0.40 * hi_a and area_s[i] >= POP_SPIKE_RATIO * hi_a and (area_s[i] - avg_a) >= min_area_jump:
            spikes.append({
                'kind': 'spike',
                'metric': 'area',
                'start_frame': int(i),
                'end_frame': int(i),
                'frame_count': 1,
                'time_ms': round(float(times_ms[i]), 1),
                'end_ms': round(float(times_ms[i]), 1),
                'baseline': round(avg_a, 5),
                'value': round(float(area_s[i]), 5),
                'ratio': round(float(area_s[i]) / max(avg_a, 1e-9), 2),
            })
            continue

        # Brightness spike (mean |dY| or peak |dY| while visibly active on both neighbours)
        if area_s[i - 1] >= vis_thr and area_s[i + 1] >= vis_thr:
            lo_m = float(min(mdy_s[i - 1], mdy_s[i + 1]))
            hi_m = float(max(mdy_s[i - 1], mdy_s[i + 1]))
            avg_m = 0.5 * float(mdy_s[i - 1] + mdy_s[i + 1])
            if lo_m >= max(0.001, peak_m * 0.08) and lo_m >= 0.40 * hi_m and mdy_s[i] >= (POP_SPIKE_RATIO + 0.05) * hi_m and (mdy_s[i] - avg_m) >= min_lum_jump:
                spikes.append({
                    'kind': 'spike',
                    'metric': 'mean_dy',
                    'start_frame': int(i),
                    'end_frame': int(i),
                    'frame_count': 1,
                    'time_ms': round(float(times_ms[i]), 1),
                    'end_ms': round(float(times_ms[i]), 1),
                    'baseline': round(avg_m, 5),
                    'value': round(float(mdy_s[i]), 5),
                    'ratio': round(float(mdy_s[i]) / max(avg_m, 1e-9), 2),
                })
                continue

            lo_p = float(min(pdy_s[i - 1], pdy_s[i + 1]))
            hi_p = float(max(pdy_s[i - 1], pdy_s[i + 1]))
            avg_p = 0.5 * float(pdy_s[i - 1] + pdy_s[i + 1])
            if lo_p >= 0.05 and lo_p >= 0.40 * hi_p and pdy_s[i] >= (POP_SPIKE_RATIO + 0.05) * hi_p and (pdy_s[i] - avg_p) >= POP_MIN_PEAK_LUM_JUMP:
                spikes.append({
                    'kind': 'spike',
                    'metric': 'peak_dy',
                    'start_frame': int(i),
                    'end_frame': int(i),
                    'frame_count': 1,
                    'time_ms': round(float(times_ms[i]), 1),
                    'end_ms': round(float(times_ms[i]), 1),
                    'baseline': round(avg_p, 4),
                    'value': round(float(pdy_s[i]), 4),
                    'ratio': round(float(pdy_s[i]) / max(avg_p, 1e-9), 2),
                })

    if len(spikes) >= 4:
        gaps = [spikes[j + 1]['start_frame'] - spikes[j]['end_frame'] - 1 for j in range(len(spikes) - 1)]
        if float(np.median(gaps)) <= 6.0:
            spikes = []

    return sorted(drops + spikes, key=lambda ev: ev['start_frame'])


class WcagTracker:
    """Tracks WCAG 2.2 general and saturated-red opposing transitions over a sliding 1-second window."""

    def __init__(self, shape, win_frames):
        self.shape = shape
        self.win = max(2, int(win_frames))
        self.initialized = False
        self.g_low = np.zeros(shape, dtype=np.float32)
        self.g_high = np.zeros(shape, dtype=np.float32)
        self.g_dir = np.zeros(shape, dtype=np.int8)
        self.g_count = np.zeros(shape, dtype=np.int16)
        self.g_queue = []

        self.r_low = np.zeros(shape, dtype=np.float32)
        self.r_high = np.zeros(shape, dtype=np.float32)
        self.r_low_sat = np.zeros(shape, dtype=bool)
        self.r_high_sat = np.zeros(shape, dtype=bool)
        self.r_dir = np.zeros(shape, dtype=np.int8)
        self.r_count = np.zeros(shape, dtype=np.int16)
        self.r_queue = []

    def update(self, y, lin_rgb_arr):
        s = lin_rgb_arr[..., 0] + lin_rgb_arr[..., 1] + lin_rgb_arr[..., 2]
        is_red = (s > 1e-6) & (lin_rgb_arr[..., 0] >= WCAG_RED_SAT * s)
        red_val = np.maximum(0.0, lin_rgb_arr[..., 0] - lin_rgb_arr[..., 1] - lin_rgb_arr[..., 2]) * 320.0

        if not self.initialized:
            self.g_low[...] = y
            self.g_high[...] = y
            self.r_low[...] = red_val
            self.r_high[...] = red_val
            self.r_low_sat[...] = is_red
            self.r_high_sat[...] = is_red
            self.initialized = True
            return self.g_count, self.r_count

        # General flash state machine
        lower = y < self.g_low
        higher = y > self.g_high
        self.g_low = np.where(lower, y, self.g_low)
        self.g_high = np.where(higher, y, self.g_high)
        g_up = (y - self.g_low >= WCAG_LUM_DELTA) & (self.g_low < WCAG_DARK_MAX) & (self.g_dir <= 0)
        g_dn = (self.g_high - y >= WCAG_LUM_DELTA) & (y < WCAG_DARK_MAX) & (self.g_dir >= 0)
        g_tr = g_up | g_dn
        self.g_dir[g_up] = 1
        self.g_dir[g_dn] = -1
        self.g_low[g_tr] = y[g_tr]
        self.g_high[g_tr] = y[g_tr]
        self.g_count += g_tr.astype(np.int16)
        self.g_queue.append(g_tr)
        if len(self.g_queue) > self.win:
            self.g_count -= self.g_queue.pop(0).astype(np.int16)

        # Saturated red state machine
        r_lower = red_val < self.r_low
        r_higher = red_val > self.r_high
        self.r_low = np.where(r_lower, red_val, self.r_low)
        self.r_low_sat = np.where(r_lower, is_red, self.r_low_sat)
        self.r_high = np.where(r_higher, red_val, self.r_high)
        self.r_high_sat = np.where(r_higher, is_red, self.r_high_sat)
        r_up = (red_val - self.r_low >= WCAG_RED_DELTA) & (is_red | self.r_low_sat) & (self.r_dir <= 0)
        r_dn = (self.r_high - red_val >= WCAG_RED_DELTA) & (is_red | self.r_high_sat) & (self.r_dir >= 0)
        r_tr = r_up | r_dn
        self.r_dir[r_up] = 1
        self.r_dir[r_dn] = -1
        self.r_low[r_tr] = red_val[r_tr]
        self.r_high[r_tr] = red_val[r_tr]
        self.r_low_sat[r_tr] = is_red[r_tr]
        self.r_high_sat[r_tr] = is_red[r_tr]
        self.r_count += r_tr.astype(np.int16)
        self.r_queue.append(r_tr)
        if len(self.r_queue) > self.win:
            self.r_count -= self.r_queue.pop(0).astype(np.int16)

        return self.g_count, self.r_count


def block_mean_grid(arr, rows, cols):
    """Compute (rows, cols) cell means for a 2D or 3D array."""
    h, w = arr.shape[:2]
    rh = (h // rows) * rows
    cw = (w // cols) * cols
    trimmed = arr[:rh, :cw]
    if arr.ndim == 2:
        return trimmed.reshape(rows, rh // rows, cols, cw // cols).mean(axis=(1, 3))
    c = arr.shape[2]
    return trimmed.reshape(rows, rh // rows, cols, cw // cols, c).mean(axis=(1, 3))


def choose_event_frames(n, times_ms, area, growth, peak_dy, n_stills=8):
    """Select 8..12 frames driven by key effect events (first, fast growth, peak, half gone, last trace)."""
    n_stills = max(4, min(12, int(n_stills), n))
    tags = {}

    def add(idx, label):
        idx = int(np.clip(idx, 0, n - 1))
        if idx not in tags:
            tags[idx] = label

    vis_idxs = np.where(area >= FIRST_VISIBLE_AREA)[0]
    add(0, 'START')
    if len(vis_idxs) > 0:
        first_i = int(vis_idxs[0])
        last_i = int(vis_idxs[-1])
        peak_i = int(np.argmax(area))
        # Fastest growth before or at peak
        grow_end = max(1, peak_i + 1)
        fast_i = int(np.argmax(growth[:grow_end]))
        # Half gone: first visible frame after peak (up to last trace) where area <= 50% of peak
        half_i = None
        if peak_i < last_i:
            peak_val = area[peak_i]
            after = np.where(area[peak_i + 1:last_i + 1] <= 0.5 * peak_val)[0]
            if len(after) > 0:
                half_i = peak_i + 1 + int(after[0])
        # Peak brightness if notably distinct from peak area
        bright_i = int(np.argmax(peak_dy))

        add(first_i, 'FIRST')
        add(fast_i, 'FAST GROW')
        add(peak_i, 'PEAK')
        if half_i is not None:
            add(half_i, 'HALF GONE')
        if abs(bright_i - peak_i) >= max(2, n // 20):
            add(bright_i, 'PEAK LUM')
        add(last_i, 'LAST TRACE')
    else:
        add(n // 2, 'MID')
        add(n - 1, 'END')

    # Fill remaining slots by bisecting largest time gaps
    while len(tags) < n_stills:
        chosen = sorted(tags.keys())
        best_gap = -1
        best_mid = None
        # Also consider end of clip if not yet included
        if (n - 1) not in tags and len(chosen) < n_stills:
            add(n - 1, 'END')
            continue
        for a, b in zip(chosen[:-1], chosen[1:]):
            gap = b - a
            if gap > best_gap:
                best_gap = gap
                best_mid = (a + b) // 2
        if best_mid is None or best_mid in tags:
            # Pick any unused frame
            for cand in range(n):
                if cand not in tags:
                    add(cand, '')
                    break
            else:
                break
        else:
            add(best_mid, '')

    # If more tags than n_stills, trim least critical non-event frames first
    priority = {'FIRST': 10, 'PEAK': 10, 'FAST GROW': 9, 'HALF GONE': 8, 'LAST TRACE': 8, 'START': 7, 'PEAK LUM': 6, 'END': 5, '': 1}
    while len(tags) > n_stills:
        drop_k = min(tags.keys(), key=lambda k: (priority.get(tags[k], 2), -k))
        del tags[drop_k]

    return [(i, tags[i]) for i in sorted(tags.keys())]


def render_strip(full_files, chosen, times_ms, title_text, out_path):
    """Render strip.png: colour row (with event badges + ms/#frame), luminance grey row, and 160 px width row."""
    n = len(chosen)
    sample = Image.open(full_files[chosen[0][0]]).convert('RGB')
    sw, sh = sample.size
    tile_w = 220
    tile_h = max(60, round(tile_w * sh / sw))
    small_w = 160
    small_h = max(40, round(small_w * sh / sw))

    pad = 8
    left_margin = 104
    header_h = 38
    badge_h = 20
    cap_h = 22
    row1_h = badge_h + tile_h + cap_h
    row2_h = tile_h + 10
    row3_h = small_h + 24

    total_w = left_margin + n * (tile_w + pad) + pad
    total_h = header_h + row1_h + 10 + row2_h + 14 + row3_h + 12

    canvas = Image.new('RGB', (total_w, total_h), (20, 23, 30))
    draw = ImageDraw.Draw(canvas)
    f_title = get_font(15)
    f_label = get_font(12)
    f_small = get_font(11)

    draw.rectangle([0, 0, total_w, header_h - 4], fill=(28, 33, 44))
    draw.text((12, 9), title_text, fill=(240, 244, 250), font=f_title)

    y1 = header_h
    y2 = y1 + row1_h + 10
    y3 = y2 + row2_h + 14

    draw.text((10, y1 + badge_h + tile_h // 2 - 12), 'COLOUR\n(full)', fill=(200, 210, 225), font=f_label)
    draw.text((10, y2 + tile_h // 2 - 16), 'GREY\n(linear\nluminance)', fill=(185, 195, 210), font=f_label)
    draw.text((10, y3 + small_h // 2 - 16), '160 px\nWIDTH\n(scale test)', fill=(185, 195, 210), font=f_label)

    tag_colors = {
        'FIRST': (45, 175, 220),
        'FAST GROW': (55, 195, 115),
        'PEAK': (235, 115, 45),
        'PEAK LUM': (235, 175, 40),
        'HALF GONE': (165, 115, 230),
        'LAST TRACE': (120, 145, 180),
        'START': (85, 95, 115),
        'END': (85, 95, 115),
    }

    for col, (idx, tag) in enumerate(chosen):
        x = left_margin + col * (tile_w + pad)
        rgb_arr = load_rgb(full_files[idx])
        im = Image.fromarray(rgb_arr)
        tile = im.resize((tile_w, tile_h), Image.Resampling.LANCZOS)
        gray_im = Image.fromarray(encode_srgb_gray(lum_from_lin(lin_rgb(rgb_arr))))
        gray_tile = gray_im.resize((tile_w, tile_h), Image.Resampling.LANCZOS)
        small_tile = im.resize((small_w, small_h), Image.Resampling.LANCZOS)

        # Event badge
        if tag:
            bg_c = tag_colors.get(tag, (80, 90, 110))
            draw.rounded_rectangle([x, y1, x + tile_w, y1 + badge_h - 2], radius=3, fill=bg_c)
            draw.text((x + 6, y1 + 2), tag, fill=(15, 18, 24), font=f_small)

        # Colour frame + caption
        canvas.paste(tile, (x, y1 + badge_h))
        draw.rectangle([x, y1 + badge_h, x + tile_w - 1, y1 + badge_h + tile_h - 1], outline=(55, 62, 78))
        cap = f'{times_ms[idx]:.0f} ms   (#{idx})'
        draw.text((x + 4, y1 + badge_h + tile_h + 4), cap, fill=(230, 235, 242), font=f_label)

        # Grey luminance frame
        canvas.paste(gray_tile, (x, y2))
        draw.rectangle([x, y2, x + tile_w - 1, y2 + tile_h - 1], outline=(55, 62, 78))

        # 160 px width frame centered under column
        sx = x + (tile_w - small_w) // 2
        canvas.paste(small_tile, (sx, y3))
        draw.rectangle([sx, y3, sx + small_w - 1, y3 + small_h - 1], outline=(70, 78, 95))
        draw.text((sx + 4, y3 + small_h + 4), f'{times_ms[idx]:.0f} ms', fill=(175, 185, 200), font=f_small)

    canvas.save(out_path)


def render_time_slice(full_files, y_slice, x_slice, times_ms, title_text, out_path):
    """Render slice.png: left = horizontal line at y_slice (time down); right = vertical line at x_slice (time right)."""
    n = len(full_files)
    sample = load_rgb(full_files[0])
    H, W, _ = sample.shape
    y_slice = int(np.clip(y_slice, 0, H - 1))
    x_slice = int(np.clip(x_slice, 0, W - 1))

    h_strip = np.zeros((n, W, 3), dtype=np.uint8)
    v_strip = np.zeros((H, n, 3), dtype=np.uint8)
    for i, fp in enumerate(full_files):
        rgb = load_rgb(fp)
        h_strip[i] = rgb[y_slice, :, :]
        v_strip[:, i, :] = rgb[:, x_slice, :]

    panel_w = 420
    panel_h = 360
    pad = 12
    hdr = 34
    cap = 26
    total_w = panel_w * 2 + pad * 3
    total_h = hdr + panel_h + cap + pad

    canvas = Image.new('RGB', (total_w, total_h), (20, 23, 30))
    draw = ImageDraw.Draw(canvas)
    f_title = get_font(15)
    f_label = get_font(12)

    draw.rectangle([0, 0, total_w, hdr - 4], fill=(28, 33, 44))
    draw.text((12, 8), title_text, fill=(240, 244, 250), font=f_title)

    im_h = Image.fromarray(h_strip).resize((panel_w, panel_h), Image.Resampling.NEAREST)
    im_v = Image.fromarray(v_strip).resize((panel_w, panel_h), Image.Resampling.NEAREST)

    x1 = pad
    x2 = pad * 2 + panel_w
    y0 = hdr
    canvas.paste(im_h, (x1, y0))
    canvas.paste(im_v, (x2, y0))
    draw.rectangle([x1, y0, x1 + panel_w - 1, y0 + panel_h - 1], outline=(70, 78, 95))
    draw.rectangle([x2, y0, x2 + panel_w - 1, y0 + panel_h - 1], outline=(70, 78, 95))

    dur_ms = times_ms[-1] if len(times_ms) > 0 else 0.0
    draw.text((x1, y0 + panel_h + 6), f'Horizontal slice y={y_slice}px (time down: 0..{dur_ms:.0f} ms)', fill=(215, 222, 235), font=f_label)
    draw.text((x2, y0 + panel_h + 6), f'Vertical slice x={x_slice}px (time right: 0..{dur_ms:.0f} ms)', fill=(215, 222, 235), font=f_label)
    canvas.save(out_path)
    return h_strip, v_strip


def compute_overlap_table(masks_seq, fps):
    """Compute IoU overlap for whole, upper, and lower halves of active bounding box at 33/66/100/200/400 ms."""
    n, sh, sw = masks_seq.shape
    freq = masks_seq.mean(axis=0)
    ys, _ = np.where(freq > 0.03)
    if ys.size == 0:
        ys, _ = np.where(masks_seq.any(axis=0))
    if ys.size < 2:
        return None
    y_top, y_bot = int(ys.min()), int(ys.max())
    y_mid = (y_top + y_bot) // 2
    lags_ms = [33, 66, 100, 200, 400]
    out = {'lags_ms': [], 'whole': {}, 'upper': {}, 'lower': {}}
    for ms in lags_ms:
        lag = max(1, int(round(ms * fps / 1000.0)))
        if lag >= n:
            continue
        ms = int(round(lag * 1000.0 / fps))  # real distance between the compared frames
        if ms in out['lags_ms']:
            continue
        out['lags_ms'].append(ms)
        for name, sl in [('whole', slice(y_top, y_bot + 1)), ('upper', slice(y_top, y_mid)), ('lower', slice(y_mid, y_bot + 1))]:
            m0 = masks_seq[:-lag, sl, :]
            m1 = masks_seq[lag:, sl, :]
            inter = (m0 & m1).sum(axis=(1, 2)).astype(np.float64)
            union = (m0 | m1).sum(axis=(1, 2)).astype(np.float64)
            valid = union > 0
            iou = float(np.mean(inter[valid] / union[valid])) if valid.any() else 0.0
            out[name][str(ms)] = round(iou, 3)
    return out


def detect_swing_or_sideways(h_strip_rgb, field_small, fps):
    """Detect if motion mainly slides sideways (travelling wave) or returns to earlier states (swinging grass/cycle)."""
    n = h_strip_rgb.shape[0]
    if n < 16:
        return None

    # Horizontal slice luminance normalized to active horizontal band
    h_y = lum_from_lin(lin_rgb(h_strip_rgb))  # (n, W)
    col_std = h_y.std(axis=0)
    active_cols = np.where(col_std > max(0.012, float(col_std.max()) * 0.12))[0]
    if active_cols.size < 12:
        return None
    x0 = max(0, int(active_cols.min()) - 4)
    x1 = min(h_y.shape[1], int(active_cols.max()) + 5)
    H_act = h_y[:, x0:x1]
    wa = H_act.shape[1]

    # Signal A: Sideways shift correlation on horizontal time slice at ~66ms lag
    lag_s = max(1, int(round(0.066 * fps)))
    max_dx = max(4, min(wa // 4, 48))
    zero_corrs = []
    shift_corrs_by_dx = {}
    if n > lag_s + 4 and wa > 16:
        # Compute zero-shift correlation
        for t in range(n - lag_s):
            a = H_act[t, max_dx:wa - max_dx]
            b = H_act[t + lag_s, max_dx:wa - max_dx]
            if a.std() > 1e-4 and b.std() > 1e-4:
                zero_corrs.append(pearson_corr(a, b))
        r_zero = float(np.mean(zero_corrs)) if zero_corrs else 0.0

        # Check constant sideways drift dx (sliding wave)
        best_const_dx, best_const_r = 0, r_zero
        for dx in range(-max_dx, max_dx + 1):
            if abs(dx) < 2:
                continue
            vals = []
            for t in range(n - lag_s):
                a = H_act[t, max_dx:wa - max_dx]
                b = H_act[t + lag_s, max_dx + dx:wa - max_dx + dx]
                if a.std() > 1e-4 and b.std() > 1e-4:
                    vals.append(pearson_corr(a, b))
            if vals:
                mr = float(np.mean(vals))
                shift_corrs_by_dx[dx] = mr
                if mr > best_const_r:
                    best_const_r = mr
                    best_const_dx = dx

        # Also check per-frame best non-zero sideways shift (catches left-right swinging grass!)
        best_frame_rs = []
        best_frame_dxs = []
        for t in range(n - lag_s):
            a = H_act[t, max_dx:wa - max_dx]
            if a.std() <= 1e-4:
                continue
            best_r_t, best_dx_t = -1.0, 0
            for dx in range(-max_dx, max_dx + 1):
                if abs(dx) < 2:
                    continue
                b = H_act[t + lag_s, max_dx + dx:wa - max_dx + dx]
                if b.std() > 1e-4:
                    r_t = pearson_corr(a, b)
                    if r_t > best_r_t:
                        best_r_t = r_t
                        best_dx_t = dx
            if best_r_t > -0.5:
                best_frame_rs.append(best_r_t)
                best_frame_dxs.append(best_dx_t)
        r_swing_shift = float(np.mean(best_frame_rs)) if best_frame_rs else 0.0
        # Check if per-frame dx reverses sign (swinging back and forth)
        dx_arr = np.asarray(best_frame_dxs, dtype=np.float64)
        has_both_dirs = bool((dx_arr >= 2).sum() >= 3 and (dx_arr <= -2).sum() >= 3)
    else:
        r_zero = best_const_r = r_swing_shift = 0.0
        best_const_dx = 0
        has_both_dirs = False

    # Signal B: Return to earlier states (temporal autocorrelation rebound on active 2D field)
    f_std = field_small.std(axis=0)
    act_mask = f_std > max(0.01, float(f_std.max()) * 0.12)
    return_peak = 0.0
    return_rebound = 0.0
    return_lag_ms = 0.0
    if int(act_mask.sum()) >= 16:
        F = field_small[:, act_mask].astype(np.float64)  # (n, M)
        # Zero-mean across time per pixel so static background doesn't inflate correlation
        F = F - F.mean(axis=0, keepdims=True)
        norms = np.linalg.norm(F, axis=1)
        max_tau = min(n - 4, int(round(n * 0.72)))
        ac = np.zeros(max_tau + 1, dtype=np.float64)
        ac[0] = 1.0
        for tau in range(1, max_tau + 1):
            num = np.sum(F[:-tau] * F[tau:], axis=1)
            den = np.maximum(1e-9, norms[:-tau] * norms[tau:])
            ac[tau] = float(np.mean(num / den))
        # Find deepest trough after lag 2, then highest secondary peak after trough
        min_so_far = 1.0
        best_rebound = 0.0
        best_pk = 0.0
        best_tau = 0
        for tau in range(2, max_tau + 1):
            if ac[tau] < min_so_far:
                min_so_far = ac[tau]
            reb = ac[tau] - min_so_far
            if reb > best_rebound:
                best_rebound = reb
                best_pk = ac[tau]
                best_tau = tau
        return_peak = float(best_pk)
        return_rebound = float(best_rebound)
        return_lag_ms = round(best_tau * 1000.0 / fps, 1)

    slide_flagged = (best_const_r >= SIDEWAYS_SHIFT_CORR and (best_const_r - r_zero) >= SIDEWAYS_SHIFT_GAIN)
    swing_shift_flagged = (has_both_dirs and r_swing_shift >= SIDEWAYS_SHIFT_CORR and (r_swing_shift - r_zero) >= SIDEWAYS_SHIFT_GAIN)
    return_flagged = (return_peak >= RETURN_STATE_PEAK and return_rebound >= RETURN_STATE_REBOUND)

    return {
        'flagged': bool(slide_flagged or swing_shift_flagged or return_flagged),
        'slide_flagged': bool(slide_flagged),
        'swing_shift_flagged': bool(swing_shift_flagged),
        'return_flagged': bool(return_flagged),
        'zero_shift_corr': round(r_zero, 3),
        'const_sideways_corr': round(best_const_r, 3),
        'const_sideways_dx': int(best_const_dx),
        'swing_sideways_corr': round(r_swing_shift, 3),
        'return_peak_corr': round(return_peak, 3),
        'return_rebound': round(return_rebound, 3),
        'return_lag_ms': return_lag_ms,
    }


def draw_dashed_vline(draw, x, y0, y1, color, dash=5):
    y = y0
    while y < y1:
        draw.line([(x, y), (x, min(y1, y + dash))], fill=color, width=1)
        y += dash * 2


def draw_polyline(draw, pts, color, width=2, dashed=False):
    if len(pts) < 2:
        return
    if not dashed:
        draw.line(pts, fill=color, width=width)
        return
    for i in range(0, len(pts) - 1, 2):
        draw.line([pts[i], pts[i + 1]], fill=color, width=width)


def render_curves(times_ms, area, mean_dy, peak_dy, target_curves, growth, markers, title_text, out_path, before_data=None, pop_markers=None):
    """Render curves.png with 4 aligned time panels and event markers (first, peak, end, pops/spikes)."""
    W, H = 1120, 890
    canvas = Image.new('RGB', (W, H), (20, 23, 30))
    draw = ImageDraw.Draw(canvas)
    f_title = get_font(15)
    f_panel = get_font(13)
    f_small = get_font(11)

    draw.rectangle([0, 0, W, 36], fill=(28, 33, 44))
    draw.text((14, 9), title_text, fill=(240, 244, 250), font=f_title)

    left = 82
    right = W - 26
    pw = right - left
    t_max = max(float(times_ms[-1]), 1.0)
    x_of = lambda t: left + int(round((t / t_max) * pw))

    panels = [
        ('Screen Changed by Effect (%)', 78, 250),
        ('Brightness Change (Linear Luminance |dY|)', 278, 450),
        ('Target Coverage (% of each target changed)', 478, 650),
        ('Growth Speed (d(area)/dt in % per second)', 678, 848),
    ]

    def draw_grid(y0, y1, y_min, y_max, fmt):
        draw.rectangle([left, y0, right, y1], fill=(14, 17, 23), outline=(55, 62, 78))
        for k in range(5):
            frac = k / 4.0
            val = y_max - frac * (y_max - y_min)
            yy = int(round(y0 + frac * (y1 - y0)))
            draw.line([(left, yy), (right, yy)], fill=(34, 39, 52), width=1)
            draw.text((8, yy - 6), fmt(val), fill=(170, 180, 195), font=f_small)
        for k in range(9):
            t_val = t_max * k / 8
            xx = x_of(t_val)
            draw.line([(xx, y0), (xx, y1)], fill=(28, 32, 44), width=1)

    def draw_pill(x, y, text, fg, bg=(20, 24, 33)):
        tw = max(40, len(text) * 6 + 12)
        draw.rounded_rectangle([x - 4, y - 2, x + tw, y + 14], radius=3, fill=bg, outline=(52, 60, 76))
        draw.text((x + 2, y), text, fill=fg, font=f_small)

    def map_pts(ts, vals, y0, y1, y_min, y_max):
        span = max(y_max - y_min, 1e-9)
        pts = []
        for t, v in zip(ts, vals):
            x = x_of(float(t))
            y = int(round(y1 - ((float(v) - y_min) / span) * (y1 - y0)))
            y = max(y0, min(y1, y))
            pts.append((x, y))
        return pts

    # Panel 1: Area %
    title1, y0, y1 = panels[0]
    area_pct = area * 100.0
    a_max = max(5.0, float(area_pct.max()) * 1.15)
    if before_data and 'area_pct' in before_data:
        a_max = max(a_max, float(np.max(before_data['area_pct'])) * 1.15)
    draw.text((left, y0 - 18), title1, fill=(225, 232, 242), font=f_panel)
    draw_grid(y0, y1, 0.0, a_max, lambda v: f'{v:5.1f}%')
    if before_data and 'area_pct' in before_data:
        draw_polyline(draw, map_pts(before_data['times_ms'], before_data['area_pct'], y0, y1, 0.0, a_max), (130, 140, 155), width=2, dashed=True)
    draw_polyline(draw, map_pts(times_ms, area_pct, y0, y1, 0.0, a_max), (65, 210, 245), width=2)
    leg = f'Current (peak {area_pct.max():.1f}%)' + ('  |  --- Before' if before_data else '')
    draw_pill(right - (len(leg) * 6 + 22), y0 + 6, leg, (175, 225, 245))

    # Panel 2: Mean & Peak |dY| (auto-scale Mean x10 when tiny compared to Peak so its shape stays visible)
    title2, y0, y1 = panels[1]
    dy_max = max(0.10, float(peak_dy.max()) * 1.15)
    mean_scale = 10.0 if (peak_dy.max() > 0.15 and mean_dy.max() > 0 and peak_dy.max() / max(mean_dy.max(), 1e-6) > 8.0) else 1.0
    draw.text((left, y0 - 18), title2, fill=(225, 232, 242), font=f_panel)
    draw_grid(y0, y1, 0.0, dy_max, lambda v: f'{v:5.2f}')
    draw_polyline(draw, map_pts(times_ms, peak_dy, y0, y1, 0.0, dy_max), (250, 105, 85), width=2)
    draw_polyline(draw, map_pts(times_ms, mean_dy * mean_scale, y0, y1, 0.0, dy_max), (250, 195, 65), width=2)
    m_lbl = f'Mean |dY| x10 ({mean_dy.max():.3f})' if mean_scale > 1.0 else f'Mean |dY| ({mean_dy.max():.3f})'
    leg2 = f'Red: Peak |dY| ({peak_dy.max():.2f})   Amber: {m_lbl}'
    draw_pill(right - (len(leg2) * 6 + 22), y0 + 6, leg2, (240, 200, 145))

    # Panel 3: Target coverage %
    title3, y0, y1 = panels[2]
    draw.text((left, y0 - 18), title3, fill=(225, 232, 242), font=f_panel)
    draw_grid(y0, y1, 0.0, 100.0, lambda v: f'{v:5.0f}%')
    ty_thr = int(round(y1 - TARGET_OCCLUDE_SHARE * (y1 - y0)))
    draw.line([(left, ty_thr), (right, ty_thr)], fill=(95, 55, 65), width=1)
    if target_curves:
        palette = [(255, 110, 165), (90, 235, 145), (175, 130, 255), (255, 210, 80)]
        lx = left + 12
        for idx_t, (tname, cov) in enumerate(target_curves.items()):
            col = palette[idx_t % len(palette)]
            cov_pct = np.asarray(cov) * 100.0
            draw_polyline(draw, map_pts(times_ms, cov_pct, y0, y1, 0.0, 100.0), col, width=2)
            label = f'{tname} (peak {cov_pct.max():.0f}%)'
            draw_pill(lx, y0 + 6, label, col)
            lx += max(150, len(label) * 6 + 24)
    else:
        draw.text((left + 12, (y0 + y1) // 2 - 7), 'No target masks declared for this capture.', fill=(130, 140, 158), font=f_small)

    # Panel 4: Growth speed (%/s)
    title4, y0, y1 = panels[3]
    g_pct = growth * 100.0
    g_lim = max(10.0, float(np.max(np.abs(g_pct))) * 1.15)
    draw.text((left, y0 - 18), title4, fill=(225, 232, 242), font=f_panel)
    draw_grid(y0, y1, -g_lim, g_lim, lambda v: f'{v:+5.0f}')
    y_zero = (y0 + y1) // 2
    draw.line([(left, y_zero), (right, y_zero)], fill=(85, 92, 110), width=1)
    pts_g = map_pts(times_ms, g_pct, y0, y1, -g_lim, g_lim)
    for (x_a, y_a), (x_b, y_b), gv in zip(pts_g[:-1], pts_g[1:], g_pct[1:]):
        col = (75, 225, 130) if gv >= 0 else (185, 115, 245)
        draw.line([(x_a, y_a), (x_b, y_b)], fill=col, width=2)
    leg4 = f'Green: expanding (+{g_pct.max():.0f}%/s)  Purple: shrinking'
    draw_pill(right - (len(leg4) * 6 + 22), y0 + 6, leg4, (175, 220, 195))

    # Event vertical markers across all 4 panels, with dedicated badge strip above Panel 1
    marker_styles = [
        ('first', 'First', (60, 200, 240)),
        ('peak', 'Peak', (250, 130, 55)),
        ('end', 'End', (195, 150, 245)),
    ]
    used_spans = []
    for key, label, col in marker_styles:
        if markers.get(key) is None:
            continue
        t_ms = markers[key]
        mx = x_of(t_ms)
        for _, py0, py1 in panels:
            draw_dashed_vline(draw, mx, py0, py1, col)
        txt = f'{label} {t_ms:.0f}ms'
        tw = len(txt) * 6 + 14
        tx = max(left, min(right - tw, mx - tw // 2))
        for u0, u1 in used_spans:
            if not (tx + tw < u0 or tx > u1):
                tx = min(right - tw, u1 + 6)
        used_spans.append((tx, tx + tw))
        draw_pill(tx, 42, txt, col, bg=(26, 31, 42))

    # Momentary dropout / spike markers
    if pop_markers:
        pop_col = (255, 85, 135)
        for pm in pop_markers[:4]:
            mx0 = x_of(pm['time_ms'])
            mx1 = x_of(pm['end_ms'])
            for _, py0, py1 in panels:
                draw_dashed_vline(draw, mx0, py0, py1, pop_col, dash=4)
                if mx1 > mx0 + 2:
                    draw_dashed_vline(draw, mx1, py0, py1, pop_col, dash=4)
                draw.rectangle([max(left, mx0 - 2), py0 + 1, min(right, mx1 + 2), py0 + 4], fill=pop_col)
            # Highlight the anomalous point directly on Panel 1 (area) or Panel 2 (brightness)
            if pm.get('scope') == 'effect':
                fi = int(np.clip(pm['start_frame'], 0, len(times_ms) - 1))
                if pm['metric'] == 'area':
                    _, py0, py1 = panels[0]
                    py = int(round(py1 - (float(area_pct[fi]) / max(a_max, 1e-9)) * (py1 - py0)))
                else:
                    _, py0, py1 = panels[1]
                    val_p = float(peak_dy[fi]) if pm['metric'] == 'peak_dy' else float(mean_dy[fi] * mean_scale)
                    py = int(round(py1 - (val_p / max(dy_max, 1e-9)) * (py1 - py0)))
                py = max(py0 + 4, min(py1 - 4, py))
                draw.ellipse([mx0 - 5, py - 5, mx0 + 5, py + 5], outline=pop_col, width=2)
            tag_prefix = 'DROP' if pm['kind'] == 'dropout' else 'SPIKE'
            scope_s = '' if pm.get('scope') == 'effect' else f" {pm['scope']}"
            txt = f"{tag_prefix}{scope_s} {pm['time_ms']:.0f}ms"
            tw = len(txt) * 6 + 14
            tx = max(left, min(right - tw, mx0 - tw // 2))
            for u0, u1 in used_spans:
                if not (tx + tw < u0 or tx > u1):
                    tx = min(right - tw, u1 + 6)
            used_spans.append((tx, tx + tw))
            draw_pill(tx, 42, txt, pop_col, bg=(52, 18, 28))

    # Bottom time axis labels
    for k in range(9):
        t_val = t_max * k / 8
        xx = x_of(t_val)
        draw.text((xx - 18, H - 28), f'{t_val:.0f} ms', fill=(185, 195, 210), font=f_small)

    canvas.save(out_path)


def render_spatial_map(bg_gray_u8, values, mask, stops, title, bar_min_txt, bar_mid_txt, bar_max_txt, out_path):
    """Render a full-frame spatial heatmap overlaid on gently lifted greyscale scene background with colourbar."""
    h, w = bg_gray_u8.shape[:2]
    # Lift dark-scene backgrounds slightly so scene geometry stays readable under the map
    bg = np.power(np.clip(bg_gray_u8.astype(np.float32) / 255.0, 0.0, 1.0), 0.72) * 0.45 + 0.04
    colored = ramp_color(values, stops)
    comp = np.where(mask[..., None], colored * 0.88 + bg * 0.12, bg)
    map_im = Image.fromarray(np.clip(comp * 255.0, 0, 255).astype(np.uint8))

    header_h = 34
    footer_h = 52
    canvas = Image.new('RGB', (w, h + header_h + footer_h), (20, 23, 30))
    draw = ImageDraw.Draw(canvas)
    f_title = get_font(14)
    f_small = get_font(12)

    draw.rectangle([0, 0, w, header_h], fill=(28, 33, 44))
    draw.text((12, 8), title, fill=(240, 244, 250), font=f_title)
    canvas.paste(map_im, (0, header_h))

    # Colourbar in footer
    bar_x0, bar_x1 = 24, w - 24
    bar_y0, bar_y1 = header_h + h + 10, header_h + h + 26
    bw = bar_x1 - bar_x0
    grad_t = np.linspace(0.0, 1.0, bw, dtype=np.float32)[None, :]
    grad_rgb = (ramp_color(grad_t, stops) * 255.0).astype(np.uint8)
    bar_im = Image.fromarray(np.repeat(grad_rgb, bar_y1 - bar_y0, axis=0))
    canvas.paste(bar_im, (bar_x0, bar_y0))
    draw.rectangle([bar_x0, bar_y0, bar_x1 - 1, bar_y1 - 1], outline=(90, 98, 115))
    draw.text((bar_x0, bar_y1 + 4), bar_min_txt, fill=(215, 222, 235), font=f_small)
    draw.text(((bar_x0 + bar_x1) // 2 - 36, bar_y1 + 4), bar_mid_txt, fill=(215, 222, 235), font=f_small)
    draw.text((bar_x1 - 82, bar_y1 + 4), bar_max_txt, fill=(215, 222, 235), font=f_small)

    canvas.save(out_path)


def render_path(bg_gray_u8, peak_mask, cx, cy, valid, times_ms, layer_paths, title, stats_line, out_path):
    """Render path.png showing movement of the centre of change over the scene."""
    h, w = bg_gray_u8.shape[:2]
    bg_f = np.power(np.clip(bg_gray_u8.astype(np.float32) / 255.0, 0.0, 1.0), 0.72) * 0.48 + 0.04
    bg = np.clip(bg_f * 255.0, 0, 255).astype(np.uint8)
    # Subtle cyan tint on peak footprint so spatial context is obvious
    if peak_mask is not None and peak_mask.any():
        perim = mask_perimeter(peak_mask, thickness=1)
        bg = bg.copy()
        bg[peak_mask] = np.clip(bg[peak_mask].astype(np.int32) + np.array([10, 22, 28]), 0, 255).astype(np.uint8)
        bg[perim] = np.array([75, 165, 195], dtype=np.uint8)

    header_h = 34
    footer_h = 46
    canvas = Image.new('RGB', (w, h + header_h + footer_h), (20, 23, 30))
    canvas.paste(Image.fromarray(bg), (0, header_h))
    draw = ImageDraw.Draw(canvas)
    f_title = get_font(14)
    f_small = get_font(12)

    draw.rectangle([0, 0, w, header_h], fill=(28, 33, 44))
    draw.text((12, 8), title, fill=(240, 244, 250), font=f_title)

    # Optional secondary layer trails
    layer_cols = [(160, 120, 255), (90, 220, 150), (255, 175, 85), (245, 115, 175)]
    leg_items = [('Full centroid', (255, 225, 70))]
    for li, (lname, (lx, ly, lv)) in enumerate(layer_paths.items()):
        lcol = layer_cols[li % len(layer_cols)]
        idxs = np.where(lv)[0]
        if len(idxs) >= 2:
            pts = [(float(lx[k]), float(ly[k]) + header_h) for k in idxs]
            draw.line(pts, fill=lcol, width=2)
            leg_items.append((lname, lcol))

    # Main effect centroid path colour-graded by time
    v_idxs = np.where(valid)[0]
    t_max = max(float(times_ms[-1]), 1.0)
    if len(v_idxs) >= 2:
        for a, b in zip(v_idxs[:-1], v_idxs[1:]):
            frac = float(times_ms[a]) / t_max
            c = tuple(int(v * 255) for v in ramp_color(np.array(frac), TIMELINE_STOPS))
            draw.line([(float(cx[a]), float(cy[a]) + header_h), (float(cx[b]), float(cy[b]) + header_h)], fill=c, width=3)
        step = max(1, len(v_idxs) // 12)
        for k in v_idxs[::step]:
            frac = float(times_ms[k]) / t_max
            c = tuple(int(v * 255) for v in ramp_color(np.array(frac), TIMELINE_STOPS))
            px, py = float(cx[k]), float(cy[k]) + header_h
            draw.ellipse([px - 4, py - 4, px + 4, py + 4], fill=c, outline=(20, 23, 30))

    def draw_tag(px, py, txt, fg, dy_off=-20):
        tw = len(txt) * 7 + 10
        tx = max(6, min(w - tw - 6, int(px) + 10))
        ty = max(header_h + 4, min(header_h + h - 22, int(py) + dy_off))
        draw.rounded_rectangle([tx - 3, ty - 2, tx + tw, ty + 16], radius=3, fill=(16, 20, 28), outline=fg)
        draw.text((tx + 2, ty), txt, fill=fg, font=f_small)

    if len(v_idxs) >= 1:
        s_i, e_i = int(v_idxs[0]), int(v_idxs[-1])
        sx, sy = float(cx[s_i]), float(cy[s_i]) + header_h
        ex, ey = float(cx[e_i]), float(cy[e_i]) + header_h
        draw.ellipse([sx - 7, sy - 7, sx + 7, sy + 7], fill=(60, 215, 255), outline=(255, 255, 255), width=2)
        draw_tag(sx, sy, f'START ({times_ms[s_i]:.0f}ms)', (150, 235, 255), dy_off=-24)
        draw.rectangle([ex - 6, ey - 6, ex + 6, ey + 6], fill=(245, 70, 85), outline=(255, 255, 255), width=2)
        draw_tag(ex, ey, f'END ({times_ms[e_i]:.0f}ms)', (255, 165, 175), dy_off=12)

    draw.text((12, header_h + h + 6), stats_line, fill=(220, 226, 238), font=f_small)
    lx = 12
    for label, col in leg_items[:6]:
        draw.rectangle([lx, header_h + h + 26, lx + 12, header_h + h + 36], fill=col)
        draw.text((lx + 16, header_h + h + 24), label, fill=(195, 204, 218), font=f_small)
        lx += len(label) * 7 + 34

    canvas.save(out_path)


def render_layers_sheet(layer_rows, out_path):
    """Render layers.png: one row per layer at its strongest frame (Full | Only layer | Removed diff x4)."""
    if not layer_rows:
        return
    tile_w = 280
    sample = layer_rows[0]['full_im']
    sw, sh = sample.size
    tile_h = max(90, round(tile_w * sh / sw))

    pad = 10
    label_w = 220
    header_h = 38
    col_hdr_h = 22
    row_h = tile_h + 14

    W = label_w + 3 * (tile_w + pad) + pad
    H = header_h + col_hdr_h + len(layer_rows) * row_h + 10
    canvas = Image.new('RGB', (W, H), (20, 23, 30))
    draw = ImageDraw.Draw(canvas)
    f_title = get_font(15)
    f_bold = get_font(13)
    f_small = get_font(11)

    draw.rectangle([0, 0, W, header_h - 4], fill=(28, 33, 44))
    draw.text((12, 9), 'Layer Contribution at Each Layer\'s Strongest Frame', fill=(240, 244, 250), font=f_title)

    col_titles = ['Full Effect', 'Layer Alone (only)', 'Removed Impact (|Full - Minus| x4)']
    for c, ct in enumerate(col_titles):
        cx = label_w + c * (tile_w + pad)
        draw.text((cx + 4, header_h), ct, fill=(195, 205, 222), font=f_bold)

    for r, row in enumerate(layer_rows):
        y = header_h + col_hdr_h + r * row_h
        draw.rectangle([8, y, label_w - 8, y + tile_h], fill=(26, 30, 40), outline=(50, 56, 72))
        draw.text((16, y + 10), row['name'], fill=(245, 248, 255), font=f_title)
        if row['dead']:
            draw.rounded_rectangle([16, y + 32, 185, y + 52], radius=3, fill=(215, 55, 65))
            draw.text((22, y + 35), 'NEAR-ZERO CONTRIBUTION', fill=(255, 255, 255), font=f_small)
            ty = y + 60
        else:
            ty = y + 36
        info_lines = [
            f"Best frame: #{row['best_frame']} ({row['best_ms']:.0f} ms)",
            f"Solo area: {row['max_only_area']*100:.2f}%",
            f"Minus area: {row['max_minus_area']*100:.2f}%",
            f"Max |dY| alone: {row['max_only_dy']:.3f}",
            f"Max |dY| minus: {row['max_minus_dy']:.3f}",
        ]
        for ln in info_lines:
            draw.text((16, ty), ln, fill=(195, 204, 218), font=f_small)
            ty += 16

        imgs = [row['full_im'], row['only_im'], row['diff_im']]
        for c, im in enumerate(imgs):
            cx = label_w + c * (tile_w + pad)
            canvas.paste(im.resize((tile_w, tile_h), Image.Resampling.LANCZOS), (cx, y))
            draw.rectangle([cx, y, cx + tile_w - 1, y + tile_h - 1], outline=(55, 62, 78))

    canvas.save(out_path)


def render_danger_sheet(times_ms, danger_stats, sample_frames, out_path):
    """Render danger.png: key frames with white/magenta/cyan overlay + missed/extra/IoU curves over time."""
    n_s = len(sample_frames)
    tile_w = 230
    sw, sh = sample_frames[0]['im'].size
    tile_h = max(80, round(tile_w * sh / sw))
    pad = 10
    header_h = 38
    strip_h = tile_h + 44
    chart_h = 250

    W = max(980, n_s * (tile_w + pad) + pad * 2)
    H = header_h + strip_h + chart_h + 36
    canvas = Image.new('RGB', (W, H), (20, 23, 30))
    draw = ImageDraw.Draw(canvas)
    f_title = get_font(15)
    f_label = get_font(12)
    f_small = get_font(11)

    draw.rectangle([0, 0, W, header_h - 4], fill=(28, 33, 44))
    draw.text((12, 9), 'Danger Boundary Check - White: Overlap | Magenta: Missed Danger | Cyan: Extra Indicated', fill=(240, 244, 250), font=f_title)

    y_img = header_h + 18
    for idx, sf in enumerate(sample_frames):
        x = pad + idx * (tile_w + pad)
        draw.text((x + 2, header_h + 2), sf['tag'], fill=(225, 232, 245), font=f_label)
        canvas.paste(sf['im'].resize((tile_w, tile_h), Image.Resampling.LANCZOS), (x, y_img))
        draw.rectangle([x, y_img, x + tile_w - 1, y_img + tile_h - 1], outline=(60, 68, 86))
        draw.text((x + 2, y_img + tile_h + 4), sf['caption'], fill=(200, 210, 224), font=f_small)

    # Bottom time plot
    cy0 = header_h + strip_h + 26
    cy1 = H - 36
    cx0, cx1 = 72, W - 24
    cw = cx1 - cx0
    t_max = max(float(times_ms[-1]), 1.0)
    x_of = lambda t: cx0 + int(round((t / t_max) * cw))

    draw.rectangle([cx0, cy0, cx1, cy1], fill=(14, 17, 23), outline=(55, 62, 78))

    # Shaded active danger band
    t_ds = danger_stats['danger_start_ms']
    t_de = danger_stats['danger_end_ms']
    t_ws = danger_stats['warn_start_ms']
    if t_ws is not None and t_ds is not None and t_ws < t_ds:
        draw.rectangle([x_of(t_ws), cy0 + 1, x_of(t_ds), cy1 - 1], fill=(42, 38, 22))
    if t_ds is not None and t_de is not None:
        draw.rectangle([x_of(t_ds), cy0 + 1, x_of(t_de), cy1 - 1], fill=(48, 22, 28))

    for k in range(5):
        frac = k / 4.0
        yy = int(round(cy0 + frac * (cy1 - cy0)))
        draw.line([(cx0, yy), (cx1, yy)], fill=(36, 42, 56), width=1)
        draw.text((14, yy - 6), f'{(1.0 - frac) * 100:4.0f}%', fill=(175, 185, 200), font=f_small)

    def map_series(vals):
        pts = []
        for t, v in zip(times_ms, vals):
            if v is None:
                continue
            x = x_of(float(t))
            y = int(round(cy1 - np.clip(float(v), 0.0, 1.0) * (cy1 - cy0)))
            pts.append((x, y))
        return pts

    draw_polyline(draw, map_series(danger_stats['missed_series']), (245, 70, 195), width=2)
    draw_polyline(draw, map_series(danger_stats['extra_series']), (60, 215, 245), width=2)
    draw_polyline(draw, map_series(danger_stats['iou_series']), (235, 240, 248), width=2)
    draw_polyline(draw, map_series(danger_stats['post_perim_series']), (250, 175, 55), width=2)

    draw.text((cx0, cy0 - 18), 'Boundary Accuracy Over Time (shaded amber = warning lead, shaded red = active danger)', fill=(225, 232, 242), font=f_label)
    leg_d = 'Magenta: Missed%   Cyan: Extra%   White: IoU%   Amber: Post-danger perim%'
    lw = len(leg_d) * 6 + 14
    draw.rounded_rectangle([cx1 - lw - 6, cy0 + 4, cx1 - 4, cy0 + 20], radius=3, fill=(18, 22, 30), outline=(52, 60, 76))
    draw.text((cx1 - lw, cy0 + 6), leg_d, fill=(220, 226, 238), font=f_small)

    for k in range(9):
        tv = t_max * k / 8
        draw.text((x_of(tv) - 18, H - 24), f'{tv:.0f} ms', fill=(185, 195, 210), font=f_small)

    canvas.save(out_path)


def render_before_diff(cur_files, bef_files, chosen, times_ms, out_path):
    """Render before_diff.png comparing Before vs Current + amplified diff at key frames."""
    picks = chosen[:min(6, len(chosen))]
    tile_w = 240
    sample = Image.open(cur_files[picks[0][0]]).convert('RGB')
    sw, sh = sample.size
    tile_h = max(70, round(tile_w * sh / sw))
    pad = 8
    left_m = 110
    header_h = 34
    W = left_m + len(picks) * (tile_w + pad) + pad
    H = header_h + 3 * (tile_h + 18) + 20
    canvas = Image.new('RGB', (W, H), (20, 23, 30))
    draw = ImageDraw.Draw(canvas)
    f_title = get_font(14)
    f_label = get_font(12)
    draw.rectangle([0, 0, W, header_h - 2], fill=(28, 33, 44))
    draw.text((12, 8), 'Before vs Current Comparison (bottom row: brighter red, darker blue x4)', fill=(240, 244, 250), font=f_title)

    y_rows = [header_h + 16, header_h + tile_h + 34, header_h + 2 * (tile_h + 18) + 16]
    for label, yy in zip(['BEFORE', 'CURRENT', 'DIFF x4'], y_rows):
        draw.text((12, yy + tile_h // 2 - 8), label, fill=(205, 215, 230), font=f_label)

    for col, (idx, tag) in enumerate(picks):
        x = left_m + col * (tile_w + pad)
        b_idx = min(idx, len(bef_files) - 1)
        c_rgb = load_rgb(cur_files[idx])
        b_rgb = load_rgb(bef_files[b_idx])
        if b_rgb.shape != c_rgb.shape:
            b_rgb = np.asarray(Image.fromarray(b_rgb).resize((c_rgb.shape[1], c_rgb.shape[0]), Image.Resampling.LANCZOS))
        dy = lum_from_lin(lin_rgb(c_rgb)) - lum_from_lin(lin_rgb(b_rgb))
        diff_vis = np.stack([
            np.clip(np.maximum(dy, 0.0) * 4.0, 0, 1),
            np.clip(np.abs(dy) * 0.6, 0, 1),
            np.clip(np.maximum(-dy, 0.0) * 4.0, 0, 1),
        ], axis=-1)
        draw.text((x + 2, header_h + 1), f'{tag} {times_ms[idx]:.0f}ms (#{idx})', fill=(215, 222, 235), font=f_label)
        canvas.paste(Image.fromarray(b_rgb).resize((tile_w, tile_h), Image.Resampling.LANCZOS), (x, y_rows[0]))
        canvas.paste(Image.fromarray(c_rgb).resize((tile_w, tile_h), Image.Resampling.LANCZOS), (x, y_rows[1]))
        canvas.paste(Image.fromarray((diff_vis * 255).astype(np.uint8)).resize((tile_w, tile_h), Image.Resampling.LANCZOS), (x, y_rows[2]))
    canvas.save(out_path)


def analyze_run(full_files, without_files, fps, times, meta, out_dir, stills=8, before_dir=None, plain_mode=False):
    out_dir.mkdir(parents=True, exist_ok=True)
    n = len(full_files)
    if n < 2:
        raise ValueError(f'Need at least 2 frames, found {n}')
    dt = 1.0 / fps
    times_ms = np.asarray(times, dtype=np.float64) * 1000.0
    sample_rgb = load_rgb(full_files[0])
    H, W = sample_rgb.shape[:2]
    total_px = float(H * W)

    # Static baseline fallback when --frames is used without --without
    static_without_rgb = None
    if without_files is None:
        static_without_rgb = sample_rgb
    elif len(without_files) == 1:
        static_without_rgb = load_rgb(without_files[0])

    # Running accumulators
    area = np.zeros(n, dtype=np.float64)
    area_001 = np.zeros(n, dtype=np.float64)
    area_003 = np.zeros(n, dtype=np.float64)
    area_008 = np.zeros(n, dtype=np.float64)
    mean_dy = np.zeros(n, dtype=np.float64)
    peak_dy = np.zeros(n, dtype=np.float64)
    cx = np.zeros(n, dtype=np.float64)
    cy = np.zeros(n, dtype=np.float64)
    c_valid = np.zeros(n, dtype=bool)

    peak_change_strength = np.zeros((H, W), dtype=np.float32)
    peak_change_frame = np.zeros((H, W), dtype=np.int32)
    changed_count = np.zeros((H, W), dtype=np.int32)
    bg_gray_u8 = None
    peak_area_so_far = -1.0
    peak_changed_mask = None

    yy_grid, xx_grid = np.mgrid[0:H, 0:W].astype(np.float32)

    # Loop & adjacent motion accumulators
    loop_sec = meta.get('loop')
    loop_frames = int(round(loop_sec * fps)) if loop_sec else None
    if loop_frames is not None:
        loop_frames = max(2, min(n, loop_frames))

    adj_diff = np.zeros(n, dtype=np.float64)
    adj_accel = np.zeros(n, dtype=np.float64)
    y_prev = None
    y_prev2 = None
    saved_y = {}  # Keep exact boundary frames for loop seam measurement

    # Downsampled luminance sequence for temporal cycle repetition, overlap table & streaming check
    sw_small, sh_small = 160, max(16, round(160 * H / W))
    y_small = np.zeros((n, sh_small, sw_small), dtype=np.float32)
    diff_small = np.zeros((n, sh_small, sw_small), dtype=np.float32)
    mask_small = np.zeros((n, sh_small, sw_small), dtype=bool)
    warm_small = np.zeros((n, sh_small, sw_small), dtype=bool)
    y_sum_full = np.zeros((H, W), dtype=np.float64)
    y_sq_full = np.zeros((H, W), dtype=np.float64)

    # Target accumulators
    targets = meta.get('targets') or []
    target_files = {t: sorted((meta['_root'] / 'target' / t).glob('*.png'), key=natural_sort_key) for t in targets}
    target_cov = {t: np.zeros(n, dtype=np.float64) for t in targets}
    target_strong_cov = {t: np.zeros(n, dtype=np.float64) for t in targets}
    target_present = {t: np.zeros(n, dtype=bool) for t in targets}
    target_union_hit = {t: np.zeros((H, W), dtype=bool) for t in targets}
    target_union_mask = {t: np.zeros((H, W), dtype=bool) for t in targets}

    # Danger accumulators
    has_danger = bool(meta.get('hasDanger')) and (meta['_root'] / 'danger').exists()
    danger_files = sorted((meta['_root'] / 'danger').glob('*.png'), key=natural_sort_key) if has_danger else []
    danger_active = np.zeros(n, dtype=bool)
    danger_area = np.zeros(n, dtype=np.float64)
    first_danger_mask = None
    last_danger_mask = None
    last_danger_perim = None
    v_filled_cache = {}  # Cache binary filled visible mask on danger scenes (small bool/packed)
    danger_missed = [None] * n
    danger_extra = [None] * n
    danger_iou = [None] * n
    post_perim_cov = [None] * n

    # WCAG flash trackers: per-pixel (half-res for speed, exact on 400x225) + 8x5 local tile means
    fh, fw = max(32, H // 2), max(32, W // 2)
    win_frames = int(math.ceil(fps))
    pix_tracker = WcagTracker((fh, fw), win_frames)
    tile_tracker = WcagTracker(WCAG_GRID, win_frames)
    # Also track 2x2 merged regional blocks (~25% visual field)
    block_grid = (max(1, WCAG_GRID[0] - 1), max(1, WCAG_GRID[1] - 1))
    flash_log = {
        'max_general_flashes_tile': 0.0,
        'max_general_flashes_pix_region': 0.0,
        'max_general_pix_region_share': 0.0,
        'general_peak_ms': 0.0,
        'general_worst_cell': None,
        'max_red_flashes_tile': 0.0,
        'max_red_flashes_pix_region': 0.0,
        'max_red_pix_region_share': 0.0,
        'red_peak_ms': 0.0,
        'red_worst_cell': None,
        'wrapped_loop': False,
    }
    wrap_count = min(loop_frames, win_frames) if loop_frames is not None else 0
    wrap_cache_y_half = []
    wrap_cache_lin_half = []
    wrap_cache_y_tile = []
    wrap_cache_lin_tile = []

    def update_flash_stats(g_pix, r_pix, g_tile, r_tile, t_ms):
        # Local tile mean flashes (pairs = transitions / 2)
        gt_fl = g_tile / 2.0
        rt_fl = r_tile / 2.0
        gt_max = float(gt_fl.max())
        rt_max = float(rt_fl.max())
        if gt_max > flash_log['max_general_flashes_tile']:
            flash_log['max_general_flashes_tile'] = gt_max
            rc = np.unravel_index(int(np.argmax(gt_fl)), gt_fl.shape)
            flash_log['general_peak_ms'] = float(t_ms)
            flash_log['general_worst_cell'] = [int(rc[0]), int(rc[1])]
        if rt_max > flash_log['max_red_flashes_tile']:
            flash_log['max_red_flashes_tile'] = rt_max
            rc = np.unravel_index(int(np.argmax(rt_fl)), rt_fl.shape)
            flash_log['red_peak_ms'] = float(t_ms)
            flash_log['red_worst_cell'] = [int(rc[0]), int(rc[1])]

        # Per-pixel transitions exceeding 3 flashes/s (>= 7 transitions), aggregated in 2x2 visual-field blocks (~10% screen)
        g_over = (g_pix >= int(WCAG_MAX_FLASHES_PER_S * 2 + 1)).astype(np.float32)
        r_over = (r_pix >= int(WCAG_MAX_FLASHES_PER_S * 2 + 1)).astype(np.float32)
        g_cell = block_mean_grid(g_over, *WCAG_GRID)
        r_cell = block_mean_grid(r_over, *WCAG_GRID)
        # 2x2 sliding block averages (each block = 4/40 = 10% of screen ~ WCAG 10-degree visual field)
        g_blk = 0.25 * (g_cell[:-1, :-1] + g_cell[:-1, 1:] + g_cell[1:, :-1] + g_cell[1:, 1:])
        r_blk = 0.25 * (r_cell[:-1, :-1] + r_cell[:-1, 1:] + r_cell[1:, :-1] + r_cell[1:, 1:])
        gs_max = float(g_blk.max())
        rs_max = float(r_blk.max())
        if gs_max > flash_log['max_general_pix_region_share']:
            flash_log['max_general_pix_region_share'] = gs_max
            rc = np.unravel_index(int(np.argmax(g_blk)), g_blk.shape)
            if gs_max >= WCAG_LOCAL_PIX_FRAC:
                flash_log['max_general_flashes_pix_region'] = max(
                    flash_log['max_general_flashes_pix_region'],
                    float(g_pix.max()) / 2.0
                )
                flash_log['general_peak_ms'] = float(t_ms)
                flash_log['general_worst_cell'] = [int(rc[0]), int(rc[1])]
        if rs_max > flash_log['max_red_pix_region_share']:
            flash_log['max_red_pix_region_share'] = rs_max
            rc = np.unravel_index(int(np.argmax(r_blk)), r_blk.shape)
            if rs_max >= WCAG_LOCAL_PIX_FRAC:
                flash_log['max_red_flashes_pix_region'] = max(
                    flash_log['max_red_flashes_pix_region'],
                    float(r_pix.max()) / 2.0
                )
                flash_log['red_peak_ms'] = float(t_ms)
                flash_log['red_worst_cell'] = [int(rc[0]), int(rc[1])]

    # Pre-initialize layer accumulators so Pass A handles full, without, and all layers in a single frame loop
    layers = meta.get('layers') or []
    valid_layers = []
    layer_only_files = {}
    layer_minus_files = {}
    layer_acc = {}
    for lname in layers:
        of = sorted((meta['_root'] / 'only' / lname).glob('*.png'), key=natural_sort_key)
        mf = sorted((meta['_root'] / 'minus' / lname).glob('*.png'), key=natural_sort_key)
        if len(of) >= n and len(mf) >= n:
            valid_layers.append(lname)
            layer_only_files[lname] = of
            layer_minus_files[lname] = mf
            layer_acc[lname] = {
                'o_area': np.zeros(n, dtype=np.float64),
                'm_area': np.zeros(n, dtype=np.float64),
                'o_mean_dy': np.zeros(n, dtype=np.float64),
                'o_max_dy': np.zeros(n, dtype=np.float64),
                'm_max_dy': np.zeros(n, dtype=np.float64),
                'o_p999_dy': np.zeros(n, dtype=np.float64),
                'm_p999_dy': np.zeros(n, dtype=np.float64),
                'lcx': np.zeros(n, dtype=np.float64),
                'lcy': np.zeros(n, dtype=np.float64),
                'lvalid': np.zeros(n, dtype=bool),
                'lcx_top': np.zeros(n, dtype=np.float64),
                'lcx_bot': np.zeros(n, dtype=np.float64),
                'lheight': np.zeros(n, dtype=np.float64),
                'lhlf_valid': np.zeros(n, dtype=bool),
                'l_small': np.zeros((n, sh_small, sw_small), dtype=np.float32),
            }

    # --- Single streaming pass over all frames ---
    for i in range(n):
        f_rgb = load_rgb(full_files[i])
        if static_without_rgb is not None:
            w_rgb = static_without_rgb
        else:
            w_rgb = load_rgb(without_files[i])

        f_lin = lin_rgb(f_rgb)
        w_lin = lin_rgb(w_rgb)
        f_y = lum_from_lin(f_lin)
        w_y = lum_from_lin(w_lin)
        f_lstar = lightness_from_lum(f_y)
        w_lstar = lightness_from_lum(w_y)

        if i == 0:
            bg_gray_u8 = encode_srgb_gray(w_y)

        abs_dy = np.abs(f_y - w_y)
        abs_dl = np.abs(f_lstar - w_lstar)
        dc = np.sqrt(np.sum((f_lin - w_lin) ** 2, axis=-1))

        changed = (abs_dy >= VIS_LUM_THRESH) | (abs_dl >= VIS_LIGHTNESS_THRESH) | (dc >= VIS_COLOR_THRESH)
        strong_changed = (abs_dy >= STRONG_LUM_THRESH) | (dc >= VIS_COLOR_THRESH * 1.8)
        strength = np.maximum(abs_dy, np.maximum(abs_dl * 0.5, dc * 0.5))

        area[i] = float(changed.mean())
        area_001[i] = float((abs_dy >= 0.01).mean())
        area_003[i] = float((abs_dy >= 0.03).mean())
        area_008[i] = float((abs_dy >= 0.08).mean())
        mean_dy[i] = float(abs_dy.mean())
        peak_dy[i] = float(np.quantile(abs_dy, 0.998)) if area[i] > 0 else float(abs_dy.max())

        changed_count += changed.astype(np.int32)
        better = changed & (strength > peak_change_strength)
        peak_change_strength[better] = strength[better]
        peak_change_frame[better] = i

        if area[i] > peak_area_so_far:
            peak_area_so_far = area[i]
            peak_changed_mask = changed.copy()

        # Weighted centroid of change
        if area[i] >= FIRST_VISIBLE_AREA:
            wt = np.where(changed, strength, 0.0)
            wsum = float(wt.sum())
            if wsum > 1e-6:
                cx[i] = float((wt * xx_grid).sum() / wsum)
                cy[i] = float((wt * yy_grid).sum() / wsum)
                c_valid[i] = True

        # Adjacent frame diffs for loop & motion analysis
        if y_prev is not None:
            adj_diff[i] = float(np.mean(np.abs(f_y - y_prev)))
        if y_prev is not None and y_prev2 is not None:
            v_cur = f_y - y_prev
            v_old = y_prev - y_prev2
            adj_accel[i] = float(np.mean(np.abs(v_cur - v_old)))
        if i in (0, 1) or (loop_frames is not None and i in (loop_frames - 2, loop_frames - 1, loop_frames)):
            saved_y[i] = f_y.copy()
        y_prev2 = y_prev
        y_prev = f_y

        # Downsampled frames for temporal cycle / spatial synchrony / overlap / time-slice selection
        y_sum_full += f_y
        y_sq_full += f_y * f_y
        y_small[i] = np.asarray(Image.fromarray(f_y).resize((sw_small, sh_small), Image.Resampling.BILINEAR), dtype=np.float32)
        diff_small[i] = np.asarray(Image.fromarray(strength).resize((sw_small, sh_small), Image.Resampling.BILINEAR), dtype=np.float32)
        mask_small[i] = np.asarray(Image.fromarray((changed.astype(np.uint8) * 255)).resize((sw_small, sh_small), Image.Resampling.NEAREST)) > 127
        warm_u8 = (((f_rgb[..., 0].astype(np.int16) > 180) & ((f_rgb[..., 0].astype(np.int16) - f_rgb[..., 2].astype(np.int16)) > 60)).astype(np.uint8) * 255)
        warm_small[i] = np.asarray(Image.fromarray(warm_u8).resize((sw_small, sh_small), Image.Resampling.NEAREST)) > 127

        # Targets
        for t in targets:
            if i < len(target_files[t]):
                tm = load_mask(target_files[t][i])
                cnt = int(tm.sum())
                if cnt > 0:
                    target_present[t][i] = True
                    target_cov[t][i] = float((changed & tm).sum() / cnt)
                    target_strong_cov[t][i] = float((strong_changed & tm).sum() / cnt)
                    target_union_hit[t] |= (changed & tm)
                    target_union_mask[t] |= tm

        # Danger pass 1: record active danger masks and filled visible regions
        if has_danger and i < len(danger_files):
            dm = load_mask(danger_files[i])
            vf = fill_enclosed(changed)
            v_filled_cache[i] = (vf, changed)
            d_cnt = int(dm.sum())
            if d_cnt > 0:
                danger_active[i] = True
                danger_area[i] = d_cnt / total_px
                if first_danger_mask is None:
                    first_danger_mask = dm.copy()
                last_danger_mask = dm.copy()
                inter = int((dm & vf).sum())
                union = int((dm | vf).sum())
                vf_cnt = int(vf.sum())
                danger_missed[i] = float((dm & ~vf).sum() / d_cnt)
                danger_extra[i] = float((vf & ~dm).sum() / max(1, vf_cnt)) if vf_cnt > 0 else 0.0
                danger_iou[i] = float(inter / max(1, union))

        # WCAG flash update (downsampled 2x for pixel grid + 8x5 tile means)
        y_half = f_y[::2, ::2][:fh, :fw]
        lin_half = f_lin[::2, ::2][:fh, :fw]
        y_tile = block_mean_grid(f_y, *WCAG_GRID)
        lin_tile = block_mean_grid(f_lin, *WCAG_GRID)
        g_pix, r_pix = pix_tracker.update(y_half, lin_half)
        g_tile, r_tile = tile_tracker.update(y_tile, lin_tile)
        update_flash_stats(g_pix, r_pix, g_tile, r_tile, times_ms[i])

        if wrap_count > 0 and i < wrap_count:
            wrap_cache_y_half.append(y_half.copy())
            wrap_cache_lin_half.append(lin_half.copy())
            wrap_cache_y_tile.append(y_tile.copy())
            wrap_cache_lin_tile.append(lin_tile.copy())

        # Per-layer stats in the same pass (reuses f_lin, w_lin, f_y, w_y, f_lstar, w_lstar!)
        for lname in valid_layers:
            acc = layer_acc[lname]
            o_lin = lin_rgb(load_rgb(layer_only_files[lname][i]))
            m_lin = lin_rgb(load_rgb(layer_minus_files[lname][i]))
            o_y = lum_from_lin(o_lin)
            m_y = lum_from_lin(m_lin)

            o_dy = np.abs(o_y - w_y)
            o_dc = np.sqrt(np.sum((o_lin - w_lin) ** 2, axis=-1))
            o_dl = np.abs(lightness_from_lum(o_y) - w_lstar)
            o_chg = (o_dy >= VIS_LUM_THRESH) | (o_dl >= VIS_LIGHTNESS_THRESH) | (o_dc >= VIS_COLOR_THRESH)

            m_dy = np.abs(f_y - m_y)
            m_dc = np.sqrt(np.sum((f_lin - m_lin) ** 2, axis=-1))
            m_dl = np.abs(f_lstar - lightness_from_lum(m_y))
            m_chg = (m_dy >= VIS_LUM_THRESH) | (m_dl >= VIS_LIGHTNESS_THRESH) | (m_dc >= VIS_COLOR_THRESH)

            acc['o_area'][i] = float(o_chg.mean())
            acc['m_area'][i] = float(m_chg.mean())
            acc['o_mean_dy'][i] = float(o_dy.mean())
            acc['o_max_dy'][i] = float(o_dy.max())
            acc['m_max_dy'][i] = float(m_dy.max())
            acc['o_p999_dy'][i] = float(np.quantile(o_dy, 0.999)) if acc['o_area'][i] > 0 else float(o_dy.max())
            acc['m_p999_dy'][i] = float(np.quantile(m_dy, 0.999)) if acc['m_area'][i] > 0 else 0.0

            o_str = np.maximum(o_dy, np.maximum(o_dl * 0.5, o_dc * 0.5))
            acc['l_small'][i] = np.asarray(Image.fromarray(o_str).resize((sw_small, sh_small), Image.Resampling.BILINEAR), dtype=np.float32)

            if acc['o_area'][i] >= FIRST_VISIBLE_AREA * 0.5:
                wt = np.where(o_chg, o_str, 0.0)
                ws = float(wt.sum())
                if ws > 1e-6:
                    acc['lcx'][i] = float((wt * xx_grid).sum() / ws)
                    acc['lcy'][i] = float((wt * yy_grid).sum() / ws)
                    acc['lvalid'][i] = True
                    ys_on = np.where(o_chg)[0]
                    if ys_on.size >= 40:
                        yh = float(int(ys_on.max()) - int(ys_on.min()))
                        acc['lheight'][i] = yh
                        if yh >= RIGID_MIN_HEIGHT_PX:
                            ymid = acc['lcy'][i]
                            wt_top = np.where(o_chg & (yy_grid < ymid), o_str, 0.0)
                            wt_bot = np.where(o_chg & (yy_grid >= ymid), o_str, 0.0)
                            st, sb = float(wt_top.sum()), float(wt_bot.sum())
                            if st > 1e-6 and sb > 1e-6:
                                acc['lcx_top'][i] = float((wt_top * xx_grid).sum() / st)
                                acc['lcx_bot'][i] = float((wt_bot * xx_grid).sum() / sb)
                                acc['lhlf_valid'][i] = True

    # Wrap WCAG flash screen around the loop seam so any 1-second window straddling the seam is checked
    if loop_frames is not None and wrap_count > 0 and n < loop_frames + win_frames:
        flash_log['wrapped_loop'] = True
        start_k = max(0, n - loop_frames)
        for step_idx, k in enumerate(range(start_k, wrap_count)):
            g_pix, r_pix = pix_tracker.update(wrap_cache_y_half[k], wrap_cache_lin_half[k])
            g_tile, r_tile = tile_tracker.update(wrap_cache_y_tile[k], wrap_cache_lin_tile[k])
            update_flash_stats(g_pix, r_pix, g_tile, r_tile, times_ms[n - 1] + (step_idx + 1) * dt * 1000.0)

    # Growth speed d(area)/dt (screen fraction per second)
    growth = np.zeros(n, dtype=np.float64)
    growth[1:] = np.diff(area) / dt

    # Key timeline markers
    vis_idxs = np.where(area >= FIRST_VISIBLE_AREA)[0]
    first_vis_i = int(vis_idxs[0]) if len(vis_idxs) > 0 else None
    last_vis_i = int(vis_idxs[-1]) if len(vis_idxs) > 0 else None
    peak_area_i = int(np.argmax(area))
    markers = {
        'first': float(times_ms[first_vis_i]) if first_vis_i is not None else None,
        'peak': float(times_ms[peak_area_i]) if len(vis_idxs) > 0 else None,
        'end': float(times_ms[last_vis_i]) if last_vis_i is not None else None,
    }

    # --- Complete Danger Analysis (warning lead, pre-activation accuracy, post-danger stale cue) ---
    danger_summary = None
    if has_danger and danger_active.any():
        act_idxs = np.where(danger_active)[0]
        ds_i, de_i = int(act_idxs[0]), int(act_idxs[-1])
        first_perim = mask_perimeter(first_danger_mask, thickness=3)
        last_danger_perim = mask_perimeter(last_danger_mask, thickness=3)
        last_perim_cnt = max(1, int(last_danger_perim.sum()))
        last_d_cnt = max(1, int(last_danger_mask.sum()))

        # Warning lead time: first frame before danger start where visible cue appears
        warn_vis = [i for i in range(ds_i) if area[i] >= FIRST_VISIBLE_AREA]
        ws_i = warn_vis[0] if warn_vis else None
        warn_lead_ms = float(times_ms[ds_i] - times_ms[ws_i]) if ws_i is not None else 0.0

        # Pre-activation accuracy against upcoming first_danger_mask
        warn_missed_vals = []
        for i in range(ds_i):
            if i in v_filled_cache and area[i] >= FIRST_VISIBLE_AREA:
                vf, _ = v_filled_cache[i]
                d_cnt = max(1, int(first_danger_mask.sum()))
                m_f = float((first_danger_mask & ~vf).sum() / d_cnt)
                e_f = float((vf & ~first_danger_mask).sum() / max(1, int(vf.sum()))) if vf.any() else 0.0
                iou_f = float((first_danger_mask & vf).sum() / max(1, int((first_danger_mask | vf).sum())))
                danger_missed[i] = m_f
                danger_extra[i] = e_f
                danger_iou[i] = iou_f
                warn_missed_vals.append(m_f)

        # Post-danger stale cue check: how long after de_i the former danger perimeter or strong zone remains visibly lit
        stale_run_frames = 0
        max_stale_frames = 0
        stale_end_i = de_i
        for i in range(de_i + 1, n):
            if i in v_filled_cache:
                vf, chg = v_filled_cache[i]
                p_cov = float((chg & last_danger_perim).sum() / last_perim_cnt)
                z_cov = float((vf & last_danger_mask).sum() / last_d_cnt)
                post_perim_cov[i] = p_cov
                if p_cov >= DANGER_STALE_PERIM or z_cov >= 0.65:
                    stale_run_frames += 1
                    stale_end_i = i
                    if stale_run_frames > max_stale_frames:
                        max_stale_frames = stale_run_frames
                else:
                    stale_run_frames = 0
        stale_ms = float(max_stale_frames * dt * 1000.0)

        act_missed = [danger_missed[i] for i in act_idxs if danger_missed[i] is not None]
        act_extra = [danger_extra[i] for i in act_idxs if danger_extra[i] is not None]
        act_iou = [danger_iou[i] for i in act_idxs if danger_iou[i] is not None]

        danger_summary = {
            'warn_start_ms': float(times_ms[ws_i]) if ws_i is not None else None,
            'danger_start_ms': float(times_ms[ds_i]),
            'danger_end_ms': float(times_ms[de_i]),
            'warn_lead_ms': round(warn_lead_ms, 1),
            'warn_mean_missed': round(float(np.mean(warn_missed_vals)), 4) if warn_missed_vals else None,
            'active_mean_missed': round(float(np.mean(act_missed)), 4),
            'active_max_missed': round(float(np.max(act_missed)), 4),
            'active_mean_extra': round(float(np.mean(act_extra)), 4),
            'active_max_extra': round(float(np.max(act_extra)), 4),
            'active_mean_iou': round(float(np.mean(act_iou)), 4),
            'stale_after_danger_ms': round(stale_ms, 1),
            'stale_end_ms': float(times_ms[stale_end_i]),
            'missed_series': danger_missed,
            'extra_series': danger_extra,
            'iou_series': danger_iou,
            'post_perim_series': post_perim_cov,
        }

        # Build key frames for danger.png
        pick_list = []
        if ws_i is not None and ds_i > ws_i:
            pick_list.append((int((ws_i + ds_i) // 2), 'WARNING', first_danger_mask))
        pick_list.append((ds_i, 'DANGER START', load_mask(danger_files[ds_i])))
        mid_d = int((ds_i + de_i) // 2)
        if mid_d != ds_i:
            pick_list.append((mid_d, 'DANGER MID', load_mask(danger_files[mid_d])))
        if de_i + 3 < n:
            after_i = min(n - 1, de_i + max(3, int(round(0.20 * fps))))
            pick_list.append((after_i, 'AFTER +200ms', last_danger_mask))
        if de_i + int(round(0.35 * fps)) < n:
            after2_i = min(n - 1, de_i + int(round(0.35 * fps)))
            pick_list.append((after2_i, 'AFTER +350ms', last_danger_mask))

        sample_frames = []
        for fi, tag, ref_dm in pick_list:
            f_rgb = load_rgb(full_files[fi])
            gray_bg = (encode_srgb_gray(lum_from_lin(lin_rgb(f_rgb))).astype(np.float32) * 0.45)
            vf, chg = v_filled_cache[fi]
            if tag.startswith('AFTER'):
                # After danger ended: show live lingering pixels in cyan, former danger perimeter outline in amber
                ov = gray_bg.copy()
                ov[vf] = ov[vf] * 0.3 + np.array([50, 215, 245]) * 0.7
                ov[last_danger_perim] = np.array([250, 185, 50])
                pc = post_perim_cov[fi] or 0.0
                cap = f'{times_ms[fi]:.0f}ms (#{fi}) perim={pc*100:.0f}%'
            else:
                ov = gray_bg.copy()
                overlap = ref_dm & vf
                missed = ref_dm & ~vf
                extra = vf & ~ref_dm
                ov[overlap] = ov[overlap] * 0.25 + np.array([245, 248, 252]) * 0.75
                ov[missed] = ov[missed] * 0.2 + np.array([245, 50, 185]) * 0.8
                ov[extra] = ov[extra] * 0.2 + np.array([50, 215, 245]) * 0.8
                m_f = danger_missed[fi] or 0.0
                e_f = danger_extra[fi] or 0.0
                iou_f = danger_iou[fi] or 0.0
                cap = f'{times_ms[fi]:.0f}ms miss={m_f*100:.0f}% ext={e_f*100:.0f}% IoU={iou_f*100:.0f}%'
            sample_frames.append({'tag': tag, 'im': Image.fromarray(np.clip(ov, 0, 255).astype(np.uint8)), 'caption': cap})

        render_danger_sheet(times_ms, danger_summary, sample_frames, out_dir / 'danger.png')

    # --- Layer summary (contribution + motion coupling + in-step clone sync) ---
    layer_stats = {}
    layer_rows = []
    layer_paths = {}
    layer_upper_lower = {}
    in_step_findings = []

    for lname in valid_layers:
        acc = layer_acc[lname]
        only_files = layer_only_files[lname]
        minus_files = layer_minus_files[lname]
        o_area = acc['o_area']
        m_area = acc['m_area']
        o_max_dy = acc['o_max_dy']
        m_max_dy = acc['m_max_dy']
        lcx = acc['lcx']
        lcy = acc['lcy']
        lvalid = acc['lvalid']
        lcx_top = acc['lcx_top']
        lcx_bot = acc['lcx_bot']
        lhlf_valid = acc['lhlf_valid']
        l_small = acc['l_small']

        score = o_area + m_area + (o_max_dy + m_max_dy) * 0.1
        best_i = int(np.argmax(score))
        max_oa = float(o_area.max())
        max_ma = float(m_area.max())
        max_ody = float(o_max_dy.max())
        max_mdy = float(m_max_dy.max())
        p999_ody = float(acc['o_p999_dy'].max())
        p999_mdy = float(acc['m_p999_dy'].max())
        dead = (max_oa < DEAD_LAYER_AREA and max_ma < DEAD_LAYER_AREA and p999_ody < DEAD_LAYER_LUM and p999_mdy < DEAD_LAYER_LUM)

        layer_stats[lname] = {
            'best_frame': best_i,
            'best_ms': round(float(times_ms[best_i]), 1),
            'max_only_area': round(max_oa, 5),
            'max_minus_area': round(max_ma, 5),
            'max_only_dy': round(max_ody, 4),
            'max_minus_dy': round(max_mdy, 4),
            'mean_only_area': round(float(o_area.mean()), 5),
            'mean_minus_area': round(float(m_area.mean()), 5),
            'near_zero': dead,
            'centroid_x_span_px': round(float(np.ptp(lcx[lvalid])), 1) if lvalid.sum() >= 2 else 0.0,
            'centroid_y_span_px': round(float(np.ptp(lcy[lvalid])), 1) if lvalid.sum() >= 2 else 0.0,
            'mean_centroid_y_px': round(float(lcy[lvalid].mean()), 1) if lvalid.sum() >= 1 else None,
        }
        layer_paths[lname] = (lcx, lcy, lvalid)
        layer_upper_lower[lname] = (lcx_top, lcx_bot, lhlf_valid)

        # Render visuals for best frame of this layer
        f_best = load_rgb(full_files[best_i])
        o_best = load_rgb(only_files[best_i])
        m_best = load_rgb(minus_files[best_i])
        diff_lin = np.abs(lin_rgb(f_best) - lin_rgb(m_best)).max(axis=-1)
        diff_vis = ramp_color(np.clip(diff_lin * 4.0, 0.0, 1.0), DURATION_STOPS)
        layer_rows.append({
            'name': lname,
            'best_frame': best_i,
            'best_ms': float(times_ms[best_i]),
            'max_only_area': max_oa,
            'max_minus_area': max_ma,
            'max_only_dy': max_ody,
            'max_minus_dy': max_mdy,
            'dead': dead,
            'full_im': Image.fromarray(f_best),
            'only_im': Image.fromarray(o_best),
            'diff_im': Image.fromarray((diff_vis * 255).astype(np.uint8)),
        })

        # Check oscillating separate similar elements inside this layer (catches identical in-step clones)
        if not dead and n >= 24:
            sync_res = detect_in_step_elements(l_small)
            if sync_res is not None:
                med_r, max_r, n_elems = sync_res
                layer_stats[lname]['oscillating_lobe_corr'] = round(med_r, 4)
                if med_r >= SYNC_CORR_THRESH:
                    in_step_findings.append((lname, med_r, max_r, n_elems))

    if layer_rows:
        render_layers_sheet(layer_rows, out_dir / 'layers.png')

    # --- Rigid parenting / glued trailing plume check ---
    # Test tall moving layers (>= RIGID_MIN_HEIGHT_PX): a released plume (smoke/wake) lags in its upper half,
    # whereas a parented plume moves its upper and lower halves in zero-lag lockstep with ~1:1 amplitude.
    rigid_findings = []
    for lname, (tx, bx, hv) in layer_upper_lower.items():
        if hv.sum() < max(12, n // 4):
            continue
        span_bot = float(np.ptp(bx[hv]))
        span_top = float(np.ptp(tx[hv]))
        if span_bot >= RIGID_SPAN_PX and span_top >= RIGID_SPAN_PX * 0.7:
            lag, best_r, r0 = best_lag_corr(bx[hv], tx[hv], max_lag=max(8, int(0.4 * fps)))
            amp_ratio = float(np.std(tx[hv]) / max(np.std(bx[hv]), 1e-6))
            layer_stats[lname]['upper_lower_lag_frames'] = int(lag)
            layer_stats[lname]['upper_lower_corr0'] = round(r0, 4)
            layer_stats[lname]['upper_lower_amp_ratio'] = round(amp_ratio, 3)
            if r0 >= RIGID_CORR_THRESH and abs(lag) <= 1 and amp_ratio >= RIGID_AMP_RATIO:
                rigid_findings.append({
                    'layer': lname,
                    'source': None,
                    'r0': r0,
                    'lag_ms': round(lag * dt * 1000.0, 1),
                    'amp_ratio': amp_ratio,
                    'span_px': span_bot,
                })

    # --- Loop & repeated cycle analysis ---
    loop_stats = None
    if loop_frames is not None and loop_frames >= 4:
        L = loop_frames
        # Internal diffs inside first loop cycle (exclude frame 0->1 startup if needed, use 1..L-1)
        internal_diffs = adj_diff[1:L]
        med_diff = float(np.median(internal_diffs)) if len(internal_diffs) > 0 else 0.0
        internal_accels = adj_accel[2:L]
        med_accel = float(np.median(internal_accels)) if len(internal_accels) > 0 else 0.0

        # Seam diff: wrap (L-1 -> 0) and live seam (L-1 -> L) if duration > loop
        wrap_diff = float(np.mean(np.abs(saved_y[0] - saved_y[L - 1]))) if (0 in saved_y and (L - 1) in saved_y) else 0.0
        live_diff = float(adj_diff[L]) if n > L else wrap_diff
        seam_diff = max(wrap_diff, live_diff)

        # Seam velocity / acceleration jump across wrap (L-2 -> L-1 -> 0 -> 1)
        seam_accel = 0.0
        if all(k in saved_y for k in (0, 1, L - 2, L - 1)):
            v_before = saved_y[L - 1] - saved_y[L - 2]
            v_across = saved_y[0] - saved_y[L - 1]
            v_after = saved_y[1] - saved_y[0]
            seam_accel = max(
                float(np.mean(np.abs(v_across - v_before))),
                float(np.mean(np.abs(v_after - v_across))),
            )
        if n > L and adj_accel[L] > seam_accel:
            seam_accel = float(adj_accel[L])

        diff_ratio = seam_diff / max(med_diff, 1e-6) if med_diff > 1e-6 else (1.0 if seam_diff < 1e-5 else 99.0)
        accel_ratio = seam_accel / max(med_accel, 1e-6) if med_accel > 1e-6 else (1.0 if seam_accel < 1e-5 else 99.0)

        # Also check peak internal discontinuity inside the loop (catches off-seam resets when warmup > 0)
        peak_int_i = int(np.argmax(internal_diffs)) + 1 if len(internal_diffs) > 0 else 1
        peak_int_diff_ratio = float(internal_diffs.max() / max(med_diff, 1e-6)) if (len(internal_diffs) > 0 and med_diff > 1e-6) else 1.0
        peak_int_acc_i = int(np.argmax(internal_accels)) + 2 if len(internal_accels) > 0 else 2
        peak_int_acc_ratio = float(internal_accels.max() / max(med_accel, 1e-6)) if (len(internal_accels) > 0 and med_accel > 1e-6) else 1.0

        # Check for shorter repeated identical sub-cycles inside the loop (P from max(4, L//10) to L//2)
        repeated_subcycle = None
        base_change = float(np.median(np.mean(np.abs(np.diff(y_small[:L], axis=0)), axis=(1, 2))))
        if base_change > 1e-4:
            best_p, best_p_ratio = None, 999.0
            for p_cand in range(max(4, L // 10), L // 2 + 1):
                if L % p_cand != 0 and abs(L / p_cand - round(L / p_cand)) > 0.08:
                    continue
                d_shift = float(np.mean(np.abs(y_small[:L - p_cand] - y_small[p_cand:L])))
                ratio_p = d_shift / base_change
                if ratio_p < best_p_ratio:
                    best_p_ratio = ratio_p
                    best_p = p_cand
            if best_p is not None and best_p_ratio < REPEAT_CYCLE_RATIO:
                repeated_subcycle = {
                    'period_frames': int(best_p),
                    'period_ms': round(best_p * dt * 1000.0, 1),
                    'diff_ratio': round(best_p_ratio, 4),
                }

        # Check exact cycle-to-cycle repetition when duration > loop
        cycle_repeat_diff = None
        if n > L + 2:
            overlap_len = min(n - L, L)
            cycle_repeat_diff = float(np.mean(np.abs(y_small[:overlap_len] - y_small[L:L + overlap_len])))

        loop_stats = {
            'loop_sec': float(loop_sec),
            'loop_frames': int(L),
            'seam_ms': round(L * dt * 1000.0, 1),
            'median_internal_diff': round(med_diff, 6),
            'seam_diff': round(seam_diff, 6),
            'seam_diff_ratio': round(diff_ratio, 2),
            'median_internal_accel': round(med_accel, 6),
            'seam_accel': round(seam_accel, 6),
            'seam_accel_ratio': round(accel_ratio, 2),
            'peak_internal_jump_ms': round(float(times_ms[peak_int_i]), 1),
            'peak_internal_diff_ratio': round(peak_int_diff_ratio, 2),
            'peak_internal_accel_ms': round(float(times_ms[peak_int_acc_i]), 1),
            'peak_internal_accel_ratio': round(peak_int_acc_ratio, 2),
            'repeated_subcycle': repeated_subcycle,
            'cycle_repeat_mean_diff': round(cycle_repeat_diff, 6) if cycle_repeat_diff is not None else None,
        }

    # If no layer info (e.g. --frames mode), also check oscillating separate elements on diff_small directly
    if not layers and n >= 24 and not has_danger:
        sync_res = detect_in_step_elements(diff_small)
        if sync_res is not None:
            med_r, max_r, n_elems = sync_res
            if med_r >= SYNC_CORR_THRESH:
                in_step_findings.append(('effect', med_r, max_r, n_elems))

    # --- Momentary dropout (1..3 frames) and 1-frame spike detection (whole effect + per layer) ---
    danger_bounds = None
    if has_danger and danger_active.any():
        d_idxs = np.where(danger_active)[0]
        danger_bounds = (int(d_idxs[0]), int(d_idxs[-1]))

    is_loop = loop_frames is not None
    full_pops = detect_pop_or_spike(
        area, mean_dy, peak_dy, times_ms,
        FIRST_VISIBLE_AREA, POP_MIN_AREA_JUMP, POP_MIN_LUM_JUMP,
        is_loop=is_loop, danger_bounds=danger_bounds
    )
    per_layer_pops = {}
    for lname in valid_layers:
        if layer_stats[lname]['near_zero']:
            continue
        acc = layer_acc[lname]
        lp = detect_pop_or_spike(
            acc['o_area'], acc['o_mean_dy'], acc['o_p999_dy'], times_ms,
            FIRST_VISIBLE_AREA * 0.5, POP_MIN_AREA_JUMP * 0.5, POP_MIN_LUM_JUMP * 0.5,
            is_loop=is_loop, danger_bounds=danger_bounds
        )
        if lp:
            per_layer_pops[lname] = lp

    # Deduplicate: keep whole-effect pop unless a brightness-only dip was caused solely by one single layer
    pop_findings = []
    claimed_spans = []
    for ev in full_pops:
        matching_layers = [
            ln for ln, evs in per_layer_pops.items()
            if any(not (le['end_frame'] < ev['start_frame'] - 1 or le['start_frame'] > ev['end_frame'] + 1) for le in evs)
        ]
        if ev['metric'] != 'area' and len(valid_layers) >= 2 and len(matching_layers) == 1:
            continue
        ev_copy = dict(ev, scope='effect')
        pop_findings.append(ev_copy)
        claimed_spans.append((ev['start_frame'], ev['end_frame']))

    for lname, evs in per_layer_pops.items():
        for ev in evs:
            if any(not (ev['end_frame'] < c0 - 1 or ev['start_frame'] > c1 + 1) for c0, c1 in claimed_spans):
                continue
            pop_findings.append(dict(ev, scope=lname))
    pop_findings.sort(key=lambda ev: (ev['start_frame'], 0 if ev['scope'] == 'effect' else 1))

    # --- Target statistics ---
    target_stats = {}
    for t in targets:
        cov = target_cov[t]
        scov = target_strong_cov[t]
        pres = target_present[t]
        # Longest continuous run >= TARGET_OCCLUDE_SHARE
        run = max_run = 0
        run_start = best_start = best_end = 0
        for i in range(n):
            if pres[i] and cov[i] >= TARGET_OCCLUDE_SHARE:
                if run == 0:
                    run_start = i
                run += 1
                if run > max_run:
                    max_run = run
                    best_start = run_start
                    best_end = i
            else:
                run = 0
        u_mask_cnt = int(target_union_mask[t].sum())
        u_hit_frac = float(target_union_hit[t].sum() / u_mask_cnt) if u_mask_cnt > 0 else 0.0
        peak_i = int(np.argmax(cov)) if pres.any() else 0
        target_stats[t] = {
            'present_frames': int(pres.sum()),
            'peak_covered': round(float(cov.max()), 4),
            'peak_strong_covered': round(float(scov.max()), 4),
            'peak_ms': round(float(times_ms[peak_i]), 1),
            'mean_covered': round(float(cov[pres].mean()), 4) if pres.any() else 0.0,
            'longest_occluded_ms': round(max_run * dt * 1000.0, 1),
            'longest_occluded_range_ms': [round(float(times_ms[best_start]), 1), round(float(times_ms[best_end]), 1)] if max_run > 0 else None,
            'cumulative_touched_share': round(u_hit_frac, 4),
            'integrated_target_seconds': round(float(cov.sum() * dt), 4),
        }

    # --- Optional --before loading ---
    before_summary = None
    before_curve_data = None
    if before_dir is not None:
        b_rep_path = before_dir / 'report.json'
        if b_rep_path.exists():
            b_json = json.loads(b_rep_path.read_text(encoding='utf8'))
            if 'series' in b_json:
                before_curve_data = {
                    'times_ms': b_json['series']['times_ms'],
                    'area_pct': [v * 100.0 for v in b_json['series']['area']],
                }
                before_summary = {
                    'before_peak_area': b_json['summary']['peak_area'],
                    'delta_peak_area': round(float(area.max()) - float(b_json['summary']['peak_area']), 5),
                    'before_first_visible_ms': b_json['summary']['first_visible_ms'],
                    'delta_first_visible_ms': (
                        round(markers['first'] - b_json['summary']['first_visible_ms'], 1)
                        if (markers['first'] is not None and b_json['summary']['first_visible_ms'] is not None)
                        else None
                    ),
                }

    # --- Render all diagnostic images ---
    chosen = choose_event_frames(n, times_ms, area, growth, peak_dy, n_stills=stills)
    view_name = meta.get('view', out_dir.name)
    title_base = f'{view_name}  |  {W}x{H}  |  {n} frames @ {fps:g} fps  ({times_ms[-1]:.0f} ms)'

    render_strip(full_files, chosen, times_ms, f'Event Strip - {title_base}', out_dir / 'strip.png')
    render_curves(
        times_ms, area, mean_dy, peak_dy, target_cov, growth, markers,
        f'Effect Curves Over Time - {title_base}', out_dir / 'curves.png',
        before_data=before_curve_data, pop_markers=pop_findings
    )

    ever_changed = changed_count > 0
    when_norm = peak_change_frame.astype(np.float32) / max(1, n - 1)
    render_spatial_map(
        bg_gray_u8, when_norm, ever_changed, TIMELINE_STOPS,
        f'When Each Pixel Changed Most - {view_name}',
        '0 ms (early)', f'{times_ms[-1]*0.5:.0f} ms (mid)', f'{times_ms[-1]:.0f} ms (late)',
        out_dir / 'when.png'
    )

    max_dur_frames = max(1, int(changed_count.max()))
    max_dur_ms = max_dur_frames * dt * 1000.0
    dur_norm = changed_count.astype(np.float32) / float(max_dur_frames)
    render_spatial_map(
        bg_gray_u8, dur_norm, ever_changed, DURATION_STOPS,
        f'How Long Each Pixel Stayed Changed - {view_name}',
        '0 ms', f'{max_dur_ms*0.5:.0f} ms', f'{max_dur_ms:.0f} ms',
        out_dir / 'how_long.png'
    )

    # Path statistics & render
    v_idxs = np.where(c_valid)[0]
    if len(v_idxs) >= 2:
        step_dists = np.hypot(np.diff(cx[v_idxs]), np.diff(cy[v_idxs]))
        path_len = float(step_dists.sum())
        span_x = float(np.ptp(cx[v_idxs]))
        span_y = float(np.ptp(cy[v_idxs]))
    else:
        path_len = span_x = span_y = 0.0
    path_stats_line = f'Centroid travel: {path_len:.0f} px total  |  X span: {span_x:.0f} px  |  Y span: {span_y:.0f} px'
    render_path(
        bg_gray_u8, peak_changed_mask, cx, cy, c_valid, times_ms, layer_paths,
        f'Path of Centre of Change - {view_name}', path_stats_line, out_dir / 'path.png'
    )

    # --- Time slice (slice.png), overlap table (whole/upper/lower), and streaming vs swinging check ---
    y_mean_full = y_sum_full / max(1, n)
    temp_std_full = np.sqrt(np.maximum(0.0, (y_sq_full / max(1, n)) - y_mean_full * y_mean_full))
    row_chg = temp_std_full.mean(axis=1)
    if float(row_chg.max()) > 1e-4:
        y_slice = int(np.argmax(row_chg))
        col_chg = temp_std_full.sum(axis=0)
        x_slice = int(np.round(np.sum(np.arange(W) * col_chg) / max(1e-6, float(col_chg.sum()))))
    else:
        y_slice = int(np.argmax(changed_count.mean(axis=1))) if changed_count.any() else H // 2
        col_c = changed_count.sum(axis=0).astype(np.float64)
        x_slice = int(np.round(np.sum(np.arange(W) * col_c) / max(1e-6, float(col_c.sum())))) if col_c.sum() > 0 else W // 2

    h_strip_rgb, _ = render_time_slice(
        full_files, y_slice, x_slice, times_ms,
        f'Time Slices - {title_base}', out_dir / 'slice.png'
    )

    # Choose best shape mask for overlap table: exact `changed` when background pass exists, else warm flame mask or temporal foreground
    if without_files is not None:
        ov_masks = mask_small
    elif float(warm_small.mean()) > 0.005:
        ov_masks = warm_small
    else:
        y_bg = np.percentile(y_small, 10, axis=0)
        ov_masks = np.abs(y_small - y_bg[None, :, :]) >= VIS_LUM_THRESH
    overlap_table = compute_overlap_table(ov_masks, fps)
    streaming_check = detect_swing_or_sideways(h_strip_rgb, y_small, fps)

    if before_dir is not None:
        bef_full_dir = before_dir / 'full' if (before_dir / 'full').exists() else before_dir
        bef_files = sorted(bef_full_dir.glob('*.png'), key=natural_sort_key)
        if bef_files:
            render_before_diff(full_files, bef_files, chosen, times_ms, out_dir / 'before_diff.png')

    # --- Assemble prioritized questions (largest first, each with number, time, and picture name) ---
    questions = []  # list of dicts: {severity, question, metric, time_ms, pictures}

    def add_q(severity, question, metric, time_ms, pictures):
        questions.append({
            'severity': round(float(severity), 2),
            'question': question,
            'metric': metric,
            'time_ms': time_ms,
            'pictures': pictures,
        })

    # 1. Determinism / repeat run mismatch
    rep = meta.get('repeat')
    if rep and not rep.get('identical', True):
        first_f = rep.get('firstDiffFrame', 0)
        first_t = round(float(times_ms[min(first_f, n - 1)]), 1) if first_f is not None else 0.0
        add_q(
            100.0,
            f"Do repeated runs differ because of a wall-clock or Math.random() leak? "
            f"({rep['changedFrames']}/{rep['checkedFrames']} frames differed, first at {first_t:.0f} ms / frame #{first_f}, "
            f"max RGB diff {rep['maxRgbDiff']}/255 — see strip.png)",
            f"changedFrames={rep['changedFrames']}, maxRgbDiff={rep['maxRgbDiff']}",
            first_t,
            ['strip.png']
        )

    # 2. Flash screen (WCAG general & saturated red)
    gen_fl = max(flash_log['max_general_flashes_tile'], flash_log['max_general_flashes_pix_region'])
    if gen_fl > WCAG_MAX_FLASHES_PER_S:
        cell = flash_log['general_worst_cell']
        add_q(
            96.0 + min(3.0, gen_fl - WCAG_MAX_FLASHES_PER_S),
            f"Could rapid local luminance flicker exceed WCAG's 3 flashes/second screen? "
            f"(up to {gen_fl:.1f} opposing flashes/s around {flash_log['general_peak_ms']:.0f} ms in local region {cell}, "
            f"local flashing pixel share {flash_log['max_general_pix_region_share']*100:.0f}% — see curves.png, strip.png; first screen only, not a safety certificate)",
            f"general_flashes_per_s={gen_fl:.2f}",
            round(flash_log['general_peak_ms'], 1),
            ['curves.png', 'strip.png']
        )
    red_fl = max(flash_log['max_red_flashes_tile'], flash_log['max_red_flashes_pix_region'])
    if red_fl > WCAG_MAX_FLASHES_PER_S:
        cell = flash_log['red_worst_cell']
        add_q(
            95.0 + min(3.0, red_fl - WCAG_MAX_FLASHES_PER_S),
            f"Could rapid local saturated-red changes exceed WCAG's 3 flashes/second red screen? "
            f"(up to {red_fl:.1f} saturated-red flashes/s around {flash_log['red_peak_ms']:.0f} ms in local region {cell} — "
            f"see curves.png, strip.png; first screen only, not a safety certificate)",
            f"red_flashes_per_s={red_fl:.2f}",
            round(flash_log['red_peak_ms'], 1),
            ['curves.png', 'strip.png']
        )

    # 3. Danger accuracy, warning lead time, and stale post-danger cue
    if danger_summary is not None:
        if danger_summary['active_mean_missed'] >= DANGER_MISSED_THRESH:
            add_q(
                90.0 + danger_summary['active_mean_missed'] * 10.0,
                f"Does the drawn effect leave part of the real dangerous area unshown? "
                f"(mean {danger_summary['active_mean_missed']*100:.1f}% missed, peak {danger_summary['active_max_missed']*100:.1f}% missed "
                f"between {danger_summary['danger_start_ms']:.0f} ms and {danger_summary['danger_end_ms']:.0f} ms — see danger.png, strip.png)",
                f"active_mean_missed={danger_summary['active_mean_missed']:.3f}",
                danger_summary['danger_start_ms'],
                ['danger.png', 'strip.png']
            )
        if danger_summary['warn_lead_ms'] < DANGER_WARN_MIN_MS:
            add_q(
                85.0 + (DANGER_WARN_MIN_MS - danger_summary['warn_lead_ms']) / 20.0,
                f"Is the warning before danger starts too short for a player to react? "
                f"(warning lead time {danger_summary['warn_lead_ms']:.0f} ms; first visible at "
                f"{danger_summary['warn_start_ms'] if danger_summary['warn_start_ms'] is not None else danger_summary['danger_start_ms']:.0f} ms, "
                f"danger starts at {danger_summary['danger_start_ms']:.0f} ms — see danger.png, curves.png)",
                f"warn_lead_ms={danger_summary['warn_lead_ms']}",
                danger_summary['danger_start_ms'],
                ['danger.png', 'curves.png']
            )
        if danger_summary['stale_after_danger_ms'] >= DANGER_STALE_MS:
            add_q(
                80.0 + min(10.0, danger_summary['stale_after_danger_ms'] / 60.0),
                f"Does the danger boundary stay visibly lit after the hazard has already ended? "
                f"(persists for {danger_summary['stale_after_danger_ms']:.0f} ms after danger ended at "
                f"{danger_summary['danger_end_ms']:.0f} ms, until {danger_summary['stale_end_ms']:.0f} ms — see danger.png, how_long.png)",
                f"stale_after_danger_ms={danger_summary['stale_after_danger_ms']}",
                danger_summary['danger_end_ms'],
                ['danger.png', 'how_long.png']
            )
        if danger_summary['active_mean_extra'] >= DANGER_EXTRA_THRESH:
            add_q(
                65.0 + danger_summary['active_mean_extra'] * 10.0,
                f"Does the drawn danger cue overstate the real hazard area? "
                f"(mean {danger_summary['active_mean_extra']*100:.1f}% extra area outside real danger between "
                f"{danger_summary['danger_start_ms']:.0f} ms and {danger_summary['danger_end_ms']:.0f} ms — see danger.png)",
                f"active_mean_extra={danger_summary['active_mean_extra']:.3f}",
                danger_summary['danger_start_ms'],
                ['danger.png']
            )

    # 4. Target occlusion & protected-zone intrusion
    for tname, ts in target_stats.items():
        if ts['longest_occluded_ms'] >= TARGET_OCCLUDE_MS:
            r0, r1 = ts['longest_occluded_range_ms']
            add_q(
                84.0 + min(10.0, ts['longest_occluded_ms'] / 50.0),
                f"Does the effect obscure target '{tname}' for too long? "
                f"(>= {TARGET_OCCLUDE_SHARE*100:.0f}% covered continuously for {ts['longest_occluded_ms']:.0f} ms "
                f"from {r0:.0f} ms to {r1:.0f} ms; peak {ts['peak_covered']*100:.1f}% at {ts['peak_ms']:.0f} ms — see curves.png, strip.png)",
                f"longest_occluded_ms={ts['longest_occluded_ms']}, peak={ts['peak_covered']:.3f}",
                r0,
                ['curves.png', 'strip.png']
            )
        elif ts['cumulative_touched_share'] >= TARGET_INTRUDE_UNION and ts['mean_covered'] >= TARGET_INTRUDE_MEAN:
            add_q(
                76.0 + ts['cumulative_touched_share'] * 12.0,
                f"Does the effect repeatedly enter protected target region '{tname}'? "
                f"({ts['cumulative_touched_share']*100:.1f}% of '{tname}' touched over the clip, "
                f"mean {ts['mean_covered']*100:.1f}% per frame, peak {ts['peak_covered']*100:.1f}% at {ts['peak_ms']:.0f} ms — see how_long.png, curves.png)",
                f"cumulative_touched={ts['cumulative_touched_share']:.3f}, mean={ts['mean_covered']:.3f}",
                ts['peak_ms'],
                ['how_long.png', 'curves.png']
            )

    # 5. Late onset (for non-loop, non-warning effects)
    if loop_frames is None and not has_danger and markers['first'] is not None and markers['first'] >= LATE_ONSET_MS:
        add_q(
            78.0 + min(10.0, markers['first'] / 30.0),
            f"Does the effect appear late after trigger? "
            f"(first visible at {markers['first']:.0f} ms / frame #{first_vis_i}, peak at {markers['peak']:.0f} ms — see curves.png, strip.png)",
            f"first_visible_ms={markers['first']:.1f}",
            round(markers['first'], 1),
            ['curves.png', 'strip.png']
        )

    # 6. Rigidly parented / glued trailing layer
    for rf in rigid_findings:
        src_txt = f"layer '{rf['source']}'" if rf['source'] else 'its own base'
        add_q(
            75.0 + rf['r0'] * 5.0,
            f"Does layer '{rf['layer']}' stay rigidly glued to {src_txt} instead of detaching into world space? "
            f"(horizontal span {rf['span_px']:.0f} px with zero-lag correlation r={rf['r0']:.3f}, "
            f"lag={rf['lag_ms']:.0f} ms, amplitude ratio={rf['amp_ratio']:.2f} across 0..{times_ms[-1]:.0f} ms — see path.png, strip.png)",
            f"r0={rf['r0']:.3f}, lag_ms={rf['lag_ms']}, amp_ratio={rf['amp_ratio']:.2f}",
            0.0,
            ['path.png', 'strip.png']
        )

    # 7. Loop seam jump / internal discontinuity / stutter / identical cycles
    if loop_stats is not None:
        if loop_stats['seam_diff_ratio'] >= LOOP_SEAM_RATIO or loop_stats['seam_accel_ratio'] >= LOOP_ACCEL_RATIO:
            add_q(
                74.0 + min(12.0, max(loop_stats['seam_diff_ratio'], loop_stats['seam_accel_ratio'])),
                f"Does the loop jump or snap at the seam? "
                f"(at {loop_stats['seam_ms']:.0f} ms: seam frame diff is {loop_stats['seam_diff_ratio']:.2f}x and "
                f"velocity change is {loop_stats['seam_accel_ratio']:.2f}x ordinary neighbour frames — see strip.png, curves.png)",
                f"seam_diff_ratio={loop_stats['seam_diff_ratio']}, seam_accel_ratio={loop_stats['seam_accel_ratio']}",
                loop_stats['seam_ms'],
                ['strip.png', 'curves.png']
            )
        elif loop_stats['peak_internal_diff_ratio'] >= LOOP_INTERNAL_JUMP_RATIO or loop_stats['peak_internal_accel_ratio'] >= LOOP_INTERNAL_JUMP_RATIO:
            j_ms = loop_stats['peak_internal_jump_ms'] if loop_stats['peak_internal_diff_ratio'] >= loop_stats['peak_internal_accel_ratio'] else loop_stats['peak_internal_accel_ms']
            add_q(
                73.0 + min(10.0, max(loop_stats['peak_internal_diff_ratio'], loop_stats['peak_internal_accel_ratio'])),
                f"Does the loop snap or reset abruptly inside the cycle? "
                f"(around {j_ms:.0f} ms: frame diff spikes to {loop_stats['peak_internal_diff_ratio']:.2f}x and "
                f"velocity jump to {loop_stats['peak_internal_accel_ratio']:.2f}x ordinary neighbour frames — see curves.png, strip.png)",
                f"peak_internal_diff_ratio={loop_stats['peak_internal_diff_ratio']}, accel_ratio={loop_stats['peak_internal_accel_ratio']}",
                j_ms,
                ['curves.png', 'strip.png']
            )
        elif loop_stats['seam_diff_ratio'] <= LOOP_STUTTER_RATIO and loop_stats['median_internal_diff'] > 1e-4:
            add_q(
                62.0,
                f"Does the loop repeat a duplicate frame and stutter at the seam? "
                f"(at {loop_stats['seam_ms']:.0f} ms: seam diff is only {loop_stats['seam_diff_ratio']:.2f}x ordinary neighbours — see strip.png)",
                f"seam_diff_ratio={loop_stats['seam_diff_ratio']}",
                loop_stats['seam_ms'],
                ['strip.png']
            )
        if loop_stats['repeated_subcycle'] is not None:
            sc = loop_stats['repeated_subcycle']
            add_q(
                68.0,
                f"Does the loop contain an identical repeated sub-cycle? "
                f"(repeats every {sc['period_ms']:.0f} ms / {sc['period_frames']} frames inside the {loop_stats['seam_ms']:.0f} ms loop, "
                f"diff ratio {sc['diff_ratio']:.3f} — see curves.png, strip.png)",
                f"subcycle_ms={sc['period_ms']}, ratio={sc['diff_ratio']}",
                sc['period_ms'],
                ['curves.png', 'strip.png']
            )

    # 8. In-step identical oscillating elements (e.g. flames marching together)
    for lname, med_r, max_r, nelems in in_step_findings:
        pic = 'layers.png' if layers else 'strip.png'
        add_q(
            70.0 + med_r * 5.0,
            f"Are repeated elements in '{lname}' oscillating identically in step instead of varying phase? "
            f"(median zero-lag correlation r={med_r:.3f}, max r={max_r:.3f} across {nelems} separate regions over 0..{times_ms[-1]:.0f} ms — see {pic}, when.png)",
            f"lobe_corr_median={med_r:.3f}, max={max_r:.3f}, regions={nelems}",
            0.0,
            [pic, 'when.png']
        )

    # 8b. Momentary dropout (1..3 frames) or 1-frame size/brightness spike
    for pf in pop_findings:
        scope = pf['scope']
        scope_prefix = '' if scope == 'effect' else f"layer '{scope}' "
        pics = ['curves.png', 'strip.png'] if scope == 'effect' else ['curves.png', 'layers.png']
        if pf['frame_count'] == 1:
            t_str = f"{pf['time_ms']:.0f} ms, frame #{pf['start_frame']} (1 frame)"
        else:
            t_str = f"{pf['time_ms']:.0f}-{pf['end_ms']:.0f} ms, frames #{pf['start_frame']}-#{pf['end_frame']} ({pf['frame_count']} frames)"
        if pf['kind'] == 'dropout':
            if pf['metric'] == 'area':
                amt = f"area {pf['baseline']*100:.2f}% -> {pf['value']*100:.2f}% (-{pf['drop_pct']:.0f}%)"
            else:
                amt = f"mean |dY| {pf['baseline']:.4f} -> {pf['value']:.4f} (-{pf['drop_pct']:.0f}%)"
            sev = 79.0 + min(6.0, pf['drop_pct'] / 20.0)
            detail = f"{scope_prefix}drops out at {t_str}: {amt}"
        else:
            if pf['metric'] == 'area':
                amt = f"area {pf['baseline']*100:.2f}% -> {pf['value']*100:.2f}% ({pf['ratio']:.2f}x neighbours)"
                lbl = 'size spike'
            elif pf['metric'] == 'mean_dy':
                amt = f"mean |dY| {pf['baseline']:.4f} -> {pf['value']:.4f} ({pf['ratio']:.2f}x neighbours)"
                lbl = 'brightness spike'
            else:
                amt = f"peak |dY| {pf['baseline']:.3f} -> {pf['value']:.3f} ({pf['ratio']:.2f}x neighbours)"
                lbl = 'brightness spike'
            sev = 77.0 + min(6.0, pf['ratio'])
            detail = f"{scope_prefix}1-frame {lbl} at {t_str}: {amt}"
        add_q(
            sev,
            f"Does the effect drop out or spike for a moment? ({detail} — see {', '.join(pics)})",
            f"scope={scope}, kind={pf['kind']}, metric={pf['metric']}, frames={pf['start_frame']}..{pf['end_frame']}, ratio={pf['ratio']}",
            pf['time_ms'],
            pics
        )

    # 9. Streaming vs swinging/sideways slide check
    if streaming_check is not None and streaming_check['flagged']:
        reasons = []
        if streaming_check['slide_flagged']:
            reasons.append(f"sideways shift dx={streaming_check['const_sideways_dx']:+d}px corr={streaming_check['const_sideways_corr']:.3f} vs zero-shift {streaming_check['zero_shift_corr']:.3f}")
        if streaming_check['swing_shift_flagged']:
            reasons.append(f"oscillating sideways shift corr={streaming_check['swing_sideways_corr']:.3f} vs zero-shift {streaming_check['zero_shift_corr']:.3f}")
        if streaming_check['return_flagged']:
            reasons.append(f"returns to earlier state at lag {streaming_check['return_lag_ms']:.0f} ms (autocorr peak={streaming_check['return_peak_corr']:.3f}, rebound=+{streaming_check['return_rebound']:.3f})")
        add_q(
            77.0,
            f"Does the shape only swing or slide sideways instead of streaming? ({'; '.join(reasons)} — see slice.png, strip.png)",
            f"slide={streaming_check['const_sideways_corr']}, return={streaming_check['return_peak_corr']}",
            streaming_check['return_lag_ms'] if streaming_check['return_flagged'] else 0.0,
            ['slice.png', 'strip.png']
        )

    # 10. Near-zero / dead layers
    for lname, ls in layer_stats.items():
        if ls['near_zero']:
            add_q(
                64.0,
                f"Does layer '{lname}' change almost nothing in the final image? "
                f"(peak solo area {ls['max_only_area']*100:.3f}%, peak removal diff {ls['max_minus_area']*100:.3f}%, "
                f"max |dY| {max(ls['max_only_dy'], ls['max_minus_dy']):.4f} at {ls['best_ms']:.0f} ms — see layers.png)",
                f"max_only_area={ls['max_only_area']}, max_minus_area={ls['max_minus_area']}",
                ls['best_ms'],
                ['layers.png']
            )

    # Sort questions largest severity first
    questions.sort(key=lambda q: -q['severity'])

    # --- Build report.json ---
    report = {
        'tool': 'effect_check',
        'version': 1,
        'mode': 'frames' if plain_mode else 'capture',
        'view': view_name,
        'size': [W, H],
        'fps': fps,
        'frameCount': n,
        'duration_ms': round(float(times_ms[-1]), 1),
        'repeat': rep,
        'summary': {
            'first_visible_ms': round(markers['first'], 1) if markers['first'] is not None else None,
            'peak_area_ms': round(markers['peak'], 1) if markers['peak'] is not None else None,
            'last_trace_ms': round(markers['end'], 1) if markers['end'] is not None else None,
            'peak_area': round(float(area.max()), 5),
            'mean_area': round(float(area.mean()), 5),
            'integrated_screen_seconds': round(float(area.sum() * dt), 4),
            'peak_area_dY_001': round(float(area_001.max()), 5),
            'peak_area_dY_003': round(float(area_003.max()), 5),
            'peak_area_dY_008': round(float(area_008.max()), 5),
            'peak_abs_dY': round(float(peak_dy.max()), 4),
            'peak_mean_abs_dY': round(float(mean_dy.max()), 4),
            'max_growth_rate_per_s': round(float(growth.max()), 4),
            'centroid_path_px': round(path_len, 1),
            'centroid_span_px': [round(span_x, 1), round(span_y, 1)],
        },
        'targets': target_stats,
        'layers': layer_stats,
        'danger': {k: v for k, v in danger_summary.items() if not k.endswith('_series')} if danger_summary else None,
        'loop': loop_stats,
        'flash_screen': {
            **flash_log,
            'general_flagged': gen_fl > WCAG_MAX_FLASHES_PER_S,
            'red_flagged': red_fl > WCAG_MAX_FLASHES_PER_S,
            'disclaimer': 'This flash screen is a first screen, not a safety certificate.',
        },
        'before_comparison': before_summary,
        'pops': pop_findings,
        'time_slice': {'y_slice': y_slice, 'x_slice': x_slice},
        'overlap': overlap_table,
        'streaming_check': streaming_check,
        'questions': questions,
        'series': {
            'times_ms': [round(float(t), 2) for t in times_ms],
            'area': [round(float(v), 5) for v in area],
            'mean_abs_dY': [round(float(v), 5) for v in mean_dy],
            'peak_abs_dY': [round(float(v), 5) for v in peak_dy],
            'growth_per_s': [round(float(v), 4) for v in growth],
        },
    }
    (out_dir / 'report.json').write_text(json.dumps(report, indent=2), encoding='utf8')

    # --- Build report.md ---
    md = [
        f'# Effect Review: {view_name}',
        '',
        f'- **Capture:** {W}x{H}, {n} frames @ {fps:g} fps ({times_ms[-1]:.0f} ms)'
        + (f', loop {loop_sec:g} s' if loop_sec else '')
        + (' (plain PNG sequence; baseline = frame 0)' if (plain_mode and without_files is None) else ''),
        f'- **Timeline:** first visible `{report["summary"]["first_visible_ms"]} ms`, '
        f'peak area `{report["summary"]["peak_area"]*100:.2f}%` at `{report["summary"]["peak_area_ms"]} ms`, '
        f'last trace `{report["summary"]["last_trace_ms"]} ms`, peak `|dY|` `{report["summary"]["peak_abs_dY"]:.3f}`.',
        f'- **Flash screen (first screen, not a safety certificate):** '
        f'general max `{gen_fl:.1f}` flashes/s (limit `> 3.0`), '
        f'saturated red max `{red_fl:.1f}` flashes/s (limit `> 3.0`)'
        + (' (loop-wrapped).' if flash_log['wrapped_loop'] else '.'),
    ]
    if rep is not None:
        if rep['identical']:
            rep_txt = 'IDENTICAL'
        else:
            rep_txt = f"DIFFERS ({rep['changedFrames']}/{rep['checkedFrames']} frames, max RGB diff {rep['maxRgbDiff']}/255)"
        md.append(f'- **Determinism repeat check:** {rep_txt}.')
    if loop_stats is not None:
        md.append(f"- **Loop seam ({loop_stats['seam_ms']:.0f} ms):** size diff ratio `{loop_stats['seam_diff_ratio']:.2f}x`, velocity jump ratio `{loop_stats['seam_accel_ratio']:.2f}x` vs neighbour frames.")
    if before_summary is not None:
        md.append(f"- **Compared with `--before`:** peak area delta `{before_summary['delta_peak_area']*100:+.2f}%`, onset delta `{before_summary['delta_first_visible_ms']} ms` — see `before_diff.png`.")

    md += ['', '## Questions (largest first)', '']
    if questions:
        for idx_q, q in enumerate(questions, 1):
            md.append(f"{idx_q}. {q['question']}")
    else:
        md.append('No automatic threshold questions were raised. Inspect the generated pictures below for visual clarity, motion feel, and craft.')

    if overlap_table is not None and overlap_table['lags_ms']:
        lags = overlap_table['lags_ms']
        md += [
            '',
            '## Overlap over time',
            '',
            '| Region | ' + ' | '.join(f'{ms} ms' for ms in lags) + ' |',
            '|---|' + '|'.join('---:' for _ in lags) + '|',
            '| Whole | ' + ' | '.join(f"{overlap_table['whole'][str(ms)]:.2f}" for ms in lags) + ' |',
            '| Upper part | ' + ' | '.join(f"{overlap_table['upper'][str(ms)]:.2f}" for ms in lags) + ' |',
            '| Lower part | ' + ' | '.join(f"{overlap_table['lower'][str(ms)]:.2f}" for ms in lags) + ' |',
        ]

    md += ['', '## Pictures', '']
    pic_list = [
        ('strip.png', 'Event Strip (colour, grey luminance, 160 px scale)'),
        ('slice.png', f'Time Slices (left: horizontal y={y_slice}px time down; right: vertical x={x_slice}px time right)'),
        ('curves.png', 'Area, Brightness, Target Coverage, and Growth Curves'),
        ('when.png', 'When Each Pixel Changed Most'),
        ('how_long.png', 'How Long Each Pixel Stayed Changed'),
        ('path.png', 'Path of Centre of Change'),
    ]
    if (out_dir / 'layers.png').exists():
        pic_list.append(('layers.png', 'Layer Contribution (alone and missing)'))
    if (out_dir / 'danger.png').exists():
        pic_list.append(('danger.png', 'Danger Mask Accuracy and Warning/Stale Timing'))
    if (out_dir / 'before_diff.png').exists():
        pic_list.append(('before_diff.png', 'Before vs Current Comparison'))
    for fname, caption in pic_list:
        md.append(f'- `{fname}` — {caption}')
    md += [
        '',
        '> Note: The flash screen is a first screen, not a safety certificate. These tools ask measured questions and do not judge beauty.',
        '',
    ]
    (out_dir / 'report.md').write_text('\n'.join(md), encoding='utf8')
    return report


def run_capture_folder(folder, stills, before_dir):
    metas = [folder / 'meta.json'] if (folder / 'meta.json').exists() else sorted(folder.rglob('meta.json'))
    if not metas:
        sys.exit(f'Error: No meta.json found under "{folder}". Pass a captured view folder or use --frames.')
    reports = {}
    for mp in metas:
        vdir = mp.parent
        meta = json.loads(mp.read_text(encoding='utf8'))
        meta['_root'] = vdir
        full_files = sorted((vdir / 'full').glob('*.png'), key=natural_sort_key)
        without_dir = vdir / 'without'
        without_files = sorted(without_dir.glob('*.png'), key=natural_sort_key) if without_dir.exists() else None
        if without_files is not None and len(without_files) != len(full_files):
            sys.exit(f'Error: full/ ({len(full_files)}) and without/ ({len(without_files)}) frame counts differ in "{vdir}".')
        bdir = None
        if before_dir is not None:
            bdir = before_dir if (before_dir / 'meta.json').exists() or (before_dir / 'full').exists() else (before_dir / vdir.name)
            if not bdir.exists():
                sys.exit(f'Error: --before folder not found: "{bdir}"')
        rep = analyze_run(full_files, without_files, float(meta['fps']), meta['times'], meta, vdir, stills=stills, before_dir=bdir, plain_mode=False)
        reports[vdir.name] = rep
        print(f"Checked {vdir}: {len(rep['questions'])} question(s) -> {vdir / 'report.md'}")
    return reports


def run_plain_frames(frames_dir, fps, without_arg, loop_sec, stills, out_arg, before_dir):
    full_files = sorted(frames_dir.glob('*.png'), key=natural_sort_key)
    if len(full_files) < 2:
        sys.exit(f'Error: --frames folder "{frames_dir}" needs at least 2 PNG files (found {len(full_files)}).')
    without_files = None
    if without_arg is not None:
        if without_arg.is_file():
            without_files = [without_arg]
        else:
            without_files = sorted(without_arg.glob('*.png'), key=natural_sort_key)
            if len(without_files) not in (1, len(full_files)):
                sys.exit(f'Error: --without has {len(without_files)} PNGs; expected 1 static frame or {len(full_files)} matched frames.')
    out_dir = out_arg if out_arg is not None else (frames_dir / 'effect_report')
    times = [i / fps for i in range(len(full_files))]
    meta = {'view': frames_dir.name, 'fps': fps, 'loop': loop_sec, 'layers': [], 'targets': [], 'hasDanger': False, '_root': frames_dir}
    rep = analyze_run(full_files, without_files, fps, times, meta, out_dir, stills=stills, before_dir=before_dir, plain_mode=True)
    print(f"Checked plain sequence {frames_dir} ({len(full_files)}f @ {fps:g}fps): {len(rep['questions'])} question(s) -> {out_dir / 'report.md'}")
    return rep


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('folder', nargs='?', type=Path, help='Captured view folder (e.g. out/play) or parent containing meta.json')
    p.add_argument('--before', type=Path, help='Previous capture folder to compare against')
    p.add_argument('--stills', type=int, default=8, help='Number of key frames in strip.png (8 to 12 recommended, default 8)')
    p.add_argument('--frames', type=Path, help='Analyze a plain PNG sequence folder from any engine or screen recording')
    p.add_argument('--fps', type=float, help='Frame rate (required with --frames)')
    p.add_argument('--without', type=Path, help='Optional matching no-effect PNG folder or single background PNG for --frames')
    p.add_argument('--loop', type=float, help='Optional loop duration in seconds for --frames')
    p.add_argument('--out', type=Path, help='Optional output folder for --frames (default: <frames>/effect_report)')
    args = p.parse_args()

    if args.frames is not None:
        if not args.fps or args.fps <= 0:
            p.error('--fps (positive number) is required with --frames')
        run_plain_frames(args.frames, args.fps, args.without, args.loop, args.stills, args.out, args.before)
    elif args.folder is not None:
        run_capture_folder(args.folder, args.stills, args.before)
    else:
        p.error('Supply a captured folder (e.g. out/play) or --frames FOLDER --fps N')


if __name__ == '__main__':
    main()
