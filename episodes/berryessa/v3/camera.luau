local camera=workspace.CurrentCamera
local markers={}
for i,color in {'12203C','FFFFFF','0073FF','FFFFFF'} do
 markers[i]=cyl("Magnified droplet",color,V(.08,1,1),V(0,0,0),A(0,pi/2,0))
 markers[i].CastShadow=false
end
local function frame(t)
 L.FogStart=620
 local mode,fov=1,53
 local eye,aim,pt,one,two
 local h=head(t)
 local roll=0
 if (t>=2.83 and t<6.57) or (t>=23.95 and t<26.64) or (t>=31.24 and t<32.88) or (t>=42.93 and t<44.63) then
  mode=2
  pt,one=experiment(t);two=one
  local u=ramp(t,2.83,4.65)
  local close=ramp(t,5.08,5.95)*(1-ramp(t,6.11,6.6)) + ramp(t,31.24,31.79)*(1-ramp(t,32.21,32.93))+.68*ramp(t,42.93,43.84)
  eye=LAB+V(-1.15+u*1.53,6.68-.54*u,16.1-2.39*u-4.62*close)
  aim=LAB+V(-.23,4.35+1.05*close,0)
  if t>=23.95 and t<26.64 then
   local k=ramp(t,24,26.29)
   eye=LAB+V(-2.13+3*k,5.61,13.53-1.61*k);aim=LAB+V(-.51+k*.9,3.96,0)
  end
 elseif t<10 or t>=44.63 then
  animateLake(t)
  eye=O+V(-11,100,115);aim=O+V(0,-3,8)
  if t>=6.57 and t<10 then
   mode=3
   local k=ramp(t,6.57,8.15)
   local v=ramp(t,8.66,10)
   eye=O+V(-18+30*k,134+24*k-89*v,91-41*k+47*v)
   aim=O+V(0,-4,0)
  end
  pt=O;one=O+V(-36,0,0);two=O+V(36,0,0)
 elseif t<11.93 then
  mode=4;underwater(t)
  local u=ramp(t,9.84,12.07)
  eye=U+V(-35+70*u,-76+40*u,133-39*u);aim=U+V(0,-35+15*u,0);pt=aim
 elseif t<13.90 then
  mode=5;animateSection(t,h)
  local k=ramp(t,12.02,13.41)
  eye=S+V(-2+80*k,-20-83*k,189+366*k);aim=S+V(-2+80*k,-20-83*k,12);pt=aim
 elseif t<15.12 then
  animateLake(t)
  local u=ramp(t,13.9,15.16)
  eye=O+V(-24+16*u,28+u*20,71-41*u);aim=O+V(0,-7,7);pt=aim
 elseif t<17.36 then
  mode=6;pt=plunge(t)
  local y=math.min(-.28,pt.Y-D.Y+18)
  eye=D+V(0,y,0);aim=D+V(0,y-29,-12)
  fov=81;roll=.15*sin((t-15.12)*1.98)
 elseif t<19.04 then
  mode=7;animateSection(t,h)
  pt=S+filled(t,elapsed(t),-1)+V(0,0,20)
  local u=math.max(0,t-18.04)
  local j=2.71*sin(u*59)*math.exp(-u*14)
  eye=S+V(22,-184+j,221);aim=S+V(22,-184+j,12)
 elseif t<21.14 then
  mode=10;pt=outlet(t)
  local u=ramp(t,19.02,21.28)
  eye=X+V(-54+13*u,9+8*u,56+9*u);aim=X+V(0,9,14+14*u);fov=58
 elseif t<23.95 then
  mode=11;animateSection(t,h)
  local u=ramp(t,21.14,23.95)
  eye=S+V(78,-103,570-32*u);aim=S+V(78,-103,12);pt=aim
  one=S+V(-36,0,14);two=S+V(202,-222,16)
 elseif t<31.24 then
  mode=8;animateSection(t,h)
  eye=S+V(-37,-2,100);aim=S+V(-37,-2,12)
  one=S+V(-37.5,0,14);two=S+V(-37.5,h,14);pt=one
 elseif t<41.36 then
  mode=9
  local bathH=bath(t)
  local u=ramp(t,33.21,34.51)*(1-ramp(t,35,36.12))
  local v=ramp(t,36.08,37.16)*(1-ramp(t,38.35,39.2))
  local x=.22-u*1.13+4.87*v
  local y=1.05-3.14*u+.91*v
  eye=B+V(x,4.57-4*u,48-22*u-16*v);aim=B+V(x,y,0)
  pt=B+V(-2.1,-4.61,3);one=B+V(8.18,2.24,2.5);two=B+V(8.18,bathH,2.5)
 else
  animateLake(t)
  eye=O+V(-11,100,115);aim=O+V(0,-3,8);pt=aim
 end
 one=one or pt;two=two or pt
 camera.CameraType=Enum.CameraType.Scriptable
 camera.FieldOfView=fov;camera.CFrame=CFrame.lookAt(eye,aim)*A(0,0,roll);camera.Focus=C(aim)
 for i,q in markers do
  local alpha=ramp(t,15.42,15.54)*(1-ramp(t,19.96,20.23))
  q.Transparency=1-alpha
  if alpha>0 then
   local v=(eye-pt).Magnitude*.051*(1+.065*sin(8*t))
   local w=v*({1,.91,.741,.209})[i]
   q.Size=V(.051,w,w)
   q.CFrame=CFrame.lookAt(pt,eye)*C(i==4 and -v*.11 or 0,i==4 and v*.093 or 0,-i*.086)*A(0,pi/2,0)
  end
 end
 local function project(p)
  local v=camera:WorldToViewportPoint(p)
  local sz=camera.ViewportSize
  return string.format('%.5f,%.5f',.5+(v.X-.5*sz.X)/(sz.Y*9/16),v.Y/sz.Y)
 end
 return string.format('%.5f,%d,%s,%s,%s,%.3f,%.3f',t,mode,project(pt),project(one),project(two),head(t),discharge(t))
end
return {frame=frame}
