"""Continuity, framing and stream checks for the 75 second release."""

import csv, json, subprocess as sp
from pathlib import Path
from PIL import Image, ImageDraw
import numpy as np

A = Path("assets")
W = Path("work")
dst = A / "Watch-the-Clock-Impact.mp4"


def layout():
    rows = {}
    for path in sorted(W.glob("layout-*.csv")):
        for r in np.loadtxt(path, delimiter=",", ndmin=2):
            rows[int(r[0])] = list(r[1:])
    assert sorted(rows) == list(range(4500))
    a = np.array([rows[i] for i in range(4500)])
    np.savetxt(
        "framing.csv",
        a,
        fmt="%.7f",
        delimiter=",",
        header="seconds,vertical_fov,stage_y,visible_avatar_heads,max_avatar_head_height,mask_height",
        comments="",
    )
    for n, cond in [
        ("group", a[:, 3] >= 2),
        ("portrait", a[:, 4] >= 0.3),
        ("mask", a[:, 5] >= 0.3),
        ("close", np.max(a[:, 4:], axis=1) >= 0.3),
    ]:
        print(
            n,
            sum(cond),
            round(cond.mean() * 100, 3),
            np.where(np.diff(np.r_[False, cond, False]))[0],
        )


def decode():
    print(
        sp.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-show_entries",
                "stream=codec_name,channels,width,height,duration,nb_frames,r_frame_rate",
                "-of",
                "compact",
                str(dst),
            ]
        ).decode()
    )
    p = sp.Popen(
        [
            "ffmpeg",
            "-loglevel",
            "error",
            "-xerror",
            "-i",
            str(dst),
            "-vf",
            "scale=162:288",
            "-pix_fmt",
            "rgb24",
            "-f",
            "rawvideo",
            "-",
        ],
        stdout=sp.PIPE,
    )
    seq = np.frombuffer(p.stdout.read(), np.uint8).reshape(-1, 288, 162, 3)
    assert p.wait() == 0 and len(seq) == 4500
    changes = np.array(
        [np.abs(b.astype(float) - a).mean() for a, b in zip(seq, seq[1:])]
    )
    print(
        "largest transitions",
        [(int(i) + 1, round(float(changes[i]), 2)) for i in np.argsort(-changes)[:24]],
    )
    print("similar frames", np.where(changes < 0.21)[0][:50])
    Path("motion-check.json").write_text(
        json.dumps(
            dict(
                total=int(len(seq)),
                identical=int((changes == 0).sum()),
                below_0_21=int((changes < 0.21).sum()),
                median_difference=float(np.median(changes)),
                min_difference=float(np.min(changes)),
            ),
            indent=2,
        )
        + "\n"
    )
    # Inspect repeats before accepting the render. Log them even on unsuccessful takes.
    if min(changes)==0: raise RuntimeError('Inspect duplicate frames before release')
    print(
        "mean extrema", seq.mean(axis=(1, 2, 3)).min(), seq.mean(axis=(1, 2, 3)).max()
    )

    def sheet(times, n, file):
        grid = Image.new("RGB", (n * 162, 310 * ((len(times) + n - 1) // n)), "#151928")
        for i, t in enumerate(times):
            j = min(round(t * 60), 4499)
            x = (i % n) * 162
            y = i // n * 310
            grid.paste(Image.fromarray(seq[j]), (x, y))
            ImageDraw.Draw(grid).text((x + 7, y + 291), f"{t:.2f} s", fill="white")
        grid.save(file, quality=96)

    sheet(
        [
            0,
            1.61,
            3.37,
            4.44,
            5.89,
            7.45,
            8.9,
            11.33,
            12.27,
            13.61,
            15.17,
            16.12,
            18.03,
            19.22,
            21.78,
            22.38,
            23.74,
            25.52,
            26.62,
            27.76,
            29.23,
            31.7,
            33.24,
            33.97,
            34.26,
            36.61,
            38.16,
            39.13,
            40.85,
            42.34,
            43.78,
            44.67,
            46.53,
            48.27,
            49.36,
            50.71,
            52.57,
            53.72,
            55.19,
            57.23,
            57.92,
            59.4,
            60.47,
            61.74,
            63,
            64.06,
            66.88,
            67.44,
            69.43,
            70.52,
            71.84,
            72.48,
            73.03,
            73.33,
            73.72,
            74.5,
        ],
        7,
        A / "storyboard.jpg",
    )
    sheet([k / 60 for k in range(4440,4500)], 6, A / "final-second.jpg")
    sheet([k / 4 for k in range(12)], 6, A / "first-three-seconds.jpg")
    for j in range(5):
        sheet([j * 15 + k / 3 for k in range(45)], 9, W / ("check%d.jpg" % j))
    for label, a, b in [
        ("reveal", 983, 1001),
        ("wipe", 423, 441),
        ("ending", 2181, 2199),
    ]:
        sheet([k / 30 for k in range(a, b)], 6, W / (label + ".jpg"))
    assert np.all(seq.max(axis=(1, 2, 3)) > 61)


if __name__ == "__main__":
    layout()
    decode()
