-- Night unit. Each frame is a pure function of time so an editor can scrub both ways.
do
 local off=at(0,-188,0)
 local crew=model('The 2027 midnight show')
 local cold=point(crew,at(-3,9,6),'FFDEBB',19)
 local blue=point(crew,at(3,9,-4),'809BFF',19)
 local stage=point(crew,at(564,183,11),'FFD3DA',21)
 local fillDesk=point(crew,at(298,7,6),'FFEACA',13)
 local sparks=model('Singed hair',crew)
 local smoke={}
 for i=-4,4 do
  local h=1.1+.29*sin(i*7)+.43*(i%2)
  local r=at(i*.19,.69,0)*rot(-26+8*(i%4),0,-9*i)
  part(sparks,'Soot',r*C(0,h*.46,0),.21,h,.51,'201C29')
  part(sparks,'Ember',r*C(0,h*.94,0),.15,.12,.34,i%2==0 and 'FF6F32' or 'BC5B3C',neon)
 end
 for i=1,6 do
  local p=ball(crew,'Nose smoke',off,.12,'B9B9C9')
  p.CastShadow=false;smoke[i]=p
 end
 local original=kid.head.Classic.Color
 local function soot(t)
  local toasted=t>=22.38 and t<28.05
  local cf=kid.head:GetPivot()
  kid.head.Classic.Color=toasted and RGB('39313D') or original
  sparks:PivotTo(toasted and cf*rot(0,0,3*sin(t*15)) or off)
  for i,p in smoke do
   local k=(t*1.19+i/6)%1
   p.CFrame=toasted and cf*C(.04+.73*k+.09*sin(13*k+t*4),-.11+1.94*k,.86+.21*k) or off
   p.Size=V(1,.77,1)*(.064+.29*k)
   p.Transparency=.28+.72*k
  end
 end
 local dancers={}
 for i,a in film.neighbors do dancers[a]=i end
 local function dance(a,t)
  local i=dancers[a]
  local s=i%2==0 and 1 or -1
  local q=(t*2.08+.035*(i%3))*pi
  local f=sin(q)
  local g=cos(q)
  local step=math.abs(g)
  local h=math.max(0,1-4*math.abs(f))*.28
  local star=(i%4==0 or i%4==1)
  local r=star and -63+68*f or -53-26*step
  local l=star and 63+68*f or 53+26*step
  return s,.41*f,.18*step+h,-s*12+18*g,-11*f,-9*g,-5-13*step,r,l,38*g,star and -16 or -22-79*(1+g),star and -18 or -22-79*(1-g)
 end
 local stands={{-6.74,-8.21},{6.92,-8.44},{-2.28,-10.1},{2.31,-10.44},{-4.43,-15.6},{4.78,-15.4},{0,-16.3},{7.5,-21.4},{-7.29,-20.93},{.36,-22}}
 local function partyDances(t)
  if (t>=4 and t<10.066) or (t>=63.8 and t<67.47) or (t>=70.52 and t<73.1) then
   for i,a in film.neighbors do
    local s,x,y,yaw,lean,turn,nod,r,l,step,rx,lx=dance(a,t)
    local a0,b0=unpack(stands[i])
    local see=smooth(t,72.25,72.93)
    if t>70 then
     local row=math.floor((i-1)/2)
     a0=s*(2+row*1.32);b0=-6.65-(row%2)*4
    end
    playActor(a,a0+x,y,b0,yaw,lean,turn-s*21*see,nod+17*see,r,l,see>.5 and 'Oops' or 'Cheer',step,rx,lx)
   end
  end
 end
 local glove=model('Your grip',crew)
 box(glove,'Palm',.06,0,.03,.63,.67,.51,'FFCD66')
 for i=-1,1 do box(glove,'Knuckle',-.11,i*.176,.24,.53,.158,.21,'FFDC72') end
 part(glove,'Thumb',at(.23,.16,.33)*rot(0,0,-38),.41,.25,.21,'ECA14D')
 local sleeve=box(crew,'Your sleeve',0,0,0,.62,.65,1,'436CDB')
 local function gag(t)
  glove:PivotTo(off);sleeve.CFrame=off
  if t>=19.03 and t<22.39 then
   local tilt=smooth(t,19.78,20.25)-smooth(t,20.47,20.94)
   local zoom=smooth(t,21.32,22.36)
   camera(.41-.92*zoom,4.93+2.12*tilt,14.73-.42*zoom,.12-.35*zoom,4.28+5.96*tilt+1.17*zoom,-.22-9.3*tilt,57+4*tilt)
   for _,p in glances:GetChildren() do
    if p.Name=='Pupil' then p.CFrame+=V(.086-.14*smooth(t,20.6,21.06),.027,0) end
   end
  elseif t>=39.51 and t<41.47 then
   hand:PivotTo(off)
   local u=smooth(t,39.51,40.19)
   local yank=hop(t,40.82,41.31,.65)
   local m=mop:GetPivot()*C(-yank,.21*yank,0)
   mop:PivotTo(m)
   local grip=m*C(.1,-1.17,-.06)
   local arm=cam.CFrame*C(.84,-1.24,-1.57)
   local cf=arm:Lerp(grip,u)
   glove:PivotTo(cf)
   local b=(cf*C(.12,-.06,.01)).Position
   sleeve.CFrame=CFrame.lookAt(.5*(arm.Position+b),b+V(0,0,.001))
   sleeve.Size=V(.59,.64,(arm.Position-b).Magnitude+.03)
  elseif t>=58.96 and t<60.53 then
   local q=glide(t,58.96,60.53)
   camera(561.8+2.8*q,179+1.3*q,28.91-3.31*q,563.25,179.79+.46*q,0,54-2*q)
  elseif t>=46.1 and t<47.90 then
   local u=smooth(t,46.56,47.90)
   camera(392.3+1.1*u,6.35-2.14*u,23.66+5.9*u,393,6.22+5.2*u,0,61+6*u)
  end
 end
 -- The header sits in the portrait safe area above the catching arc.
 local titles={}
 for i,words in {'HAPPY NEW YEAR','2027'} do
  local plate=box(crew,words,0,0,0,i==1 and 8 or 6,i==1 and 1.25 or 2.5,.01,white)
  plate.Transparency=1;plate.CastShadow=false
  local f=label(plate,words,i==1 and 'FFF5DC' or 'FFD248')
  f.TextStrokeTransparency=0;f.TextStrokeColor3=RGB('331A3F')
  f.Parent.AlwaysOnTop=false;f.Parent.LightInfluence=0
  local inkline=Instance.new('UIStroke');inkline.Thickness=3.8;inkline.Color=RGB('361833');inkline.Parent=f
  titles[i]=plate
 end
 local function year(t)
  if t>=68.75 then
   ten:PivotTo(off)
   film.score:PivotTo(off)
  end
  for i,p in titles do
   if (t>=70.75 and t<72.06) or t>=74.08 then
    local u=hop(t,70.75,71.16,.1)+hop(t,74.08,74.44,.08)
    local d=1.77
    local h=2*d*math.tan(rad(cam.FieldOfView*.5))
    p.Size=V(i==1 and .507 or .36,i==1 and .082 or .126,.015/h)*h*(1+u)
    p.CFrame=cam.CFrame*C(0,h*((i==1 and .372 or .281)+.004*sin(t*8)),-d)
   else p.CFrame=off end
  end
 end
 -- Two separate impact planes. Exterior courses shear, exposing recessed burning rooms.
 local strata={}
 local fire={}
 local blocks={set:FindFirstChild('FIREWORKS'),set:FindFirstChild('SHAWARMA')}
 for j,m in blocks do
  local s=j==1 and -1 or 1
  local wall=m:FindFirstChild('Facade')
  local top=wall.Size.Y
  local base=wall.CFrame*C(0,-top/2,5)
  local origin=base*C(0,7,-2)
  local pieces={}
  for _,p in m:GetDescendants() do
   if p:IsA('BasePart') and p~=wall then
    local xyz=base:PointToObjectSpace(p.Position)
    if xyz.Y>5.35 then table.insert(pieces,{p,origin:ToObjectSpace(p.CFrame),xyz.X,xyz.Y}) end
   end
  end
  for k=0,3 do
   local p=wall:Clone();p.Parent=crew
   local w=wall.Size.X/4
   p.Size=V(w,top-6,8)
   local x=(k-1.5)*w
   local cf=base*C(x,6+(top-6)*.5,-6)
   table.insert(pieces,{p,origin:ToObjectSpace(cf),x,top})
   p.CFrame=off
  end
  local lower=wall:Clone();lower.Size=V(wall.Size.X,6,10);lower.Parent=crew;lower.CFrame=off
  local hot=point(crew,base*C(0,6,2),'FF6C18',24)
  for k=-6,6 do
   local a=base*C(k*.97,4.76+1.28*sin(k*2),-.44+.63*cos(k*3))
   local flame=ellipsoid(crew,'Flame',off,1,1,1,'FF4C0B');flame.Material=neon
   local core=ellipsoid(crew,'Core',off,1,1,1,'FFF174');core.Material=neon
   local vapor=ball(crew,'Rolling smoke',off,1,'403347')
   table.insert(fire,{a,flame,core,vapor,k,j})
  end
  table.insert(strata,{pieces,origin,wall,lower,base,hot,s})
  for i=0,3 do
   local hit=O:PointToObjectSpace((base*C(-s*3+s*i,10.8+i*1.61,.61)).Position)
   showBurst(32,74.015+.107*(j-1)+i*.098,hit.X,hit.Y,hit.Z,3.17+.38*i,colors75[(i+j)%5+1],15,.48,V(-s*.4,3+2*i,-5))
  end
 end
 local last=false
 local function collapse(t)
  if t<73.65 and not last then return end
  last=t>=73.65
  for j,v in strata do
   local pieces,b,w,floor,base,lamp,s=unpack(v)
   local u=glide(t,74.015+.107*(j-1),74.91+.04*(j-1))
   w.Transparency=u>0 and 1 or 0
   floor.CFrame=u>0 and base*C(0,3,-5) or off
   lamp.Brightness=math.min(u*12,1)*(1.36+.29*sin(t*41))
   for i,r in pieces do
    local p,cf,x,y=unpack(r)
    if u>0 then
     local h=math.clamp(u*1.33-.15*(1+sin(x*1.51)),0,1)
     local k=h*h
     local fall=math.min(y-1,14.6*k)
     local spin=17*sin(x*.67)+s*11
     p.CFrame=b*C(-s*k*(.8+1.2*cos(i)),.53*sin(pi*h)-fall,k*(3+2*cos(i*.71)))*rot(21*k,15*k*sin(x),spin*k)*cf*rot(9*k*cos(i),0,22*k*sin(i))
    else p.CFrame=p.Parent==crew and off or b*cf end
   end
  end
  for _,v in fire do
   local cf,a,b,c,k,j=unpack(v)
   local h=smooth(t,74.05+.107*(j-1),74.61+.014*k)
   if h>0 then
    local tall=(5.45+1.9*sin(k+32*t)+1.31*cos(13*t+7*k))*h
    a.Size=V(1.96,tall+1.3,1.38);b.Size=V(1.22,tall*.71+.65,1.12)
    a.CFrame=cf*C(0,tall*.4,1.16)*rot(0,0,15*sin(k+17*t))
    b.CFrame=cf*C(0,tall*.23,1.75)*rot(0,0,-13*cos(k+26*t))
    c.Size=V(3,5,2.5)*(.25+.8*h)
    c.CFrame=cf*C(1.49*sin(k),4.21+(6+k%5)*h,1.1)
    c.Transparency=.45+.18*cos(k)
   else a.CFrame=off;b.CFrame=off;c.CFrame=off end
  end
  if t>=73.65 then
   local a=cam.CFrame
   local f=cam.FieldOfView
   local lift=smooth(t,73.65,74.09)
   local crash=smooth(t,74.6,74.92)
   local shake=hop(t,74.6,74.93,1)
   camera(.22+.27*shake*sin(t*65),5.13+5.53*crash,16.61+3.61*crash,0,7.9+2*crash+.8*shake,-14,75+5*crash)
   cam.CFrame=a:Lerp(cam.CFrame*rot(0,0,-3.4*shake*sin(t*48)),lift)
   cam.FieldOfView=f+(cam.FieldOfView-f)*lift
  end
 end
 -- A demonstration on the chalkboard, then the real thing on the shutter.
 local silk=model('Fire drill • a repeated silhouette',crew)
 local strands={}
 for j=0,7 do
  local a=rot(0,0,45*j)
  for _,r in {0,.64,1.21} do
   local p=part(silk,'Silk',off,.068,.068,.064,'FBF6DD')
   table.insert(strands,{p,a,r,j})
  end
 end
 local ember=ball(silk,'Hot center',off,.27,'FFD632',neon)
 local function burn(t)
  local school=t>=10.066 and t<12.56
  local shop=t>=41.47 and t<42.95
  if not school and not shop then
   for _,v in strands do v[1].CFrame=off end
   ember.CFrame=off
   return
  end
  local b=school and at(139.27,8.21,-6.42) or at(-6.63,10.31,-12.32)*rot(0,18,0)
  local f=school and smooth(t,11.67,12.46) or smooth(t,42.54,42.94)
  local size=school and 1.08 or 1.68
  for _,v in strands do
   local p,a,r,j=unpack(v)
   local u=math.clamp((f-.08*(j%3))*1.22,0,1)
   local k=size*math.max(.01,1-u)
   p.Size=V(r==0 and .08 or r*.83,r==0 and 1.55 or .076,.075)*k
   p.CFrame=b*a*C(.18*u,(r==0 and .76 or r)*size+1.93*u,0)*rot(0,0,(j%2==0 and 1 or -1)*141*u)
   p.Color=RGB(u>.01 and 'FF8124' or 'FFEDBE')
   p.Material=u>.01 and neon or Enum.Material.SmoothPlastic
   p.Transparency=u
  end
  ember.CFrame=f<.02 and off or b*C(.3*sin(16*f),1.51*f,0)
  ember.Size=V(1,1,1)*(.14+.55*sin(pi*f))
  ember.Transparency=f
 end
 function acting.festival(t)
  burn(t)
  L.ClockTime=.09
  L.OutdoorAmbient=RGB('818CAF')
  L.Ambient=RGB('797993')
  cold.Brightness=t<63.8 and .66 or 0
  blue.Brightness=t<63.8 and .29 or 0
  stage.Brightness=.41
  fillDesk.Brightness=.42
  soot(t);partyDances(t);gag(t);collapse(t);year(t)
 end
end
