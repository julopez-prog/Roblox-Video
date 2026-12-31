"""Contact sheets from captured viewport frames or finished caption compositions."""

from PIL import Image, ImageDraw
from pathlib import Path
import sys


def sheet(times, path="work/poses.jpg", cols=6, w=176, finish=False):
    if finish:
        from finish import caption
    h = round(w * 16 / 9)
    sheet = Image.new(
        "RGB", (cols * w, ((len(times) + cols - 1) // cols) * (h + 18)), "#15192a"
    )
    d = ImageDraw.Draw(sheet)
    for j, k in enumerate(times):
        i = min(round(k * 60), 4499)
        p = Path(f"work/frames/{i:04}.png")
        if not p.exists():
            continue
        x, y = j % cols * w, j // cols * (h + 18)
        im = caption(i) if finish else Image.open(p)
        sheet.paste(im.resize((w, h), Image.Resampling.LANCZOS), (x, y))
        d.text((x + 6, y + h + 2), str(k) + " s", fill="white")
    sheet.save(path, quality=96)


if __name__ == "__main__":
    sheet(list(map(float, sys.argv[1:])))
