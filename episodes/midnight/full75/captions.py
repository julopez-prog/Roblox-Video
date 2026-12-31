"""One caption timeline for the live surface and both portrait encodes."""

from pathlib import Path
import re

root = Path(__file__).parent
# Split after this many words, at the measured vowel boundary in the mix.
splits = {
    1: (3, 0.74),
    2: (4, 3.13),
    4: (2, 6.02),
    6: (3, 8.8),
    10: (1, 13.01),
    11: (2, 15.12),
    12: (2, 16.68),
    14: None,
    15: None,
    17: (5, 24.11),
    22: (2, 28.69),
    23: (3, 30.56),
    25: (3, 32.87),
    26: (2, 35.0),
    28: (1, 38.66),
    31: (4, 42.53),
    34: (3, 46.16),
    41: (4, 57.29),
    43: (3, 61.31),
    45: (3, 64.74),
}
cues = []
script = []


def cue(a, b, w):
    s = " ".join(w)
    key = re.findall("[A-Za-z]+(?:'[a-z]+)?", s)[-1]
    cues.append((a, b, s, key))


for i, line in enumerate(
    (root / "lines.txt").read_text(encoding="utf8").splitlines(), 1
):
    a, b, n, text = line.split("|")
    script.append(text)
    a = float(a)
    b = float(b)
    words = text.split()
    if i == 46:
        for x, y, t in [
            (66, 66.81, "Three!"),
            (66.91, 67.74, "Two!"),
            (67.87, 68.48, "One!"),
        ]:
            cue(x, y, [t])
    elif i == 34:
        cue(a, 46.16, words[:3])
        cue(46.16, 47.11, words[3:6])
        cue(47.11, b, words[6:])
    elif splits.get(i):
        k, m = splits[i]
        cue(a, m, words[:k])
        cue(m, b, words[k:])
    else:
        cue(a, b, words)
assert all(a < b and len(s) > 0 for a, b, s, k in cues)
assert all(b <= a[0] for (_, b, *_), a in zip(cues, cues[1:]))
if __name__ == "__main__":
    (root / "script.txt").write_text("\n".join(script) + "\n", encoding="utf8")
    print(len(cues), "cues", len(" ".join(script).split()), "words")
    print([(a, t) for a, b, t, k in cues if len(t) > 25])
