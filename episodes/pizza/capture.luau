-- A visual timecode in the left overscan. Never enters the portrait crop.
local folder=workspace.OneSecondOfPizza
local f=require(folder.Film).frame
local camera=workspace.CurrentCamera
local prior=folder:FindFirstChild("Capture strip")
if prior then prior:Destroy() end
local q=Instance.new("Part")
q.Name="Capture strip"
q.Anchored=true;q.CanQuery=false;q.CanCollide=false;q.Transparency=1;q.CastShadow=false
local canvas=Instance.new("SurfaceGui")
canvas.SizingMode=Enum.SurfaceGuiSizingMode.FixedSize
canvas.Face=Enum.NormalId.Back;canvas.AlwaysOnTop=true;canvas.LightInfluence=0;canvas.Brightness=1
canvas.CanvasSize=Vector2.new(40,800);canvas.Parent=q
local bits={}
for i=0,15 do
 local p=Instance.new('Frame')
 p.BorderSizePixel=0;p.Size=UDim2.fromOffset(40,50)
 p.Position=UDim2.fromOffset(0,50*i)
 p.BackgroundColor3=Color3.fromRGB(255,0,235)
 if i==15 then p.BackgroundColor3=Color3.fromRGB(0,255,229) end
 p.Parent=canvas;bits[i]=p
end
q.Parent=folder
local function sample(i)
 local value=f(i/60)
 local h=8*math.tan(math.rad(camera.FieldOfView*.5))
 q.Size=Vector3.new(.026*h,.64*h,.02)
 q.CFrame=camera.CFrame*CFrame.new(-.413*h,0,-4)
 for k=1,14 do
  local b=k==13 and (WAITS<9 and 1 or 0) or bit32.extract(i,k==14 and 12 or k-1,1)
  bits[k].BackgroundColor3=Color3.fromRGB(245*b,245*b,245*b)
 end
 return value
end
local list={FRAMELIST}
local rows={}
for k,i in list do
 local row=sample(i)
 table.insert(rows,i..','..row)
 for j=1,WAITS do
  if WAITS>=9 and j==WAITS-3 then bits[13].BackgroundColor3=Color3.fromRGB(245,245,245) end
  task.wait()
 end
end
return table.concat(rows,';')
