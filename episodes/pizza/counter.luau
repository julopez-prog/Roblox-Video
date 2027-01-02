-- Actual geometry for every slice. A pair of joined right-triangle wedges
-- gives a triangular silhouette even at an angle to the lens.
set('Pay window',O)
local function wedge(name,c,w,h,d)
 for k=-1,1,2 do
  part(name,c,V(d,h,w*.5),V(k*w*.25,0,0),nil,A(0,-k*pi/2,pi),Enum.PartType.Wedge)
 end
end
local function pizza(j)
 local m,g=enter('Pepperoni | '..j)
 wedge('Base','D26718',1.43,1.553,.185)

 wedge('Mozzarella','FFCC31',1.38,1.509,.182)
 for _,p in group:GetChildren() do
  if p.Name=='Mozzarella' then p.CFrame+=V(0,.044,.066) end
 end
 cyl('Crust','F28A25',V(1.538,.255,.253),V(0,.768,.024),C())
 for _,q in {{-.32,.455},{.268,.342},{0,-.084}} do
  faceDisc('Pepperoni','D71D21',q[1],q[2],.171,.264,.074)
 end
 if j<4 then
  for i=1,6 do
   local x=.41*sin(i*8)
   faceDisc('Cheese fleck','FFF58D',x,.577+sin(i*7)*.066,.182,.056,.039)
  end
 end
 group=g
 return m
end
local slices={}
for i=1,60 do slices[i]=pizza(i) end
local sample=pizza(0)
sample:ScaleTo(.754)
local crust,g=enter('Tip')
cyl('Toasty','E97314',V(1.472,.259,.259),V(0,0,0),C())
for i=-4,4 do dot('Baked','FFA331',.166*i,.02*sin(i*3),.052,.259,.249,.244) end
group=g
local trayX=1.982
box('Podium','13516B',trayX,.421,.15,2.684,1.467,1.711)
box('Trim','F6AF22',trayX,1.155,.15,2.82,.146,1.801)
box('Inset','102D49',trayX,.485,1.054,2.36,.886,.084)
local lamps={}
for i=1,2 do
 local x=trayX+(i-1.5)*.98
 faceDisc('Socket','EFA825',x,.49,1.12,.771,.151,M.Metal)
 lamps[i]=faceDisc('Payout dot','142D42',x,.49,1.201,.582,.097)
end
local crumbs={}
for i=1,36 do
 crumbs[i]=box('Cheese crumb',i%3==0 and 'E93318' or 'FFCF27',0,0,0,.087,.121,.076)
end
local function payoff(t,n)
 local hookPos=captainAt(t,C(O+V(2.211, .681+.756*ramp(t,42.23,42.9)+.157*math.max(0,sin((t-19.98)*14))*(win(t,19.88,20,20.57,20.82)+win(t,33.57,33.7,34.15,34.56)),.27)))
 for j,d in lamps do
  local on=t>12.6 and n>=j
  d.Color=hex(on and '57FF94' or '366782')
  d.Material=on and M.Neon or M.SmoothPlastic
 end
 for j,d in bulbs do
  d.Color=hex((t>41.34 and (math.floor(t*10)+j)%2==0) and 'FF6525' or 'FFDF87')
 end
 local s=win(t,-1,-.5,2.23,2.67)+win(t,5.79,6.49,9.76,10.24)
 sample:PivotTo(C(O+V(0.648+.046*sin(6*t),1.938+.071*sin(5*t)+16*(1-s),.96))*A(.091,.07,-.31+.1*sin(t*5)))
 -- The dispenser has six lanes. Each earns ten slices.
 local count=0
 for i,m in slices do
  local t0=41.35+(i-1)/60
  local age=t-t0+1e-7
  if age>=0 then count+=1 end
  if age>=0 then
   local j=(i-1)%6
   local row=math.floor((i-1)/6)
   local x=(j-2.5)*1.297
   local y=-.064+row*.234
   local dest=V(x,y,2.63+.146*cos(i*13))
   local u=sat(age/.363)
   local v=dest:Lerp(V(x*.72,9.32,2.1),1-u*u)
   local b=math.max(0,age-.363)
   v+=V(.099*sin(i*54),.213*abs(sin(22*b))*math.exp(-10*b),0)

   m:PivotTo(C(O+v)*A(-1.397*u+.49*sin(i)*(1-u),.072*sin(i)+1.861*(1-u),.112*sin(7*i)+2.2*(1-u)))
  else
   m:PivotTo(C(O+V(23+((i-1)%6)*2,22+math.floor(i/6)*2,-12)))
  end
 end
 -- Crust travels from the captain's hook into Rae's hands.
 local pass=ramp(t,43.82,44.63)
 local tip=(hookPos-O+V(.086,-.13,0)):Lerp(V(-2.897,5.069,-1.5),pass)
 tip+=V(0,.279+sin(pi*pass)*1.503,0)
 crust:PivotTo(C(O+tip+V(0,14*(1-ramp(t,42.63,43.25)),.07))*A(0,0,-.32+pass*6.63))
 for j,q in crumbs do
  local u=(t-41.37-(j-1)*.027)/.828
  q.Transparency=if u<0 or u>1 then 1 else sat((u-.73)*4)
  q.CFrame=C(O+V(3.41*sin(j*2.7)+u*cos(j),.47+u*(7+2*sin(5*j))-8.54*u*u,3.13))*A(j,u*12,j+6*u)
 end
 return count
end
task.wait()
