-- Replay the countdown on a shorter clock, keep score cues in real seconds.
do
 local marks={{63.8,63.8},{64.82,66},{66.12,68.48},{66.34,68.87},{67.31,69.98},{67.47,70.16},{68.51,71.62},{69.05,72.18},{69.65,73},{70.18,73.67},{70.61,74.15},{75,74.999}}
 function acting.map(t)
  if t>=52.94 and t<54.52 then return 54.8+1.85*glide(t,52.94,54.52)
  elseif t>=54.52 and t<56.05 then return 56.65+1.81*glide(t,54.52,56.05)
  elseif t>=56.05 and t<57.58 then return 58.48+.65*glide(t,56.05,57.58)
  elseif t>=57.58 and t<58.96 then return 59.13+1.11*glide(t,57.58,58.96)
  elseif t>=58.96 and t<60.53 then return 52.95+1.82*glide(t,58.96,60.53)
  elseif t>=60.53 and t<62.16 then return 60.25+1.9*glide(t,60.53,62.16) end
  if t<63.8 then return t end
  for j=2,#marks do
   local a,b=marks[j-1],marks[j]
   if t<=b[1] then return a[2]+(b[2]-a[2])*glide(t,a[1],b[1]) end
  end
  return t
 end
 local parked=at(0,-113,0)
 local payload=model('Roof of the mouth')
 local salvo={}
 for i=-1,1 do
  local m=film.rockets[i][1]:Clone()
  m.Parent=set
  m:ScaleTo(.31)
  salvo[i]=m
  showBurst(31,59.77+.107*math.abs(i)+.04*i,515.32+2.1*i,9.68,-.53,3.3,colors75[3+i],23,.004,V(515.3+2.1*i,9.68,-.53))
 end
 for i=-3,3 do
  ellipsoid(payload,'Palate',at(0,11+.23*cos(i),i*2.15),26,2.19,3.71,i%2==0 and 'BE3356' or 'DF4C6B')
 end
 local lamp=point(payload,at(.35,8,-1),'FFAE57',15)
 local function launch(t)
  local climb=smooth(t,58.62,59.85)
  local jolt=hop(t,59.77,60.22,1)
  payload:PivotTo(at(515,.26*jolt,0))
  lamp.Brightness=.62+1.14*jolt
  for i,m in salvo do
   local impact=59.77+.107*math.abs(i)+.04*i
   local d=glide(t,58.63+.21*math.abs(i),impact)
   local f=.34*d+.66*d*d
   m:PivotTo(t>=impact and parked or at(515.64+1.25*i+(.85*i-.32)*f,1.59+6.7*f-.61*math.abs(i)*(1-f),1.9-2.48*f)*rot(-16+13*f,0,-i*7))
  end
  playActor(kid,512.87,.16+.22*sin(t*10),.05,15,11+12*jolt,5,-4-44*climb,-57-67*climb,19+98*climb,t<59 and 'Gasp' or t<59.77 and 'Sob' or 'KO',17*sin(t*9))
  camera(514.32+1.8*climb+.11*jolt*sin(t*71),4.06-1.98*climb,11.11-3.86*climb,514.79+.53*climb,3.01+5.68*climb+.2*jolt*cos(t*50),.36,62+5*climb)
  effects(t,31)
  flash.Brightness=math.min(flash.Brightness,.75)
 end
 -- Sky shells, window-height shells and finally a ring at pavement height.
 for i=1,23 do
  local s=i%2==0 and 1 or -1
  showBurst(32,70.93+.046*i,s*(1.5+(2.7*i)%10),13+(3.75*i)%15,-12-i%7,4.2+i%5,colors75[i%5+1],18,.43+.048*(i%4),V(s*(3+i%6),2,-11))
 end
 for i=1,6 do
  local s=i%2==0 and 1 or -1
  showBurst(32,71.98+.051*i,s*(6.2+i%6),5.8+(i*1.74)%6,-13-i%4,3.4+i%3,colors75[i%5+1],16,.33,V(-s*3,12,-8))
 end
 for i=1,10 do
  local x=(i%2==1 and 1 or -1)*(.5+i*.49)
  showBurst(32,73.13+.062*i,x,1.24+(i%4)*.63,-4+i%7,1.96+(i%3),colors75[(i+2)%5+1],14,.18,V(0,1,-5))
 end
 for i=1,18 do
  showBurst(32,74.24+i*.034,10*sin(2*i),23+i%5*4,-19-i%7,3.5+i%4,colors75[i%5+1],19,.39,V(0,1,-4))
 end
 local wild=rocket("Aria's runaway", '892BFF')
 wild:ScaleTo(1.29)
 local wick={}
 for i=1,15 do wick[i]=ball(set,'Hot fuse',parked,.42-.019*i,i%3==1 and "FFD8FF" or "AC32FF",neon) end
 local function pivot(t)
  local tilt=smooth(t,72.53,72.96)
  local fly=glide(t,72.91,73.17)
  local returnTrip=glide(t,73.25,74.653)
  local q=.24*returnTrip+.76*returnTrip^3
  local x,y,z=.82-.78*fly,4.28-3.14*fly,4.12-9*fly
  if t<73.17 then
   return at(x,y+.32*sin(tilt*pi),z)*rot(-99*tilt,0,9-44*sin(tilt*pi))
  end
  local spin=smooth(t,73.17,73.44)
  return at(.04-4.2*sin(q*pi*2)*(1-q),1.14+3.81*q+2.41*sin(pi*q),-4.88+20.9*q)*rot(-99-180*spin-24*(1-q),45*sin(q*6)*(1-q),-15*sin(q*pi))
 end
 local function encore(t)
  local up=smooth(t,70.58,71.55)
  local down=smooth(t,71.5,72.25)
  local e=smooth(t,72.16,72.53)
  local slope=smooth(t,72.58,73)
  local back=smooth(t,72.91,73.5)
  local run=glide(t,73.15,74.86)
  local scatter=smooth(t,73.13,74.76)
  local hit=glide(t,74.61,75)
  local shock=math.min(1,hit*1.28)
  local r=sin(18*t)
  local shout=t<73.1
  for i,a in film.neighbors do
   local s=i%2==1 and -1 or 1
   local row=math.floor((i-1)/2)
   local k=glide(t,73.1+.036*(i%4),74.77)
   local leap=math.abs(sin(10*t+1.36*i))
   local h=leap*(.88+.2*cos(i))+hop(k,0,.53,2.42)
   local step=sin(t*21+i)*k*72
   playActor(a,s*(2+row*1.32+8*k*k),h,-6.65-(row%2)*4+12*k,s*(-12+62*k),s*(3-18*k),-s*8,-15+12*k,-101+27*leap,135-52*leap,shout and 'Cheer' or 'Oops',step,step,-step)
  end
  local jump=.78*math.abs(r)
  local j=12.6*scatter
  local tip=at(.53+j,5.07+.35*jump,-.24+5*run)*rot(0,0,7-18*run+3*sin(9*t))
  mop:PivotTo(tip)
  dial:PivotTo(tip*C(0,6.87,0)*rot(0,0,12*sin(8*t)))
  playActor(james,1.92+j,.35*jump,5*run,-8+66*run,-5-7*r,-4,-13,-21,57+37*r,shout and 'Dead' or 'Sob',58*r*run,-51,-22)
  playActor(film.dean,-2.34-j,jump,-.6+7*run,19-86*run,3*r,-9,-6,-98,24+28*r,shout and 'Grin' or 'Dizzy',56*r*run)
  film.score:PivotTo(at(-3.04-j,5.31+jump,.1+7*run)*rot(0,0,8+4*r))
  playActor(kid,-4.62-6*scatter,jump+hop(run,0,.48,1.36),.6+8*run,18-71*run,-7*r,4,-10,-111,105+r*21,shout and 'Joy' or 'Gasp',63*r*run)
  playActor(eric,4.67+7*scatter,.91-jump+hop(run,0,.55,2.14),-.81+9*run,-22+66*run,7*r,-3,-12,-115+r*24,121,t<71.89 and 'Starlit' or shout and 'Sus' or 'Yell',-66*r*run)
  local face=t<72.52 and 'Proud' or t<72.82 and 'Tiny' or t<73.3 and 'Gasp' or 'Sob'
  playActor(aria,-.68-6*(1-e)-9*scatter,.04+.16*math.abs(r)+hop(t,73.09,73.59,1.43),3.57+7*run,11+39*slope-108*run,4*r-19*slope,19-12*back,-8+20*slope,-44-86*slope,64+57*back,face,63*r*run,-38,-18)
  if t>=72.16 and t<74.62 then
   wild:PivotTo(pivot(t)+V(-6*(1-e),0,0))
   for i,p in wick do
    p.CFrame=(pivot(math.max(72.16,t-.0077*i))*C(.18*sin(t*37+i),-1.35-.049*i,.1*cos(i)))+V(-6*(1-e),0,0)
   end
  end
  effects(t,32)
  flash.Brightness=math.min(flash.Brightness,.57)
  local a=cam.CFrame
  local fov=cam.FieldOfView
  local reveal=smooth(t,70.52,70.89)
  camera(-.58+3*up-3.49*down+1.1*back,7.49+3.55*up-6.4*down+.5*back+12.3*hit,20.16-1.28*up+3*down-10.74*e+4*back+4*hit,.25+1.14*up-1.39*down,7.42+12.66*up-15.83*down+24.8*shock,-12.7*up+16.09*e-4*back,63+9*up-15*e+9*back+12*hit)
  cam.CFrame=a:Lerp(cam.CFrame*rot(0,0,-66*hit),reveal)
  cam.FieldOfView=fov+(cam.FieldOfView-fov)*reveal
 end
 function acting.encore(t)
  if t<63.8 then t=acting.time end
  wild:PivotTo(parked)
  for _,p in wick do p.CFrame=parked end
  for _,m in salvo do m:PivotTo(parked) end
  payload:PivotTo(parked)
  if t>=58.48 and t<60.24 then launch(t)
  elseif t>=70.52 then encore(t) end
 end
end
