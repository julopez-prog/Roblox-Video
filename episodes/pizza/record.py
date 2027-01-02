"""StudioMCP capture driver. Match a single local filename, never by window order."""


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
        clientInfo=dict(name="GarageCapture", version="1"),
    ),
)
send(dict(method="notifications/initialized"))
instances = json.loads(call("list_roblox_studios")["text"])["studios"]
chosen = [
    s["id"]
    for s in instances
    if s.get("file") == "OneSecondOfPizza.rbxlx"
    and s["mode"] == "Edit"
]
if len(chosen) != 1:
    raise RuntimeError("Expected exactly one matching place open for editing")
opts = dict(studio_id=chosen[0], datamodel_type="Edit")


def luau(code):
    return call("execute_luau", **opts, code=code)["text"]


def capture():
    r = call("screen_capture", **opts, capture_id="Pit_" + str(seq))
    if "data" not in r:
        raise RuntimeError(str(r)[:500])
    im = Image.open(io.BytesIO(base64.b64decode(r["data"]))).convert("RGB")
    w, h = im.size
    x = round((w - h * 9 / 16) / 2)
    if x < 0:
        raise ValueError("Viewport too narrow")
    return im.crop((x, 0, w - x, h))


LOAD = """-- Keep only this set under our named local folder. Never touch a different scene.
local prev=workspace:FindFirstChild("OneSecondOfPizza")
if prev then
 assert(prev:GetAttribute("Production")=="OneSecondOfPizza_1","Name in use")
end
local folder=Instance.new('Folder');folder.Name="OneSecondOfPizza";folder:SetAttribute("Production","OneSecondOfPizza_1")
local mod=Instance.new('ModuleScript');mod.Name='Film';mod.Source=[==[SOURCE]==];mod.Parent=folder;folder.Parent=workspace
local ok,controller=pcall(require,mod)
if not ok then folder:Destroy() error(controller) end
if prev then prev:Destroy() end
return controller.frame(0)"""


def pose(t):
    return luau(f"return require(workspace.OneSecondOfPizza.Film).frame({t:.7f})")


def sheet(images, path, n=5, w=210):
    h = round(w * 16 / 9)
    grid = Image.new("RGB", (n * w, ((len(images) + n - 1) // n) * (h + 20)), "#141722")
    for k, (t, im) in enumerate(images):
        x = k % n * w
        y = k // n * (h + 20)
        grid.paste(im.resize((w, h), Image.Resampling.LANCZOS), (x, y))
        ImageDraw.Draw(grid).text((x + 8, y + h + 2), f"{t:.2f}s", fill="white")
    grid.save(path, quality=95)



def deploy():
    code='\n'.join((ROOT/f).read_text(encoding='utf-8-sig') for f in ['scene.luau','envelopes.luau','siblings.luau','captain.luau','engine.luau','counter.luau','direct.luau'])
    print(luau(LOAD.replace('SOURCE',code)),flush=True)

if __name__=='__main__':
    if 'load' in sys.argv: deploy()
    times=[float(x) for x in sys.argv[1:] if x!='load']
    samples=[]
    for t in times:
        print(t,pose(t),flush=True)
        time.sleep(.19)
        im=capture()
        im.save(OUT/f't{t:g}.jpg',quality=98)
        samples.append((t,im))
    if samples:sheet(samples,OUT/'still.jpg',min(5,len(samples)),235)
    luau('workspace.CurrentCamera.CameraType=Enum.CameraType.Fixed')
    p.stdin.close()
