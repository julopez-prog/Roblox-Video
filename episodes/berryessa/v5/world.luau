-- The viewer can repeat the experiment in a much smaller basin.
local B=V(5100,800,0)
set('Pip | the second overflow',B)
for j=-12,12 do
 for i=-12,12 do
  local c=({'53BFBC','68D4D0','4BB8B8','7AD8CD'})[(i+j*j)%4+1]
  part('Glazed tile',c,V(3.95,3.95,1),V(4*i,4*j,-8),M.Glass).Transparency=0
 end
end
slab('Grout','D5ECED',0,0,110,110,-9,1)
slab('Counter','696CAE',0,-10.7,88,3,0,3)
slab('Porcelain basin','F5F5FF',0,-.5,18,12,-3,2)
slab('Inset','CDE6F9',0,0,16,10,-1.85,.2)
slab('Floor','FFFDF9',0,-5.89,18,1.28,0,4)
slab('Wall','FFFDF9',-8.54,0,1.16,11.6,0,4)
for _,a in {{-1.67,7.81},{5.15,1.65}} do slab('Wall','FAFAFF',8.54,a[1],1.16,a[2],0,4) end
for _,k in {-1,1} do
 slab('Foot','D9DBFE',7*k,-7.76,1.63,2.53,0,3)
 slab('Rim','FFFFFF',k*8.61,5.94,3.37,1.01,0,4.3)
end
slab('Ledge','E3EEFF',0,5.94,18,1,-2.53,2)
slab('Rubber seal','243145',-2.1,-5.58,2.5,1.32,2.21,.35)
slab('Stopper seat','8195AE',-2.1,-5.3,3.18,.4,2.48,.23)
local plug=model('Red stopper');local saved=group;group=plug
cyl('Plug','EC3C3F',V(.83,3.23,3.23),V(0,0,0))
cyl('Knob','FFBC22',V(.79,1.09,1.09),V(0,.71,0))
group=saved
slab('Plumbing','486681',9.5,3.33,3.18,2.12,-.4,.4)
slab('Overflow bottom','FFD10B',9.46,2.24,3.35,.32,2.24,.5,M.Neon)
slab('Spout','849EC1',11.26,.56,.5,7.62,1,2)
slab('Riser','7693B6',-8.5,8.35,1,4.9,0,1.45)
slab('Tap','BCD5E3',-6.54,10.62,4.9,1.06,0,1.44)
slab('Aerator','526585',-4.57,10.18,1.05,1.31,0,1.72)
slab('Lever','FF6663',-8.54,11.62,2.43,.69,0,1.43)
for j=1,3 do
 local x=4+j*1.34
 local h=2.25+sin(j*4)
 slab('Bottle',({'FFA41C','EF4988','4569F9'})[j],x,6.46+h*.5,1.12,h,-2,1)
 slab('Cap','F5F4FC',x,6.51+h,.63,.48,-2,1)
 slab('Rose label','FFFFFF',x,6.39+h*.55,.67,.63,-1.4,.25)
end
local bathWater=slab('Full bath','00AFDC',0,-1,16,6,1.5,.46)
local bathLine=slab('Meniscus','70FCFF',0,1,16,.32,2,.3)
local faucet=slab('Tap water','C4FFFE',-4.58,7,.7,6,2.21,.3)
local bathDuck=toy('Pip | bathtub',.99)
local outlet={}
for j=1,69 do
 local s=rnd(.15,.43)
 outlet[j]={ball('Overflow bubbles',j%3==1 and 'BEFFFF' or '13CBFC',V(s,s,s),V(0,0,0)),rnd(0,1),rnd(-.45,.45)}
end
local drops,reflex={},{}
for i=1,52 do
 local size=rnd(.052,.21)
 drops[i]={ball('Tap splash','C0FDFF',V(size,size,size),V(0,0,0)),rnd(0,1),rnd(-1,1)}
end
for j=1,54 do
 reflex[j]={slab('Underwater glint','4EDFED',0,0,rnd(.13,1.3),.047,2,.066),rnd(-7.29,7.25),rnd(0,1),rnd(0,5)}
end
local function bath(t)
 t+=2.28
 local h=.37+3.27*ramp(t,37.62,39.73)-1.56*ramp(t,40.04,42.03)
 local y=(h-5.3)/2
 bathWater.Size=V(16,h+5.3,.46);bathWater.Position=B+V(0,y,1.54)
 bathLine.Position=B+V(0,h,2.04)
 local q=ramp(t,37.62,37.86)*(1-ramp(t,39.85,40.11))
 faucet.Size=V(.019+q*.7,9.7-h,.3);faucet.Position=B+V(-4.58,(9.7+h)/2,2.22);faucet.Transparency=1-q
 local k=ramp(t,36.49,37.57)
 plug:PivotTo(C(B+V(-2.1,-4.55+9.14*(1-k),2.62))*A(0,0,(1-k)*.33))
 bathDuck:PivotTo(C(B+V(2.72+.51*sin(2*t),h+.21+.09*sin(6*t),.02))*A(.02,-.56,.096*sin(t*4)))
 for _,row in drops do
  local v,u,b=row[1],(row[2]+2.35*t)%1,row[3]
  v.Position=B+V(-4.58+b*u*2.37,h+(1.05+abs(b)*2.15)*u*(1-u),2.54)
  v.Transparency=1-q*(1-u)
 end
 for _,row in reflex do
  local a=row[4]+t*2.6
  row[1].Position=B+V(row[2]+.29*sin(a),-5.14+row[3]*(h+4.99),2.05)
  row[1].Transparency=.79+.19*sin(a)
 end
 for _,row in outlet do
  local u=(t*1.97+row[2])%1;local w=row[3]
  local x=7.94+2.52*math.min(1,u*2.79)+w*.75
  local v=math.max(0,u-.31)
  row[1].Position=B+V(x,2.56+w-19*v*v,2.75)
  row[1].Transparency=1-ramp(t-u*.49,38.78,38.97)*(1-ramp(t-u*.49,41.40,41.62))
 end
 return h
end
