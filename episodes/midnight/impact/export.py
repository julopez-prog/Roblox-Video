"""Use the Studio serializer on a private clone of the authored folder only."""

from record import luau, p, ROOT, base64

code = """local svc=game:GetService('SerializationService')
local m=workspace.ClockImpact
assert(m:GetAttribute('Production')=='ClockImpact_v1')
local snapshot=m:Clone()
local street=snapshot:FindFirstChild('Clock Street')
assert(street)
street:SetAttribute('ClockSnapshot',true)
snapshot.Film.Source=[=[-- Drop the baked preview only when the shot is first explicitly run.
local preview=script.Parent:FindFirstChild("Clock Street")
if preview and preview:GetAttribute("ClockSnapshot") then preview:Destroy() end
]=]..snapshot.Film.Source
local b=svc:SerializeInstancesAsync({snapshot})
local check=svc:DeserializeInstancesAsync(b)[1]
assert(#check:GetDescendants()==#snapshot:GetDescendants() and check.Film.Source==snapshot.Film.Source)
check:Destroy()
snapshot:Destroy()
local data=buffer.tostring(game:GetService('EncodingService'):Base64Encode(b))
local temp=Instance.new('Folder')
temp.Name='ClockExport_'..game:GetService('HttpService'):GenerateGUID(false)
for i=1,#data,60000 do local v=Instance.new('StringValue');v.Name='part'..i;v.Value=data:sub(i,i+59999);v.Parent=temp end
temp.Parent=game:GetService('ServerStorage')
return temp.Name..','..#data"""
try:
    luau(
        "require(workspace.ClockImpact.Film).frame(6.42);workspace.CurrentCamera.CameraType=Enum.CameraType.Fixed"
    )
    name, size = luau(code).split(",")
    assert name.startswith("ClockExport_")
    temp = f"game:GetService('ServerStorage'):FindFirstChild('{name}')"
    try:
        s = "".join(
            luau("return " + temp + ".part" + str(i) + ".Value")
            for i in range(1, int(size) + 1, 60000)
        )
        assert len(s) == int(size)
    finally:
        luau(temp + ":Destroy()")
    data = base64.b64decode(s, validate=True)
    assert data.startswith(b"<roblox!") and len(data) > 10000
    (ROOT / "assets/ClockImpact.rbxm").write_bytes(data)
    print(len(data))
finally:
    p.stdin.close()
