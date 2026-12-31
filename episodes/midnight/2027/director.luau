-- Clock75. Camera coordinates and set pieces are relative to the new stage.
local function glide(t,a,b) return math.clamp((t-a)/(b-a),0,1) end
local function move(a,b,f)
 cam.CFrame=a:Lerp(b,f)
 cam.Focus=cam.CFrame*C(0,0,-9)
end
local function focus(a,u,x,y,z)
 local q=a.head:GetPivot().Position
 local target=q+V(0,-.21,0)
 move(cam.CFrame,CFrame.lookAt(q+V(x or .27,y or .52,z or 3.7),target),u)
end
local function reset(v)
 normalDay();resetCast();film.mask=nil
 film.rewindTown(0); clock(0)
end
local function spin(theta)
 for _,h in hands do h[1].CFrame=h[2]*rot(0,0,theta*(h[3]==1 and 1/12 or 1))*C(0,h[4]*.5-.16,0) end
end
local pod=model("Tongue • pocket of the world")
local orange='FF751C'
local acid='F8678A'
local function ellipsoid(m,n,cf,w,h,d,col)
 local p=part(m,n,cf,w,h,d,col)
 local sh=Instance.new('SpecialMesh');sh.MeshType=Enum.MeshType.Sphere;sh.Parent=p
 return p
end
local shoe=model('Your left sneaker')
box(shoe,'Upper',0,.33,0,1.82,.82,3.07,'D33741')
box(shoe,'Sole',0,-.12,0,1.89,.27,3.15,white)
box(shoe,'Toe',0,.37,-1.24,1.87,.67,.66,cream)
box(shoe,'Sock',0,.92,1.14,1.17,.56,.8,'FFF1CB')
box(shoe,'Cuff',0,1.19,1.69,1.52,.72,1.05,'507DC8')
part(shoe,'Jeans',at(0,1.21,4.52)*rot(-8,0,0),1.34,.89,5.12,'203967')
for j=0,3 do box(shoe,'Lace',0,.8,-.82+.41*j,1.29,.11,.19,white) end
local nodules={}
for j=1,79 do
 local x=10*sin(j*6.85);local z=-9+(j*2.351)%18
 local p=ellipsoid(pod,'Taste bud',at(515+x,-.03,z),.64,.21,.58,j%2==0 and 'EA6078' or 'FB8A97')
 if math.abs(x)<1.7 and z>3 then p.Transparency=1 end
 nodules[j]=p
end
ellipsoid(pod,'Tongue',at(515,-2.91,0),54,6,59,'F67890')
ellipsoid(pod,'Palate',at(515,1,-18),69,44,12,'59152F')
for _,k in {-1,1} do for j=-7,7 do
 local x=j*2.22
 ellipsoid(pod,'Molar',at(515+x,4+k*(21-.026*x*x),-10+.037*x*x),2.38,9,3,'FFE1B3')
end end
for i=1,38 do
 local x=sin(i*13)*6;local z=i*.41-8
 ellipsoid(pod,'Papilla',at(515+x,-.06,z),.33,.34,.33,'DB4666')
end
local glow=point(pod,at(515,6,5),'FFA9A5',24)
local function tongue(t)
 local u=smooth(t,.62,1.64)
 local w=smooth(t,2.18,3.42)
 local x=515
 local bump=hop(t,3.19,3.79,.48)
 glow.Brightness=.6+.26*sin(t*5)
 playActor(kid,x-1.7*u,0,0,7+20*u,-4,3,-4+35*w,-15-68*u,6+34*w,t<.18 and 'Oops' or 'Yell',0,-34,-12-44*u)
 shoe:PivotTo(at(515+.38*w,.37+bump,4.32)*rot(-13*bump,8,4))
 for i,p in nodules do local a=p.Position;p.Position=V(a.X,O.Y-.02+.22*sin(i+t*6)*w,a.Z) end
 camera(x+.08+.69*u,5.03+3.73*u,3.78+6.69*u,x+.09-.59*u,4.64-1.44*u-1.29*w,.4+3.47*w,54+11*u,-4+4*u+2*bump)
 effects(t,12)
end
clean(eric.head,{'Band','Headband'})
part(eric.head,"Tangerine",at(0,.97,0)*rot(0,0,83),.51,2.09,2.09,orange,nil,'Cylinder')
part(eric.head,'Bill',at(.27,.78,.95)*rot(-6,11,6),1.94,.14,.93,orange)
disk(eric.head,"E",at(0,1,1.046),.28,.06,cream)
local secret=rocket("Eric's striped giant",orange)
secret:ScaleTo(1.78)
local hand=model("Your wave")
box(hand,"Sleeve",0,-2,0,1.24,2.81,1.26,'2358C4')
box(hand,"Cuff",0,-.69,0,1.3,.32,1.31,cream)
box(hand,"Palm",0,0,0,1.09,1.08,1.04,'FFBF58')
local colors75={'FF4058','8BDAFF','FFD846','EA68FF','14FFAB'}
for j=1,13 do
 local x=(j%2==1 and -1 or 1)*(1.18+(j*2.81)%5.3)
 showBurst(15,8.08+(j-1)*.172,x,8.6+(j*1.83)%8,-6-j%3*2,2.5+j%3,colors75[1+j%5],17,.68,V(x,1.5,-7))
end
local function party(t)
 local w=hop(t,7.38,7.82,1)
 local f=smooth(t,4.54,5.64)
 local close=smooth(t,5.67,7.31)-smooth(t,7.55,8.4)
 local reach=smooth(t,7.03,7.42)-smooth(t,7.44,7.84)
 local lift=smooth(t,7.71,8.95)
 local joy=smooth(t,7.76,7.95)
 local phase=glide(t,7.98,10.45)
 spin((1-smooth(t,4,5.32))*650)
 playActor(eric,1.14+w*.21,hop(t,7.46,7.96,.42),0,-8,-16*w,2+25*w,-4-20*lift,-116-35*sin(t*11),18,w>.08 and 'Oops' or joy>.7 and 'Cheer' or 'Smirk',0,-11,-27)
 playActor(kid,-3.53,hop(t,8.08,8.72,.55),-2.8,22,4,8,-10-13*lift,-32-98*joy,50+83*joy,'Clean')
 secret:PivotTo(at(3.42,2.61,-.08)*rot(0,0,-9))
 film.people(5.8+glide(t,4.2,10.4)*2.69)
 local a=CFrame.lookAt(at(1,24,-34).Position,at(1.74,24,-50).Position)
 local b=CFrame.lookAt(at(-.95+2.09*close+phase*3.9,6.57-1.58*close+phase*3.2,16.8-11.78*close-4.4*phase).Position,at(-.21+close*1.37,3.89+.77*close+lift*5.8,-.4-lift*6).Position)
 move(a,b,f);cam.FieldOfView=54+9*f-8*close;cam.CFrame*=rot(0,0,w*5)
 if t>7 and t<7.85 then hand:PivotTo(at(3.61-1.62*reach,2.15+2.49*reach,2.61-1.46*reach)*rot(-10,0,54)) end
 effects(t,15)
end
local function park()
 hand:PivotTo(at(0,-45,0));secret:PivotTo(at(0,-45,0))
end
local function stats(t)
 local z=0
 if film.mask then
  local q,visible=cam:WorldToViewportPoint(film.mask)
  if visible then z=10.64/(2*q.Z*math.tan(rad(cam.FieldOfView*.5))) end
 end
 return report(t)..','..z
end
film.space(29.4);film.school(10.2);film.office(20.1);film.street(43.5)
-- Second act props. Each cue is deterministic, including debris trajectories.
local james=newcast(3,'James • custodian','EDA45E','32AE49','124B43','563220')
clean(james.torso,{'Staff','Apron','Apron strap'})
box(james.torso,'Overall',0,-.16,.55,1.63,1.28,.1,'116345')
label(box(james.torso,'Badge',.28,.09,.62,.93,.36,.07,white),'JAMES',green)
local mop=model("James's best friend")
box(mop,'Handle',0,0,0,.19,7,.19,'A25E32')
box(mop,'Head',0,3.38,0,1.61,.35,.5,'138756')
for i=-6,6 do
 part(mop,'Yarn',at(i*.145,3.14,.19*sin(i))*rot(0,0,-i*4),.138,1.28+.37*sin(i*4),.26,i%2==0 and 'D3E9ED' or white)
end
local aria=newcast(2,'Aria • timekeeper','CC7951','FFCA18','62438F','34233E')
clean(aria.head,{'Cup','Ear defender','Band','Headband'})
clean(aria.torso,{'Vest','Patch','Zip'})
part(aria.torso,'Baldric',at(0,0,.58)*rot(0,0,-40),.38,2.28,.13,'592589')
ball(aria.head,'Bun',at(.54,1.04,-.19),1.38,'34233E')
for _,i in {19,-44} do part(aria.head,'Clock pins',at(.47,1.14,.26)*rot(0,0,i)*C(0,.36,0),.113,1.31,.12,gold) end
disk(aria.head,'Brooch',at(.51,1.19,.48),.41,.13,'FFC92D')
local bell=model('Midnight bell')
box(bell,'Grip',0,0,0,.24,1.6,.27,navy)
for i=0,7 do local d=1.01+i^2*.013
 part(bell,'Brass',at(0,-.29-i*.14,0)*rot(0,0,90),.17,d,d,i==6 and orange or 'FFCD30',metal,'Cylinder')
end
ball(bell,'Clapper',at(0,-1.38,0),.49,'813D28')
local cup=model("World's best president")
part(cup,'Coffee',at(0,.78,0)*rot(0,0,90),1.55,1.57,1.57,cream,nil,'Cylinder')
part(cup,'Coffee surface',at(0,1.56,0)*rot(0,0,90),.08,1.42,1.42,'483026',nil,'Cylinder')
for j=0,12 do local a=j*pi/12;ball(cup,'Loop',at(.66+.5*sin(a),.79+.41*cos(a),0),.2,cream) end
label(box(cup,'Motto',0,.86,.771,1.23,.62,.1,cream),'#1',navy)
part(film.prez.torso,'Sash',at(.27,0,.63)*rot(0,0,-37),.41,2.24,.1,'A368FF')
disk(film.prez.torso,'Seal',at(.58,.36,.74),.46,.12,gold)
local brow=model("Last eyebrow")
part(brow,'Brow',at(0,0,0)*rot(0,0,12),1.2,.28,.1,ink)
local stars={}
local tile=model("Blown ceiling")
local shards={}
for i=-4,4 do for j=-2,2 do
 local p=box(tile,'Tile',142+2.36*i,12.92,j*2.4-1,2.33,.18,2.36,'FFF5E1')
 table.insert(shards,{p,p.CFrame,i*2+rng:NextNumber(-3,3),rng:NextNumber(4,16),j*2.85-3,rng:NextNumber(-270,270)})
end end
for i=1,10 do
 local s=model("Star "..i)
 for j=1,5 do part(s,'Point',O*rot(0,0,72*j)*C(0,.29,0)*rot(0,0,45),.43,.43,.17,'FFD348',neon) end
 disk(s,'Heart',O,.58,.22,'FFE260',neon)
 stars[i]=s
end
for j=1,11 do
 local x=142+(j%2==0 and -1 or 1)*(1.6+j%4)
 showBurst(1,8.59+j*.218,x,8+sin(j)*2,-1,2.57,colors75[j%5+1],14,.42,V(x,2.67,2))
end
showBurst(1,9.53,142,9.2,-.5,6.2,'FFAF28',42,.31,V(142,1.8,0))
local rack=model('Twelve launchers')
local tubes={}
for side=-1,1,2 do
 local a=213+side*4.61
 box(rack,'Mirror frame',a,5,-7.51,5.9,5.96,.21,white)
 box(rack,'Mirror',a,5,-7.36,5.67,5.77,.2,'83CCED',Enum.Material.Glass)
 for j=0,5 do
  local x=213+side*(2.16+j*1.01)
  local y=2.72+.43*(j%3)
  local r=rocket('Striped volley',colors75[1+j%5]);local twin=r:Clone();twin.Name='Reflection';twin.Parent=set
  r:PivotTo(at(0,-78,0));twin:PivotTo(at(0,-78,0))
  local p=box(rack,'Tube',x,y-1.82,-2,.91,y,.94,'22326C')
  label(box(rack,'Number',x,y-.85,-1.49,.84,.67,.1,orange),tostring(j+(side==1 and 7 or 1)),white)
  table.insert(tubes,{r,twin,x,y,side})
  showBurst(2,12.67+.06*j,x*.97+6.39,7.84+1.13*(j%3),-1,1.64+1.5*(j%2),colors75[j%5+1],15,.48,V(x,y,-2))
 end
end
local school75={}
function school75.class(t)
 local u=if t<12 then 8.5+.97*glide(t,10.066,12) else 9.47+2.16*glide(t,12,14.3)
 film.school(u);film.people(u)
 local v=math.max(0,t-12.01)
 for _,k in shards do
  local p,c,x,y,z,r=unpack(k)
  local d=math.max(0,v-math.abs(x)*.012)
  p.CFrame=(c+V(x*d,math.max(-12.73,y*d-15.9*d*d),z*d))*rot(d*r,d*45,r*d*.8)
  p.Transparency=d>.25 and smooth(d,.37,1.18) or 0
 end
 local open=smooth(v,0,.6)
 for i,s in stars do
  local x=(i-5.5)*1.19
  local go=smooth(t,13.9,14.36)
  local cf=at(142+1.97*go+x*open*(1-go),9.8+open*(1.31+1.41*cos(x*.46))-1.23*go,.55+20.2*go)*rot(0,0,10*sin(i+t*4))
  s:PivotTo(v>0 and cf or at(142,-20,0))
 end
 local a=glide(t,10.066,14.36);local j=hop(t,12.06,12.42,.75)
 camera(140+4.1*a,10.75-1.1*a+j,26-5*a,142,5.27+1.79*smooth(t,11.74,12.7),-1,61,j*4)
 if t<12.56 then film.score:PivotTo(at(142,-55,0)) else
  local lift=smooth(t,12.56,12.82)
  film.score:PivotTo(at(145,6.5+1.25*lift,-2.75)*rot(0,0,12-17*lift))
 end
end
function school75.bath(t)
 local u=11.65+2.84*glide(t,14.36,18.9)
 film.school(u)
 local v=glide(t,15.43,15.98)
 for _,a in tubes do
  local r,q,x,y,k=unpack(a)
  r:PivotTo(at(x+k*v,y+16*v*v,-2)*rot(0,0,-k*5))
  q:PivotTo(at(x+k*v+k*.48,2.6+y+16*v*v,-7)*rot(0,0,-k*5))
 end
 local a=smooth(t,15.96,17.08)
 local h=hop(t,17.31,17.83,.38)
 playActor(james,217.89-2*a,h,3.1,-19,4-8*h,10,-6-11*h,-28-147*h,25,'Yell',0,-40,-55)
 mop:PivotTo(at(219-1.83*a,4.05+h*2,3.85)*rot(0,0,6-14*a))
 local v=glide(t,16,19)
 camera(213+5.95*v,6.5-.72*v,25.1-11.2*a-4.99*v,213+2.9*a,4.08+.59*a,0+3*a,58,-3*h)
 local p=shards[1][1]
 p.CFrame=mop:GetPivot()*C(0,3.92+12*(1-smooth(t,16.58,17.57)),0)*rot(8,0,-8)
 p.Transparency=0
end
local glances=model('Rocket eyes')
for _,k in {-1,1} do
 disk(glances,'White',at(k*.147,.69,.319),.245,.09,white)
 disk(glances,'Pupil',at(k*.147-.045,.7,.389),.118,.07,ink)
end
function school75.hit(t)
 local u=14.52+4.96*glide(t,18.9,22.95)
 if t<19.03 then u=15.59+glide(t,18.9,19.03)*.33
 else u=15.92+3.54*glide(t,19.03,22.95) end
 film.school(u);film.people(u)
 glances:PivotTo(tucked:GetPivot())
 local look=smooth(t,19.49,19.86)-smooth(t,20.96,21.16)
 kid.head:PivotTo(kid.head:GetPivot()*rot(0,104*look,0))
 local aim=smooth(t,19.81,20.25)-smooth(t,20.57,21.02)
 local b=CFrame.lookAt(at(-1.8,9,-2).Position,at(1.74,23,-50).Position)
 move(cam.CFrame,b,aim)
 focus(kid,smooth(t,22.26,22.51),.2,.5,3.9)
end
function school75.office(t)
 local d=t>=34 and t<38
 local final=t>=54
 local u=if d then 33.02+3.57*glide(t,34.18,37.88) elseif final then 54.61+2.47*glide(t,54.7,58.37) else 19.51+6.07*glide(t,23.72,28.05)
 film.office(u)
 local a=film.prez
 local shock=hop(t,24.4,25.25,1)
 if not d and not final then
  local jerk=smooth(t,24.37,24.56)
  if t<25.62 then
   playActor(a,302.66,.53+shock,-2.21,0,9*shock,-12-31*jerk,19-22*jerk,-23-126*shock,8+112*shock,jerk>.31 and 'Yell' or 'Smirk',0,-32,-125+61*glide(t,22.94,24.36))
   film.pen:PivotTo(at(0,-90,0))
  end
  local f=smooth(t,23.57,24.29)
  local q=CFrame.lookAt(at(305.4,6.63,5.31).Position,at(304.02,4.47,-.71).Position)
  move(q,cam.CFrame,f)
  local g=smooth(t,24.36,25.05)
  brow:PivotTo(kid.head:GetPivot():Lerp(at(301.07,3.12,.12)*rot(-90,0,0),g)*C(0,1.28*sin(g*pi),.76*(1-g)))
  focus(kid,smooth(t,25,25.23)-smooth(t,25.91,26.16),1,.44,3.99)
  focus(a,smooth(t,26,26.3)-smooth(t,26.66,26.91),.3,.29,4.1)
 end
 local hide=if d then 1 elseif final then 1-smooth(t,55.28,56.07) else smooth(t,27.32,27.99)
 cup:PivotTo(at(305.99-1.81*hide,3.01+hop(t,55.28,56.22,2.36),1.19)*rot(0,0,-21*hop(t,55.35,56.01,1)))
 if t<24.49 then a.la:PivotTo(at(304.16,4.52+.73*(1-glide(t,22.93,24.41)),-2.01)*rot(-90,0,0)) end
 if final then focus(a,.83*(1-smooth(t,55.61,56.46)),1,.26,3.6) end
end
-- Timekeeper's gallery at the foot of the dial.
local ledge=model('Gallery rail')
box(ledge,'Platform',1.7,17.64,-45.82,14,.54,6.5,'AE6D2F')
for i=-6,6 do box(ledge,'Baluster',1.7+i,16.33,-42.8,.19,2.48,.22,'FBC574') end
box(ledge,'Lintel',1.7,15.02,-42.8,14,.37,.53,cream)
local fill=point(ledge,at(1.5,26,-36),'FFB578',27)
local raker=point(ledge,at(-3,34,-36),'FF3F44',31)
local claw=model('Eight hands')
local fingers={}
for i=1,8 do
 local a={}
 for j=1,3 do
  local w=1.35-.18*j
  local p=part(claw,'Foreleg',O,w,w,2,j==3 and 'A31222' or '310D21')
  local b=ball(claw,'Hinge',O,1.22*w,'C81525')
  table.insert(a,{p,b})
 end
 table.insert(fingers,a)
end
local function chain(leg,pts)
 for j=1,3 do
  local a,b=pts[j],pts[j+1]
  local p,h=leg[j][1],leg[j][2]
  p.Size=V(p.Size.X,p.Size.Y,(a-b).Magnitude+.13)
  p.CFrame=O*CFrame.lookAt((a+b)/2,b)
  h.CFrame=O*C(b)
 end
end
local function gallery(t)
 effects(t,12)
 local command=t>=44
 L.ClockTime=17.65;fill.Brightness=.56
 local u=glide(t,28.06,30.4)
 local pull=smooth(t,29.98,31.54)
 local shriek=smooth(t,32,32.25)
 local ring=hop(t,28.22,29.06,1)+hop(t,44.14,44.67,1)
 playActor(aria,.23-5*smooth(t,32.08,32.96),17.91,-44.55,14,5*ring,2-12*pull,-9-26*pull,-27-81*ring,21+98*shriek,command and 'Accuse' or shriek>.1 and 'Yell' or 'Smirk',0,-61-31*ring,-21)
 bell:PivotTo(aria.ra:GetPivot()*C(0,-1.31,.88)*rot(25+52*ring,0,-24))
 camera(2.58-3.48*u,23.44-.68*u,-32.22-.94*u,.05,21.7,-44.6,52)
 if command then
  focus(aria,smooth(t,44.15,44.45),1.04,.63,3.93)
 else
  local cf=CFrame.lookAt(at(1.73,24,-34.72).Position,at(1.74,24,-49.4).Position)
  move(cam.CFrame,cf,pull)
  spin(5+glide(t,28,33)*-3)
 end
end
local function menace(t)
 local a=smooth(t,33,33.88)
 local high=glide(t,33.01,34.19)
 fill.Brightness=.56;raker.Brightness=.74*a
 L.ClockTime=17.65+.91*a
 L.OutdoorAmbient=RGB('948DA1')
 local center=at(1.88+.41*sin(t*6),42.17-9.65*a,-47.8+5.78*a)
 film.spider(center*rot(11,0,-5),0,1,.02,0,t)
 film.mask=center.Position
 for i,leg in fingers do
  local k=i<=4 and -1 or 1
  local j=(i-1)%4
  local close=smooth(t,32.92+.048*i,33.26+.08*i)
  local y=27-j*2
  chain(leg,{V(1.74+k*4,34-j*.5,-44),V(1.74+k*(8+j*.7),32-j*1.77,-43),V(1.74+k*(7.76-2.29*close),y+1.65,-46),V(1.74+k*((i==1 and 3.37 or 8.83)*(1-close)+2.22*close),y-.56*close,-48.54)})
 end
 camera(1.74+1.22*high,24+5.83*a,-34.72+16.1*a,1.74,24+4.59*a,-49.4+4*a,52+12*a,-5*a)
end
local function poke(t)
 effects(t,12);film.people(37.62)
 L.ClockTime=18.3;L.OutdoorAmbient=RGB('A48A91')
 local hit=hop(t,38.03,38.57,1)
 local raise=smooth(t,37.72,38.06)
 local hug=smooth(t,39.54,40.92)
 local check=smooth(t,38.58,38.81)
 playActor(james,-1.29,.2*hit,-6,14+20*raise-29*check,6*hit,16-28*check,-32+28*check,-36,58,check>.2 and 'Accuse' or 'Yell',0,-31,-42-44*raise)
 local edge=at(.59,4.33+1.48*raise+.38*hit,-4.6)*rot(0,0,-20+21*check)
 mop:PivotTo(edge)
 local tip=O:PointToObjectSpace((edge*C(0,3.71,0)).Position)+V(0,.03+1.38*hit,0)
 chain(fingers[1],{V(3.2,28,-49),V(-4,27,-27),V(6,18,-8),tip})
 for i=2,8 do chain(fingers[i],{V(-2,30,-49),V(1,22,-50),V(4,21,-51),V(2,21,-52)}) end
 local u=smooth(t,38.31,39.29)
 for _,j in {-1,1} do
  local a=j<0 and kid or eric
  playActor(a,3.58+j*(2.65-1.58*u),0,-9.3+u,j*-43,7*j*u,-3,-17,-39-45*u,36+45*u,'Oops')
 end
 local back=smooth(t,38.31,38.8)-smooth(t,39.24,39.88)
 camera(1.53+back*3.3,7.3-2.7*hug,8.32+back*5-8.73*hug,-.45+2.24*back,5.45-1.02*hug,-5,57,-4*hit)
 if hug>.027 then hand:PivotTo(at(.84+.2*(1-hug),.95+2.67*hug,-3.85)*rot(50,0,64)) end
end
local function alarm(t)
 if t<33 then gallery(t)
  focus(aria,(smooth(t,28.53,28.91)-smooth(t,30.42,30.98)),.33,.37,4.21)
 elseif t<34.2 then menace(t)
 elseif t<37.77 then school75.office(t)
 elseif t<41.47 then poke(t)
 elseif t<43.03 then
  local u=38.49+2.78*glide(t,41.47,43.03)
  film.rewindTown(u);film.street(u);film.people(u)
 elseif t<44.16 then film.space(41.43+1.3*glide(t,43.03,44.16))
 elseif t<45.18 then gallery(t)
 elseif t<47.90 then
  film.street(43.34+3.84*glide(t,45.18,47.90))
  local lift=smooth(t,45.75,46.63)
  local rip=smooth(t,45.47,45.76)
  if t<46.84 then playActor(kid,390.94-2*lift,0,3.53,1+69*lift,-4*rip,-3,0,-13-39*rip,13+32*rip+90*lift,'Focus',0,-80,-80-63*lift) end
 elseif t<51.45 then film.space(47.22+4.33*glide(t,47.90,51.45))
 elseif t<52.94 then tongue(3.6*smooth(t,51.45,52.72))
 elseif t<54.78 then film.space(52.36+2.21*glide(t,52.94,54.78))
 elseif t<58.48 then school75.office(t)
 elseif t<60.24 then tongue(1.45)
 elseif t<62.16 then film.space(59.19+2.59*glide(t,60.24,62.16))
 else
  film.space(61.71)
  local u=glide(t,62.16,63.8)
  local a=at(563+1.2*u,177-1.51*u,24.92)
  playActor(james,563+1.2*u,177-1.51*u,24.92,-8,-19+31*u,11,-5,-41,24,'Accuse')
  mop:PivotTo(a*C(1.53,3.69,0)*rot(0,0,-21-15*u))
  camera(563,182,34-2*u,563.3,180.7-1.28*u,24.92,52,4*sin(u*5))
  film.mask=nil
 end
end
-- A separate dial is the catchable face of the clock.
local originalFace={}
for _,p in tower:GetChildren() do
 if p:IsA('BasePart') and p.Position.Y-O.Y>19 and p.Position.Y-O.Y<29 then table.insert(originalFace,p) end
end
local dial=model("Big Ben • loose face")
for _,p in tower:GetChildren() do
 if p:IsA('BasePart') and p.Position.Z-O.Z>-50 and p.Position.Y-O.Y>19 and p.Position.Y-O.Y<29 and table.find({'Gilt ring','Midnight','Porcelain','Hub','Index','Hand'},p.Name) then
  local q=p:Clone();q.Parent=dial
  q.CFrame=O*at(1.74,24,-49.42):ToObjectSpace(p.CFrame)
  if q.Name=='Hand' then
   q.CFrame=at(0,q.Size.Y/2-.38,.54)
  end
 end
end
local ten=model("Ten in lights")
local bulbs={}
local function streak(x,y)
 local p=ball(ten,"Golden flare",at(x,y,0),.66,'FFD33F',neon)
 table.insert(bulbs,p)
end
for i=0,16 do streak(-2.81,i*.47-3.7) end
for i=-4,4 do streak(-2.81+i*.42,-3.7) end
for i=1,5 do streak(-2.81-i*.35,3.7-i*.33) end
for i=1,38 do streak(1.96+2.38*cos(2*pi*i/38),3.71*sin(2*pi*i/38)) end
local function last(t)
 local u
 if t<68.73 then u=61.81+1.64*glide(t,63.8,68.73)
 elseif t<70.16 then u=63.45+1.38*glide(t,68.73,70.16)
 elseif t<72.18 then u=64.83+1.09*glide(t,70.16,72.18)
 else u=65.92+3.06*glide(t,72.18,75) end
 film.rewindTown(u);clock(u);film.finale(u);film.people(u)
 local f=smooth(t,64,65.64)
 local drop=smooth(t,70.08,70.35)
 if t<68.73 then
  local down=smooth(t,64.03,65.33)
  local crowd=smooth(t,65.14,66.3)
  playActor(aria,.26,.11+hop(t,68.25,68.72,.65),3.3,7,4*sin(t*5),0,-12,-21-107*crowd,28+91*crowd,'Cheer',0,-19,-6)
  bell:PivotTo(aria.ra:GetPivot()*C(0,-1.31,.43)*rot(0,0,-25+38*sin(t*7)))
  camera(1.67-3*f,21.8-15.3*down,-31.8+51.1*down-5*crowd,1.74-1.66*down,24-19.75*down,-50+50.8*down,52+11*f)
  spin(6*(1-smooth(t,66,68.45)))
 elseif t<70.42 then
  focus(eric,smooth(t,68.74,69.1)-smooth(t,69.82,70.18),-.84,.74,3.71)
 end
 if t>=70.08 and t<72.18 then
  local rise=smooth(t,70.58,71.96)
  playActor(kid,-1.89,.04,.02,15,-43*drop,5,-15,-47,31,'Oops',45*drop)
  local a=kid.torso:GetPivot()
  for _,m in kid.model:GetChildren() do if m:IsA('Model') then m:PivotTo(m:GetPivot()-V(0,1.1*drop,0)) end end
  camera(1.51,5.96-2*drop+14.68*rise,15.42-42.77*rise,.12+1.6*rise,4.55-1.31*drop+20.7*rise,-47*rise,59-9*rise,-3*drop)
 end
 if t>=72.18 then
  local v=glide(t,72.98,73.67)
  local impact=hop(t,73.67,74.08,.37)
  local popup=smooth(t,72.32,72.73)
  local settle=smooth(t,73.08,73.59)
  local front=smooth(t,73.18,73.71)
  local u=glide(t,73.65,75)
  ten:PivotTo(at(1.7,22.1+popup*2.06,-34)*rot(0,0,2*sin(t*10)))
  ten:ScaleTo(.01+.935*popup)
  local tip=at(.53,5.07-impact,-.24)*rot(0,0,7)
  mop:PivotTo(tip)
  playActor(james,1.92,0,0,-8,-3-9*impact,-3,-28+25*u,-21,52,impact>.2 and 'Yell' or 'Accuse',0,-51,-22)
  playActor(film.dean,-2.34,0,-.6,19,0,-9,-6,-98,4,'Smirk')
  film.score:PivotTo(at(-3.04,4.31+smooth(t,73.29,73.94),.1)*rot(0,0,8))
  local strike=tip*C(0,6.87,0)
  local p=at(1.74,35.6,-48.4):Lerp(strike,v)
  dial:PivotTo((p+V(0,14*v*(1-v),0))*rot(-360*v,-9*(1-v),-360*v))
  dial:ScaleTo(1-.19*front)
  camera(1.67-2.72*settle+u,20.5-13*settle,-12+32.7*settle-1.33*u,1.69-1.42*settle,23.72-16.32*settle,-37+37*settle,51+12*settle,hop(t,72.2,72.54,3))
 end
end
local function frame(v)
 v=math.clamp(v,0,74.999)
 for _,p in originalFace do p.Transparency=v>=72.18 and 1 or 0 end
 reset(v);park()
 for _,p in {glances,brow,bell,mop,dial,ten} do p:PivotTo(at(0,-65,0)) end
 cup:PivotTo(at(305.86,3.01,1.18))
 fill.Brightness=0;raker.Brightness=0
 if v<33 or v>=34.2 and (v<37.77 or v>=41.47) then
  for _,l in fingers do for _,b in l do for _,q in b do q.CFrame=at(0,-130,0) end end end
 end
 if film.above and not (v>=33 and v<34.2) then film.spider(at(510,90,-77),0,0,0,0,0);film.above=false end
 if v>=33 and v<34.2 then film.above=true end
 if v<4 then tongue(v)
 elseif v<10.066 then party(v)
 elseif v<14.36 then school75.class(v)
 elseif v<18.9 then school75.bath(v)
 elseif v<22.94 then school75.hit(v)
 elseif v<28.05 then school75.office(v)
 elseif v<63.8 then alarm(v)
 else last(v) end
 return stats(v)
end
return {frame=frame}
