"""Use the Studio serializer on a private clone of the authored folder only."""

from record import luau, p, ROOT, base64

code = """local svc=game:GetService('SerializationService')
local m=workspace.OneSecondOfPizza
assert(m:GetAttribute('Production')=='OneSecondOfPizza_1')
local snapshot=m:Clone()
local scene=snapshot:FindFirstChild('Garage')
assert(scene)
scene:SetAttribute('Baked',true)
local b=svc:SerializeInstancesAsync({snapshot})
local check=svc:DeserializeInstancesAsync(b)[1]
assert(#check:GetDescendants()==#snapshot:GetDescendants() and check.Film.Source==snapshot.Film.Source)
check:Destroy()
snapshot:Destroy()
local data=buffer.tostring(game:GetService('EncodingService'):Base64Encode(b))
local temp=Instance.new('Folder')
temp.Name='PitExport_'..game:GetService('HttpService'):GenerateGUID(false)
for i=1,#data,60000 do local v=Instance.new('StringValue');v.Name='part'..i;v.Value=data:sub(i,i+59999);v.Parent=temp end
temp.Parent=game:GetService('ServerStorage')
return temp.Name..','..#data"""
try:
    luau(
        "require(workspace.OneSecondOfPizza.Film).frame(35.15);workspace.CurrentCamera.CameraType=Enum.CameraType.Fixed"
    )
    name, size = luau(code).split(",")
    assert name.startswith("PitExport_")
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
    (ROOT / "assets/OneSecondOfPizza.rbxm").write_bytes(data)
    print(len(data))
finally:
    p.stdin.close()
