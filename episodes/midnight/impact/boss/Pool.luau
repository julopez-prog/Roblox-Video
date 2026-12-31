-- Preallocate a single reusable ground effect. Y is normal to the target surface.
local Pool = {}
local C,V = CFrame.new,Vector3.new
local function node(folder,name,color,size,mat)
 local p=Instance.new("Part")
 p.Name=name
 p.Size=size
 p.Color=color
 p.Anchored=true
 p.CanCollide=false
 p.CanQuery=false
 p.CanTouch=false
 p.CastShadow=false
 p.Material=mat
 p.Transparency=1
 p.Parent=folder
 return p
end
function Pool.new(folder)
 local arcs,pebbles,puffs={},{},{}
 local anchor=node(folder,"Emitter root",Color3.new(1,1,1),V(.1,.1,.1),Enum.Material.SmoothPlastic)
 local light=Instance.new("PointLight")
 light.Range=23
 light.Color=Color3.fromRGB(255,79,45)
 light.Brightness=0
 light.Parent=anchor
 for i=1,28 do
  arcs[i]=node(folder,"Arc",Color3.fromRGB(255,42,23),V(1,.08,.15),Enum.Material.Neon)
  if i<=14 then
   pebbles[i]=node(folder,"Tile",Color3.fromRGB(134,119,106),V(.26,.23,.32),Enum.Material.Slate)
  end
  if i<=7 then
   local a=Instance.new("Attachment")
   a.CFrame=CFrame.Angles(0,i*math.pi*2/7,0)*C(0,-1.85,-2.5)
   a.Parent=anchor
   local p=Instance.new("ParticleEmitter")
   p.Enabled=false
   p.Rate=0
   p.Texture="rbxasset://textures/particles/smoke_main.dds"
   p.Color=ColorSequence.new(Color3.fromRGB(227,198,168))
   p.Lifetime=NumberRange.new(.31,.58)
   p.Speed=NumberRange.new(8,15)
   p.Drag=3
   p.EmissionDirection=Enum.NormalId.Front
   p.Acceleration=V(0,10,0)
   p.SpreadAngle=Vector2.new(26,12)
   p.Size=NumberSequence.new(1.4,3.5)
   p.Transparency=NumberSequence.new(.44,1)
   p.Parent=a
   puffs[i]=p
  end
 end
 local self={}
 function self:burst()
  for _,p in puffs do p:Emit(4) end
 end
 function self:draw(base,t,cue,wave,reduce)
  local e=t-.25
  local radius=e<0 and .1+3.1*cue or 3.2+9*wave
  anchor.CFrame=base*C(0,2,0)
  light.Brightness=not reduce and e>=0 and 5*math.exp(-17*e) or 0
  for i,p in arcs do
   p.Size=V(.228*radius,.07,.13)
   p.CFrame=base*CFrame.Angles(0,i*math.pi/14,0)*C(0,.055,-radius)
   p.Transparency=e<0 and .08 or wave
  end
  for i,p in pebbles do
   if e>=0 and e<.60 then
    local u=math.min(e/(.36+.07*(i%4)),1)
    p.Transparency=u^5
    p.CFrame=base*CFrame.Angles(0,i*math.pi/7,0)*C(0,.13+(5+i%4)*u*(1-u),-2.8-u*3)*CFrame.Angles(u*8,i,u*4)
   else p.Transparency=1 end
  end
 end
 function self:reset()
  for _,a in {arcs,pebbles} do for _,p in a do p.Transparency=1 end end
  for _,p in puffs do p:Clear() end
  light.Brightness=0
 end
 return self
end
return Pool
