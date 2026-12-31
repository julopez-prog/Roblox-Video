"""Keep the supplied music, existing project music and effects independent of the voices."""

from pathlib import Path
import numpy as np
import soundfile as sf
import json, subprocess as sp, sys
from scipy.signal import resample_poly, butter, sosfilt
from scipy.ndimage import maximum_filter1d, gaussian_filter1d

R = 48000
N = 75 * R
A = Path("assets")
W = Path("work")
W.mkdir(exist_ok=True)
P = Path("../full75/assets")


def stereo(p):
    a, r = sf.read(p, always_2d=True)
    assert r == R
    return np.broadcast_to(a, (len(a), 2))


def decoded(p, filters):
    raw = sp.check_output(
        [
            "ffmpeg",
            "-v",
            "error",
            "-i",
            str(p),
            "-ar",
            "48000",
            "-ac",
            "2",
            "-af",
            filters,
            "-f",
            "f32le",
            "-",
        ]
    )
    return np.frombuffer(raw, "<f4").reshape(-1, 2).astype("float64")


def rms(x):
    return max(1.0e-8, np.mean(x * x) ** 0.5)


def gain(x, level):
    return x * (10 ** (level / 20) / rms(x))


def deposit(bus, source, t, level, fadein=0.012, fadeout=0.016, pan=0):
    offset = round(t * R)
    a = gain(source[: len(bus) - offset], level)
    ni = min(len(a), round(fadein * R))
    no = min(len(a), round(fadeout * R))
    if ni:
        a[:ni] *= np.linspace(0, 1, ni)[:, None]
    if no:
        a[-no:] *= np.linspace(1, 0, no)[:, None]
    bus[offset : offset + len(a)] += a * np.array([min(1, 1 - pan), min(1, 1 + pan)])


voice = stereo(P / "dialogue.wav")
sound = stereo(P / "effects.wav").copy()
music = np.zeros_like(sound)
files = {
    k: stereo(p)
    for k, p in {
        "room": "../assets/street.wav",
        "town": "../assets/foley.wav",
        "props": "../film/assets/foley.wav",
        "space": "../film/assets/cosmos.wav",
    }.items()
}

# Continuous perspective layer. Offset the room loops so the background remains alive.
for i in range(15):
    t = 5 * i
    src = files["room"][
        int(R * (0.6 + i % 3 * 0.23)) : int(R * (0.6 + i % 3 * 0.23 + 5.35))
    ]
    if 9 <= i <= 12:
        src = sosfilt(butter(2, 900, fs=R, output="sos"), src, axis=0)
    deposit(
        sound,
        src,
        t,
        (-41 if i in (0, 5, 6, 11) else -39),
        0.35 if i else 0,
        0.35 if i < 14 else 0.014,
        (-1) ** i * 0.11,
    )


def fx(t, k, a, b, db, rate=1, pan=0, reverse=False):
    y = files[k][round(R * a) : round(R * b)]
    if reverse:
        y = y[::-1]
    if rate != 1:
        y = resample_poly(y, 100, round(rate * 100), axis=0)
    deposit(sound, y, t, db, 0.009, 0.038, pan)


for i, t in enumerate(
    [
        1.96,
        4.97,
        6.81,
        8.48,
        10.74,
        11.79,
        12.65,
        13.78,
        15.55,
        16.36,
        21.18,
        22.03,
        24.22,
        26.81,
        28.3,
        30.48,
        32.74,
        34.59,
        36.16,
        38.48,
        39.39,
        43.87,
        45.08,
        47.61,
        49.07,
        51.32,
        54.56,
        56.66,
        57.55,
        58.28,
        60.07,
        62.02,
        64.41,
        66.79,
        68.65,
        70.01,
        71.84,
        73.34,
    ]
):
    fx(
        t,
        "props",
        5.18,
        5.67,
        -36 + (i % 4),
        1.09 + 0.13 * (i % 5),
        0.34 * (-1) ** i,
        i % 3 == 1,
    )
for i, t in enumerate(
    [
        0.18,
        2.24,
        5.28,
        6.4,
        7.57,
        10.99,
        12.9,
        14.38,
        16.68,
        19.14,
        21.53,
        24.51,
        25.11,
        25.99,
        26.93,
        27.98,
        28.91,
        30.79,
        31.63,
        33.91,
        35.91,
        36.47,
        37.3,
        38.64,
        39.72,
        40.53,
        44.25,
        47.14,
        49.53,
        50.66,
        51.95,
        53.91,
        55.59,
        56.99,
        57.74,
        59.99,
        62.63,
        64.14,
        65.86,
        67.04,
        67.97,
        70.33,
        72.83,
        74.46,
    ]
):
    fx(t, "props", 13.50, 13.98, -36 + (i % 3), 0.79 + 0.15 * (i % 6), 0.31 * (-1) ** i)
fx(0.02, "space", 3.93, 4.55, -29, 1.19)
fx(0.49, "space", 1.48, 3.7, -36, 1.46)
fx(2.48, "town", 2.46, 4.66, -33, 1.3)
fx(6.25, "props", 3.51, 4.09, -33, 1.19, 0.36)
fx(9.02, "town", 10.64, 12.12, -34, 1.16)
fx(15.87, "props", 2.84, 4.72, -34, 1.31, -0.28)
fx(19.87, "town", 2, 4, -32, 0.91)
fx(21.51, "props", 11.65, 12.11, -36, 1.2)
fx(24.53, "space", 5.13, 5.97, -33, 1.46)
fx(31.49, "space", 2, 4.05, -32, 1.36)
fx(34.17, "space", 4.02, 4.68, -28, 0.81)
fx(38.67, "town", 0.44, 0.93, -28, 1.49)
fx(39.02, "space", 4.08, 4.73, -34, 1.22)
fx(40.75, "props", 13.5, 14.06, -33, 0.63)
fx(49.39, "space", 4.04, 5.02, -30, 0.97)
fx(51.28, "space", 2.4, 3.95, -35, 1.26, 0.07, True)
fx(53.67, "space", 4.66, 5.52, -31, 1.61)
fx(56.83, "town", 2.25, 4.2, -34, 1.77)
fx(61.87, "town", 6.46, 7.95, -32, 1.18)
fx(64.56, "town", 10.64, 12.08, -34, 1.16)
fx(68.51, "town", 10.65, 12.17, -33, 1.18)
fx(74.14, "props", 3.51, 4.59, -32, 1.28, -0.28)

# Duck for speech before each attack, then recover across 100 ms.
v = np.sqrt(np.mean(voice.reshape(-1, 480, 2) ** 2, axis=(1, 2)))
duck = gaussian_filter1d(maximum_filter1d(np.clip(v / 0.058, 0, 1), 11), 3)
env = np.interp(np.arange(N) / 480, np.arange(len(duck)), duck)
if len(sys.argv) > 1:
    # Only the supplied file is used for the 33–75 second cue.
    theme = decoded(sys.argv[1], "highpass=f=42,equalizer=f=2350:t=q:w=0.75:g=-3.7")
    assert len(theme) >= 42 * R
    tick = stereo("../red/assets/redminute.wav")
    deposit(music, tick[round(0.18 * R) : round(8.32 * R)], 0, -26, 0, 0.21)
    deposit(music, tick[: round(8.4 * R)], 7.94, -25, 0.19, 0.16)
    deposit(music, tick[round(0.05 * R) : round(8.61 * R)], 16.19, -25, 0.18, 0.28)
    deposit(music, tick[: round(8.71 * R)], 24.50, -26, 0.23, 0.21)
    deposit(music, theme[: 42 * R], 33, -24.1, 0.009, 0.14)
    # Brief dips retain the swallow and line break. Let the end play out.
    g = np.interp(
        np.arange(N) / R,
        [
            0,
            31.5,
            32.92,
            33.12,
            34.14,
            34.5,
            47.7,
            48.68,
            51.3,
            51.55,
            52.29,
            53,
            54.89,
            58.87,
            60.4,
            63,
            68.67,
            72.23,
            73.15,
            74.94,
        ],
        [0, 0, -2, 1.7, 2.2, 0, 0, 1, 0, -5, -3, -2, -1, -1, 1, -1, 0, 0, 2.8, 1.7],
    )
    music *= 10 ** ((g - 3.6 * env) / 20)[:, None]
    sf.write(A / "music.wav", music, R, subtype="PCM_24")
else:
    music = stereo(A / "music.wav")
sound *= 10 ** ((-1.7 * env) / 20)[:, None]
sf.write(A / "effects.wav", sound, R, subtype="PCM_24")
# Read the quantized stems back so the committed performance can be rebuilt as-is.
sound = stereo(A / "effects.wav")
music = stereo(A / "music.wav")
sf.write(W / "pre.wav", voice + sound + music, R, subtype="PCM_24")


def meter(path):
    raw = sp.run(
        [
            "ffmpeg",
            "-nostats",
            "-i",
            str(path),
            "-af",
            "loudnorm=I=-14:TP=-1.65:LRA=8:print_format=json",
            "-f",
            "null",
            "-",
        ],
        stderr=sp.PIPE,
        check=True,
    ).stderr.decode(errors="ignore")
    return json.loads(raw[raw.rfind("{") : raw.rfind("}") + 1])


value = -14 - float(meter(W / "pre.wav")["input_i"])
sp.run(
    [
        "ffmpeg",
        "-v",
        "error",
        "-y",
        "-i",
        str(W / "pre.wav"),
        "-af",
        f"volume={value:.2f}dB,aresample=192000,alimiter=limit=0.8:attack=4:release=67:level=0:latency=1,aresample=48000",
        "-c:a",
        "pcm_s24le",
        str(A / "mix.wav"),
    ],
    check=True,
)
report = {"master": meter(A / "mix.wav")}
for label, x in [("effects", sound), ("music", music), ("dialogue", voice)]:
    levels = 10 * np.log10(1e-13 + np.mean(x.reshape(2250, 1600, 2) ** 2, axis=(1, 2)))
    report[label] = {
        "silent_frames": int((levels < -75).sum()),
        "min_frame_rms_dbfs": round(float(min(levels)), 3),
        "median_frame_rms_dbfs": round(float(np.median(levels)), 3),
    }
    if label != "dialogue":
        assert report[label]["silent_frames"] == 0
print(report)
Path("sound-check.json").write_text(json.dumps(report, indent=2) + "\n")
