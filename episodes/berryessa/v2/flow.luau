-- The elapsed time of a packet is the coordinate along the section.
-- Local height accelerates under gravity. Slow the cutaway clock at the elbow.
local duckB=toy('Pip | water level witness',2.48)
local gauge={}
local bridge={}
local shallows={}
local drift={}
for i=1,144 do
 local r=rnd(.075,.41)
 drift[i]={ball('Air beads',i%2==0 and 'ADEFFF' or 'E4FEFF',V(r,r,r),V(0,0,0)),rnd(0,1),rnd(0,1),i%2==0 and 1 or -1}
end
for _,k in {-1,1} do
 shallows[k]=slab('Wall contact','149BC1',38*k,-10,4.85,20,9.45,.093)
 bridge[k]=slab('Rollover','15D4F4',37*k,0,4.32,2,14.55,.24)
end
for j=1,16 do
 gauge[j]=slab('Crest reference','FFCD09',-86+j*3.5,0,2.51,.67,14.91,.18,M.Neon)
end
local function elapsed(t)
 if t<18.77 then return t-15.67 end
 if t<20.88 then return 3.1+(t-18.77)*.22 end
 return 3.5642+(t-20.88)*.74
end
local function feed(t,a)
 -- Retain the tail of the last sheet below the crest.
 if t<12 then return 0 end
 return discharge(math.max(10,t-a))
end
local function path(a,k)
 if a<=3.1 then
  local y=math.max(0,(12+16.11*a)*a)
  -- Use a finite tangent at entry so the tracker cannot jump forward on the first frame.
  local z=sat(a/1.0)
  local x=36-25.6*math.min(1,(sqrt((y+.65)/28.65)-.150626*(1-z)^5))
  return V(x*k,-y,0)
 end
 if a<3.5642 then
  local r=24-10.4*k
  local b=pi*.5*(a-3.1)/.4642
  return V(24-r*cos(b),-192-r*sin(b),0)
 end
 local x=24+86*(a-3.5642)
 local p=math.max(0,x-178)
 return V(x,-216+10.4*k-(1.4+9.72*k)*ramp(x,24,139)-.006*p*p,0)
end
local strips,mist={},{}
for _,side in {-1,1} do
 for n=1,126 do
  local a,b=(n-1)*.047,n*.047
  if n<25 then a=1.128*((n-1)/24)^1.55;b=1.128*(n/24)^1.55 end
  local q=slab('Sheet',side<0 and '13D7F7' or '0DAFDE',0,0,1,1,15,.2)
  local edge=slab('Foam','C7FAFF',0,0,1,1,15.5,.15)
  table.insert(strips,{a,b,side,q,edge})
 end
end
for i=1,108 do
 local size=rnd(.16,1.16)
 mist[i]={ball('Breakaway','CCF7FF',V(1,1,1)*size,V(0,0,0)),rnd(0,1),rnd(0,1)}
end
local function filled(t,a,k)
 local q=feed(t,a)
 local r=path(a,k)
 local u=1-ramp(a,0,.97)
 local b=ramp(a,3.04,3.31)
 local variation=1+.102*sin(19*a-18*t+4*k)+.085*sin(37*a-31*t)
 local w=math.max(.02,(6.05/sqrt(1+a*1.28)+b*(k<0 and 5.7 or 2.9))*sqrt(q)*variation)
 return r+V(k*.78*sin(10*a-12*t)*ramp(a,1.2,1.9)*(1-b),u*math.min(w*.43,3),0),w
end
local function streak(q,p1,p2,w,z)
 local v=p2-p1;local r=(p1+p2)*.5
 q.Size=V(v.Magnitude+math.min(.7,w*.42),w,.18)
 q.CFrame=C(S+V(r.X,r.Y,z))*A(0,0,math.atan2(v.Y,v.X))
end
local function animateSection(t,h)
 for _,v in water do
  local x=v[4];local b=v[1]
  b.Size=V(v[5],h+184,20)
  b.Position=S+V(x,(h-184)/2,-1)
  v[2].Position=S+V(x,h-1.03,6)
  v[3].Position=S+V(x,h-.08,10)
 end
 detail(t,h)
 for k,v in bridge do
  local y=math.min(0,h)
  shallows[k].Size=V(4.83,31+y,.092)
  shallows[k].Position=S+V(38.6*k,(y-31)/2,9.65)
  v.Size=V(4.94,math.max(.02,h),.25);v.Position=S+V(37.48*k,h*.5,14.55)
  v.Transparency=h<=0 and 1 or 0
 end
 local duckX=-49.6+1.46*sin(t*1.77)
 duckB:PivotTo(C(S+V(duckX,h+.49+.29*sin(t*4),8))*A(.051,-.28,.098*sin(t*3.41)))
 for i,q in gauge do
  q.Transparency=((t>=8.34 and t<14.48) or (t>=26.96 and t<33.15)) and 1-ramp(t,8.34,8.76)*sat((t<14.48 and t-8.34 or t-26.96)*3-i*.12) or 1
 end
 for i,m in fish do m:PivotTo(C(S+V(-128+(i*26+t*(7+i*.22))%85,-13-i*9+sin(i+t*3),11))*A(0,.31*sin(t*7+i),.13*sin(t*3+i))) end
 for i,v in rain do
  local fade=ramp(t,9.98,10.65)*(1-ramp(t,25.13,26.68))
  local y=h+(1-(t*v[4]*1.21+v[3])%1)*90
  v[1].Transparency=1-.65*fade
  v[1].CFrame=C(S+V(v[2]+y*.12,y,19))*A(0,0,-.12)
 end
 for _,v in strips do
  local p,w=filled(t,v[1],v[3]);local p2,w2=filled(t,v[2],v[3])
  local q,e=v[4],v[5]
  local f=sat((math.min(w,w2)-.03)*2.1)
  q.Transparency=1-f;e.Transparency=1-.86*f
  if f>0 then
   streak(q,p,p2,(w+w2)*.5,15)
   local d=(p2-p).Unit;local norm=V(-d.Y,d.X,0)*(-.439*v[3])
   streak(e,p+norm*w,p2+norm*w2,math.max(.09,w*.137),15.55)
  end
 end
 for i,v in specks do
  local q,seed,j,k,rate=unpack(v)
  local a=(elapsed(t)*rate+seed*5.94)%5.94
  local p,w=filled(t,a,k)
  local f=sat((w-.09)*1.91)
  q.Transparency=1-f*(.7+.23*sin(t*6+i))
  if f>0 then
   local tangent=(path(a+.006,k)-path(a,k)).Unit
   local center=p+V(tangent.Y,-tangent.X,0)*j*(.53+.18*w)+V(0,.31*sin(t*18+i),16)
   q.CFrame=C(S+center)*A(0,0,math.atan2(-tangent.X,tangent.Y))
  end
 end
 for i,row in drift do
  local q,b,r,k=unpack(row)
  local a=(elapsed(t)*(1+.057*r)+b*3.11)%3.11
  local p,w=filled(t,a,k)
  local gap=(.68+3.36*r)*(.7+.25*sin(a*5+r))*ramp(a,.47,1.77)
  q.Position=S+p+V(-k*(w*.4+gap),0,16)
  q.Transparency=1-.82*sat(w-.4)*ramp(a,.3,.95)
 end
 for i,v in mist do
  local q,u,b=v[1],(v[2]+t*1.54)%1,v[3]
  if i<=77 then
   q.Position=S+V(-7+(6+17*b)*u,-212-14*b+u*(1-u)*53,17)
   q.Transparency=1-(1-u)*sat(feed(t,3.34)*8)
  else
   q.Position=S+V(-36+u*(5+14*b),6*u*(1-u)-16*u*u,16)
   q.Transparency=1-(1-u)*ramp(t,12.07,12.4)*(1-ramp(t,30.68,31.32))
  end
 end
end
