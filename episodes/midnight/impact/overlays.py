"""Portrait finishing. Name and role marks only during introductions."""

from PIL import ImageDraw, ImageFont
from functools import lru_cache
from math import sin, cos, pi
import os
from pathlib import Path

fontpath = os.environ.get("CLOCK_FONT", "C:/Windows/Fonts/ariblk.ttf")
if not Path(fontpath).exists():
    fontpath = "C:/Windows/Fonts/arialbd.ttf"
gold = "#ffda45"
ink = "#111329"


@lru_cache(maxsize=96)
def font(size):
    return ImageFont.truetype(fontpath, int(size))


# Start, exclusive end, name, job, signature accent
marks = [
    (4.04, 5.19, "LAST YEAR", "", gold),
    (5.29, 6.98, "ERIC", "BEST FRIEND", "#ff9944"),
    (16.55, 17.73, "JAMES", "JANITOR", "#6bff9d"),
    (23.84, 25.12, "THE PRESIDENT", "", "#e4b5ff"),
    (28.18, 30.02, "ARIA", "TIMEKEEPER", gold),
    (33.08, 34.89, "ARG SPIDERMAN", "", "#ff747a"),
    (63.86, 64.82, "NEXT NEW YEAR'S", "", "#71e5ff"),
    (64.87, 66.12, "11:59 PM", "", gold),
    (66.12, 66.95, "12:00 AM", "", "#85ffb0"),
]


def family(d, t):
    for a, b, name, role, col in marks:
        if not a <= t < b:
            continue
        f = font(66 if a == 33.08 else 55)
        small = font(40)
        w = f.getlength(name)
        w2 = small.getlength(role) + 58 if role else 0
        width = w + w2 + 82
        x = 540 - width / 2
        y = (1211 if a == 33.08 else 174) - int(17 * max(0, 1 - (t - a) * 10))
        if a == 16.55:
            y = 142
        d.rounded_rectangle(
            (x, y + 6, x + width, y + 106), 21, fill=ink, outline=ink, width=5
        )
        d.rounded_rectangle(
            (x, y, x + width, y + 98), 21, fill=ink, outline="white", width=5
        )
        d.text((x + 39, y + 46), name, font=f, anchor="lm", fill=col)
        if role:
            d.rounded_rectangle(
                (x + w + 64, y + 16, x + width - 15, y + 82), 10, fill=col
            )
            d.text((x + w + 82, y + 47), role, font=small, anchor="lm", fill=ink)


def title(d, y, line, key, age):
    # Avoid small print by breaking at a word group around the middle.
    rows = [line]
    if (
        font(76).getlength(line) > 871
        and len(line.split()) >= 4
        and line != "And that's your shoe."
    ):
        w = line.split()
        i = min(
            range(1, len(w)),
            key=lambda k: abs(
                font(76).getlength(" ".join(w[:k]))
                - font(76).getlength(" ".join(w[k:]))
            ),
        )
        rows = [" ".join(w[:i]), " ".join(w[i:])]
    size = 91 if len(rows) > 1 else 100
    if len(line) < 7:
        size = 122
    while max(font(size).getlength(text) for text in rows) > 884:
        size -= 2
    sz = size
    f = font(sz)
    index, color = key
    for i, l in enumerate(rows):
        ty = y - int((len(rows) - 1 - i) * (size * 1.05))
        x = 540 - f.getlength(l) / 2
        for ox, oy, c, sw in [(2, 9, ink, 11), (0, 0, "white", 9)]:
            d.text(
                (x + ox, ty + oy),
                l,
                font=f,
                anchor="lm",
                fill=c,
                stroke_width=sw,
                stroke_fill=ink,
            )
        parts = l.split()
        if 0 <= index < len(parts):
            pre = " ".join(parts[:index]) + (" " if index else "")
            pos = x + f.getlength(pre)
            # Cover the white fill on the spoken token alone. No reflow on the other words.
            d.text((pos, ty), parts[index], font=f, anchor="lm", fill=color,
                   stroke_width=1, stroke_fill=color)
        index -= len(parts)


def emphasize(im, t):
    # Edge-only impact ticks. No full-frame flash.
    for event, length in [
        (7.43, 0.21),
        (12.08, 0.2),
        (22.36, 0.27),
        (33, 0.24),
        (34.22, 0.16),
        (38.2, 0.13),
        (43.39, 0.16),
        (51.15, 0.18),
        (55.27, 0.22),
        (58.38, 0.19),
        (60.94, 0.23),
        (69.05, 0.24),
        (70.18, 0.22),
    ]:
        if event <= t < event + length:
            u = (t - event) / length
            d = ImageDraw.Draw(im, "RGBA")
            for i in range(29):
                a = 2 * pi * i / 29

                def pt(r, s=0):
                    return 540 + cos(a + s) * r * 540, 890 + sin(a + s) * r * 940

                d.polygon(
                    [
                        pt(1.55, -0.029),
                        pt(0.84 + 0.13 * cos(5 * i) + 0.67 * u),
                        pt(1.55, 0.029),
                    ],
                    fill=(255, 250, 226, round(175 * (1 - u))),
                )
    return im
