do
local x=142
local m=room(x,"Room 10 • math",27,'FFDF9E','408287','CEA06B')
box(m,'Frame',x,8.5,-8.35,15.8,6.45,.54,'70392D')
box(m,'Board',x,8.5,-8,15.24,5.98,.28,'154F42')
label(box(m,'Lesson',x,10.25,-7.81,11.1,1.66,.12,'154F42'),'5 + 5 = ?',cream)
label(box(m,'Subject',x,12.51,-8.52,6.8,1.44,.2,navy),'MATH',gold)
for j=-2,2 do
 box(m,'Chalk',x+j*.68,3.52,-7.72,.54,.11,.14,j==1 and gold or white)
end
for _,s in {-1,1} do
 local a=x+10*s
 box(m,'Storage',a,2.8,-7,4.35,5.6,2.1,'814E2C')
 for i=1,3 do
  box(m,'Shelf',a,1.69*i,-5.96,4,.18,.44,'AD5E2F')
  for j=-3,3 do box(m,'Book',a+j*.5,1.69*i-.77,-5.81,.436,1.2+.12*(j%3),.47,({red,cream,green,navy,gold})[(j+i)%5+1]) end
 end
 for j=0,2 do
  local cx=x+s*5.34;local z=1.9+j*4.38
  box(m,'Desk',cx,2.15,z,4.41,.27,2.48,'B96B34')
  for _,k in {-1,1} do box(m,'Desk leg',cx+k*1.74,1,z,.19,2,.7,navy) end
  box(m,'Exercise book',cx,2.36,z,1.8,.17,1.4,white)
  box(m,'Pencil',cx,2.52,z,.85,.085,.09,gold)
  box(m,'Seat',cx,1.3,z+1.56,2.76,.21,1.51,green)
  box(m,'Chair',cx,1.75,z+2.26,2.76,3.5,.2,green)
 end
end
local prof=newcast(2,'04 • Teacher','D5854F','864FBA','432966','3E2130')
clean(prof.head,{'Cup','Band','Ear defender','Headband'})
clean(prof.torso,{'Patch','Zip'})
ball(prof.head,"Bun",at(0,1.022,-.39),1.08,'44212C')
local dean=newcast(2,'05 • Principal','F7AE64',navy,'1A2144','B3BACC')
blazer(dean,red)
local score=model('Grade paddle')
box(score,'Handle',0,.74,0,.19,1.95,.18,'A7653B')
box(score,'Edge',0,1.83,0,2.58,1.95,.24,navy)
label(box(score,'Grade',0,1.83,.14,2.35,1.75,.15,cream),'10',red)
box(m,'Stage',x,1.41,-5.6,15,2.83,4.82,'9A5638',Enum.Material.WoodPlanks)
box(m,'Step',x,.72,-2.88,7,1.41,1.32,'DF9755')
box(m,'Skirting',x,2.88,-5.6,15.14,.14,4.91,'F2C770')
local pupils={kid,eric}
showBurst(1,9.38,x-.45,7.29,-3.7,2.7,'FFB42A',21,.74,V(x-2.64,2.6,.45))
showBurst(1,10.45,x-4.45,10,-5,2.17,'FF3951',17,.68,V(x-3.44,3.27,0))
local bx=213
local wash=room(bx,"Nursery • washroom",22,'A6E2EB','237C9B','C8DFDD')
for i=-7,7 do for j=-5,9 do
 box(wash,'Porcelain tile',bx+i*1.55,.01,j*1.55,1.53,.035,1.53,(i+j)%2==0 and 'DAF7F7' or '91D6DE')
end end
for _,side in {-1,1} do
 local sx=bx+side*6
 pane(wash,at(sx,6.9,-8.45),5.37,7.6,'69C5F1')
 box(wash,'Sink',sx,2.46,-6,4.4,.85,2.94,white)
 box(wash,'Pedestal',sx,1,-6,1.6,2,1.6,white)
 box(wash,'Tap',sx,3.5,-6.4,.29,1.31,.33,glass)
 box(wash,'Spout',sx,4.06,-5.98,.29,.23,1,glass)
end
label(box(wash,'Door sign',bx,8.8,-8.25,6.25,1.38,.24,'166C93'),'RESTROOM',white)
box(wash,'Cistern',bx,3.97,-6.33,3.1,3.34,1.33,white)
box(wash,'Flush',bx+.94,4.91,-5.62,.59,.24,.16,glass)
disk(wash,'Seat',at(bx,3.62,-5.38),3.35,.4,white)
disk(wash,'Inner',at(bx,3.62,-5.15),2.65,.23,'AFDADF')
disk(wash,'Seat cover',at(bx,3.62,-4.96),2.19,.22,cream)
part(wash,'Bowl',at(bx,1.69,-4.51)*rot(0,0,90),.9,3.7,3.7,white,nil,'Cylinder')
box(wash,'Foot',bx,.7,-4.78,2.29,1.4,2.46,white)
local babies={}
for _,s in {-1,1} do
 local col=s<0 and 'F985A6' or '28B5E5'
 local a=newcast(2,s<0 and '06 • Pip' or '07 • Pop',s<0 and 'FFBD6A' or 'E69958',col,col,'914722')
 clean(a.head,{'Fringe','Hair','Band','Cup','Headband','Ear defender','Sideburn'})
 clean(a.torso,{'Vest','Patch','Zip'})
 box(a.head,'Beanie',0,.662,-.04,1.66,.55,1.5,col)
 box(a.head,'Rib',0,.526,-.04,1.76,.19,1.56,cream)
 ball(a.head,'Pom',at(0,1.04,-.04),.55,white)
 a.head:ScaleTo(.848);a.headSize=1.2
 for _,q in {a.torso,a.ra,a.la,a.rl,a.ll} do q:ScaleTo(.5) end
 babies[s]=a
end
local reflected=point(wash,at(bx,4,2),gold,12)
local function baby(a,s,t)
 local u=t-11.64;local beat=(u+.05*s)% .69
 local j=hop(beat,.07,.58,.73)
 local b=at(bx+s*1.56,j+.06,1+s*.29)*rot(0,-s*13,0)
 a.torso:PivotTo(b*C(0,1.5,0)*rot(0,0,7*sin(u*8)))
 a.head:PivotTo(b*C(0,2.58,0)*rot(-14,-s*6,8*sin(u*8+s)))
 a.la:PivotTo(b*C(.75,1.85,0)*rot(-11,0,68+99*j))
 a.ra:PivotTo(b*C(-.75,1.85,0)*rot(-11,0,-68-99*j))
 a.rl:PivotTo(b*C(-.27,1,0)*rot(-25*j,0,-6));a.ll:PivotTo(b*C(.27,1,0)*rot(25*j,0,6))
 for n,g in a.cards do g.Enabled=n==(u<.34 and 'Oh' or 'Cheer') end
end
showBurst(3,18.86,-1.93,4.69,1.1,2.25,'FF9316',22,.02,V(-1.93,4.69,1.1))
function film.school(t)
 local s=function(a,b)return smooth(t,a,b) end
 if t<11.64 then
  local u=(t-8.5)/3.14
  camera(x-2.48+4.41*u,9.26+.46*sin(u*pi),18.61-1.67*u,x-.56+1.31*u,5.75,-2,59)
  local happy=s(9.37,9.58);local lift=s(10.55,10.95)
  playActor(prof,x-2.67,2.95+hop(t,9.44,9.93,.55),-4.6,16,4,5,-9,-12-120*happy,25+98*happy,happy>.4 and 'Cheer' or 'Oh')
  playActor(dean,x+1.55,2.95,-4.6,-15,-3*lift,11,-7,-9,5,lift>.5 and 'Smirk' or 'Accuse',0,-19,-36-102*lift)
  score:PivotTo(C((dean.la:GetPivot()*C(0,-1.5,.2)).Position)*rot(0,0,-130*(1-lift)+5))
  for i,a in pupils do
   local k=i==1 and -1 or 1
   local jump=hop(t,9.32+.1*i,9.87+.1*i,.83)+hop(t,10.81,11.31,.66)
   playActor(a,x+k*2.2,jump,.4,-k*15,k*3,-k*5,-16,-18-126*happy,13+95*happy,happy>.3 and 'Cheer' or (i==1 and 'Clean' or 'Smirk'),18*jump)
  end
  effects(t,1)
 elseif t<14.51 then
  local u=(t-11.64)/2.87
  for k,a in babies do baby(a,k,t) end
  reflected.Brightness=.72*(.5+.5*sin(9*t));reflected.Color=RGB(u<.49 and 'FFB363' or '68D9FF')
  camera(bx+2-3.7*u,5.65-.8*u,13.9-3.52*u,bx,3.02,0,57)
  effects(t,2)
 else
  local u=(t-14.51)/5
  local fire=s(16.88,17.45)
  local fly=math.clamp((t-17.44)/1.42,0,1)
  local alarm=s(17.93,18.09)
  local hit=s(18.825,18.922)
  local recoil=hop(t,18.84,19.31,.59)
  local look=s(15.92,16.09)-s(17.56,17.76)
  playActor(kid,-1.93,recoil,.19,17,-6*look+14*recoil,18*look-15*hit,-10-24*look-12*recoil,-9-81*alarm,7+34*alarm,hit>.5 and 'Yell' or alarm>.3 and 'Surprise' or 'Clean',42*recoil)
  playActor(eric,2.09,0,-.61,-20,-7*look,16-23*alarm,-9,-9-111*look,8+7*look,hit>.1 and 'Oops' or 'Smirk',0,-24-19*look,-27-58*fire)
  local r=eric.la:GetPivot()*C(0,-1.54,.53)
  local pos=r.Position:Lerp(at(-1.93,4.69,.9).Position,fly)+V(0,sin(pi*fly)*3.1,sin(pi*fly)*1.74)
  tucked:PivotTo(hit>.32 and at(0,-23,0) or C(pos)*rot(0,0,-12+36*fire+113*fly))
  for i,p in smoke do local v=(i/7+t)%1;p.CFrame=kid.head:GetPivot()*C(-.33+.09*sin(i),1.19+v*1.74,0);p.Transparency=hit<.6 and 1 or .26+.74*v end
  local punch=s(18.4,18.92)
  camera(2.39-4.1*u,6.16+.49*sin(u*4),14.6-1.12*u-1.23*punch,.65-1.1*u-.62*punch,4.71+.55*sin(fly*pi),0,60,-3.4*recoil)
  effects(t,3)
 end
end
end
