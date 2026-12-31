"""Use the Studio serializer on a private clone of the authored folder only."""
from studio import luau, p, ROOT, base64
code="""local svc=game:GetService('SerializationService')
local m=workspace.WatchTheClock
assert(m:GetAttribute('Production')=='ClockOpening_v1')
local snapshot=m:Clone()
local street=snapshot:FindFirstChild('Clock Street')
assert(street)
street:SetAttribute('ClockSnapshot',true)
snapshot.Opening.Source=[=[-- Drop the baked preview only when the shot is first explicitly run.
local preview=script.Parent:FindFirstChild("Clock Street")
if preview and preview:GetAttribute("ClockSnapshot") then preview:Destroy() end
]=]..snapshot.Opening.Source
local b=svc:SerializeInstancesAsync({snapshot})
local check=svc:DeserializeInstancesAsync(b)[1]
assert(#check:GetDescendants()==#snapshot:GetDescendants() and check.Opening.Source==snapshot.Opening.Source)
check:Destroy()
snapshot:Destroy()
return buffer.tostring(game:GetService('EncodingService'):Base64Encode(b))"""
try:
 s=luau(code)
 print('Model base64 length',len(s))
 try:data=base64.b64decode(s,validate=True)
 except ValueError:
  print(s[:40],s[-55:]);raise
 assert data.startswith(b'<roblox!') and len(data)>10000
 (ROOT/'assets/WatchTheClock.rbxm').write_bytes(data)
 print(len(data))
finally:p.stdin.close()
