"""Capture the portrait region of the designated live edit window, with a frame index in the left margin."""

from visible import title
from record import p, luau, ROOT, OUT, pose, deploy
import ctypes, sys, os, time
import numpy as np
import cv2
from windows_capture import WindowsCapture
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

cv2.setNumThreads(1)
h = ctypes.windll.user32.FindWindowW(
    None, title()
)
if not h:
    raise RuntimeError("Expected the visible named Studio window")
source = (ROOT / "capture.luau").read_text(encoding="utf8")


def sample(frames, waits):
    s = source.replace("FRAMELIST", ",".join(map(str, frames))).replace(
        "WAITS", str(waits)
    )
    result = luau(s)
    rows = result.split(";")
    if len(rows) != len(frames) or not all(r.count(",") == 10 for r in rows):
        raise RuntimeError(result[:290])
    return rows


def write(i, im):
    path = OUT / "frames" / f"{i:04}.png"
    temp = path.with_name(f"save-{i}.png")
    if not cv2.imwrite(str(temp), im, [cv2.IMWRITE_PNG_COMPRESSION, 1]):
        raise IOError("Capture write failed")
    temp.replace(path)


folder = OUT / "frames"
folder.mkdir(exist_ok=True)
pool = ThreadPoolExecutor(max_workers=3)
futs = []
seen = set()
allow = set()
cam = WindowsCapture(cursor_capture=False, window_hwnd=h, secondary_window=False)
cx, cy = map(int, os.environ.get("DRAIN_CENTER", "901,602").split(","))
counter_x = cx - 336
ys = cy + np.rint(np.arange(-7.5, 8) * 32.55).astype(int)
counters = [0, 0, 0]


@cam.event
def on_frame_arrived(frame, control):
    a = frame.frame_buffer
    if not allow or frame.width < cx + 228 or frame.height < cy + 406:
        return
    counters[0] += 1
    stripe = a[ys, counter_x, :3]
    if not (
        stripe[0, 2] > 210
        and stripe[0, 0] > 180
        and stripe[0, 1] < 55
        and stripe[-1, 2] < 55
        and stripe[-1, 0] > 175
        and stripe[-1, 1] > 210
    ):
        return
    counters[1] += 1
    values = stripe[1:-1, 1]
    if values[-2] < 210:
        return
    i = int((values[:12].astype(int) > 128).dot(2 ** np.arange(12)))
    if values[-1]>128: i+=4096
    if i not in allow or i in seen:
        return
    counters[2] += 1
    im = a[cy - 406 : cy + 406, cx - 228 : cx + 228, :3].copy()
    if im.max() < 65:
        return
    seen.add(i)
    futs.append(pool.submit(write, i, im))


@cam.event
def on_closed():
    pass


def run(lo, hi, wait):
    global allow
    log = {}
    start = time.monotonic()
    picks = os.environ.get("LAKE_PICKS")
    pending = (
        list(map(int, Path(picks).read_text().split()))
        if picks
        else list(range(lo, hi))
    )
    requested = pending.copy()
    for d in [wait, wait + 1, wait + 3]:
        if not pending:
            break
        for k in range(0, len(pending), 65):
            ids = pending[k : k + 65]
            allow = set(ids)
            if picks or (d > wait and len(pending)<45):
                rows = []
                last = -100
                for idx in ids:
                    if idx - last > 6:
                        allow = set()
                        sample([max(0, idx - 2),idx,idx,idx,idx,idx], 5)
                        time.sleep(0.06)
                        sample([idx], 13)
                        sample([idx], 12)
                        allow = set(ids)
                    rows.extend(sample([idx], max(12, d)))
                    last = idx
            else:
                rows = sample(ids, d)
            time.sleep(0.09)
            log.update(zip(ids, rows))
            if k == 0 and not seen:
                raise RuntimeError(
                    "Cannot see frame counter. Check window and viewport center."
                )
            print(
                ids[0],
                ids[-1],
                len(seen),
                "received",
                counters,
                "elapsed",
                round(time.monotonic() - start, 1),
                flush=True,
            )
            if len(seen) < 0.3 * len(ids):
                raise RuntimeError("Capture interrupted")
        pending = sorted(set(pending) - seen)
        print("Remaining", len(pending), pending[:20], flush=True)
    allow = set()
    if pending:
        from record import capture

        clean()
        for i in pending:
            pose(i / 60)
            time.sleep(0.07)
            capture().save(folder / f"{i:04}.png")
    for job in futs:
        job.result()
    assert all((folder / f"{i:04}.png").exists() for i in requested)
    if picks:
        return
    with (OUT / f"layout-{lo:04d}.csv").open("w") as fp:
        for i in range(lo, hi):
            print(log[i], file=fp)


def clean():
    luau("""local x=workspace.OneSecondOfPizza:FindFirstChild("Capture strip")
 if x then x:Destroy() end
 workspace.CurrentCamera.CameraType=Enum.CameraType.Fixed""")


old = luau("return settings().Rendering.EditQualityLevel.Name")
ctrl = None
try:
    if "load" in sys.argv:
        deploy()
    luau("settings().Rendering.EditQualityLevel=Enum.QualityLevel.Level21")
    assert luau("return tostring(workspace.CurrentCamera.ViewportSize)") == "1798, 812"
    ctrl = cam.start_free_threaded()
    lo, hi, d = map(int, sys.argv[1:4])
    sample([lo], 5)
    # When isolating the immersed set, allow the ceiling to settle in the light grid.
    time.sleep(4.3 if lo==468 else 0.52)
    run(lo, hi, d)
finally:
    if ctrl:
        ctrl.stop()
    pool.shutdown()
    clean()
    if old.isalnum():
        luau(f"settings().Rendering.EditQualityLevel=Enum.QualityLevel.{old}")
    p.stdin.close()
