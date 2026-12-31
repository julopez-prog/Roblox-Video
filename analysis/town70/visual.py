"""Visual-only research. Run with authorized public stream references or local paths.
measure accepts an input reference, an anonymous post id and expected duration.
Private review sheets are excluded from the published research."""

import subprocess as sp, numpy as np, cv2, json, sys
from pathlib import Path

cv2.setNumThreads(1)


def hue_share(frame):
    """Fraction of colorful pixels inside the most populous 30-degree band."""
    h, s, v = cv2.split(cv2.cvtColor(frame, cv2.COLOR_BGR2HSV))
    h = h[(s >= 80) & (v >= 50)]
    if len(h) < 10:
        return float("nan")
    bins = np.bincount(h, minlength=180)
    return float(
        np.convolve(np.r_[bins, bins[:14]], np.ones(15), "valid").max() / len(h)
    )


def measure(uri, name, duration, out):
    out = Path(out)
    out.mkdir(exist_ok=True)
    p = sp.Popen(
        [
            "ffmpeg",
            "-nostdin",
            "-loglevel",
            "quiet",
            "-threads",
            "2",
            *(["-rw_timeout", "16000000"] if "://" in uri else []),
            "-i",
            uri,
            "-map",
            "0:v:0",
            "-an",
            "-sn",
            "-dn",
            "-vf",
            "fps=12,scale=108:192:flags=area",
            "-pix_fmt",
            "bgr24",
            "-f",
            "rawvideo",
            "-",
        ],
        stdout=sp.PIPE,
    )
    data = []
    prev = None
    imgs = []
    opening = []
    j = 0
    while True:
        raw = p.stdout.read(108 * 192 * 3)
        if len(raw) != 108 * 192 * 3:
            break
        c = np.frombuffer(raw, np.uint8).reshape(192, 108, 3)
        t = j / 12
        if j < 36 and j % 3 == 0:
            opening.append(c)
        if j % 12 == 0:
            imgs.append(c)
        gray = cv2.cvtColor(c, cv2.COLOR_BGR2GRAY)
        hsv = cv2.cvtColor(c, cv2.COLOR_BGR2HSV)
        hist = cv2.calcHist([c], [0, 1, 2], None, [8] * 3, [0, 256] * 3)
        cv2.normalize(hist, hist, 1, 0, cv2.NORM_L1)
        m = gray[8:134, 5:-5]
        diff = hd = speed = resid = bad = 0
        if prev is not None:
            diff = cv2.absdiff(c, pc).mean() / 255
            hd = cv2.compareHist(hist, ph, cv2.HISTCMP_BHATTACHARYYA)
            pts = cv2.goodFeaturesToTrack(prev, 75, 0.012, 6)
            if pts is not None and len(pts) >= 6:
                nxt, ok, err = cv2.calcOpticalFlowPyrLK(
                    prev, m, pts, None, winSize=(13, 13), maxLevel=2
                )
                good = (ok[:, 0] > 0) & (err[:, 0] < 24)
                x = pts[good, 0]
                y = nxt[good, 0]
                bad = 1 - good.mean()
                if len(x) >= 5:
                    B, inl = cv2.estimateAffinePartial2D(
                        x, y, ransacReprojThreshold=2.5
                    )
                    if B is not None and inl.mean() >= 0.4:
                        a = np.float32(
                            [[24, 31], [73, 31], [24, 94], [73, 94], [49, 63]]
                        )
                        motion = lambda u: cv2.transform(u[None], B)[0]
                        speed = (
                            np.median(np.linalg.norm(motion(a) - a, axis=1)) * 12 / 108
                        )
                        resid = (
                            np.median(np.linalg.norm(motion(x) - y, axis=1)) * 12 / 108
                        )
        data.append(
            [
                t,
                diff,
                hd,
                bad,
                speed,
                resid,
                hsv[:, :, 1].mean() / 255,
                gray.mean() / 255,
            ]
        )
        prev = m
        pc = c
        ph = hist
        j += 1

    if p.wait() != 0 or j < 240 or abs(j / 12 - duration) > max(2.5, duration * 0.035):
        raise RuntimeError("Incomplete visual stream: " + str(j))
    dur = j / 12
    samples = [imgs[k] for k in np.linspace(0, len(imgs) - 1, 21, dtype=int)]
    cv2.imwrite(
        str(out / (name + ".jpg")),
        np.hstack([*opening, *samples]),
        [cv2.IMWRITE_JPEG_QUALITY, 91],
    )
    a = np.array(data)
    t, d, h, b, m, r, s, l = a.T
    candidates = (
        (d > 0.113)
        & ((h > 0.48) | ((b > 0.75) & (h > 0.28)))
        & (
            d
            > np.maximum(
                0.11,
                np.median(
                    np.lib.stride_tricks.sliding_window_view(
                        np.pad(d, 4, mode="edge"), 9
                    ),
                    axis=1,
                )
                * 1.6,
            )
        )
    )
    cuts = []
    for i in np.flatnonzero(candidates):
        if not cuts or i - cuts[-1] > 4:
            cuts.append(i)
        elif d[i] > d[cuts[-1]]:
            cuts[-1] = i
    mask = np.ones(len(a), bool)
    mask[cuts] = False
    mask[0] = False
    lengths = np.diff([0, *t[cuts], dur])

    # A flat or nearly static patch is part of the shot. Include it in motion rates.
    def q(x):
        return round(float(x), 5)

    obj = dict(
        frames=j,
        seconds=q(dur),
        cuts=len(cuts),
        cpm=q(len(cuts) * 60 / dur),
        median_hold=q(np.median(lengths)),
        hold3_pct=q(100 * lengths[lengths >= 3].sum() / dur),
        moved_pct=q((m[mask] > 0.025).mean() * 100),
        motion50=q(np.median(m[mask])),
        motion90=q(np.percentile(m[mask], 90)),
        residual50=q(np.median(r[mask])),
        saturation=q(np.median(s)),
        luma=q(np.median(l)),
        hook_sat=q(np.median(s[:27])),
        hook_luma=q(np.median(l[:27])),
        hook_cuts=sum(int(t[z] <= 2.2) for z in cuts),
        cut_times=" ".join(f"{t[z]:.2f}" for z in cuts),
    )
    strip = cv2.imread(str(out / (name + ".jpg")))
    pictures = np.hsplit(strip, 33)
    points = [10, 25, 40, 55, 70, 85, 95]
    obj["checkpoint_hue"] = [hue_share(pictures[12 + k // 5]) for k in points]
    obj["dominant_hue_pct"] = round(float(100 * np.nanmedian(obj["checkpoint_hue"])), 3)
    obj["checkpoint_hue"] = [
        round(n, 6) if np.isfinite(n) else None for n in obj["checkpoint_hue"]
    ]
    if not np.isfinite(obj["dominant_hue_pct"]):
        obj["dominant_hue_pct"] = None
    (out / (name + ".json")).write_text(json.dumps(obj))
    return obj


if __name__ == "__main__":
    print(measure(sys.argv[1], sys.argv[2], float(sys.argv[3]), sys.argv[4]))
