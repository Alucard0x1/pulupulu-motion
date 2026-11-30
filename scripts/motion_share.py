#!/usr/bin/env python3
"""Motion share: what fraction of the film is actually moving?

A shot that is assembled in half a second and then held is a slideshow, no matter how many elements it contains.
This measures consecutive frames 0.1 s apart and asks, for every interval, whether anything changed:

    meanAbsDiff > 1.0 grey levels  -> visibly animating
    meanAbsDiff < 0.2 grey levels  -> frozen
    meanAbsDiff > 15               -> a cut, counted separately

Capture the frames first (19-20 per window, 0.1 s apart, several windows spread across the film), naming them so the
time is in the filename (``m_60.00.png``). Then:

    python scripts/motion_share.py work/ms --min-moving 60

Exit code is 1 when the film fails the gate, so it can be used in a render loop.
"""
import argparse
import re
import sys
from pathlib import Path

try:
    import numpy as np
    from PIL import Image
except ImportError:
    raise SystemExit("needs numpy and pillow: python -m pip install numpy pillow")

TIME = re.compile(r"(\d+(?:\.\d+)?)\.png$")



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


def load(path):
    return np.asarray(Image.open(path).convert("L"), dtype=np.int16)


def clusters(files):
    """Group the frames into sampling windows: a gap of more than 0.5 s starts a new window."""
    out, cur = [], []
    for t, f in files:
        if cur and t - cur[-1][0] > 0.5:
            out.append(cur)
            cur = []
        cur.append((t, f))
    if cur:
        out.append(cur)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("frames", help="directory of frames with the time in the filename")
    ap.add_argument("--min-moving", type=float, default=60.0,
                    help="percent of intervals that must be visibly animating (default 60). "
                         "DO NOT use this gate on childrens content: there the target is stillness "
                         "(>= 40 percent settled holds, <= 3 simultaneous movers), not movement share.")
    ap.add_argument("--moving", type=float, default=1.0, help="meanAbsDiff that counts as moving")
    ap.add_argument("--frozen", type=float, default=0.2, help="meanAbsDiff that counts as frozen")
    ap.add_argument("--cut", type=float, default=15.0, help="meanAbsDiff that counts as a cut")
    args = ap.parse_args()

    files = []
    for p in Path(args.frames).glob("*.png"):
        m = TIME.search(p.name)
        if m:
            files.append((float(m.group(1)), p))
    files.sort()
    _check_resolution([p for _, p in files])
    if len(files) < 4:
        raise SystemExit(f"need at least 4 frames with a time in the filename, found {len(files)}")

    print(f"{'window':>8} {'moving':>8} {'frozen':>8} {'cuts':>6} {'dead run':>9}  verdict")
    tot_moving = tot_int = 0
    worst = (100.0, None)
    for cl in clusters(files):
        moving = frozen = cuts = 0
        run = longest = 0.0
        prev = prev_t = None
        for t, f in cl:
            a = load(f)
            if prev is not None:
                m = float(np.abs(a - prev).mean())
                if m > args.cut:
                    cuts += 1
                elif m > args.moving:
                    moving += 1
                    longest = max(longest, run)
                    run = 0.0
                elif m < args.frozen:
                    frozen += 1
                    run += t - prev_t
                else:
                    moving += 1
                    run = 0.0
            prev, prev_t = a, t
        longest = max(longest, run)
        n = max(len(cl) - 1, 1)
        pct = 100 * moving / n
        tot_moving += moving
        tot_int += n
        if pct < worst[0]:
            worst = (pct, cl[0][0])
        verdict = "MOVES" if pct > 60 else ("DEAD" if 100 * frozen / n > 50 else "MIXED")
        print(f"{cl[0][0]:>8.1f} {pct:>7.0f}% {100 * frozen / n:>7.0f}% {100 * cuts / n:>5.0f}% "
              f"{longest:>8.1f}s  {verdict}")

    total = 100 * tot_moving / max(tot_int, 1)
    print(f"\nTOTAL {total:.0f}% of intervals visibly animating over {tot_int} intervals of 0.1 s")
    print(f"worst window: {worst[1]} at {worst[0]:.0f}% moving")
    if total < args.min_moving:
        print(f"FAIL: below the {args.min_moving:.0f}% gate — shots are being held, not animated")
        return 1
    print(f"PASS: at or above the {args.min_moving:.0f}% gate")
    return 0


if __name__ == "__main__":
    sys.exit(main())
