-- The crowd's goodbye, the accidental defense, and the final clock match
do
local evening=point(town,at(0,7,6),'FFE3B5',19)
local skyLamp=point(town,at(0,11,-9),'78BFFF',26)
local function night()
 L.ClockTime=18.57;L.OutdoorAmbient=RGB('898CB2');L.Ambient=RGB('6C6992')
 evening.Brightness=.95;skyLamp.Brightness=1.06
end
local board=model('Out of business')
for _,s in {-1,1} do part(board,'Plank',at(-9.02,2.96,-17.08)*rot(0,18,0)*rot(0,0,s*31),5.58,.59,.25,'AC6534') end
label(part(board,'Closed',at(-8.71,4.2,-16.82)*rot(0,18,-8),4.65,1.11,.26,navy),'CLOSED',cream)
local blaze=model('Shop blaze')
local flames={}
for j=1,42 do
 local p=part(blaze,'Flame',at(0,-30,0),1,1,1,({'FF8328','FF3405','FFAE14','FFCF2C'})[j%4+1],neon)
 p.CastShadow=false;table.insert(flames,p)
end
local fireLight=point(blaze,at(-7.8,5,-12),'FF681A',18)
local garage=model('Absolutely empty garage')
local gx=393
box(garage,'Driveway',gx,-.4,0,76,.8,48,'778597',Enum.Material.Concrete)
box(garage,'Back wall',gx,8,-9,38,21,1,'27364B')
for _,d in {-1,1} do
 box(garage,'Siding',gx+d*12.38,8,-2,10,17,6,'C46F49',Enum.Material.Brick)
 box(garage,'Trim',gx+d*7.5,6,1,.6,12,.7,cream)
 pane(garage,at(gx+d*10.85,6.5,1.16),4,6,'FFBF58')
end
box(garage,'Header',gx,12.65,-2,35,5.45,6,'AC583E',Enum.Material.Brick)
box(garage,'Trim',gx,10.03,1.22,21,.37,.45,cream)
box(garage,'Roof',gx,15.04,0,38,.61,7.4,navy)
label(box(garage,'Alibi',gx,11.9,1.24,11.49,2.28,.65,navy),'NOTHING HERE',gold)
local rolls={}
for i=1,10 do rolls[i]=box(garage,'Shutter',gx,i-.52,.66,14.67,.962,.31,'93AABE') end
local stash={}
for row=0,2 do
 for j=-6,6 do
  local rx=gx+j*1.04;local z=-1.31-row*1.81
  local p=rocket('Stockpile',({red,green,'148FFF','F27BA9'})[(j+row)%4+1])
  local position=V(rx,2.68+row*2.27+.46*sin(j*4),z)
  p:PivotTo(O*C(position));table.insert(stash,{p,position,rng:NextNumber(0,.63),rng:NextNumber(-6,6)})
 end
 box(garage,'Crate',gx,1.01+row*2.27,-.71-row*1.81,14.6,1.62,.37,'9E5E2F')
 for _,s in {-1,1} do box(garage,'Slat',gx,1.01+row*2.27+s*.61,-.455-row*1.81,14.6,.2,.28,'EBAD5B') end
end
local drivewayFill=point(garage,at(gx,6.2,9.6),'FFEACE',19)
drivewayFill.Brightness=1.14
local stashLight=point(garage,at(gx,6,1),'FFBA58',16)
local flare1=rocket('The first launch',gold)
local comet={}
for j=1,11 do comet[j]=ball(town,'Comet',at(0,-20,0),.28-j*.015,gold,neon) end
function film.street(t)
 local s=function(a,b)return smooth(t,a,b) end
 if t<42 then
  night()
  local hug=s(36.62,37.31)-s(38.72,39.39)
  local gasp=s(39.04,39.23)
  local joy=s(40.11,40.31)
  local track=s(38.14,40.13)
  local tilt=s(40.43,41.32)
  playActor(kid,0,0,0,-29*gasp,5*hug,-19*gasp,-6-13*joy,-13-66*hug-116*joy,8+67*hug+117*joy,joy>.35 and 'Cheer' or gasp>.45 and 'Yell' or 'Oops')
  for _,d in {-1,1} do
   local face=if joy>.35 then 'Cheer' elseif gasp>.51 then 'Yell' else 'Oops'
   playActor(d==1 and eric or seller,d*(4.28-1.93*hug),.15*math.abs(sin(hug*2*pi)),-1.18,-d*(16+22*hug)-23*gasp,d*9*hug,-14*gasp,-6-19*joy,-13-57*hug-112*joy,13+57*hug+112*joy,face,23*sin(hug*2*pi))
  end
  local heat=s(38.86,39.65)
  fireLight.Brightness=heat*(1.29+.21*sin(17*t))
  for j,p in flames do
   local f=(j*.347+t*(.73+.19*sin(j)))%1
   local v=-12+(j%12)*.65
   p.CFrame=at(v+.49*sin(j+4*t),1.64+f*(5.21+1.42*sin(j)),-13.63+.87*sin(j))*rot(28,j*12,45+t*56)
   local w=1.52*(1-.64*f)
   p.Size=V(w,w*1.43,w);p.Transparency=1-heat*(1-smooth(f,.55,1))*.83
  end
  local fly=s(40.23,41.44)
  local cf=at(-7.72+fly*2.33,3+fly*18,-12)
  flare1:PivotTo(t<40.13 and at(0,-30,0) or cf*rot(0,0,-6))
  for j,p in comet do p.CFrame=cf*C(0,-1.5-j*.24,0);p.Transparency=1-s(40.21,40.53)*(1-j/12) end
  camera(-1.41-4.53*track+1.63*sin((t-36.6)*1.21),6.71+1.05*track+4.62*tilt,15.62-12.65*track,-1.42*s(36.55,38.62)-6.25*track+1.86*tilt,4.16+1.08*track+12.6*tilt,-13.08*track,59)
 else
  night()
  local u=(t-42.83)/4.37
  local open=s(44.14,45.29)
  local joy=s(44.34,44.54)
  local look=s(43.64,43.85)-s(45.91,46.12)
  for j,p in rolls do
   local y=j-.52+open*10.45;p.CFrame=at(gx,y,.66);p.Transparency=y>10.3 and 1 or 0
  end
  stashLight.Brightness=.45*open
  for _,a in stash do
   local v=math.max(0,t-45.83-a[3])
   a[1]:PivotTo(O*C(a[2]+V(a[4]*v*v,19*v*v,7*v*v))*rot(9*v,0,-a[4]*2*v))
  end
  for _,d in {-1,1} do
   local a=d==1 and eric or kid
   playActor(a,gx+d*(2.06+2.03*open),hop(t,45.62,46.15,.7),3.7,-d*(14+19*look),-d*4,-d*21*look,-7-18*joy,-9-129*joy,5+120*joy,joy>.5 and 'Cheer' or 'Oops',19*sin(open*2*pi))
  end
  playActor(seller,gx,0,1.54,0,2,7,-11,-9-116*joy,9+116*joy,joy>.5 and 'Cheer' or 'Accuse')
  camera(gx-2.95+5.77*u,6.1+3.67*u,21.77+2.9*open,gx,5.98+2.67*s(46.2,47.19),0,61)
 end
 effects(t,8)
end
local setoff=65.92
local debris={}
for _,p in tower:GetChildren() do
 if p:IsA('BasePart') then
  local y=p.Position.Y-O.Y
  if y>=18.5 or p.Name=='Buttress' or p.Name=='Brickwork' then
   local face=y>=20 and y<=28 and p.Name~='Gilt ledge'
   table.insert(debris,{p,p.CFrame,face,rng:NextNumber(-18,18),rng:NextNumber(1,14),rng:NextNumber(-210,210)})
  end
 end
end
local newyear=model("Midnight")
local answer=paddle:Clone();answer.Name='The new rule';answer.Parent=newyear
for _,v in answer:GetDescendants() do if v:IsA('TextLabel') then v.Text='ERIC?' end end
local tail={}
for j=1,22 do tail[j]=ball(newyear,'Rocket trail',at(0,-12,0),.41-j*.011,j%2==0 and gold or cream,neon) end
local function fire(t,x,y,z,r,col)
 showBurst(9,t,x,y,z,r,col,26,.16,V(x,y-3,z))
end
fire(62.58,-7,14,-12,5.12,'FF3354')
fire(63.22,7,14.02,-10.25,4.32,'00DFFF')
fire(64.23,-6.1,11.55,-9.3,3.42,'FFBC00')
fire(setoff,1.72,24.85,-47,14,'FFC72D')
fire(66.17,-1.7,24,-40,10.38,'FF4825')
fire(66.49,3.19,21,-39,8.43,'19EBFF')
fire(67.09,-3,10.69,-12,3.92,'FF3F99')
fire(67.75,4,12,-10,5.29,'FECD21')
fire(68.39,-3,11.55,-9,4.37,'1BDDFF')
local function breakTower(t)
 local v=math.clamp(t-setoff,0,2.9)
 local pivot=at(1.74,24,-54)
 local flying=pivot*C(6.13*v,12*v-16*v*v,11*v)*rot(-17*v,25*v,-132*v)
 for _,a in debris do
  local p,cf,face,dx,dy,roll=unpack(a)
  if v==0 then
   if p.Name~="Hand" then p.CFrame=cf end
  elseif face then p.CFrame=flying*pivot:ToObjectSpace(cf)
  else p.CFrame=(cf+V(v*dx,v*dy-17*v*v,v*6))*rot(v*roll*.35,0,v*roll) end
 end
end
function film.rewindTown(t)
 evening.Brightness=0;skyLamp.Brightness=0;fireLight.Brightness=0
 for _,p in flames do p.Transparency=1 end
 for _,p in comet do p.Transparency=1 end
 for _,p in tail do p.Transparency=1 end
 flare1:PivotTo(at(0,-40,0));answer:PivotTo(at(0,-30,0))
 board:PivotTo(t>36.59 and t<41.32 and O or at(0,-30,0))
 breakTower(t)
end
function film.finale(t)
 night()
 local s=function(a,b)return smooth(t,a,b) end
 local down=s(61.94,63.46)
 local point=s(63.49,63.74)-s(64.52,64.93)
 local up=s(64.18,64.83)
 local hit=s(65.93,66.08)
 local watch=s(64.26,65)-s(66.62,66.96)
 local win=s(66.74,67.39)
 local punch=hop(t,65.94,66.34,1)
 local wink=s(67.37,67.59)
 local u=(t-61.8)/7.2
 playActor(kid,-1.91+.62*win,hop(t,66,66.51,.46),0,18,4*hit,4+16*watch,-7-24*watch,-15-61*hit,6+5*win,hit>.2 and 'Yell' or point>.4 and 'Oops' or 'Clean',17*punch,-17,-27-114*win)
 playActor(eric,2.04+1.07*win,0,-1.58,-16,-4*point,12-13*watch,-8-23*watch,-8-127*point,15+21*hit,wink>.4 and 'Smirk' or hit>.1 and 'Oops' or 'Smirk',0,-12,-23-102*up+91*hit)
 local start=at(4.02,5.23,-2.33).Position
 local function flight(v)
  return start:Lerp(at(1.74,24,-49.3).Position,v)+V(1.4*sin(v*pi),5.6*sin(v*pi),0)
 end
 local v=math.clamp((t-64.84)/1.08,0,1)
 local launch=eric.la:GetPivot()*C(0,-1.41,.49)
 local center=launch.Position:Lerp(flight(v),s(64.69,64.85))
 tucked:PivotTo(hit>0 and at(0,-45,0) or C(center)*rot(-7-56*v,0,-9+13*up))
 for j,p in tail do local k=v-j*.014
  if k>0 and t<setoff then p.CFrame=C(flight(k));p.Transparency=j/24 end
 end
 if win>.03 then
  answer:ScaleTo(.884*(.05+.95*win))
  answer:PivotTo(C((kid.la:GetPivot()*C(0,-1.42,.12)).Position)*rot(0,0,-22+29*win))
 end
 local rise=s(64.78,65.91)-s(66.35,67.32)
 local x=1.49+1.9*sin(u*5.6)*down
 camera(x,17.34-11.45*down+7.4*rise,-21.2+37.1*down-16.8*rise-4.2*win,
  1.72-1.66*down+1.67*rise,24-19.17*down+18.7*rise,-50+50*down-47*rise,52+9*down-6*rise,2.4*punch)
 effects(t,9)
end
end
