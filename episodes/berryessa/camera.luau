-- Bath overflow match cut
local B=V(5100,800,0)
set('Bath | overflow',B)
for j=-3,5 do for i=-7,7 do
 slab('Bathroom tile',(i+j)%2==0 and '60C5CB' or '4CB9C7',i*5,j*4,4.93,3.92,-6,1)
end end
slab('Porcelain','F3F4EE',0,-2,46,17,-2,2)
slab('Rolled edge','FFFAF1',0,6.63,46,1.14,-2.1,4)
slab('Bath water','26BDDB',0,-4.1,42,5,10,22)
slab('Surface','86F2EF',0,-1.63,42,.14,10,22)
for _,x in {-12,12} do slab('Tub','F9F5E8',x,-2,1.3,17,8,22) end
for i,d in {3.56,3.24,2.9,2.45} do
 cyl('Overflow',({'718396','F4FEFF','9BAFBA','102436'})[i],V(.14,d,d),V(0,1.1,-.96+i*.125),A(0,pi/2,0),M.Metal)
end
local duck=Instance.new('Model');duck.Name='Duck';duck.Parent=group
group=duck
ball('Body','FFBD08',V(4,2.86,2.65),V(0,0,0))
ball('Head','FFCE12',V(2.22,2.31,2.34),V(1.03,1.39,0))
ball('Wing','F6A110',V(1.97,1.26,.6),V(-.43,.1,1.15))
ball('Beak','FD631E',V(1.58,.61,1.4),V(2.04,1.25,.17))
ball('Eye','1C2034',V(.4,.4,.34),V(1.41,1.75,1.01))
ball('Glint','FFFFFF',V(.12,.12,.1),V(1.44,1.84,1.17))
duck.WorldPivot=C(B)
group=duck.Parent
for i=1,32 do
 ball('Suds','F7FEFF',V(.9,.72,.91)*rnd(.38,1.65),V(rnd(-9,10),-1.54,rnd(.5,8)))
end
local markers={}
set('Tracer',S)
for i,c in {'061E46','FFFFFF','0049FF','71EDFF'} do
 markers[i]=cyl('Water tracer',c,V(.22,3,3),V(0,0,0),A(0,pi/2,0),i==3 and M.SmoothPlastic or M.Neon)
 markers[i].CastShadow=false
end
local camera=workspace.CurrentCamera
local function frame(t)
 local eye,aim,fov,pt,one,two,mode
 local function view(base,x,y,z,dx,dy,angle)
  eye=base+V(x,y,z);aim=base+V(dx,dy,0);fov=angle
 end
 if t<9.6 or t>=43.47 then
  mode=1
  local z=t>43 and t-45 or t
  animateLake(z)
  local e=ramp(z,0,7.5)
  local dive=ramp(z,7.5,9.6)
  view(O,-23+56*e-74*dive,121+30*e-137*dive,88+100*e-151*dive,
   -30*dive,-6+14*e-12*dive,53-6*dive)
  aim+=V(0,0,-15*e*(1-dive))
  if z<0 then eye+=V(11,-6,20)*(-z/1.53) end
  pt=O+V(-52,4,0)
  one=O+V(-36,3,0);two=O+V(36,3,0)
 elseif t<40.13 then
  mode=2
  animateSection(t)
  local x,y,z,off=-6,4,181,0
  if t<16.8 then
   local k=ramp(t,9.6,15.96)
   x=-24+28*k;y=4-86*k;z=164+212*k;off=-62*(1-k)
  elseif t<24.6 then
   local k=ramp(t,16.8,19.34)
   x=4-21*k;y=-82+81*k;z=376-186*k-37*ramp(t,19.5,24.6)
  elseif t<32.95 then
   local u=ramp(t,24.6,28.08)
   local v=ramp(t,27.94,32.75)
   x=-17+30*u+186*v;y=-1-192*u-15*v-29*sin(pi*u);z=153+58*u+38*v
  else
   local k=ramp(t,33,36.98);local e=ramp(t,37,40.13)
   x=4-23*k+19*e;y=-68+69*k-53*e;z=348-211*k+160*e
  end
  view(S,x+off,y+8,z,x,y,51)
  local p=V(-53+9*ramp(t,10.4,14),head(t)+1,18)
  if t>22 then
   local u=sat((t-22)/2.6)
   p=V(-44+35*u,head(t)+1-34*u^3,18)
   if t>=24.6 then
    local d=28+164*ramp(t,24.6,27.65)+38*ramp(t,27.65,29.12)+192*ramp(t,29.12,32.74)
    p=track(d)+V(-9*(1-ramp(t,27,28)),9*ramp(t,27.4,29)-15*ramp(t,32.08,32.74),18)
   end
  end
  pt=S+p
  one=S+V(-36,0,14);two=S+V(36,0,14)
  if t>24.6 and t<32.95 then one=S+V(-14,-165,16);two=S+V(14,-165,16) end
 else
  mode=3
  local e=ramp(t,40.52,43.47)
  view(B,-2*(1-e),4-2.9*e,26-18*e,-.94*(1-e),.88+.22*e,48)
  duck:PivotTo(C(B+V(-4.4+.45*(t-40),-1.31+.18*sin(t*4),3.5))*A(.04,-.23,.08*sin(t*4)))
  pt=B+V(0,1.1,0);one=pt;two=pt
 end
 camera.CameraType=Enum.CameraType.Scriptable
 camera.FieldOfView=fov;camera.CFrame=CFrame.lookAt(eye,aim);camera.Focus=C(aim)
 local show=t>=10.67 and t<32.85
 for i,q in markers do
  q.Transparency=show and 0 or 1
  if show then
   local v=(eye-pt).Magnitude*.045*(1+.11*sin(6*t))*ramp(t,10.67,10.91)*(1-ramp(t,32.55,32.85))
   local w=v*({1,.9,.72,.24})[i]
   q.Size=V(.052,w,w)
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
