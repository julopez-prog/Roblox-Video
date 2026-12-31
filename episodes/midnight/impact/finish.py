"""Assemble the portrait viewport sequence with timed phrase captions."""

from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps
from pathlib import Path
import csv, os, subprocess as sp, json, sys

A = Path("assets")
W = Path("work")
from captions import cues as words, active
import re, time

norm = lambda s: re.sub("[^a-z]", "", s.lower())
assert norm(" ".join(w[2] for w in words)) == norm(
    Path("script.txt").read_text(encoding="utf8")
)
assert all(a[1] <= b[0] for a, b in zip(words, words[1:]))


def timestamp(s):
    ms = round(s * 1000)
    return f"00:{ms//60000:02d}:{ms//1000%60:02d},{ms%1000:03d}"


(A / "Watch-the-Clock-Impact.srt").write_text(
    "".join(
        f"{i+1}\n{timestamp(t)} --> {timestamp(e)}\n{line}\n\n"
        for i, (t, e, line, _) in enumerate(words)
    ).rstrip()
    + "\n",
    encoding="utf8",
)
from overlays import title, family, emphasize, font


def caption(i):
    path = W / "frames" / f"{i:04d}.png"
    for attempt in range(1200):
        try:
            im = Image.open(path).convert("RGB")
            break
        except (OSError, ValueError):
            if attempt == 1199:
                raise
            time.sleep(0.25)
    if im.size != (456, 812):
        im = im.resize((456, 812), Image.Resampling.LANCZOS)
    # Warm street colors, softer warm highlights against cooler night shadows.
    frame = i
    i = frame / 2
    # Lift darker midtones without clipping emissive sparks or making the sky gray.
    if 302<=i<363 or 689<=i<843 or 1046<=i<1134 or 1588<=i<1682:
        im=im.point([round(255*(n/255)**.90) for n in range(256)]*3)
    if i < 990:
        im = ImageEnhance.Color(im).enhance(.77 if i<120 else 1.04 if 302<=i<567 else .96)
        if i < 120: im=im.point([round(255*(n/255)**.87) for n in range(256)]*3)
    if 1134 <= i < 1298 or 1914 <= i < 2250:
        im = im.point(
            [
                round(min(255, 255 * (n / 255) ** gamma))
                for gamma in (0.94, 0.96, 0.95)
                for n in range(256)
            ]
        )
    # Restrict subtle analog texture and the darker reds to the creature.
    if (
        990 <= i < 1047
        or 1298 <= i < 1325
        or 1437 <= i < 1544
        or 1769 <= i < 1816
        or 1808 <= i < 1865
    ):
        rgb = np.asarray(im, dtype=np.float32)
        r, g, b = rgb.transpose(2, 0, 1)
        weight = np.clip((r - np.maximum(b, g) - 30) / 130, 0, 1)
        r *= 1 - 0.18 * weight
        b += 3.1 * weight
        if 990 <= i < 1047 or 1464 <= i <= 1494 or 1769 <= i <= 1815:
            yy, xx = np.ogrid[-1:1:812j, -1:1:456j]
            rgb *= np.clip(1.02 - 0.14 * xx**2 - 0.19 * yy**2, 0, 1)[:, :, None]
            rgb += np.random.default_rng(149 + int(frame)).normal(0, 1.12, (812, 456, 1))
            rgb[::3] *= 0.982
        im = Image.fromarray(np.clip(rgb, 0, 255).astype("uint8"))
    if 1544 <= i < 1589:
        im = ImageEnhance.Color(im).enhance(0.81)
    im = im.filter(
        ImageFilter.UnsharpMask(radius=1.03, percent=58, threshold=4)
    ).resize((1080, 1920), Image.Resampling.LANCZOS)
    t = i / 30
    if 22.42 <= t < 23.22:
        k = min(1, (t-22.42)*16, (23.22-t)*9)
        gray = ImageOps.grayscale(im).convert("RGB")
        im = Image.blend(im,gray,.86*k)
        banner = ImageDraw.Draw(im,"RGBA")
        banner.rectangle((0,1052,1080,1244),fill=(8,5,17,round(161*k)))
        banner.text((540,1143),"WASTED",anchor="mm",font=font(151),fill=(255,41,31,round(255*k)),stroke_width=8,stroke_fill=(16,6,7,round(255*k)))
    emphasize(im, t)
    d = ImageDraw.Draw(im)
    family(d, t)
    for start, end, line, key in active:
        if start <= t < end:
            y = 1490
            if 2 <= start < 4:
                y = 1030
            if 51.8 <= start < 52.9:
                u = max(0, min(1, (t - 51.96) / 0.38))
                y = round(1320 - 340 * u * u * (3 - 2 * u))
            if 45.18 <= t < 46.12: y=1560
            if 23 <= t < 25.05 or 54.54 <= t < 55.95:
                y = 1575
            if 20.08 <= t < 21.04: y=1515
            if 21.2 <= t < 22.34:
                y = 555
            title(d, y, line, key, t - start)
    return im


import numpy as np
from concurrent.futures import ThreadPoolExecutor


def frame_bytes(i):
    im = caption(i)
    if i%2==0 and i//2 in [
        12,
        175,
        339,
        370,
        478,
        647,
        740,
        949,
        1017,
        1033,
        1143,
        1172,
        1455,
        1603,
        1711,
        1776,
        2227,
    ]:
        im.save(A / ("still-%04d.jpg" % (i//2)), quality=95)
    return im.tobytes()


def render():
    dst = Path(os.environ.get("CLOCK_MASTER", A / "Watch-the-Clock-Impact.mp4"))
    cmd = [
        "ffmpeg",
        "-loglevel",
        "error",
        "-y",
        "-f",
        "rawvideo",
        "-s",
        "1080x1920",
        "-pix_fmt",
        "rgb24",
        "-r",
        "60",
        "-i",
        "-",
        "-i",
        str(A / "mix.wav"),
        "-c:v",
        "libx264",
        "-threads",
        "7",
        "-preset",
        "fast",
        "-crf",
        "18",
        "-maxrate",
        "8200k",
        "-bufsize",
        "12M",
        "-pix_fmt",
        "yuv420p",
        "-vf",
        "scale=out_color_matrix=bt709",
        "-colorspace",
        "bt709",
        "-color_primaries",
        "bt709",
        "-color_trc",
        "bt709",
        "-c:a",
        "aac",
        "-b:a",
        "256k",
        "-movflags",
        "+faststart",
        str(dst),
    ]
    p = sp.Popen(cmd, stdin=sp.PIPE)
    t0 = time.monotonic()
    with ThreadPoolExecutor(4) as pool:
        for j in range(0, 4500, 15):
            for buf in pool.map(frame_bytes, range(j, j + 15)):
                p.stdin.write(buf)
            if not j % 90:
                print(j, round(time.monotonic() - t0, 2), flush=True)
    p.stdin.close()
    assert p.wait() == 0
    sp.run(
        ["ffmpeg", "-v", "error", "-xerror", "-i", str(dst), "-f", "null", "-"],
        check=True,
    )
    print("Checked", dst.stat().st_size, flush=True)


if __name__ == "__main__":
    if "sample" in sys.argv:
        grid = Image.new("RGB", (1120, 3 * 398))
        for k, i in enumerate(
            [0, 42, 103, 171, 221, 249, 337, 395, 460, 500, 535, 675, 731, 780, 871]
        ):
            grid.paste(
                caption(2*i).resize((224, 398), Image.Resampling.LANCZOS),
                (k % 5 * 224, k // 5 * 398),
            )
        grid.save(W / "text.jpg", quality=95)
    else:
        render()
