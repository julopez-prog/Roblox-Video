"""Build the mobile delivery, check the streams, and measure the encoded film."""

import hashlib
import json
import subprocess as sp
import sys
from pathlib import Path

assets = Path("assets")
master = assets / "Watch-the-Clock-Impact.mp4"
phone = assets / "Watch-the-Clock-Impact-Phone.mp4"
py = sys.executable


def run(*args):
    sp.run(list(map(str, args)), check=True)


def report(src):
    probe = json.loads(
        sp.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-show_entries",
                "stream=codec_name,channels,sample_rate,width,height,duration,nb_frames,r_frame_rate",
                "-of",
                "json",
                str(src),
            ]
        )
    )
    video, audio = probe["streams"]
    assert int(video["nb_frames"]) == 4500 and video["r_frame_rate"] == "60/1"
    assert float(video["duration"]) == 75 and abs(float(audio["duration"]) - 75) < 0.023
    assert audio["channels"] == 2 and int(audio["sample_rate"]) == 48000
    assert video["width"] * 16 == video["height"] * 9
    meter = sp.run(
        [
            "ffmpeg",
            "-nostats",
            "-xerror",
            "-i",
            str(src),
            "-af",
            "loudnorm=I=-15:TP=-1.8:LRA=8:print_format=json",
            "-f",
            "null",
            "-",
        ],
        stderr=sp.PIPE,
        check=True,
    ).stderr.decode(errors="ignore")
    levels = json.loads(meter[meter.rfind("{") : meter.rfind("}") + 1])
    probe["measured"] = {k: v for k, v in levels.items() if k.startswith("input_")}
    probe["sha256"] = hashlib.sha256(src.read_bytes()).hexdigest()
    return probe


if __name__ == "__main__":
    run(py, "qa.py")
    print("Audio & frames checked", flush=True)
    run(
        "ffmpeg",
        "-v",
        "error",
        "-y",
        "-i",
        master,
        "-vf",
        "scale=720:1280:flags=lanczos",
        "-c:v",
        "libx264",
        "-preset",
        "fast",
        "-crf",
        "21",
        "-maxrate","7600k","-bufsize","9M",
        "-pix_fmt",
        "yuv420p",
        "-c:a",
        "copy",
        "-movflags",
        "+faststart",
        phone,
    )
    audit = {x.name: report(x) for x in [master, phone]}
    print(audit, flush=True)
    Path("delivery.json").write_text(json.dumps(audit, indent=2) + "\n")
    run(py, "../../../analysis/town70/visual.py", phone, "measurement", 75, "work")
    Path("measurement.json").write_text(
        json.dumps(json.loads(Path("work/measurement.json").read_text()), indent=2)
        + "\n"
    )
