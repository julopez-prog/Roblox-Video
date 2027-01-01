-- Open-front demonstration tank. Maya makes a prediction, then moves the yellow gauge.
local function buildTank()
 set("Maya | reservoir lab",LAB)
 local function box(name,c,x,y,z,w,h,d,m) return part(name,c,V(w,h,d),V(x,y,z),m) end
 box("Timber counter","B9632F",0,.78,0,28,.55,8,M.WoodPlanks)
 box("Counter edge","FFB641",0,.89,4,28,.14,.12)
 box("Tool cabinet","1E5267",0,-2,0,26,5,7.64)
 for i=-3,3 do
  box("Drawer","317788",i*3.61,-.6,3.84,3.41,1.54,.12)
  box("Handle","FDCA44",i*3.61,-.36,4,1.36,.11,.13)
 end
 box("Wall","366487",0,9,-12,64,33,1)
 box("Floor","847459",0,-2,0,50,1,32)
 box("Window","79CFFA",0,10,-11,22,13,1)
 for j=1,23 do
  local x=j-12
  box("Hill","4A9672",x,3+sin(x*.88),-10,1.1,8,1,M.Grass)
  if j%2==1 then tree(V(x,6+sin(x*.88),-9.72),.48) end
 end
 for i=-3,3 do
  box("Mullion","F8DDAC",i*4,10,-9,.27,15,.34)
 end
 for _,v in {3.9,10.81,16.4} do box("Frame","FFF0C5",0,v,-8.7,25,.41,.58) end
 for _,k in {-1,1} do
  box("Post","83432E",k*6.33,8,-5.3,.78,24,.76,M.Wood)
  for j=0,2 do
   local x=k*(4.69+.93*j)
   cyl("Tin",j==0 and "FF8842" or "165579",V(1.46,.77,.77),V(x,1.8,-.14))
   for n=1,4 do
    local q=box("Pencil",n%2==1 and "FFB223" or "08ABC5",x+.14*n-.32,2.76,.11*math.cos(n),.095,1.65,.09)
    q.CFrame*=A(.04*n,0,.24-.107*n)
   end
  end
 end
 -- A high standpipe takes water through the bottom of the tank.
 box("Steel base","13354C",0,1.23,.11,7.73,.34,3.3)
 box("Seal","EDF7FF",0,1.44,.11,7.64,.14,3.06)
 for _,x in {-3.72,3.72} do
  box("Glass corner","AAF6FF",x,2.91,1.54,.093,2.96,.12)
  box("Side","A7EFFF",x,2.91,.13,.13,2.96,2.89).Transparency=.61
  box("Rail","2395B5",x,4.39,.13,.16,.13,2.96)
 end
 box("Window pane","D4FDFF",0,2.91,1.5,7.36,2.95,.04).Transparency=.91
 box("Top edge","D9FAFF",0,4.39,1.52,7.53,.057,.075).Transparency=.79
 box("Back plate","245077",0,2.89,-1.33,7.45,2.9,.12)
 local volume=box("Water","0893D7",0,2.53,.03,7.33,2.07,2.72)
 local waterLevel=box("Waterline","71EDFF",0,3.61,1.383,7.33,.092,.095)
 local cork=toy("Pip | test float",.458)
 local wakeA=ripples(2)
 local x=1.48
 for _,k in {-1,1} do
  box("Clear shaft","FFF0C6",x+k*.455,2.34,1.539,.16,1.74,.17)
  box("Flared lip","FFF2D9",x+k*.619,3.14,1.558,.46,.17,.16)
 end
 box("Bore","061932",x,2.334,1.516,.78,1.78,.09)
 for i=1,10 do
  local y=1.68+.28*(i-1)
  box("Rule","152A46",-3.38,y,1.59,i%3==1 and .51 or .25,.038,.05)
 end
 local guide=box("Yellow mark","FFD000",0,3.23,1.688,.1,.071,.09,M.Neon)
 local slider=box("Slider","F96A21",1.5,3.23,1.71,.2,.31,.13)
 local flux={}
 for i=1,84 do
  local q=box("Droplet",i%4==0 and "E2FFFF" or "00CCFA",0,0,0,rnd(.042,.097),rnd(.09,.26),.047)
  q.CastShadow=false
  flux[i]={q,rnd(0,1),rnd(.77,1.33),rnd(-.063,.063)}
 end
 local gleams={}
 for i=1,68 do
  local q=box("Reflection","91EFFF",0,0,0,rnd(.044,.49),.022,.021)
  q.CastShadow=false
  gleams[i]={q,rnd(-3.33,3.33),rnd(.1,.97),rnd(0,6)}
 end
 return function(t)
  local h=4.04-.823*ramp(t,27.2,29.66)
  volume.Size=V(7.33,h-1.5,2.72)
  volume.Position=LAB+V(0,(h+1.50)/2,.03)
  waterLevel.Position=LAB+V(0,h,1.383)
  local draw=ramp(t,24.40,26.12)
  local span=math.max(.03,5.39*draw)
  guide.Size=V(span,.071,.09);guide.Position=LAB+V(-3.56+span*.5,3.23,1.688)
  guide.Transparency=draw==0 and 1 or 0
  slider.Position=LAB+V(-3.56+span,3.23,1.71)
  local fall=ramp(t,3.53,4.28)
  local buoy=V(-2.01+fall*.96+.14*sin(t*2)+.47*ramp(t,25.81,29.4),h+.155+1.46*(1-fall)+.055*sin(t*5),.34)
  cork:PivotTo(C(LAB+buoy)*A(.065*sin(6*t),-.29+.17*sin(t*5),.11*sin(t*4)))
  wakeA(LAB+V(buoy.X,h+.05,buoy.Z),t,.384*fall+.01,0)
  local base=C(LAB+V(.06+.14*sin(t*3),1.08,-2.44))
  act(t,base)
  for j,b in gleams do
   b[1].Position=LAB+V(b[2]+.18*sin(t*2+b[4]),1.53+(h-1.61)*b[3],1.435)
   b[1].Transparency=.66+.23*sin(3*t+b[4])
  end
  for j,v in flux do
   local q,u,k=v[1],(v[2]+t*v[3]*1.84)%1,j%2==1 and 1 or -1
   local age=t-.47*u
   local active=ramp(age,4.47,4.74)*(1-ramp(age,28.87,29.66))
   q.Transparency=1-active*.9
   local fallDist=1.91*u*u
   q.Position=LAB+V(x+k*(.28+.62*(1-ramp(u,0,.31)))+v[4],3.51-fallDist,1.653)
   q.Size=V(.065,.075+.21*u,.04)
  end
  return LAB+buoy,LAB+V(-3.56+span,3.23,1.71)
 end
end
local experiment=buildTank()
