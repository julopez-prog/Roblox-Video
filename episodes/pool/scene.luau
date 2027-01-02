-- Our Pool Set Sail | the stage origin is the seated pool floor.
local V,C,A,R=Vector3.new,CFrame.new,CFrame.Angles,Color3.fromRGB
local sin,cos,pi,sqrt,abs=math.sin,math.cos,math.pi,math.sqrt,math.abs
local function sat(v) return math.clamp(v,0,1) end
local function smooth(x) x=sat(x) return x*x*(3-2*x) end
local function ramp(t,a,b) return smooth((t-a)/(b-a)) end
local function mix(a,b,v) return a+(b-a)*v end
local function hex(c) return Color3.fromHex(c) end
local M=Enum.Material
local root=script.Parent
local old=root:FindFirstChild('Harbor')
if old and old:GetAttribute('Baked') then old:Destroy() end
local world=Instance.new('Model')
world.Name='Harbor';world.Parent=root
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
set('Harbor | back garden',O)
box('Grass','53AC58',0,-3.94,-7,120,.6,37,M.Grass)
box('Bay','10B5DB',0,-4.24,-62,240,.33,105,M.Glass)
for i=-23,23 do
 local x=i*2
 box('Painted picket','F6D79F',x,-.85,-10,1.945,5.4,.36,M.Wood)
 box('Cap','FFF1C4',x,1.85,-10,1.99,.16,.45)
 if i%4==0 then
 box('Post','FFEDBE',x,0,-9.88,.59,4.22,.46)
 for j=1,2 do dot('Shrub',j==1 and '117563' or '3EAC58',x+j*1.7,-.54,-8.5,5,rnd(4.2,6),3) end
 end
 if i%6==0 then
 local z=-19
 box('Palm trunk','B86B32',x,1.3,z,.91,10,.91,M.Wood,A(0,0,.09))
 for j=1,7 do dot('Palm leaf',j%2==0 and '21AB76' or '6DD23E',x+3*cos(j*2),6+sin(j*1.45),z+sin(j)*2,5.6,1.55,2.1,.58*sin(j*2.4)) end
 end
end
for j=0,6 do cyl('Light house',j%2==0 and 'FFF4DD' or 'F14D39',V(3,6.2-j*.47,6.2-j*.47),V(-8,-2+3*j,-37)) end
cyl('Gallery','1D4268',V(.55,5,5),V(-8,17.6,-37))
cyl('Lantern','FFCF50',V(2.2,2.83,2.83),V(-8,19,-37),nil,M.Neon)
cyl('Lantern roof','D33331',V(1,4,4),V(-8,20.5,-37))
for i=1,34 do dot('Cloud','FAFDFF',rnd(-64,64),rnd(10,24),-58,rnd(9,21),rnd(2,4),5) end
for j=-1,1,2 do
 box('Pergola','9F532B',j*10,3.8,-5.5,.56,16,.56,M.Wood)
 box('Leg','135779',j*6,-2.6,0,1,3,4)
end
local flags={}
local last
for i=-10,10 do
 local p=V(i,8.25+i*i*.023,-5.25)
 if last then beam('Line','693622',.05,last,p) end
 last=p
 if i%2==0 then
  local f=part('Bunting',({'FF5F49','FFD739','09BCDA','FCF7D7'})[1+(i/2)%4],V(.88,.88,.089),p-V(0,.47,0),M.SmoothPlastic,A(0,0,pi*.25))
  flags[#flags+1]={f,f.CFrame}
 end
end
set('Boathouse worktop',O)
for i=-5,4 do box('Oiled oak',i%2==0 and 'CB793E' or 'DB8D50',0,-1.13,i*.8,17,.5,.786,M.Wood) end
box('Apron','18547B',0,-1.98,0,16.8,1.27,7.6)
for _,x in {-5,0,5} do
 box('Drawer','2674A0',x,-1.99,3.85,4.83,1.05,.09)
 box('Handle','FFC757',x,-1.96,3.98,1.98,.16,.2,M.Metal)
end
box('Footing','113561',0,-.69,0,10.8,.42,4.55)
box('Brass rail','FFBA25',0,-.495,0,10.84,.089,4.59)
for _,s in {-1,1} do
 box('Clear bay wall','B9F9FF',5.15*s,1.59,0,.16,4.12,4.15,M.Glass).Transparency=.55
 box('Strut','1B5A7C',5.15*s,1.59,2,.18,4.12,.21)
 box('Rim cap','B5F7FF',5.15*s,3.66,0,.28,.17,4.28)
end
task.wait()
