-- Cast. Rig pivots use the same positive-Z facing as the field camera.
local function ovalPart(n,c,d,p,m)
 local q=part(n,c,d,p,m)
 local mesh=Instance.new("SpecialMesh");mesh.MeshType=Enum.MeshType.Sphere;mesh.Parent=q;q.CastShadow=false
 return q
end
local function model(n,p)
 local m=Instance.new('Model');m.Name=n;m.Parent=p or group;m.WorldPivot=C(origin);return m
end
local function toy(title,scale)
 local saved=group;local m=model(title);group=m
 ovalPart('Float','FFB000',V(4,2.55,2.8),V(0,0,0))
 ovalPart('Crown','FFD51B',V(2.48,2.3,2.39),V(.94,1.47,0))
 ovalPart('Bill','FF590C',V(1.66,.48,1.62),V(2.42,1.25,0))
 ovalPart('Bill lower','E94710',V(1.23,.29,1.26),V(2.46,1.06,0))
 ovalPart('Tail','FFCA07',V(.9,1.46,1.34),V(-1.58,.59,0))
 for _,k in {-1,1} do
  ovalPart('Wing','FF9500',V(1.98,1.24,.57),V(-.45,.21,1.21*k))
  ovalPart('Eye','121429',V(.61,.69,.41),V(1.36,1.75,1.038*k))
  ovalPart('Catchlight','FFFFFF',V(.19,.19,.14),V(1.46,1.86,1.235*k),M.Neon)
  ovalPart('Cheek','FF8028',V(.46,.23,.18),V(.97,1.29,1.168*k))
 end
 m:ScaleTo(scale);group=saved
 return m
end
local function ripples(count)
 local pool={}
 for j=1,count do
  pool[j]={}
  for i=1,28 do
   local q=part('Wake','A9F5FF',V(1,1,1),V(0,0,0));q.CastShadow=false
   pool[j][i]=q
  end
 end
 return function(point,t,size,tilt)
  for j,row in pool do
   local u=(.71*t+j/count)%1
   local r=(2+u*2.35)*size
   for i,q in row do
    local function endPoint(k)
     local a=k*pi/14;return point+V(cos(a)*r*.98,tilt*sin(a)*r,sin(a)*r*.88)
    end
    rod(q,endPoint(i),endPoint(i+1),size*.071)
    q.Transparency=.38+.62*u
   end
  end
 end
end
set('Survey pontoon',O)
local floatDuck=toy('Pip | lake buoy',2.73)
local wake=ripples(3)
local function engineer()
 local rig=group
 local torso=model('Maya | safety vest');group=torso
 local function block(n,c,x,y,z,w,h,d)
  return part(n,c,V(w,h,d),V(x,y,z))
 end
 block('Coveralls','143D67',0,0,0,2.01,2.2,1.1)
 for _,k in {-1,1} do
  block('Safety vest','FF5911',.622*k,.01,.02,.8,2.16,1.17)
  block('Reflective tape','FFE343',.67*k,.26,.622,.19,1.67,.04)
  block('Reflective tape','FFFBE4',.62*k,-.34,.64,.81,.24,.04)
 end
 block('Radio','202634',-.55,.5,.72,.39,.55,.26)
 block('Antenna','192032',-.68,.92,.72,.071,.34,.11)
 block('Signal','61FFD9',-.55,.6,.867,.22,.09,.04)
 block('Belt','15243D',0,-.96,.02,2.12,.36,1.2)
 block('Buckle','D9EBE8',0,-.96,.65,.44,.29,.13)
 local legs,arms={},{}
 for _,sign in {-1,1} do
  local g=model('Boot',rig);group=g
  block('Denim','193868',0,-.98,0,.93,1.92,.95)
  block('Rubber boot','152137',0,-1.84,.1,1,.64,1.28)
  block('Sole','FFB234',0,-2.15,.1,1,.13,1.28);legs[sign]=g
  g=model('Arm',rig);group=g
  block('Sleeve','1464A0',0,-.48,0,.84,1.72,.91)
  block('Cuff','F9CB0D',0,-1.04,0,.86,.24,.922)
  block('Hand','FFBC67',0,-1.64,0,.81,.64,.85);arms[sign]=g
 end
 local head=model('Saffron hard hat',rig);group=head
 block('Face','FFBD67',0,0,0,2.04,1.87,1.81)
 block('Hair','462634',0,.14,-.53,2.23,2.1,1.27)
 for _,k in {-1,1} do
  block('Side curl','582E25',k*.97,.27,.47,.23,1.02,.83)
  block('Ear pad','0C2034',k*1.12,.02,0,.34,.88,.82)
  block('Headset','FEB10E',k*1.25,.02,0,.26,.72,.66)
 end
 cyl('Hard hat','FFB100',V(.62,2.59,2.59),V(0,.95,0))
 ovalPart('Hard hat','FFBF13',V(2.49,1.2,2.49),V(0,1.18,0))
 cyl('Visor','FF9D0D',V(.145,2.93,2.93),V(0,.73,.18))
 block('Helmet stripe','FFDF41',0,1.51,0,.3,.6,1.68)
 block('Lamp mount','233045',0,1.17,1.19,.66,.52,.31)
 block('Head torch','FFF3BB',0,1.17,1.362,.48,.29,.055)
 local eyes={}
 for _,k in {-1,1} do
  local function oval(n,col,x,y,z,sx,sy)
   return ovalPart(n,col,V(sx,sy,.091),V(x,y,z))
  end
  oval('Blush','FB7F57',.71*k,-.29,.92,.32,.175)
  eyes[k]={oval('Liner','162034',k*.42,.066,.927,.67,.81),
   oval('Sclera','FFFDF1',k*.42,.066,.966,.56,.693),
   oval('Iris','151124',k*.41,.04,1.005,.295,.41),
   oval('Spark','FFFFFF',k*.41,.154,1.051,.091,.112),
   block('Brow','392633',.405*k,.56,.92,.53,.091,.074)}
 end
 local mouth=ovalPart('Jaw','331D29',V(.71,.36,.096),V(0,-.54,.925))
 local tongue=ovalPart('Tongue','FF7172',V(.45,.17,.09),V(0,-.61,.956))
 local teeth=block('Grin','FFFFFF',0,-.48,.969,.56,.14,.043)
 group=rig
 return function(t,base)
  local check=ramp(t,25.83,26.30)*(1-ramp(t,26.53,26.94))
  local shock=ramp(t,25.94,26.34)*(1-ramp(t,29.9,30.73))
  local shrug=ramp(t,26.48,26.97)*(1-ramp(t,27.77,28.6))+ramp(t,40.55,40.94)*(1-ramp(t,42,42.85))
  local poke=ramp(t,35.51,36.25)*(1-ramp(t,37.16,37.65))
  local point=ramp(t,4,4.53)*(1-ramp(t,5.37,6))+ramp(t,20.72,21.38)*(1-ramp(t,22.14,22.64))+poke
  local waveOn=ramp(t,1.63,2.26)*(1-ramp(t,2.84,3.51))+ramp(t,42.63,43.15)
  local hold=1-ramp(t,5.92,6.57)
  local talk=(t>5.1 and t<6.51) or (t>20.93 and t<21.41) or (t>34.23 and t<36.26) or (t>40.56 and t<41.9)
  local smirk=ramp(t,34.16,34.63)*(1-ramp(t,36.31,36.86))
  local leap=ramp(t,40.5,40.82)*(1-ramp(t,40.82,41.13))
  local bo=sin(5*t)
  local c=base*C(-.24*check,3.28+.49*leap-.48*poke-.46*check+.041*bo-.15*shrug,0)*A(-.05,0,.04*bo)
  torso:PivotTo(c)
  local face=c*C(0,2.04,0)*A((.13+.22*check+.066*shock+.1*point-.12*waveOn),-.33*shock+.18*point+.14*bo-.18,.135*shrug+.05*bo-.21*smirk)
  head:PivotTo(face)
  for _,k in {-1,1} do
   legs[k]:PivotTo(base*C(k*.52,2.2,.04*k))
   local raise=shrug*1.77+(k>0 and waveOn*(2.4+.42*sin(t*12)) or 0)+.12*sin(5*t+k)
   if k<0 then raise+=hold*.48 end
   local reach=ramp(t,20.75,21.43)*(1-ramp(t,22.13,22.63))
   if k>0 then raise+=poke*.38+reach*(-.21+.86*ramp(t,21.65,22.07)) end
   arms[k]:PivotTo(c*C(1.444*k,.74,0)*A(-.24*shock-(k<0 and 1.38*hold or 1.05*point+.34*reach),0,k*(.18+raise)))
   local e=eyes[k]
   local blink=(1-(k==1 and .85 or 0)*ramp(t,34.76,34.87)*(1-ramp(t,35.07,35.18)))-.9*math.max(0,1-abs((t+.2)%2.53-1.265)*13)
   for i=1,4 do
    local q=e[i];q.Size=V(q.Size.X,({.81,.695,.412,.119})[i]*math.max(.08,blink),q.Size.Z)
    q.CFrame=face*C(.42*k+(i>=3 and (-.109*shock-.093*point+.036*bo) or 0),.05-(i>=3 and .118*check or 0)+(i==4 and .1 or 0),.888+.04*i)
   end
   e[5].CFrame=face*C(.41*k,.53+.173*k*smirk+.12*shock+.064*k*shrug,.935)*A(0,0,k*(.17-.38*shock))
  end
  mouth.Size=V(.8-.39*shock+.26*smirk+.16*leap,.38+.19*shock+.065*bo+(talk and .19*sin(t*27) or 0),.105)
  teeth.Transparency=(shock>.35 or (talk and sin(t*27)>.3)) and 1 or 0
  tongue.Size=V(.47-.21*shock,.17,.094)
 end
end
local act=engineer()
local LAB=V(-2600,800,0)
act(0,C(LAB+V(.1,1.08,-2.44)))
local function pontoon(t,h)
 local u=ramp(t,0,1.41)*(1-ramp(t,43.1,44.70))
 local radius=66-19*(1-(1-u)^2)+34*ramp(t,12,13)*(1-ramp(t,16,19))
 local x=-13+5*u
 local p=O+V(x+.58*sin(t*2.6),h+.53+.193*sin(t*5),radius)
 floatDuck:PivotTo(C(p)*A(.081*sin(5*t),.30+.46*u+.21*sin(4*t),.105*sin(4*t)))
 wake(V(p.X,O.Y+h+.27,p.Z),t,2.35,0)
end
