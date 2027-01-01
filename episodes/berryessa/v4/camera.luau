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
 local h,qFlow=head(t),discharge(t)
 local roll=0
 if (t>=2.80 and t<8.86) or (t>=21.10 and t<34.07) or (t>=42.84 and t<44.70) then
  mode=2
  pt,one,two,h,qFlow=experiment(t)
  local close=.66*ramp(t,31.56,33.32)*(1-ramp(t,33.7,34.5))+.61*ramp(t,42.84,43.84)
  local flag=ramp(t,20,21)*(1-ramp(t,21.46,22.94))
  local intro=(1-ramp(t,3.0,5.53))
  -- Lock the optical center and magnification while the level actually falls.
  eye=LAB+V(-.81*intro-1.24*flag,4.75-2.1*flag+1.08*close+1.35*intro,15.6-6.93*flag-5.51*close-3.58*intro)
  aim=LAB+V(-1.24*flag,4.46-2.1*flag+1.08*close+1.35*intro,0)
 elseif t<2.80 or t>=44.70 then
  animateLake(t)
  eye=O+V(-11,100,115);aim=O+V(0,-3,8)
  pt=O;one=O+V(-36,0,0);two=O+V(36,0,0)
 elseif t<10.65 then
  mode=4;underwater(t)
  local u=ramp(t,8.7,10.82)
  eye=U+V(-35+70*u,-76+40*u,133-39*u);aim=U+V(0,-35+15*u,0);pt=aim
 elseif t<13 then
  animateLake(t);mode=3
  local k=ramp(t,10.65,11.92)
  local v=ramp(t,12.16,13.1)
  eye=O+V(-18+30*k,134+24*k-89*v,91-41*k+47*v)
  aim=O+V(0,-4,0)
  pt=O;one=O+V(-36,0,0);two=O+V(36,0,0)
 elseif t<14.79 then
  mode=5;animateSection(t,h)
  local k=ramp(t,13,14.42)
  eye=S+V(-2+80*k,-20-83*k,189+366*k);aim=S+V(-2+80*k,-20-83*k,12);pt=aim
 elseif t<15.46 then
  animateLake(t)
  local u=ramp(t,14.79,15.46)
  eye=O+V(-24+16*u,28+u*20,71-41*u);aim=O+V(0,-7,7);pt=aim
 elseif t<17.50 then
  mode=6;pt=plunge(t)
  local y=math.min(-.28,pt.Y-D.Y+18)
  eye=D+V(0,y,0);aim=D+V(0,y-29,-12)
  fov=81;roll=.15*sin((t-15.46)*1.98)
 elseif t<18.90 then
  mode=7;animateSection(t,h)
  pt=S+filled(t,elapsed(t),-1)+V(0,0,20)
  local u=math.max(0,t-18.04)
  local j=1.52*sin(u*59)*math.exp(-u*14)
  local pan=ramp(t,17.97,18.96)
  local cx=mix(3,56.65,pan)
  local cy=mix(-157,-225,pan)+j
  eye=S+V(cx,cy,221);aim=S+V(cx,cy,12)
 elseif t<21.10 then
  mode=10;pt=outlet(t)
  local u=ramp(t,18.91,20.42)
  eye=X+V(-32+20*u,26+28*u,60+9*u);aim=X+V(-1-2*u,11-10*u,1+32*u);fov=58
 elseif t<41.00 then
  mode=9
  local bathH=bath(t)
  local u=ramp(t,34.07,34.73)*(1-ramp(t,35,36.12))
  local v=ramp(t,35.58,37.04)*(1-ramp(t,38.35,39.2))
  local x=.22-u*1.13+4.87*v
  local y=1.05-3.14*u+.91*v
  eye=B+V(x,4.57-4*u,48-22*u-16*v);aim=B+V(x,y,0)
  pt=B+V(-2.1,-4.61,3);one=B+V(8.18,2.24,2.5);two=B+V(8.18,bathH,2.5)
 else
  mode=8;animateSection(t,h)
  eye=S+V(-37,-2,100);aim=S+V(-37,-2,12)
  one=S+V(-37.5,0,14);two=S+V(-37.5,h,14);pt=one
 end
 one=one or pt;two=two or pt
 camera.CameraType=Enum.CameraType.Scriptable
 camera.FieldOfView=fov;camera.CFrame=CFrame.lookAt(eye,aim)*A(0,0,roll);camera.Focus=C(aim)
 for i,q in markers do
  local alpha=ramp(t,15.55,15.69)*(1-ramp(t,19.96,20.23))
  q.Transparency=1-alpha
  if alpha>0 then
   local v=(eye-pt).Magnitude*.096*math.tan(fov*pi/360)*(1+.03*sin(8*t))
   local w=v*({1,.91,.741,.209})[i]
   q.Size=V(.051,w,w)
   q.CFrame=CFrame.lookAt(pt+(eye-pt).Unit*v*.67,eye)*C(i==4 and -v*.11 or 0,i==4 and v*.093 or 0,-i*.086)*A(0,pi/2,0)
  end
 end
 local function project(p)
  local v=camera:WorldToViewportPoint(p)
  local sz=camera.ViewportSize
  return string.format('%.5f,%.5f',.5+(v.X-.5*sz.X)/(sz.Y*9/16),v.Y/sz.Y)
 end
 return string.format('%.5f,%d,%s,%s,%s,%.3f,%.3f',t,mode,project(pt),project(one),project(two),h,qFlow)
end
return {frame=frame}
