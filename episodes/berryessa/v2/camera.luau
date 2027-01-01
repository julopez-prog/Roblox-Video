local camera=workspace.CurrentCamera
local markers={}
for i,color in {'12203C','FFFFFF','0073FF','FFFFFF'} do
 markers[i]=cyl("Magnified droplet",color,V(.08,1,1),V(0,0,0),A(0,pi/2,0))
 markers[i].CastShadow=false
end
local function frame(t)
 local mode,fov=1,53
 local eye,aim,pt,one,two
 local h=head(t)
 local roll=0
 if t<8.34 or (t>=33.15 and t<35.42) or t>=42.63 then
  animateLake(t)
  eye=O+V(-19,130,91);aim=O+V(0,-4,3)
  if (t>=1.93 and t<3.36) or (t>=7.15 and t<8.34) or (t>=33.15 and t<35.42) then
   mode=2
   local u=t<3.36 and ramp(t,1.93,3.36) or (t<8.34 and 1-ramp(t,7.15,8.34) or ramp(t,33.15,35.42))
   eye=O+V(-1+3*u,h+5.6,72+3*u);aim=O+V(.8,h+3.6,54)
  elseif t>=3.36 and t<7.15 then
   mode=3
   eye=O+V(20*sin((t-4.25)*.57),152-62*ramp(t,5.26,7.15),43+60*ramp(t,5.15,7.15))
   aim=O+V(0,-4,0)
  end
  pt=O;one=O+V(-36,0,0);two=O+V(36,0,0)
 elseif t>=35.42 and t<42.63 then
  mode=9
  local bathH=bath(t)
  local u=ramp(t,36.41,37.71)*(1-ramp(t,38.2,39.32))
  local v=ramp(t,39.28,40.36)*(1-ramp(t,41.93,42.64))
  local x=.22-u*1.13+4.87*v
  local y=1.05-3.14*u+.91*v
  eye=B+V(x,4.57-4*u,48-22*u-16*v);aim=B+V(x,y,0)
  pt=B+V(-2.1,-4.61,3);one=B+V(8.18,2.24,2.5);two=B+V(8.18,bathH,2.5)
 else
  animateSection(t,h)
  local a=elapsed(t)
  local mark=filled(t,math.max(0,a),-1)
  if a<0 then mark=V(-36+11.5*a/(1-.64*a),h*.43,0) end
  pt=S+mark+V(0,0,20)
  one=S+V(-37.5,0,14);two=S+V(-37.5,h,14)
  local x,y,d=-37,-2,100
  if t<14.5 then
   mode=4
   local u=ramp(t,8.34,10.05)
   x=-29-8*u;y=-14+12*u;d=165-68*u
  elseif t<22.86 then
   mode=5
   local u=ramp(t,14.5,15.5)
   -- Smooth the small change of tangent as the sheet sweeps past the lip.
   local aimX=mark.X
   if abs(a)<.39 then
    local function cx(v) return v<0 and (-36+11.5*v/(1-.64*v)) or path(v,-1).X end
    aimX+=((cx(a-.14)+cx(a+.14))*.5-aimX)*(1-ramp(abs(a),.22,.39))
   end
   x=mix(-37,aimX,u)
   y=mix(-2,mark.Y,u)-8*ramp(t,15.28,17.3)*(1-ramp(t,18,19.33))
   d=97-20*u+75*ramp(t,15.68,17.45)-31*ramp(t,18.5,20.91)
   roll=.09*sin(pi*ramp(t,18.38,21.64))
   if t>=16.31 and t<18.55 then
    one=S+V(-14,mark.Y-19,14);two=S+V(14,mark.Y-19,14)
   end
  elseif t<24.61 then
   mode=6
   x=162+46*ramp(t,22.86,24.28);y=-210;d=144
  elseif t<26.96 then
   mode=7
   local u=ramp(t,24.61,26.96)
   x=-3-34*u;y=-12+10*u;d=219-119*u
  else
   mode=8
  end
  eye=S+V(x,y,d);aim=S+V(x,y,12)
 end
 camera.CameraType=Enum.CameraType.Scriptable
 camera.FieldOfView=fov;camera.CFrame=CFrame.lookAt(eye,aim)*A(0,0,roll);camera.Focus=C(aim)
 for i,q in markers do
  local alpha=ramp(t,14.5,14.67)*(1-ramp(t,23.58,23.89))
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
