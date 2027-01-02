-- Open cutaway. The yellow datum is mounted to the stationary wall.
local function buildTank()
 set("Cutaway | side reservoirs",O)
 box('Riser','193F67',0,1.36,-2.09,10.14,3.73,.15)
 box('Riser trim','62BCDD',0,3.188,-2.07,10.34,.18,.18)
 for _,k in {-1,1} do
  box('Foot deck','9A542F',k*2.5,.54,-3.43,4.6,.3,2.02,M.Wood)
  box('Support','482B26',k*2.5,-.57,-3.45,4.45,2,1.49,M.Wood)
  box('Gauge', 'CAFCFF',k*3.922,1.68,1.91,.094,4.2,.14)
  for i=0,14 do
   box('Gauge mark',i==10 and '00E9FF' or '102848',k*3.81,i*.25,1.955,i%2==0 and .32 or .16,.043,.053)
  end
  box('Datum','19233A',k*4.12,3.50,2.025,2.29,.255,.127)
  box('Reference','FFF608',k*4.12,3.50,2.11,2.25,.135,.117,M.Neon)
 end
 local gravel={}
 for j=1,158 do
  local s=j%2==0 and 1 or -1
  local p=V(s*rnd(4.12,4.93),.008+math.floor((j-1)/10)*.188,rnd(.7,1.57))
  local a=A(rnd(-.23,.33),rnd(-.5,.4),rnd(-.51,.6))
  local q=part('Stone',({'A65A38','EFBA7E','BC7952','825045','FFCC9C'})[j%5+1],V(rnd(.25,.53),rnd(.17,.4),rnd(.48,.89)),p,M.Slate,a)
  gravel[j]={q,q.CFrame}
 end
 local pool,back=enter("Floating pool | shell")
 box('Blue tile','83BCDC',0,1.69,-1.474,7.68,3.57,.22)
 for i=-6,6 do box('Band',i%2==0 and '0972B3' or '1CA6C4',i*.58,3.18,-1.33,.561,.319,.038) end
 for i=-6,6 do box('Vertical grout','ACDFED',i*.58,1.7,-1.354,.016,3.4,.025) end
 for i=0,5 do box('Horizontal grout','BCF0FA',0,.58*i,-1.35,7.6,.017,.02) end
 for _,k in {-1,1} do
  box('Porcelain','149DF0',k*3.67,1.71,0,.253,3.71,3.18)
  box('White cap','FCFDFF',k*3.69,3.5,0,.35,.136,3.23)
  box('Section edge','E4FCFF',k*3.67,1.705,1.61,.157,3.69,.09)
  box('Bumper','FFFFFF',3.48*k,3.50,1.62,.56,.141,.081)
 end
 box('Back edge','FCFDFF',0,3.5,-1.53,7.59,.14,.267)
 box('Shell base','1971C2',0,-.11,0,7.61,.22,3.37)
 box('Porcelain','E5FAFE',0,-.035,1.676,7.61,.076,.11)
 for i=-6,6 do
  if i~=-3 then box('Floor','6ADAEF',i*.547,-.02,0,.53,.05,3.23) end
 end
 group=back
 local socket=enter("Valve | detail")
 box('Inlet','122947',-2.71,-.122,0,.792,.32,3.5)
 for _,s in {-1,1} do
  box('Brass housing','FFC32F',-2.71+s*.418,-.11,0,.105,.345,3.5)
  for i=1,3 do dot('Bolt','FFF5CC',-2.71+s*.421,.07,(i-2)*1.12,.09,.09,.095) end
 end
 group=back
 local plug=enter("Stopper")
 box('Red cap','FF3934',0,.107,0,.931,.184,1.15)
 box('Rubber','AB242C',0,-.08,0,.691,.201,1)
 box('Tab','E62034',0,.252,0,.38,.274,.394)
 group=back
 local flap=enter("One way check")
 box('Valve','FFAE20',.38,.044,0,.88,.105,1.18)
 box('Pressure disc','6BFFB6',.424,.106,0,.56,.051,.89)
 cyl('Hinge','153251',V(1.41,.16,.16),V(0,.08,0),Z)
 group=back
 local bell=enter("Strike bell")
 for j=0,7 do
  local r=.50+.79*((7-j)/7)^2
  cyl('Bell','FFAD0B',V(.129,r,r),V(0,.286+.11*j,0),nil,M.Metal)
 end
 cyl('Lip','FFDE42',V(.121,1.336,1.336),V(0,.244,0))
 cyl('Throat','864620',V(.065,1.154,1.154),V(0,.16,0))
 dot('Clapper','FFCD25',0,.112,0,.231,.226,.23)
 cyl('Hardware','42291D',V(.3,.135,.135),V(0,1.141,0))
 group=back
 -- Hang the bell in the gap between the two faces.
 for i=0,11 do
  local big=i%2==0
  box('Chain','78461E',mastX-.52,6.367+.187*i,0,big and .073 or .12,.208,.089,M.Metal)
 end
 local function water(width,x,z,d,bottom)
  local panels,glints={},{}
  local base=box('Water depth','008ADE',0,0,0,1,1,1)
  base.CastShadow=false
  local top=box('Cyan shallows','12C4E5',0,0,0,1,1,1)
  top.CastShadow=false
  local N=width>3 and 48 or 7
  for i=1,N do
   local q=box('Ripple','31D5F4',0,0,0,.15,.1,d)
   q.CastShadow=false
   local w=box('Meniscus','99F8FF',0,0,0,.15,.024,.039)
   w.CastShadow=false
   panels[i]={q,w}
  end
  for i=1,N do
   local q=dot('Shimmer','CFFFFF',0,0,0,rnd(.041,.294),rnd(.014,.039),.046)
   glints[i]={q,rnd(-.49,.49),rnd(-.47,.47),rnd(0,5)}
  end
  return function(t,y,h,flow)
   local level=math.max(.015,h)
   local hide=if h<.014 then 1 else 0
   local height=math.min(.23,level*.3)
   local low=level-height
   base.Size=V(width,low,d);base.CFrame=C(O+V(x,y+low*.5,z))
   base.Transparency=hide==1 and 1 or bottom and .24 or .09
   top.Size=V(width,height,d);top.CFrame=C(O+V(x,y+level-height*.5,z))
   top.Transparency=hide==1 and 1 or bottom and .23 or .035
   local function wave(dx)
    local a=math.abs(dx+x+2.71)
    return (.026*sin(t*5.76+dx*3)+.013*sin(t*10.9-dx*5.4)+.092*flow*cos(a*7.9-12*t)*math.exp(-a*.72))*math.min(1,h*5)
   end
   local step=width/N
   for i,p in panels do
    local u=(i-.5)*step-width*.5;local a=wave(u-step*.5);local b=wave(u+step*.5)
    local cf=C(O+V(x+u,y+level+(a+b)*.5,z))*A(0,0,math.atan2(b-a,step))
    p[1].CFrame=cf*C(0,-.039,0);p[1].Size=V(step+.028,.138,d+.012)
    p[1].Transparency=hide
    p[2].CFrame=cf*C(0,.032,d*.5+.01);p[2].Size=V(step+.025,.029,.034);p[2].Transparency=hide
   end
   for _,g in glints do
    local u=width*g[2]+.056*sin(6*t+g[4])
    g[1].CFrame=C(O+V(x+u,y+level+wave(u)+.047,z+g[3]*d))
    g[1].Transparency=math.max(hide,.49+.46*sin(5.7*t+g[4]*3))
   end
  end
 end
 local inside=water(7.13,0,.114,3.13,false)
 local below=water(7.75,0,.051,3.25,false)
 local left=water(1.22,-4.526,.07,3.71,true)
 local right=water(1.22,4.526,.07,3.71,true)
 local bubbles={}
 for i=1,68 do
  local r=rnd(.031,.109)
  bubbles[i]={dot('Air','B2FFFF',0,0,0,r,r,r),rnd(-1,1),rnd(.65,1.56),rnd(0,2),rnd(0,1)}
 end
 local scoop=enter('Backhoe')
 box('Boom','F7AB17',0,1.84,0,.55,4,.52,nil,A(0,0,.35))
 box('Joint','38383F',.617,0,0,.741,.624,.781)
 box('Scoop','F29A10',1.21,-.472,0,1.76,.48,2.01)
 box('Lip','38383F',1.99,-.343,0,.24,.263,2.07)
 for i=1,5 do box('Tooth','FFF1BF',2.135,-.45,(i-3)*.438,.36,.13,.23) end
 group=back
 local soil=box('Pit','A56135',0,0,0,7.71,3.41,3.73,M.Ground)
 return function(t)
  local pre=win(t,7.705,7.71,9.69,10.53)
  local load=win(t,7.705,7.71,10.36,11.15)
  local outer,h,y,z,q=depth(1,t),depth(2,t),depth(3,t),depth(4,t),depth(5,t)
  local drop=y+14*pre
  local base=C(O+V(0,drop,0))
  pool:PivotTo(base);socket:PivotTo(base)
  local swap=ramp(t,27.24,28.03)
  plug:PivotTo(base*C(-2.71-swap*6,swap*8,0)*A(0,0,swap*.829))
  local add=1-ramp(t,28.12,28.98)
  flap:PivotTo(base*C(-3.11+4*add,6*add,0)*A(0,0,add*.474+math.min(1,q*3.41)*1.14))
  local pulse=math.max(0,t-2432/60)
  local angle=.63*sin(pulse*16)*math.exp(-pulse*3.2)
  bell:PivotTo(C(O+V((mastX-.52),6.287,0))*A(0,0,angle)*C(0,-1.257+math.max(0,z-2.18),0))
  local shown=win(t,7.65,7.76,8.27,9.07)
  soil.CFrame=C(O+V(0,-3.12+4.6*shown,0))
  scoop:PivotTo(C(O+V(-7.1+10*ramp(t,7.58,8.69),2.752+16*(1-win(t,7.705,7.83,8.39,9.13)),0))*A(0,0,.41*sin(6*t)))
  for i,r in gravel do
   local v=win(t,7.705,7.71,8.48+i*.004,9.17+i*.004)
   r[1].CFrame=r[2]+V(0,v*11,0)
  end
  left(t,-.446,outer>0 and outer+.446 or 0,q)
  right(t,-.446,outer>0 and outer+.446 or 0,q)
  inside(t,0,h,q*2.8)
  below(t,-.446,math.min(1,outer*3)*(.233+y),.15)
  for i,g in bubbles do
   local side=i%4==0
   local u=(t*g[3]+g[5])%1
   local radius=(.24+1.77*u)*g[2]
   local x=side and ((i%8==0 and 1 or -1)*4.442+g[2]*.453) or -2.71+radius
   local H=side and outer or h
   local ay=u*(H+.032)+(side and 0 or .24*sin(pi*u)*q)
   g[1].CFrame=C(O+V(x,ay,side and 1.979 or 1.71))
   g[1].Transparency=if H<.09 or (not side and q<.012) then 1 else .44+.35*sin(u*6)
  end
  local rocking=math.min(1,z*5)*(1-ramp(t,39.62,40.49))
  local pivot=C(O+V(-.52+.038*sin(t*4)*rocking,y+z+11*load+.024*rocking*sin(4.23*t),0))*A(0,.032*rocking*sin(3*t),.028*rocking*sin(5.2*t)+load*.294)
  sailAt(t,pivot)
  return y+z,outer,h,y,q
 end
end
local flood=buildTank()
task.wait()
