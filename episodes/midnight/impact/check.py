"""Continuity report on live frames before typography and mastering."""

import numpy as np
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import cv2, json
from sheet import sheet


def read(i):
    a = cv2.imread("work/frames/%04d.png" % i)
    assert a.shape == (812, 456, 3)
    return cv2.resize(a, (114, 203), interpolation=cv2.INTER_AREA)


cv2.setNumThreads(1)
with ThreadPoolExecutor(6) as pool:
    x = np.stack(list(pool.map(read, range(4500))))
d = np.mean(np.abs(np.diff(x.astype("int16"), axis=0)), axis=(1, 2, 3))
weak = np.where(d < 0.5)[0]
top = np.sort(np.argsort(-d)[:48]) + 1
err = np.where((d[1:] > 38) & (d[:-1] > 38))[0] + 1
print("weak", weak[:50], "high", top, "check", err[:50])
print(d.min(), np.median(d), d.max())
lum = np.mean(x, axis=(1, 2, 3))
flips = (
    np.where(
        ((lum[2:] - lum[1:-1]) * (lum[:-2] - lum[1:-1]) > 0)
        & (np.minimum(abs(lum[2:] - lum[1:-1]), abs(lum[:-2] - lum[1:-1])) > 14)
    )[0]
    + 1
)
print("Single-frame light changes", flips)
np.savetxt("work/luma.txt", lum, fmt="%.3f")
if len(flips):
    sheet(
        [j / 60 for i in flips[:12] for j in range(i - 1, i + 2)],
        "work/lighting.jpg",
        6,
        139,
    )
np.savetxt("work/changes.txt", d, fmt="%.3f")
for col in range(3):
    y = np.concatenate(
        [
            np.concatenate(x[k : k + 500 : 50], axis=1)
            for k in range(col * 1500, col * 1500 + 1500, 500)
        ],
        axis=0,
    )
    cv2.imwrite("work/series%d.jpg" % col, y)
if len(err) > 0:
    sheet(
        [j / 60 for i in err[:12] for j in range(i - 1, i + 2)],
        "work/inspect.jpg",
        6,
        139,
    )
Path("continuity.json").write_text(
    json.dumps(
        dict(
            frames=len(x),
            identical_neighbors=int(sum(d == 0)),
            minimum_change=round(float(min(d)), 4),
            median_change=round(float(np.median(d)), 4),
            under_half_code_value=weak.tolist(),
        ),
        indent=2,
    )
    + "\n"
)
