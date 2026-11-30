#!/usr/bin/env python3
"""Film-wide motion map: where does the film stop moving?

Sampling a handful of windows can hide the real failure. Map the WHOLE timeline instead: with six browser
processes this is cheap — 2,454 frames at 0.2 s across a 489,66 s film took **32 seconds**, which is 15x faster
than realtime and far cheaper than discovering it after a render.

Reads frames named ``t_<seconds>.png`` and reports the share of intervals animating, every dead run of 0,6 s or
longer with its timestamps, and a per-30 s window summary.

    python scripts/motion_share_map.py work/map --window 30
"""
import re
import sys
from pathlib import Path

import numpy as np
from PIL import Image

d = Path(sys.argv[1] if len(sys.argv) > 1 else "work/map")
WIN = int(sys.argv[sys.argv.index("--window") + 1]) if "--window" in sys.argv else 30
MOVING, FROZEN, CUT = 1.0, 0.2, 15.0

items = []
for p in d.glob("t_*.png"):
    m = re.search(r"t_(\d+(?:\.\d+)?)\.png", p.name)
    if m:
        items.append((float(m.group(1)), p))
items.sort()
if len(items) < 10:
    raise SystemExit(f"only {len(items)} frames found in {d}")



def _check_resolution(paths):
    """Bilinear downscaling hides thin-stroke motion. A gate that under-reports by 4x is worse than no gate."""
    from PIL import Image as _I
    w = _I.open(paths[0]).size[0]
    if w < 1600:
        raise SystemExit(
            f"frames are {w} px wide: motion must be measured at delivery width (>= 1600). "
            "Downscaled frames average hairlines away and can report 22% on a film that is 98% alive."
        )
    return w


def load(p):
    return np.asarray(Image.open(p).convert("L"), dtype=np.int16)


times = [t for t, _ in items]
step = round(times[1] - times[0], 2)
RES_W = _check_resolution([p for _, p in items])
print(f"{len(items)} frames, step {step}s, span {times[0]:.1f}-{times[-1]:.1f}s")

prev, prev_t = load(items[0][1]), times[0]
moving = frozen = cuts = 0
dead, run_start, rows = [], None, []
for t, p in items[1:]:
    cur = load(p)
    m = float(np.abs(cur - prev).mean())
    if m > CUT:
        cuts += 1
    elif m > MOVING:
        moving += 1
    elif m < FROZEN:
        frozen += 1
        run_start = prev_t if run_start is None else run_start
    else:
        moving += 1
    if m > MOVING or m > CUT or m >= FROZEN:
        if run_start is not None:
            dead.append((run_start, prev_t))
            run_start = None
    rows.append((t, m))
    prev, prev_t = cur, t
if run_start is not None:
    dead.append((run_start, prev_t))

n = len(rows)
print(f"\nMOVING {100 * moving / n:.0f}%  FROZEN {100 * frozen / n:.0f}%  CUTS {cuts}")
long_runs = sorted([r for r in dead if r[1] - r[0] >= 0.6], key=lambda r: r[1] - r[0], reverse=True)
print(f"dead runs >= 0.6 s: {len(long_runs)}  (total {sum(r[1] - r[0] for r in long_runs):.1f}s held)")
for a, b in long_runs[:15]:
    print(f"   {a:7.1f} -> {b:7.1f} s   held {b - a:.1f}s")
print(f"\nper {WIN} s window:")
for w0 in range(0, int(times[-1]) + 1, WIN):
    sel = [(t, m) for t, m in rows if w0 <= t < w0 + WIN]
    if not sel:
        continue
    mv = sum(1 for _, m in sel if m > MOVING) / len(sel)
    fz = sum(1 for _, m in sel if m < FROZEN) / len(sel)
    flag = "" if mv >= 0.6 else ("  <-- DEAD" if fz > 0.5 else "  <-- weak")
    print(f"{w0:>4}-{w0 + WIN:<7} {100 * mv:>7.0f}% {100 * fz:>7.0f}%{flag}")
