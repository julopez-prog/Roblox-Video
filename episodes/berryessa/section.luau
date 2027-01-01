-- Longitudinal cut. The two systems share dimensions, colours and the datum y=0.
local S=V(2600,800,0)
set('Section | hillside and foundations',S)
local function slab(n,c,x,y,w,h,z,d,m)
 local q=part(n,c,V(w,h,d or 1),V(x,y,z or 0),m);q.CastShadow=false;return q
end
slab('Sky','69C8FB',100,110,1250,860,-174,2,M.SmoothPlastic)
for i=1,45 do
 local x=rnd(-360,510);local y=rnd(40,141)
 for j=1,3 do cyl('Cloud','ECFCFF',V(1,20+8*(j%2),20+8*(j%2)),V(x+j*13,y+(j==2 and 5 or 0),-145),A(0,pi/2,0),M.SmoothPlastic) end
end
for i=1,105 do
 local x=i*8-350
 local y=37+31*math.noise(x/125,.55,7)+18*sin(x/37)
 slab('Ridge','65A958',x,y-162,10,324,-85,10,M.Grass)
 if i%2==0 then tree(V(x,y,-85),rnd(1.4,2.7)) end
end
-- Bedrock in section, strata and fractured edges. Keep the downstream creek below the outlet.
slab('Silt','874E30',-20,-201,270,31,9.5,.2,M.Sandstone)
slab('Bedrock','704633',40,-314,1100,248,-8,17,M.Rock)
for j=1,11 do
 for i=1,35 do
  local x=i*26-400
  local y=-186-j*14+5*sin(x/59+j*.28)
  local q=slab('Stratum',({'A66039','BE7647','DA9157','A55936','864530'})[j%5+1],x,y,29,17,1+j*.13,2,M.Sandstone)
  q.CFrame*=A(0,0,.1*cos(x/59+j*.28))
 end
end
slab('Outcrop','996534',201,-163,58,52,-33,2,M.Rock)
slab('Downstream bank','7A543C',338,-184,312,57,-40,32,M.Rock)
for i=1,55 do
 local x=178+i*5;local h=9+82*math.sin(i*.031)
 slab('Ravine','9D7D53',x,-210+h,7,2*h,-18,8,M.Rock)
 slab('Rim grass','70A643',x,-210+2*h,7,5,-18,8,M.Grass)
 tree(V(x,-209+2*h,-18),rnd(1.3,3.5))
end
slab('Dam','A49B89',124,-98,40,226,0,25,M.Concrete)
for j=1,14 do
 local x=145+2.1*j
 slab('Stepped downstream face','CEC8AF',x,-209+j*0+(209-j*14)/2,2.4,209-j*14,0,25,M.Concrete)
end
slab('Crest','F5EBD3',124,15,46,3,0,28,M.Concrete)
for i=0,7 do slab('Guardrail','36485B',103+i*6,18,.6,3,11,1) end
slab('Rail','414D60',124,20,43,.7,11,1)
slab('Discharge','087BA0',319,-244,302,40,10,16)
slab('Putah Creek','54DDEC',319,-224,302,2,12,13)
set('Section | reservoir and bellmouth',S)
local water={}
local function volume(x,w)
 local body=slab('Lake water','129DC4',x,-91,w,187,-1,20)
 local skin=slab('Surface','5AE3EC',x,0,w,2.1,6,7)
 local line=slab('Waterline','BDFDFF',x,0,w,.48,10,1,M.Neon)
 table.insert(water,{body,skin,line,x,w})
end
volume(-223,370);volume(71,66)
for i=1,2 do
 local sign=2*i-3
 for j=1,18 do
  local h=j*10
  slab('Depth',hex('0C9DC5'):Lerp(hex('023958'),j/18),sign*(sign==1 and 70 or 199),-h-7,sign==1 and 68 or 335,10.15,9.25,.3)
 end
 -- The bellmouth curves into a vertical 28 ft ID downpipe.
 for j=1,23 do
  local r1=36-22*((j-1)/23)^.53;local r2=36-22*(j/23)^.53
  local function wallPt(r) return V(sign*(r+1.7),-((36-r)/22)^2*28,12) end
  local a=wallPt(r1);local b=wallPt(r2)
  local q=beam('Shaft collar','E9DCCA',3.4,a,b,M.Concrete);q.CastShadow=false
  local x=sign*(r1+r2)*.5
  slab('Behind lip','817C6D',x,(a.Y-30)/2,abs(r2-r1)+.16,30+a.Y,9.9,.4,M.Concrete)
 end
 slab('Intake lip','F7ECCE',sign*37.5,-1.05,5.2,2.1,12,4,M.Concrete)
 slab('Gold datum','FFBB10',sign*37.5,.05,5.2,.42,14.1,.45,M.Neon)
 slab('Shaft wall','D7D5C6',sign*16,-109,4,166,10,5,M.Concrete)
 for j=1,10 do
  slab('Joint','857D71',sign*16,-21-j*15,3.9,.34,12.6,.3)
  slab('Lake beside shaft',hex('0786B3'):Lerp(hex('043854'),j/10),sign*27.4,-22-j*16,18.8,16.2,9.3,.25)
 end
end
-- A round elbow, centerline radius 24 ft, after the near-200 ft drop.
local function track(dist)
 if dist<0 then return V(0,0,0) end
 if dist<192 then return V(0,-dist,0) end
 if dist<192+12*pi then local a=(dist-192)/24;return V(24-24*cos(a),-192-24*sin(a),0) end
 return V(24+dist-192-12*pi,-216,0)
end
local function band(n,c,a,b,w,z,d,m)
 local v=b-a
 local q=slab(n,c,(a.X+b.X)/2,(a.Y+b.Y)/2,v.Magnitude+.29,w,z,d,m)
 q.CFrame*=A(0,0,math.atan2(v.Y,v.X))
 return q
end
for _,k in {-1,1} do
 local function point(a)return V(24-(24+16*k)*cos(a),-192-(24+16*k)*sin(a),0) end
 for i=1,24 do band('Elbow lining','E6DCCA',point(pi*(i-1)/48),point(pi*i/48),4,12.9,2,M.Concrete) end
 slab('Outlet tunnel','D4D3BF',101,-216-16*k,155,4,12.8,2.4,M.Concrete)
end
slab('Dark throat','082B42',0,-111,28,168,10.23,.35)

slab('Tailrace','082B42',101,-216,154,28,13.02,.34)
for i=0,24 do
 local p=track(192+i*pi/2)
 cyl('Elbow bore','082B42',V(.6,28,28),p+V(0,0,12.91),A(0,pi/2,0))
end
-- Water below the lip cannot start a new packet. Existing packets continue downstream.
local function head(t)
 if t<17.75 then return 3 end
 if t<19 then return 3-10*ramp(t,17.75,19) end
 if t<33 then return -7+12*ramp(t,19.3,23.52) end
 return 5-14*ramp(t,33.45,39.3)
end
local function discharge(t) return (math.max(0,head(t))/5)^1.5 end
local function elapsed(d)
 if d<=192 then return (sqrt(12^2+64.4*d)-12)/32.2 end
 return (sqrt(12^2+64.4*192)-12)/32.2+(d-192)/81
end
local function wetted(sign,v)
 if v<0 then return V(sign*(36-v*27),2.5,0) end
 if v<1 then return V(sign*(36-26*v),2.5-31*v*v,0) end
 return V(sign*9,-28.5-(v-1)*30,0)
end
local segments={}
local function addWater(a,b,w,delay,edge)
 local q=band('Flow','0AC8E7',a,b,w,15,.65)
 local shine=band('Foam','CAFFFF',a,b,.5,15.5,.23,M.Neon)
 table.insert(segments,{q,shine,w,delay,edge,(a+b)*.5,(b-a).Unit})
end
for _,sign in {-1,1} do
 for j=-3,18 do local v=j/18;addWater(wetted(sign,v),wetted(sign,v+1/18),5,.78*math.max(v,0),true) end
 for j=1,41 do
  local d=28+(j-1)*4;addWater(V(sign*9,-d,0),V(sign*9,-d-4.4,0),5.8,elapsed(d),false)
 end
 for j=0,24 do
  local function pos(a) return V(24-(24-9*sign)*cos(a),-192-(24-9*sign)*sin(a),0) end
  addWater(pos(j*pi/50),pos((j+1)*pi/50),6.2,elapsed(192+37*j/25),false)
 end
 for j=1,31 do
  local x=24+5*(j-1);local y=-216+sign*9
  addWater(V(x,y,0),V(x+5.3,y,0),6.2,elapsed(206+x),false)
 end
end
local specks,rain,fish={},{},{}
for i=1,340 do
 local q=slab('Bubble','D0FBFF',0,0,rnd(.16,.6),rnd(.6,2.7),16,.32)
 specks[i]={q,rnd(0,1),rnd(-2,2),i%2==0 and -1 or 1,rnd(.9,1.12)}
end
for i=1,140 do
 local q=slab('Rain','DCF7FF',0,0,.31,rnd(2.1,4.2),19,.35,M.Neon)
 rain[i]={q,rnd(-149,110),rnd(0,1),rnd(.82,1.4)}
end
for i=1,8 do
 local m=Instance.new('Model');m.Name='Trout';m.Parent=group
 local g=group;group=m
 ball('Body',i%2==0 and 'FFC32D' or 'FF751E',V(5,2.5,1.5),V(0,0,0))
 part('Tail','FF8424',V(1.5,2,.7),V(-2.5,0,0),M.SmoothPlastic,A(0,0,.71))
 ball('Eye','16203E',V(.58,.58,.58),V(1.3,.38,.61))
 group=g;m.WorldPivot=C(S);fish[i]=m
end
-- Reveal the back of the flooded concrete funnel only through the cut plane.
for i=0,56 do
 local y=i*.5
 local width=72-44*sqrt(y/28)
 slab('Bell interior',hex('467C89'):Lerp(hex('082B42'),sqrt(y/28)),0,-y-.25,width,.54,10.22,.28)
end
for i=1,36 do
 local x=179+i*1.4
 local y=-207-(x-179)^2/96
 if y > -225 then
  slab('Outfall jet','10BEDA',x,y,1.53,6.15,15,.7)
  slab('Crest foam','B7FAFF',x,y+3,1.53,.61,15.8,.5,M.Neon)
 end
end
local spray,waves={},{}
for j=1,124 do
 local q=ball('Aerated splash',j%3==1 and '6FE2FB' or 'E5FFFC',V(1,1,1)*rnd(.34,2.1),V(0,0,0))
 spray[j]={q,rnd(0,1),rnd(2,14),rnd(1.1,2.1)}
end
for i=1,180 do
 local q=slab('Refracted light',i%2==0 and '3BBDEC' or '67EBFE',0,0,rnd(.6,6),rnd(.09,.6),10,.12)
 waves[i]={q,rnd(39,122)*(i%2==0 and 1 or -1),rnd(.4,78),rnd(0,6)}
end
for i=1,80 do
 local x=rnd(-150,105)
 local p=V(x,rnd(-190,-186),9.7)
 local q=part('Gravel',i%2==0 and '735347' or '896757',V(rnd(2,12),rnd(3,8),1),p,M.Slate,A(0,0,rnd(-1,1)))
 if abs(x)<19 then q.Transparency=1 end
end
for i=1,68 do
 local x=rnd(186,270);local y=rnd(-187,-142)
 local q=part('Cut bank',i%2==0 and 'AD7644' or '796143',V(rnd(6,16),rnd(4,9),7),V(x,y,-8),M.Rock,A(0,.2,rnd(-.65,.3)))
 if i%3==0 then tree(V(x,y+3,-8),rnd(.8,1.7)) end
end
slab('Lake bed','845337',-46,-190,52,12,9.56,.08,M.Sandstone)
slab('Far shore','44864E',-4,1.2,400,6,-51,2,M.Grass)
for i=1,80 do
 local x=rnd(-142,122)
 local k=rnd(.4,1.65)
 local p=V(x,rnd(4,11),-54)
 ball('Tree line',i%2==0 and '83AB45' or '669337',V(11,8,5)*k,p,M.Grass)
 if i%2==0 then tree(p+V(0,1,3),k) end
end
local function detail(t,h)
 for _,b in spray do
  local u=(t*b[4]+b[2])%1
  b[1].Position=S+V(210+u*27+sin(30*b[2])*6,-224+4*u*(1-u)*b[3],17)
 end
 for _,v in waves do
  v[1].Position=S+V(v[2]+sin(v[4]+t)*2,h-v[3],9.76)
  v[1].Transparency=.84+.12*sin(v[4]+2*t)+.035*v[3]/78
 end
end

local function animateSection(t)
 local h=head(t) detail(t,h)
 for _,b in water do
  b[1].Size=V(b[5],h+190,20);b[1].Position=S+V(b[4],(h-190)*.5,-1)
  b[2].Position=S+V(b[4],h-1,6);b[3].Position=S+V(b[4],h,10)
 end
 for i,v in segments do
  local f=discharge(t-v[4]);local w=v[3]*sqrt(f)
  local dy=v[5] and (math.min(0,head(t-v[4])*.5-2.5)*sat((v[6].Y+20)/22)) or 0
  local q=v[1];q.Size=V(q.Size.X,math.max(.06,w),.65)
  q.Position=S+v[6]+V(0,dy,15);q.Transparency=1-sat(f*28)
  v[2].Position=S+v[6]+V(-v[7].Y*w*.34,v[7].X*w*.34+dy,15.5)
  v[2].Transparency=1-sat(f*23)*(.52+.39*sin(2*i-15*t))
 end
 for i,b in specks do
  local q,u,j,k,rate=unpack(b)
  local age=((u+t*rate/5.6)%1)*5.6
  local d=age<elapsed(192) and 12*age+16.1*age*age or 192+(age-elapsed(192))*81
  local p=track(d);local dir=(track(d+.12)-p).Unit
  local f=discharge(t-age)
  local x=(9+j*sqrt(f))*k
  local point=p+V(-dir.Y*x,dir.X*x,16.2)
  if d<28 then point=wetted(k,sqrt((d+2.5)/31))+V(j*.55,-2.5+math.max(0,head(t-age))*.5,16.2) end
  if p.X>178 then point=V(p.X,-219+3*sin(t*6+i)-.01*(p.X-178)^2,16.5) end
  q.CFrame=C(S+point)*A(0,0,math.atan2(dir.Y,dir.X)-pi/2)
  q.Transparency=1-.8*sat(f*19)
 end
 for _,v in rain do
  local y=((v[3]-t*v[4]*1.24)%1)*112+h
  v[1].CFrame=C(S+V(v[2]+y*.16,y,19))*A(0,0,-.16)
  v[1].Transparency=1-.84*ramp(t,19,19.65)*(1-ramp(t,22.2,23.22))
 end
 for i,m in fish do
  local x=i%2==0 and -82 or 62
  m:PivotTo(C(S+V(x+14*sin(t*.52+i),-16-17*i+2*sin(t*1.9+i),11))*A(0,0,.12*sin(i+4*t)))
 end
end
