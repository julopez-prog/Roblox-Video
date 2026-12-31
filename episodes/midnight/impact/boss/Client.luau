-- Start this module from a LocalScript once. No camera type switch or control lock.
local Players = game:GetService("Players")
local Gui = game:GetService("GuiService")
local Content = game:GetService("ContentProvider")
local Replicated = game:GetService("ReplicatedStorage")
local Run = game:GetService("RunService")
local Motion = require(script.Parent.Motion)
local Pool = require(script.Parent.Pool)
local Client = {}
local busy = false
local before, after = "TownImpactRestore", "TownImpactOffset"

function Client.start(template, beds, hits)
 assert(Run:IsClient() and not busy, "Start once per client")
 local remote=Replicated:WaitForChild("TownEntrance")
 assert(remote:IsA("RemoteEvent"))
 local assets={template.Slam,template.Idle}
 for _,a in hits do
  assert(a:IsA("AudioPlayer"), "Use wired one-shot AudioPlayers")
  table.insert(assets,a)
 end
 for _,b in beds do assert(b:IsA("AudioFader"), "Use dedicated bed faders") end
 -- Delay the ready handshake until both tracks and the one-shots are cached.
 local failed=false
 Content:PreloadAsync(assets,function(_,status)
  if status~=Enum.AssetFetchStatus.Success then failed=true end
 end)
 assert(not failed, "Check asset ownership and fetch status")
 local folder=Instance.new("Folder")
 folder.Name="Local boss presentation"
 folder.Parent=workspace
 local rig=template:Clone()
 rig.PrimaryPart.Anchored=true
 for _,p in rig:GetDescendants() do
  if p:IsA("BasePart") then p.CanCollide=false;p.CanQuery=false;p.CanTouch=false end
 end
 rig:PivotTo(CFrame.new(0,-5000,0))
 rig.Parent=folder
 local animator=assert(rig:FindFirstChildWhichIsA("Animator",true),"Need a jointed Animator rig")
 local slam=animator:LoadAnimation(rig.Slam)
 local idle=animator:LoadAnimation(rig.Idle)
 slam.Priority=Enum.AnimationPriority.Action4
 slam.Looped=false
 idle.Priority=Enum.AnimationPriority.Idle
 idle.Looped=true
 local pool=Pool.new(folder)
 local originals={}
 local last,base,t0=0,nil,0
 local contact,blend=false,false
 local previousCamera,clean,output
 local me=Players.LocalPlayer
 local function restore()
  -- Only undo a camera value still owned by this effect.
  if previousCamera and previousCamera.CFrame==output then previousCamera.CFrame=clean end
  previousCamera=nil
 end
 local function clear()
  Run:UnbindFromRenderStep(before)
  Run:UnbindFromRenderStep(after)
  restore()
  for f,value in originals do f.Volume=value end
  table.clear(originals)
  pool:reset()
  base=nil
 end
 local function update()
  local t=math.min(os.clock()-t0,1.20)
  local reduce=Gui.ReducedMotionEnabled or me:GetAttribute("ReducedMotion")==true
  local y,cue,wave,duck=Motion.pose(t)
  for f,value in originals do f.Volume=value*duck end
  rig:PivotTo(base*CFrame.new(0,y,0))
  pool:draw(base,t,cue,wave,reduce)
  if t>=.25 and not contact then
   contact=true
   pool:burst()
   for _,a in hits do a.TimePosition=0;a:Play() end
  end
  -- Freeze the pose only. If a render step is late, sample the correct point on the clip.
  if t<.85 then
   if slam.Length>0 then slam.TimePosition=math.min(slam.Length-.001,t<.25 and t or math.max(.25,t-.045)) end
  elseif not blend then
   blend=true
   idle:Play(.15)
   slam:Stop(.15)
  end
  local camera=workspace.CurrentCamera
  if camera and t>=.25 and t<.85 and not reduce then
   previousCamera=camera
   clean=camera.CFrame
   camera.CFrame=clean*Motion.offset(t,false)
   output=camera.CFrame
  end
  if t>=1.2 then clear() end
 end
 local function tickEffect()
  local ok,err=pcall(update)
  if not ok then clear();warn(err) end
 end
 local conn=remote.OnClientEvent:Connect(function(id,cf)
  if type(id)~="number" or id<=last or typeof(cf)~="CFrame" then return end
  if base then clear() end
  last,base,t0=id,cf,os.clock()
  contact,blend=false,false
  for _,f in beds do originals[f]=f.Volume end
  idle:Stop(0)
  slam:Play(0,1,0)
  Run:BindToRenderStep(before,Enum.RenderPriority.Camera.Value-1,restore)
  Run:BindToRenderStep(after,Enum.RenderPriority.Camera.Value+1,tickEffect)
  tickEffect()
 end)
 busy=true
 remote:FireServer("ready")
 return function()
  conn:Disconnect()
  clear()
  slam:Stop(0)
  idle:Stop(0)
  folder:Destroy()
  busy=false
 end
end
return Client
