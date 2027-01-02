-- One Second of Pizza | kitchen counter datum
local V,C,A,R=Vector3.new,CFrame.new,CFrame.Angles,Color3.fromRGB
local sin,cos,pi,sqrt,abs=math.sin,math.cos,math.pi,math.sqrt,math.abs
local function sat(v) return math.clamp(v,0,1) end
local function smooth(x) x=sat(x) return x*x*(3-2*x) end
local function ramp(t,a,b) return smooth((t-a)/(b-a)) end
local function mix(a,b,v) return a+(b-a)*v end
local function hex(c) return Color3.fromHex(c) end
local M=Enum.Material
local root=script.Parent
local old=root:FindFirstChild('Garage')
if old and old:GetAttribute('Baked') then old:Destroy() end
local world=Instance.new('Model')
world.Name='Garage';world.Parent=root
local rng=Random.new(713)
local function rnd(a,b) return rng:NextNumber(a,b) end
local O=V(0,800,0)
local origin=O
local group=world
local function set(name,offset)
 group=Instance.new('Model');group.Name=name;group.Parent=world;origin=offset
end
local function part(name,col,d,p,mat,rot,shape)
 local q=Instance.new('Part')
 q.Name=name;q.Anchored=true;q.CanCollide=false;q.CanTouch=false;q.CanQuery=false
 q.Size=d;q.Color=type(col)=='string' and hex(col) or col;q.Material=mat or M.SmoothPlastic
 if shape then q.Shape=shape end
 q.CFrame=C(origin+p)*(rot or CFrame.identity);q.Parent=group
 return q
end
local function ball(n,c,d,p,m) local q=part(n,c,d,p,m,nil,Enum.PartType.Ball);q.CastShadow=false;return q end
local function rod(q,a,b,w,h)
 q.Size=V(w,h or w,(b-a).Magnitude)
 q.CFrame=CFrame.lookAt((a+b)*.5,b)
end
local function beam(n,c,w,a,b,m)
 local q=part(n,c,V(1,1,1),a,m);rod(q,origin+a,origin+b,w);return q
end
local function cyl(n,c,d,p,rot,m) return part(n,c,d,p,m,rot or A(0,0,pi/2),Enum.PartType.Cylinder) end
local function pol(r,a,y) return V(r*cos(a),y,r*sin(a)) end
local L=game:GetService('Lighting')
L.ClockTime=13.5;L.GeographicLatitude=29;L.Brightness=2.5;L.Ambient=R(139,146,169)
L.OutdoorAmbient=R(154,169,179);L.EnvironmentDiffuseScale=.34;L.EnvironmentSpecularScale=.54
L.GlobalShadows=true;L.ExposureCompensation=-.12;L.FogColor=R(187,226,255);L.FogStart=415;L.FogEnd=1160
-- Cast. Rig pivots use the same positive-Z facing as the field camera.
local function ovalPart(n,c,d,p,m)
 local q=part(n,c,d,p,m)
 local mesh=Instance.new("SpecialMesh");mesh.MeshType=Enum.MeshType.Sphere;mesh.Parent=q;q.CastShadow=false
 return q
end
local function model(n,p)
 local m=Instance.new('Model');m.Name=n;m.Parent=p or group;m.WorldPivot=C(origin);return m
end

local function box(n,c,x,y,z,w,h,d,m,a) return part(n,c,V(w,h,d),V(x,y,z),m,a) end
local function dot(n,c,x,y,z,w,h,d,a) local b=ovalPart(n,c,V(w,h,d),V(x,y,z));if a then b.CFrame*=A(0,0,a) end;return b end
local function win(t,s,a,b,e) return ramp(t,s,a)*(1-ramp(t,b,e)) end
local function enter(n) local g=group;group=model(n,g);return group,g end
local Z=A(0,pi/2,0)
-- The pizza pit. Broad, bright shapes behind the tiny crank.
set('Pizzeria | street',O)
box('Floor','168C97',0,-3.4,-9,95,.45,48)
box('Wall','14536C',0,4,-10,75,25,.4)
for i=-10,10 do
 for j=0,5 do
  box('Brick',j%2==1 and '28647C' or '24657A',i*2+(j%2),j*.84-.36,-9.71,1.94,.791,.17)
 end
end
-- Framed pale sky through the garage door
box('Window','89D8ED',0,9,-9.63,17,9.6,.26)
for i=-7,7 do
 local h=rnd(1.1,3.31)
 box('Buildings',i%3==1 and '4CA0AB' or '62BCCC',i*1.23,4.5+h/2,-9.37,1.22,h,.161)
 for j=1,3 do box('Panes','BBEEF6',i*1.23+(j-2)*.32,4.5+h-.44,-9.25,.22,.39,.09) end
end
for i=-5,5 do
 box('Frame','0F3A56',i*3.8,8.5,-9.06,.18,9.2,.28)
end
for _,y in {4.54,8.78,11.21} do box('Frame','14324A',0,y,-9,25,.18,.3) end
for i=-15,15 do
 local c=i%2==0 and 'FF3A3B' or 'FFEFBC'
 box('Awning',c,i*1.38,10.39,-6.6,1.37,.25,4.54,M.Fabric,A(.35,0,0))
 box('Valance',c,i*1.38,9.23,-4.52,1.38,.84,.18)
 cyl('Round',c,V(.19,1.38,1.38),V(i*1.38,8.97,-4.51),Z)
end
for _,x in {-6.71,6.71} do
 box('Red post','BC2C27',x,2.7,-5.45,.47,15,.47)
 for j=1,5 do
  box('Band','FFD15F',x,j*2-2,-5.45,.54,.277,.54)
 end
end
for i=-14,14 do
 for j=1,2 do box('Checkerboard',(i+j)%2==0 and 'FDFAEC' or '13243F',i*.71,2.67+j*.71,-6.12,.717,.716,.12) end
end
local bulbs={}
for i=-6,6 do
 local x=i*1.09
 local y=7.792+x*x*.019
 beam('Cable','17304A',.05,V(x,y,-5),V(x+1.09,7.792+(x+1.09)^2*.019,-5))
 cyl('Fixture','243251',V(.21,.132,.132),V(x,y-.12,-5))
 bulbs[#bulbs+1]=ball('Lamp','FFE574',V(.203,.254,.203),V(x,y-.291,-5),M.Neon)
end
set('Kitchen | service counter',O)
for i=-4,6 do box('Counter',i%2==0 and 'D57E3D' or 'EAA152',0,-.588,i*.7,34,.55,.69,M.Wood) end
box('Trim','FCAD28',0,-.73,4.62,34,.18,.21)
box('Apron','C72030',0,-2.33,.1,34,3.14,8.73)
for i=-19,19 do
 for j=0,1 do box('Check',(i+j)%2==0 and 'FFF7CE' or 'D72C31',i*.69,-1.43-j*.69,4.501,.705,.705,.12) end
end
for _,k in {-1,1} do
 for j=0,6 do
  box('Takeout','FFDB98',k*(5.55+.08*sin(j)),.16+j*.47,-.87,2.67,.453,2.45)
  box('Box stripe','CF3538',k*(5.55+.08*sin(j)),.31+j*.47,-.87,2.7,.09,2.5)
  box('Box mark','F24B32',k*(5.55+.08*sin(j)),.091+j*.47,.391,.85,.17,.025)
 end
end
task.wait()
