"""Conform dry performances using measured intervals. All time values are seconds."""

import numpy as np, soundfile as sf, subprocess as sp, json
from pathlib import Path
from scipy.signal import butter, sosfilt, resample_poly

A = Path("assets")
B = Path("../film/assets")
W = Path("work")
W.mkdir(exist_ok=True)
R = 48000


def read(f):
    a, r = sf.read(f, always_2d=True)
    assert r == R
    return a


def norm(a, d):
    return a * (10 ** (d / 20) / max(0.000001, np.mean(a * a) ** 0.5))


def taper(a, d=0.026):
    a = a.copy()
    n = min(round(R * d), len(a) // 4)
    a[:n] *= np.linspace(0, 1, n)[:, None]
    a[-n:] *= np.linspace(1, 0, n)[:, None]
    return a


def mix(bus, y, t, pan=0):
    i = round(R * t)
    y = y[: len(bus) - i]
    bus[i : i + len(y)] += y * np.array([1 - max(0, pan), 1 + min(0, pan)])


voice = np.zeros((75 * R, 2))
sound = np.zeros_like(voice)
score = np.zeros_like(voice)
takes = json.loads(Path("takes.json").read_text(encoding="utf8"))
takes["eric"] = [[0.06, 1.41], [2.56, 3.91]]
takes["spider"] = [[0.045, 1.8]]
takes["principal2"] = [[0.22, 2.89]]
idx = {n: 0 for n in takes}


def speak(t, end, actor, words):
    n = {"president": "president2", "principal": "principal2", "class": "class2"}.get(
        actor, actor
    )
    q = idx[n]
    idx[n] += 1
    a, b = takes[n][q][:2]
    dry = read((B if n in ["eric", "spider"] else A) / (n + ".wav"))
    z = dry[max(0, int((a - 0.174) * R)) : int((b + 0.187) * R)]
    gate = np.where(np.max(abs(z), axis=1) > 0.0045)[0]
    z = z[max(0, gate[0] - 1350) : gate[-1] + 2430]
    semi = {"mc": 1, "class": 2.6, "eric": 0.55, "aria": 0.42}.get(n, 0)
    factor = 2 ** (semi / 12)
    tempo = len(z) / R / (end - t) / factor
    data = sp.check_output(
        [
            "ffmpeg",
            "-loglevel",
            "error",
            "-f",
            "f32le",
            "-ar",
            "48000",
            "-ac",
            "2",
            "-i",
            "-",
            "-af",
            f"asetrate={round(R*factor)},aresample=48000,atempo={tempo:.7f}",
            "-f",
            "f32le",
            "-",
        ],
        input=z.astype("float32").tobytes(),
    )
    y = np.frombuffer(data, "<f4").reshape(-1, 2)
    N = round((end - t) * R)
    if len(y) > N:
        y = resample_poly(y, 1000, round(len(y) / N * 1000), axis=0)[:N]
    y = sosfilt(butter(2, 82, "highpass", fs=R, output="sos"), y, axis=0)
    y = taper(0.6 * np.tanh(norm(y, -21.3) / 0.6), 0.008)
    mix(voice, y, t)
    if n == "spider":
        for j in range(1, 4):
            mix(voice, y * (0.32**j), t + 0.085 * j, 0.29 * (-1) ** j)
    if n == "class2":
        for j in range(5):
            mix(
                voice,
                0.27 * resample_poly(y, 100, 81 + 8 * j, axis=0),
                t + 0.018 * j,
                (-1) ** j * 0.45,
            )


for row in Path("lines.txt").read_text(encoding="utf8").splitlines():
    a, b, n, w = row.split("|")
    speak(float(a), float(b), n, w)
files = {
    "F": read(B / "foley.wav"),
    "C": read(B / "cosmos.wav"),
    "A": read("../assets/foley.wav"),
    "S": read("../assets/street.wav"),
    "Y": read(A / "class2.wav"),
}


def cue(t, k, a, b, db, pan=0, speed=1, rev=False):
    y = files[k][round(a * R) : round(b * R)].copy()
    if rev:
        y = y[::-1]
    if speed != 1:
        y = resample_poly(y, 100, round(100 * speed), axis=0)
    mix(sound, taper(norm(y, db), 0.013), t, pan)


def cheer(t, level):
    for i in range(6):
        cue(t + 0.024 * i, "Y", 1.6, 2.9, level - 7, (-1) ** i * 0.49, 1.02 + 0.099 * i)


def pops(t, count, spacing, db):
    for i in range(count):
        cue(
            t + i * spacing,
            "A",
            6.64,
            7.51,
            db,
            (-1) ** i * 0.43,
            0.77 + 0.16 * (i % 6),
        )


for t, stop in [
    (4, 10.2),
    (10.2, 16.2),
    (16.2, 22.9),
    (28, 34),
    (37.9, 44),
    (44, 48.2),
    (63.81, 70),
    (70, 75),
]:
    cue(t, "S", 0, stop - t, -41)
for t in [3.22, 51.9]:
    cue(t, "F", 3.5, 3.93, -31, -0.08, 1.34)
cue(3.75, "A", 1.96, 4.1, -30, 0, 1.5, True)
cue(5.11, "F", 11.67, 12.4, -33)
cue(7, "F", 5.33, 5.89, -28, 0.22, 1.37)
cue(7.4, "A", 0.45, 0.85, -25, 0.25, 1.25)
cue(7.75, "A", 5.13, 6.66, -31, 0.19)
pops(8.05, 10, 0.202, -32)
cue(10.09, "F", 0.06, 1.55, -34, -0.25)
pops(10.36, 6, 0.24, -36)
cue(11.93, "C", 4.05, 4.87, -26)
cue(12.18, "C", 21.54, 23.46, -32, -0.2, 1.27)
cheer(13.74, -30)
cue(13.94, "F", 5.33, 5.88, -30, 0, 1.2)
cue(14.4, "F", 2.74, 5.18, -34, 0.13)
cue(15.47, "A", 5.21, 6.66, -29, -0.11, 1.69)
pops(16.03, 7, 0.094, -34)
cheer(16.36, -34)
cue(17.57, "A", 0.44, 0.91, -29, 0.21)
cue(19.69, "A", 2, 4.17, -30)
cue(21.32, "A", 5.1, 6.58, -31, 0.26)
cue(22.32, "C", 4.02, 4.66, -24, -0.13)
pops(22.35, 2, 0.1, -32)
cue(23.31, "F", 11.64, 12.51, -33)
cue(24.36, "F", 24.08, 24.72, -28, -0.24, 1.77)
cue(25.21, "A", 0.45, 0.95, -29, -0.26)
cue(27.54, "F", 13.54, 14.02, -29)
cue(27.78, "A", 0.45, 0.91, -27)
cue(28.41, "A", 1.99, 4.37, -31, 0.22)
for j in range(3):
    cue(30.18 + 0.83 * j, "F", 11.69, 12.21, -33)
# The existing original score enters at the first red limb, never before.
cue(33, "C", 4.12, 6.79, -30, -0.15, 1.25)
cue(33.42, "C", 7.96, 9.09, -31, 0.2)
cue(36.43, "A", 0.46, 0.98, -30, 0.27)
cue(38.11, "A", 0.46, 1.21, -28, 0.21, 1.26)
cue(39.64, "F", 5.33, 6.08, -33)
cue(41.56, "F", 15.17, 17.86, -30, -0.24, 1.21)
cue(42.62, "A", 5.09, 6.89, -27, 0, 1.4)
cue(43.55, "C", 4.06, 4.65, -25, -0.15, 0.8)
cue(44.14, "A", 1.93, 3.05, -32, 0.14, 1.33)
cue(45.55, "F", 24, 25.71, -29, 0, 1.32)
cue(46.41, "A", 10.66, 12.24, -35)
cue(47.01, "C", 18.23, 20.65, -32, 0, 1.43)
pops(47.69, 9, 0.16, -34)
cue(48.94, "C", 8.51, 10.11, -32)
cue(50.4, "C", 11.32, 12.34, -30)
cue(51.03, "C", 4.11, 4.41, -26, 0, 0.91)
cue(55.56, "F", 5.37, 5.93, -32)
cue(57.54, "F", 13.54, 14.11, -27)
cue(57.69, "A", 0.44, 1.07, -28)
cue(58.26, "C", 18.07, 21.68, -32, 0, 1.56)
pops(59.79, 5, 0.09, -30)
cue(60.17, "C", 14.81, 16.63, -30, 0, 1.59)
cue(60.85, "F", 5.33, 6.14, -30, 0.14)
cue(61.28, "C", 1.99, 4.31, -33, 0, 1.65, True)
cue(63.43, "A", 0.067, 0.336, -30, 0.29, 0.8)
cue(63.76, "A", 2.01, 4.55, -30)
pops(64.72, 5, 0.29, -34)
for j in range(3):
    cue(66 + j * 1.03, "A", 0.06, 0.35, -32, 0, 1 + 0.2 * j)
cheer(68.3, -32)
cue(69.94, "A", 5.13, 7.31, -28, 0.21)
cue(72.12, "C", 21.33, 24.93, -26, 0, 1.61)
cue(72.3, "F", 24.02, 26.4, -30, 0.13, 1.64)
pops(72.22, 5, 0.19, -33)
cue(73.64, "A", 2, 4.08, -27, -0.06, 1.48)
cue(73.72, "A", 0.46, 0.95, -27)
cue(74.26, "A", 0.069, 0.35, -28, 0.27, 0.93)


def bed(track, lo, hi, t, level, rate=1):
    y = read("../red/assets/" + track + ".wav")[int(lo * R) : int(hi * R)]
    if rate != 1:
        y = resample_poly(y, 100, round(100 * rate), axis=0)
    mix(score, taper(norm(y, level), 0.09), t)


bed("redminute", 0, 8.34, 4, -32)
bed("redminute", 0.02, 7.97, 12.22, -34)
bed("redminute", 3.37, 8.13, 20.12, -34)
bed("score", 8.73, 17.65, 33, -28.2, 0.82)
bed("score", 12.96, 17.62, 43.72, -29, 0.63)
bed("score", 19.42, 22.97, 54.83, -31, 0.5)
bed("redminute", 0, 8.04, 63.83, -31)
bed("redminute", 23.93, 27, 71.93, -28)
for bus in (score, sound):
    bus[int(R * 51.41) : int(R * 51.89)] = 0
    bus[-13000:] *= np.linspace(1, 0, 13000)[:, None]
for name, y in [("dialogue", voice), ("effects", sound), ("score", score)]:
    sf.write(A / (name + ".wav"), y, R, subtype="PCM_16")
sf.write(W / "pre.wav", voice + sound + score, R, subtype="PCM_24")


def meter(p):
    out = sp.run(
        [
            "ffmpeg",
            "-nostats",
            "-i",
            str(p),
            "-af",
            "loudnorm=I=-15:TP=-1.8:LRA=8:print_format=json",
            "-f",
            "null",
            "-",
        ],
        stderr=sp.PIPE,
    ).stderr.decode(errors="ignore")
    return json.loads(out[out.rfind("{") : out.rfind("}") + 1])


m = meter(W / "pre.wav")
gain = -15 - float(m["input_i"])
sp.run(
    [
        "ffmpeg",
        "-v",
        "error",
        "-y",
        "-i",
        str(W / "pre.wav"),
        "-af",
        f"volume={gain:.2f}dB,aresample=192000,alimiter=limit=0.804:attack=4:release=67:level=0:latency=1,aresample=48000",
        "-c:a",
        "pcm_s24le",
        str(A / "mix.wav"),
    ],
    check=True,
)
print(meter(A / "mix.wav"))
