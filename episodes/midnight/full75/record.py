"""StudioMCP capture driver. Select edit place by id, never by window order."""

from adapt import adapt
from visible import visible

visible()
from pathlib import Path
import base64, io, json, os, subprocess, sys, time
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "work"
OUT.mkdir(exist_ok=True)
exe = os.environ.get("STUDIO_MCP") or max(
    (Path(os.environ["LOCALAPPDATA"]) / "Roblox/Versions").glob("*/StudioMCP.exe"),
    key=lambda p: p.stat().st_mtime,
)
p = subprocess.Popen(
    [exe],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    stderr=(OUT / "studio.log").open("w"),
)
seq = 0


def send(msg):
    p.stdin.write((json.dumps(dict(msg, jsonrpc="2.0")) + "\n").encode())
    p.stdin.flush()


def rpc(method, params):
    global seq
    seq += 1
    send(dict(id=seq, method=method, params=params))
    while True:
        b = p.stdout.readline()
        if not b:
            raise RuntimeError("Studio connection ended")
        msg = json.loads(b)
        if msg.get("id") == seq:
            if "error" in msg:
                raise RuntimeError(msg["error"])
            return msg["result"]


def call(name, **kwargs):
    r = rpc("tools/call", dict(name=name, arguments=kwargs))
    if r.get("isError"):
        raise RuntimeError(str(r)[:500])
    return next(
        (item for item in r["content"] if item["type"] == "image"), r["content"][0]
    )


rpc(
    "initialize",
    dict(
        protocolVersion="2025-03-26",
        capabilities={},
        clientInfo=dict(name="ClockCapture", version="1"),
    ),
)
send(dict(method="notifications/initialized"))
instances = json.loads(call("list_roblox_studios")["text"])["studios"]
chosen = [
    s["id"]
    for s in instances
    if str(s.get("placeId")) == os.environ.get("CLOCK_PLACE", "136397166602808")
    and s["mode"] == "Edit"
]
if len(chosen) != 1:
    raise RuntimeError("Expected exactly one matching place open for editing")
opts = dict(studio_id=chosen[0], datamodel_type="Edit")


def luau(code):
    return call("execute_luau", **opts, code=code)["text"]


def capture():
    r = call("screen_capture", **opts, capture_id="Clock_" + str(seq))
    if "data" not in r:
        raise RuntimeError(str(r)[:500])
    im = Image.open(io.BytesIO(base64.b64decode(r["data"]))).convert("RGB")
    w, h = im.size
    x = round((w - h * 9 / 16) / 2)
    if x < 0:
        raise ValueError("Viewport too narrow")
    return im.crop((x, 0, w - x, h))


LOAD = """-- Keep only this set under our named local folder. Never touch a different scene.
local prev=workspace:FindFirstChild("Clock75")
if prev then
 assert(prev:GetAttribute("Production")=="Clock75_v1","Name in use")
end
local folder=Instance.new('Folder');folder.Name="Clock75";folder:SetAttribute("Production","Clock75_v1")
local mod=Instance.new('ModuleScript');mod.Name='Film';mod.Source=[==[SOURCE]==];mod.Parent=folder;folder.Parent=workspace
local ok,controller=pcall(require,mod)
if not ok then folder:Destroy() error(controller) end
if prev then prev:Destroy() end
return controller.frame(0.29)"""


def pose(t):
    return luau(f"return require(workspace.Clock75.Film).frame({t:.7f})")


def sheet(images, path, n=5, w=210):
    h = round(w * 16 / 9)
    grid = Image.new("RGB", (n * w, ((len(images) + n - 1) // n) * (h + 20)), "#141722")
    for k, (t, im) in enumerate(images):
        x = k % n * w
        y = k // n * (h + 20)
        grid.paste(im.resize((w, h), Image.Resampling.LANCZOS), (x, y))
        ImageDraw.Draw(grid).text((x + 8, y + h + 2), f"{t:.2f}s", fill="white")
    grid.save(path, quality=95)


def base(name):
    f = ROOT / name
    if not f.exists():
        f = ROOT.parent / "red" / name
    if not f.exists():
        f = ROOT.parent / "film" / name
    s = f.read_text(encoding="utf-8-sig")
    if name == "stage.luau":
        s = s.replace(
            "local function report(t)",
            """local query=RaycastParams.new()
query.FilterType=Enum.RaycastFilterType.Include
query.FilterDescendantsInstances={cast}
local function report(t)""",
        ).replace(
            "then n+=1;largest=math.max(largest,h) end",
            """then
   local ray=workspace:Raycast(cam.CFrame.Position,a.head:GetPivot().Position-cam.CFrame.Position,query)
   if not ray or ray.Instance:IsDescendantOf(a.model) then n+=1;largest=math.max(largest,h) end
  end""",
        )
    return s


def source():
    src = (
        (ROOT.parent / "Opening.luau")
        .read_text(encoding="utf-8-sig")
        .split("return {frame=frame}")[0]
    )
    src = src.replace("local O=C(0,130,-300)", "local O=C(3200,130,-300)").replace(
        "local group=model(name,cast)", "local group=model(name,cast);a.model=group"
    )
    src = src.replace("table.insert(fireworks,a)", "table.insert(fireworks,a);return a")
    src = src.replace(
        "local function effects(t)", "local function effects(t,show)"
    ).replace("local e=t-a.time", "local e=(if a.show==show then t-a.time else -100)")
    src = src.replace("local function frame(t)", "local function opening(t)")
    src = adapt(src)
    assembled = (
        src
        + "\n"
        + "\n".join(
            adapt(base(s))
            for s in [
                "stage.luau",
                "school.luau",
                "palace.luau",
                "cosmos.luau",
                "finale.luau",
                "crowd.luau",
                "director.luau",
            ]
        )
    )
    phase = os.environ.get("CLOCK_PHASE", "complete")
    if phase == "opening":
        return assembled.split("-- Second act props.")[0] + """local function frame(v)
 reset(v);park()
 if v<4 then tongue(v) else party(v) end
 return stats(v)
end
return {frame=frame}"""
    if phase == "school":
        return (
            assembled.split("-- Timekeeper's gallery")[0] + """local function frame(v)
 reset(v);park();cup:PivotTo(at(305.8,3.01,1.18));glances:PivotTo(at(0,-54,0));mop:PivotTo(at(0,-45,0));bell:PivotTo(at(0,-45,0));brow:PivotTo(at(0,-45,0))
 if v<4 then tongue(v)
 elseif v<10.066 then party(v)
 elseif v<14.36 then school75.class(v)
 elseif v<18.9 then school75.bath(v)
 elseif v<22.94 then school75.hit(v)
 elseif v<28.05 then school75.office(v)
 else school75.office(v) end
 return stats(v)
end
return {frame=frame}"""
        )
    if phase != "complete":
        raise ValueError("Choose complete, opening, or school for CLOCK_PHASE")
    return assembled


def deploy():
    src = source()
    print("Live scene", len(src), luau(LOAD.replace("SOURCE", src))[:180], flush=True)


def stills(times):
    frames = []
    for t in times:
        print(t, pose(t)[:36], flush=True)
        time.sleep(0.04)
        frames.append((t, capture()))
    sheet(frames, OUT / "check.jpg", min(5, len(times)), 182)


def render(lo, hi):
    directory = OUT / "frames"
    directory.mkdir(exist_ok=True)
    begin = time.monotonic()
    pose(lo / 30)
    capture()
    time.sleep(1.5)
    capture()
    with (OUT / f"layout-{lo:04}.csv").open("w") as fp:
        for i in range(lo, hi):
            name = directory / f"{i:04}.png"
            for retry in range(5):
                try:
                    s = pose(i / 30)
                    if len(s.split(",")) < 5:
                        raise RuntimeError(s[:220])
                    im = capture()
                    if im.convert("L").getextrema()[1] < 62:
                        visible()
                        raise RuntimeError("Blank")
                    im.save(name, compress_level=1)
                    print(i, s, sep=",", file=fp, flush=True)
                    break
                except Exception:
                    if retry == 4:
                        raise
                    time.sleep(0.23)
            if i % 30 == 0:
                print(i, round(time.monotonic() - begin, 1), flush=True)


def scan():
    data = []
    for i in range(0, 2250, 25):
        s = luau(
            "local f=require(workspace.Clock75.Film).frame local tab={} for j=%d,%d do table.insert(tab,f(j/30)) end return table.concat(tab,';')"
            % (i, i + 24)
        )
        if s.count(";") != 24:
            raise RuntimeError(s[:250])
        data.extend(s.split(";"))
    (OUT / "check.csv").write_text("\n".join(data))


def play(start, end):
    print(luau("""local f=require(workspace.Clock75.Film).frame
 local t0=os.clock() local a,b=%s,%s
 repeat f(math.min(b,a+os.clock()-t0)) task.wait() until os.clock()-t0>=b-a
 return "Previewed" """ % (start, end)))


if __name__ == "__main__":
    action = sys.argv[1]
    old = luau("return settings().Rendering.EditQualityLevel.Name")
    try:
        if action in ("load", "check", "build"):
            deploy()
        if action in ("stills", "check", "render", "build"):
            luau("settings().Rendering.EditQualityLevel=Enum.QualityLevel.Level21")
        if action in ("check", "stills"):
            stills(list(map(float, sys.argv[2:])))
        if action in ("render", "build"):
            render(int(sys.argv[2]), int(sys.argv[3]))
        if action == "scan":
            scan()
        if action == "play":
            play(float(sys.argv[2]), float(sys.argv[3]))
    finally:
        if old.isalnum():
            luau(f"settings().Rendering.EditQualityLevel=Enum.QualityLevel.{old}")
        luau("workspace.CurrentCamera.CameraType=Enum.CameraType.Fixed")
        p.stdin.close()
