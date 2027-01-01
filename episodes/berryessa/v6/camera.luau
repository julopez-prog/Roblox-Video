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
 local snap=0
 -- One shot can move as long as it locks before the measurement.
 if (t>=1.56 and t<7.8) or (t>=18.43 and t<31.13) or (t>=34.15 and t<44.71) then
  mode=2
  pt,one,two,h,qFlow=experiment(t)
  local intro=(1-ramp(t,1.96,2.79))
  local duck=ramp(t,4.61,5.24)*(1-ramp(t,5.93,6.81))
  local flag=ramp(t,18,18.42)*(1-ramp(t,19.15,20.79))
  local inspect=ramp(t,26.09,26.6)*(1-ramp(t,27.05,27.64))
  local pipe=ramp(t,27.19,28.48)*(1-ramp(t,30.25,31.19))
  local wink=ramp(t,33.62,34.11)*(1-ramp(t,35.49,36.54))
  local pull=ramp(t,36.31,36.95)*(1-ramp(t,37.3,38.22))
  local win=ramp(t,39.73,40.52)*(1-ramp(t,40.72,41.2))
  local party=ramp(t,40.77,41.41)
  local prize=ramp(t,41.93,43.17)
  local x=-.36*intro-1.33*duck-1.26*flag-.26*inspect+.23*pipe+.51*pull-.94*win
  local y=4.46+1.78*intro+.94*duck-2.15*flag+1.35*inspect-1.25*pipe+1.57*wink-.78*pull-.19*win+1.48*party-1.225*prize
  local zoom=5.45*intro+5.1*duck+6.43*flag+4.21*inspect+4.22*pipe+5.36*wink+3*pull+5.88*win+3.58*party-3.88*prize
  local pan=-1.37*intro+.86*duck-.63*inspect+.91*wink+.37*party-.56*prize
  eye=LAB+V(x+pan,y+.29,15.6-zoom)
  aim=LAB+V(x,y,0)
  roll=.053*intro-.056*duck-.036*inspect+.078*wink-.038*win+.025*party*sin((t-41.145)*pi/.407)
  if t>20.79 and t<26 then eye=LAB+V(0,4.75,15.6);aim=LAB+V(0,4.46,0) end
 elseif t<1.56 or t>=44.71 then
  local a=t>=44.71 and t-45 or t
  animateLake(a)
  local e=ramp(a,-.29,.52)
  eye=O+V(-20+9*e,83+17*e,101+14*e);aim=O+V(0,-3,13-5*e)
  pt=O;one=O+V(-36,0,0);two=O+V(36,0,0)
 elseif t<9.39 then
  mode=4;underwater(8.86+(t-7.8)*1.12)
  local u=ramp(t,7.68,9.51)
  eye=U+V(-39+76*u,-76+54*u,133-48*u);aim=U+V(0,-35+18*u,0);pt=aim
 elseif t<11.55 then
  local a=10.65+(t-9.39)
  animateLake(a);mode=3
  local k=ramp(t,9.39,10.65)
  local v=ramp(t,10.76,11.73)
  eye=O+V(-18+30*k,126+32*k-67*v,91-41*k+34*v)
  aim=O+V(0,-4,0)
  pt=O;one=O+V(-36,0,0);two=O+V(36,0,0)
 elseif t<12.54 then
  mode=5;animateSection(t+1.9,6)
  local k=ramp(t,11.48,12.5)
  eye=S+V(76-77*k,-103+79*k,555-362*k);aim=S+V(76-77*k,-103+79*k,12);pt=aim
 elseif t<13.16 then
  animateLake(t+2.26)
  local u=ramp(t,12.54,13.16)
  eye=O+V(-24+16*u,28+u*20,71-41*u);aim=O+V(0,-7,7);pt=aim
 elseif t<15.2 then
  mode=6;pt=plunge(t+2.3)
  local y=math.min(-.28,pt.Y-D.Y+18)
  eye=D+V(0,y,0);aim=D+V(0,y-29,-12)
  fov=81;roll=.15*sin((t-13.16)*1.98)
 elseif t<16.60 then
  mode=7;animateSection(t+2.3,6)
  pt=S+filled(t+2.3,elapsed(t+2.3),-1)+V(0,0,20)
  local u=math.max(0,t-15.74)
  local j=1.52*sin(u*59)*math.exp(-u*14)
  local pan=ramp(t,15.67,16.66)
  local cx=mix(3,56.65,pan)
  local cy=mix(-157,-225,pan)+j
  eye=S+V(cx,cy,221);aim=S+V(cx,cy,12)
 elseif t<18.43 then
  mode=10;pt=outlet(t+2.3)
  local u=ramp(t,16.61,18.19)
  eye=X+V(-32+20*u,26+28*u,60+9*u);aim=X+V(-1-2*u,11-10*u,1+32*u);fov=58
 else
  mode=9
  local bathH=bath(34.07+(t-31.13)*2.28)
  local v=ramp(t,31.32,32.69)*(1-ramp(t,33.63,34.21))
  local x=.22+5.25*v
  local y=1.05+.91*v
  eye=B+V(x,4.57,44-19*v);aim=B+V(x,y,0)
  pt=B+V(-2.1,-4.61,3);one=B+V(8.18,2.24,2.5);two=B+V(8.18,bathH,2.5)
 end
 -- Timed recoil returns to the authored pose. No shake during the drop.
 for _,v in {{1.08,.013},{6.60,.022},{15.74,.013},{17.49,.012},{26.35,.019},{36.55,.012},{40.52,.023},{43.19,.012}} do
  local a=t-v[1]
  if a>=0 and a<.32 then snap+=math.exp(-14*a)*v[2]*cos(66*a) end
 end
 one=one or pt;two=two or pt
 camera.CameraType=Enum.CameraType.Scriptable
 camera.FieldOfView=fov;camera.CFrame=CFrame.lookAt(eye,aim)*A(-snap,.35*snap,roll+.72*snap);camera.Focus=C(aim)
 for i,q in markers do
  local alpha=ramp(t,13.25,13.39)*(1-ramp(t,17.66,17.93))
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
