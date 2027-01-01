-- Lake Berryessa | one stud represents a foot in the inlet and shaft.
local V,C,A,R=Vector3.new,CFrame.new,CFrame.Angles,Color3.fromRGB
local sin,cos,pi,sqrt,abs=math.sin,math.cos,math.pi,math.sqrt,math.abs
local function sat(v) return math.clamp(v,0,1) end
local function smooth(x) x=sat(x) return x*x*(3-2*x) end
local function ramp(t,a,b) return smooth((t-a)/(b-a)) end
local function mix(a,b,v) return a+(b-a)*v end
local function hex(c) return Color3.fromHex(c) end
local M=Enum.Material
local root=script.Parent
local old=root:FindFirstChild('Reservoir')
if old and old:GetAttribute('Baked') then old:Destroy() end
local world=Instance.new('Model')
world.Name='Reservoir';world.Parent=root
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
L.ClockTime=14.15;L.GeographicLatitude=29;L.Brightness=2.5;L.Ambient=R(110,129,157)
L.OutdoorAmbient=R(154,169,179);L.EnvironmentDiffuseScale=.34;L.EnvironmentSpecularScale=.54
L.GlobalShadows=true;L.ExposureCompensation=-.18;L.FogColor=R(187,226,255);L.FogStart=415;L.FogEnd=1160
local function tree(p,k)
 part('Pine trunk','765335',V(k*.6,3*k,.6*k),p+V(0,k,0),M.Wood)
 for n=1,3 do
  local w=(4.7-n*.78)*k
  part('Needles',({'155851','23745B','479457'})[n],V(w,2.1*k,w),p+V(0,(1.6+n*1.3)*k,0),M.Grass,A(0,n,0))
 end
end
set('Monticello | crest road and banks',O)
for j=-16,16 do
 local a=j*.054
 local p=V(455*sin(a),0,349-455*cos(a));local rot=A(0,-a,0)
 local function station(n,c,d,h,z,m)
  return part(n,c,d,p+rot:VectorToWorldSpace(V(0,h,z)),m,rot)
 end
 station('Arch wall','B9AC97',V(25.9,37,22),-4.5,0,M.Concrete)
 station('Coping','EADCC6',V(25.6,1.4,23),14.4,0,M.Concrete)
 station('Highway','475463',V(25.5,.4,18),15.15,0,M.Asphalt)
 station('Road stripe','F9D451',V(14,.15,.48),15.4,0)
 for _,z in {-10,10} do
  station('Guardrail','F6F1D8',V(25.6,.52,.57),18,z,M.Metal)
  for _,x in {-9,-3,3,9} do part('Picket','344450',V(.35,3,.41),p+rot:VectorToWorldSpace(V(x,16.5,z)),M.Metal,rot) end
 end
 station('Joint','968675',V(.32,16,1),6,11,M.Concrete)
 if j%4==0 then
  station('Lamp','364C5C',V(.65,13,.65),21,-9,M.Metal)
  station('Light','FFF4C2',V(.95,.64,3),27.5,-8,M.Neon)
 end
end
local asset=game:GetService('AssetService')
local function bake(mesh,n,base)
 local q=asset:CreateMeshPartAsync(Content.fromObject(mesh))
 q.Name=n;q.Anchored=true;q.CanCollide=false;q.DoubleSided=true;q.Color=Color3.new(1,1,1);q.CFrame=C(base);q.Parent=group
 return q
end
-- Continuous triangulated hills. Trees use the same samples as the ground.
local function ridge(x,z)
 local y=(-z-143)
 return math.min(1,y/80)*(18+90*(.54+math.noise(x/157,z/185,11.6))+.22*y)+9*math.noise(x/40,z/44,.4)
end
do
 local m=asset:CreateEditableMesh()
 local last,lcol={},{}
 for j=0,56 do
  local row,col={},{}
  for i=0,108 do
   local x=(i-54)*9;local z=-110-9*j
   local h=ridge(x,z);local p=V(x,h,z)
   row[i]=m:AddVertex(p);col[i]=m:AddColor(hex('385A2F'):Lerp(hex('D9B954'),sat(.54+math.noise(x/60,z/50,11)+rnd(-.12,.12))),1)
   if h>8 and j<38 and rnd(0,1)<.165 then tree(p-V(0,2,0),rnd(1,2.3)) end
   if h>1 and j<10 and rnd(0,1)<.24 then part('Scree','968472',V(11,10,8),p,M.Slate,A(.3,rnd(-2,2),.45)) end
   if i>0 and j>0 then
    m:SetFaceColors(m:AddTriangle(last[i-1],last[i],row[i]),{lcol[i-1],lcol[i],col[i]})
    m:SetFaceColors(m:AddTriangle(last[i-1],row[i],row[i-1]),{lcol[i-1],col[i],col[i-1]})
   end
  end
  last,lcol=row,col
 end
 bake(m,'Vaca Mountains',O)
end
local truck=Instance.new('Model');truck.Name='Scale truck';truck.Parent=group
do
 local g=group;group=truck
 part('Coachwork','F75C26',V(15,3,6),V(0,18,3))
 part('Windshield','193E53',V(7,2.6,5.7),V(1,20.6,3))
 part('Cab','FFC640',V(8,.7,6),V(1,22,3))
 for _,x in {-5,5} do cyl('Tyre','182433',V(6.5,3,3),V(x,16.86,3),A(0,pi/2,0)) end
 group=g;truck.WorldPivot=C(O+V(0,0,0))
end

for i=1,42 do
 local p=V((i%2==0 and -1 or 1)*rnd(156,230),0,rnd(-115,185))
 local h=rnd(16,53)
 part('Basalt','8D806B',V(56,h,49),p,M.Slate,A(rnd(-.3,.3),rnd(-1,1),.2))
 tree(p+V(0,h*.5-2,0),rnd(1.5,3))
end
-- A single continuous bellmouth surface. Turbulent white water converges on a dark throat.
set('Glory Hole | converging flow',O)
local asset=game:GetService('AssetService')
local mesh=asset:CreateEditableMesh()
local N=144
local rings,cols={},{}
local radii={-1,14,14.2,14.6,15,15.5,16,17,18,19,20,21,22,23,24,25,26,27,28,29,30,31,32,33,34,35,36,37,38,39,40,42,44,46,48,50,53,56,59,62,65,68,72,76,81,86,92,98,107,116,125,136,148,164,182,211,260,343,550}
local function elev(r) return r<14.1 and -85 or (r>=36 and 3-1.45*(36/r)^3 or 1.55+11*math.log(math.max(.001,(r-14)/22))) end
local palette={{0,'020F24'},{14,'021022'},{15,'073355'},{17,'126986'},{19,'4E9FB5'},{23,'C1E9ED'},{29,'F1FCFC'},{33,'C6F8FA'},{36,'75E0E8'},{40,'24BECF'},{50,'0D9FB9'},{76,'067DA0'},{145,'105F82'},{550,'186387'}}
local function shade(r)
 for j=2,#palette do local a,b=palette[j-1],palette[j];if r<=b[1] then return hex(a[2]):Lerp(hex(b[2]),sat((r-a[1])/(b[1]-a[1]))) end end
 return hex('114466')
end
for j,r in radii do
 rings[j]={};cols[j]={}
 for i=1,N do
  local a=2*pi*i/N
  local streak=sin(31*a+.04*r)*.31+.18*sin(67*a)+.35*sin(14*a+r*.042)+rnd(-.23,.23)
  local h=elev(r)+math.min(1,r/25)*(r<38 and .78*streak or rnd(-.46,.46))
  rings[j][i]=mesh:AddVertex(pol(math.max(0,r),a,h))
  local c=shade(r)
  c=c:Lerp(streak>0 and hex('EEFFFF') or hex('034567'),abs(streak)*(r<36 and .5 or .22))
  cols[j][i]=mesh:AddColor(c,1)
 end
end
for j=2,#radii do
 for i=1,N do
  local k=i%N+1
  local a,b,c,d=rings[j-1][i],rings[j-1][k],rings[j][k],rings[j][i]
  local e,f,g,h=cols[j-1][i],cols[j-1][k],cols[j][k],cols[j][i]
  if j>2 then mesh:SetFaceColors(mesh:AddTriangle(a,b,c),{e,f,g}) end
  mesh:SetFaceColors(mesh:AddTriangle(a,c,d),{e,g,h})
 end
end
local lake=asset:CreateMeshPartAsync(Content.fromObject(mesh))
lake.Anchored=true;lake.CanCollide=false;lake.DoubleSided=true;lake.Color=R(183,197,198)
lake.CFrame=C(O);lake.Material=M.SmoothPlastic;lake.Name='Moving spillway skin';lake.Parent=group
local flow={}
for i=1,850 do
 local foam=i<=580
 local q=part(foam and 'Streamline' or 'Glint',i%4==0 and '86ECF5' or 'E2FFFF',V(.2,.2,.6),V(0,0,0),M.SmoothPlastic)
 q.CastShadow=false;q.Transparency=rnd(.07,.51)
 flow[i]={q,rnd(0,2*pi),rnd(0,1),rnd(.08,.44),rnd(.45,3.8),rnd(.75,1.3),rnd(38,143)}
end
local buoys={}
for i=1,19 do
 local a=pi*.04+pi*.92*(i-1)/18;local p=pol(68,a,3.46)
 local q=ball('Safety float',i%2==0 and 'F74B23' or 'FFAB23',V(2.4,2.4,2.4),p)
 buoys[i]={q,p}
 if i>1 then beam('Safety boom','F9D769',.28,buoys[i-1][2],p) end
end
local rim={}
for i=1,96 do
 local a=i*pi/48
 local q=beam('Highlighted rim','FFDB34',.61,pol(36,a,2.63),pol(36,a+pi/48,2.63),M.Neon)
 rim[i]=q
end
local function animateLake(t)
 local a=(t-4)*.047
 truck:PivotTo(C(O+V(455*sin(a),0,349-455*cos(a)))*A(0,-a,0))
 for i,item in flow do
  local q,a,seed,w,len,speed,r=unpack(item)
  if i<=580 then
   -- Equal time along a radial approach, then gravity accelerates the sheet down the bell.
   local u=(seed+t*speed*.392)%1
   local function loc(v)
    local radius= v<.55 and sqrt(36^2+((.55-v)/.55)*1260) or 14+22*math.exp(-((v-.55)*5+(v-.55)^2*15)/1.9)
    return O+pol(radius,a+.01*sin(a*12+v*2),elev(radius)+.36+.27*sin(a*15+v*8))
   end
   local b=loc(u);local c=loc(u+.012*len)
   rod(q,b,c,w*(1-.5*u),w*.72)
   q.Transparency=.18+.82*math.max(1-sat(u*6),sat((u-.78)*4.65))
  else
   local g=.5+.5*sin(13*seed+speed*t*3.2)
   q.Size=V(len*g+.04,.09,w);q.CFrame=C(O+pol(r-sin(t*.75+seed),a,elev(r)+.35+.18*g))*A(0,.24*sin(a),0)
   q.Transparency=1-.72*g
  end
 end
 for i,b in buoys do b[1].Position=O+b[2]+V(0,.26*sin(t*3+i),0) end
 for i,q in rim do q.Transparency=1-sat((t-.61)*3-i/96*1.02)*(1-ramp(t,2.28,2.7)) end
end
