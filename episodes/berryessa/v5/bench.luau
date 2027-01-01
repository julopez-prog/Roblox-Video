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
 -- Clear tank, checkered target on the bottom and a standpipe with a sliding gate.
 local lip=2.98
 local risers,tops={},{}
 local floorY=1.35
 box("Steel base","13354C",0,1.17,.11,7.73,.26,3.3)
 box("Seal","EDF7FF",0,1.30,.11,7.64,.1,3.06)
 for _,xx in {-3.72,3.72} do
  box("Glass corner","B0EEFF",xx,3,1.54,.093,3.42,.12)
  box("Side","7FCFF5",xx,3,.13,.13,3.42,2.89).Transparency=.61
  box("Rail","2395B5",xx,4.68,.13,.16,.13,2.96)
 end
 box("Window pane","D4FDFF",0,3,1.5,7.36,3.4,.04).Transparency=.94
 box("Top edge","D9FAFF",0,4.68,1.52,7.53,.057,.075).Transparency=.83
 box("Back plate","285477",0,3,-1.33,7.45,3.35,.12)
 local volume=box("Water","0780CC",0,2.53,.03,7.33,2.07,2.72)
 local waterLevel=box("Meniscus","71EDFF",0,3.61,1.383,7.33,.086,.095)
 local cork=toy("Pip | test float",.447)
 local wakeA=ripples(3)
 local x=1.62
 for _,k in {-1,1} do
  risers[k]=box("Clear shaft","FBF7D8",x+k*.46,2.12,1.539,.151,1.62,.17)
  tops[k]=box("Flared lip","FFF8DD",x+k*.61,lip-.078,1.558,.46,.156,.16)
 end
 local bore=box("Bore","042443",x,2.12,1.517,.79,1.58,.09)
 -- Gate opens sideways and exposes a channel below the waterline.
 local gate=box("Sliding plug","F13431",x,lip,1.72,.96,.17,.15)
 local stem=box("Rod","A0C6C6",x,3.96,1.61,.081,1.89,.1)
 local knob=box("Handle","FF4D27",x,4.94,1.66,.56,.29,.24)
 local led=box("Latch","FD2920",x,1.13,1.84,.41,.101,.12,M.Neon)
 for i=1,12 do
  local y=1.49+.265*(i-1)
  box("Scale","183853",-3.41,y,1.59,i%3==1 and .51 or .25,.038,.05)
 end
 -- Flag and measurement sit in front of the translucent body of the tank.
 local pole=-2.82
 box("Finish foot","0B2435",pole,1.41,1.67,.63,.16,.12)
 box("Finish pole","FFBB18",pole,1.92,1.67,.083,1.03,.1)
 ball("Finial","FFDC33",V(.18,.18,.18),V(pole,2.46,1.68))
 for j=1,3 do for i=1,5 do
  box("Check",(i+j)%2==0 and "102341" or "FFFCEC",pole-.066+i*.259,2.535-j*.236,1.68,.26,.237,.078)
 end end
 local guide=box("Yellow mark","FFCF12",0,lip,1.721,.1,.071,.079,M.Neon)
 local slider=box("Slider","F96A21",1.5,lip,1.752,.15,.21,.10)
 local flux,glints,skin={},{},{}
 local curtains={}
 for _,k in {-1,1} do
  for j=0,21 do
   local q=box("Falling sheet",j%4==0 and "74F6FF" or "1CD0F4",0,0,0,.1,.12,.09)
   q.CastShadow=false
   table.insert(curtains,{q,k,j/22})
  end
 end
 for i=1,144 do
  local q=ball("Aeration",i%4==0 and "E2FFFF" or "00CCFA",V(.058,.15,.043),V(0,0,0))
  flux[i]={q,rnd(0,1),rnd(.78,1.31),rnd(-.075,.075)}
 end
 for i=1,76 do
  local q=box("Reflection","91EFFF",0,0,0,rnd(.044,.41),.02,.021)
  glints[i]={q,rnd(-3.33,3.33),rnd(.1,.96),rnd(0,6)}
 end
 for i=1,92 do
  skin[i]=box("Surface ripple",i%4==2 and 'BBFCFF' or '60EBFF',0,4,1.443,.083,.045,.043)
 end
 -- The model alone has a telescoping riser. Five embossed tokens mark the wager.
 local coins={}
 for j=1,5 do
  local m=model("Prize token")
  local saved=group;group=m
  cyl("Rim","CC6E10",V(.132,.76,.76),V(0,0,0),A(0,pi/2,0),M.Metal)
  cyl("Gold","FFE73C",V(.149,.66,.66),V(0,0,0),A(0,pi/2,0))
  box("Stamp","FF9D09",0,0,.089,.29,.29,.042).CFrame=C(LAB+V(0,0,.089))*A(0,0,.78)
  group=saved;coins[j]=m
 end
 -- External sight glass shows discharge even when the riser is fully lowered.
 local column={}
 box("Behind discharge","092C43",1.38,-.21,4.05,.78,2.41,.14)
 for _,side in {-1,1} do box("Steel sight glass","C8E6E6",1.38+side*.435,-.23,4.08,.089,2.43,.16) end
 for _,yy in {.93,-1.37} do box("Coupler","EB9C29",1.38,yy,4.16,1.03,.15,.31) end
 for j=0,24 do column[j]=box("Jet",j%4==0 and "80FCFF" or "1BBEEC",1.38,0,4.16,.42,.124,.07) end
 local spray={}
 for j=1,65 do
  local r=rnd(.046,.126)
  spray[j]={ball("Splash crown",j%3==0 and "F7FCFF" or "7AE8FF",V(r,r,r),V(0,0,0)),rnd(0,6.28),rnd(.2,1.32),rnd(.35,.61)}
 end
 local function lower(t) return ramp(t,36.48,37.39) end
 local function drain(t)
  local age=sat((t-22)/3.89)
  local fall=(1-(1+age*.83)^(-2))/(1-1.83^(-2))
  local a=sat((t-36.61)/3.97)
  local empty=a^1.25
  return 4.33-1.375*fall-1.59*empty,fall,empty
 end
 return function(t)
  local open=ramp(t,21.65,22.07)
  local shrink=lower(t)
  local lip=2.98-1.59*shrink
  local h,fall,empty=drain(t)
  local power=sat((h-lip)/1.35)^1.5*open
  local vol=math.max(.015,h-floorY)
  volume.Size=V(7.33,vol,2.72)
  volume.Position=LAB+V(0,(h+floorY)/2,.03)
  waterLevel.Position=LAB+V(0,h,1.383)
  local length=lip-1.30
  for k,q in risers do
   q.Position=LAB+V(x+k*.46,lip-length*.5,1.539)
   q.Size=V(.151,length,.17)
   tops[k].Position=LAB+V(x+k*.61,lip-.078,1.558)
   tops[k].Color=hex("FFF8DD"):Lerp(hex("FFB90C"),ramp(t,35.81,36.46))
  end
  bore.Size=V(.79,length,.09);bore.Position=LAB+V(x,lip-length*.5,1.517)
  for j,m in coins do
   local early=t<10
   local fr=early and 2.27 or 42.27
   local u=ramp(t,fr+j*.115,fr+.38+j*.115)
   local vanish=early and ramp(t,3.52,3.98) or 0
   local px=early and (-1.14+.72*j) or (.05+.57*j)
   local py=early and (4.02-.052*j) or (2.54+.042*sin(6*t+j))
   m:ScaleTo(early and .87 or .69)
   m:PivotTo(C(LAB+V(px+(1-u)*.5,py+1.3*(1-u)+.75*sin(pi*u)-vanish*9,1.99))*A(0,(1-u)*5.5+.18*sin(t*5+j),.14*sin(j+t*4)))
   if u<=0 then m:PivotTo(C(LAB+V(0,-11,0))) end
  end
  local gx=x+1.32*open
  gate.Position=LAB+V(gx,lip,1.72)
  stem.Position=LAB+V(gx,3.96-1.59*shrink,1.67)
  knob.Position=LAB+V(gx,4.94-1.59*shrink,1.66)
  led.Color=hex("F3151B"):Lerp(hex("39FFBD"),open)
  local draw=ramp(t,4.16,5.5)
  local span=math.max(.03,4.3*draw)
  guide.Size=V(span,.071,.09);guide.Position=LAB+V(-3.55+span*.5,lip,1.73)
  guide.Transparency=draw==0 and 1 or .09
  slider.Position=LAB+V(-3.55+span,lip,1.752)
  slider.Transparency=1-ramp(t,4.05,4.32)+ramp(t,5.64,5.85)
  local release=sat((t-5.94)/.66)
  local flight=1-release^2
  local bounce=math.max(0,t-6.60)
  local amp=math.exp(-bounce*4)
  local bx=-2.06+.25*release+.83*fall+.21*empty+.052*(1-empty)*sin(t*2.8)
  local by=math.max(1.911,h+.174+.34*empty)+flight*1.04-.154*amp*sin(16*bounce)+.024*sin(t*5)*(1-empty)+.16*ramp(t,40.46,40.66)*(1-ramp(t,40.66,40.86))
  local buoy=V(bx,by,.52)
  cork:PivotTo(C(LAB+buoy)*A(.046*sin(6*t),-.36+.16*sin(t*2),(.082+.19*empty)*sin(t*4)+amp*.083*sin(13*bounce)-.12*power))
  wakeA(LAB+V(bx,h+.05,.5),t,.012+(.35+.05*amp)*ramp(t,6.58,6.7)*(1-empty),0)
  act(t,C(LAB+V(.06+.125*sin(t*2.7),1.08,-2.44)))
  for j,q in column do
   local u=j/24
   local d=t-.17-.3*u
   local f=ramp(d,21.99,22.17)*sat((drain(d)-2.98+1.59*lower(d))/1.35)
   q.Transparency=1-sat(f*26)*.98
   q.Size=V(.04+(.58-.22*u)*sqrt(f),.111,.054)
   q.Position=LAB+V(1.38+.038*sin(19*t-9*u),.85-2.14*u,4.17)
   q.Color=hex("00ABF8"):Lerp(hex("D3FFFF"),.48+.43*sin(18*u-46*t))
  end
  for j,s in spray do
   local u=sat((t-6.6)/s[4])
   s[1].Transparency=(u==0 or u==1) and 1 or u*u
   s[1].Position=LAB+V(-1.82+cos(s[2])*(.48+u*s[3]),4.31+3.9*u*(1-u)*s[3],.52+sin(s[2])*(.54+u*s[3]))
  end
  for j,b in glints do
   b[1].Position=LAB+V(b[2]+.15*sin(t*2+b[4]),1.4+(h-1.48)*b[3],1.435)
   b[1].Transparency=math.min(1,.69+.22*sin(3*t+b[4])+empty*.42)
  end
  for i,b in skin do
   local dx=-3.69+.0799*i
   local wake=.072*math.exp(-abs(dx-bx)*.92)*amp*sin(7*abs(dx-bx)-bounce*21)
   b.Position=LAB+V(dx,h+.041+.018*sin(7*dx-4*t)+wake-.082*power*math.exp(-4*(dx-x)^2),1.446)
  end
  for _,line in curtains do
   local q,k,u=unpack(line)
   local born=t-.405*u
   local q0=sat((drain(born)-2.98+1.59*lower(born))/1.35)
   local speed=ramp(born,21.93,22.13)*q0^.75
   local function knot(r)
    local xx=.163+.57*(1-ramp(r,0,.28))+.02*sin(5*r-19*t)
    return LAB+V(x+k*xx,lip+.065-length*r*r,1.798)
   end
   rod(q,knot(u),knot(u+.056),.047+.192*speed,.091)
   q.Transparency=1-sat(6*speed)*(.76+.16*sin(38*u-22*t))
  end
  for j,v in flux do
   local q,u,k=v[1],(v[2]+t*v[3]*1.78)%1,j%2==1 and 1 or -1
   local departure=t-.405*u
   local left=sat((drain(departure)-2.98+1.59*lower(departure))/1.35)
   local on=ramp(departure,21.96,22.15)*sat(left*14)
   local gap=sat((.19+.81*left)-v[2])
   q.Transparency=1-on*(.75+.22*sin(15*t+j))*sat(gap*9)
   local d=.077+.055*left
   q.Size=V(d,d*(1.2+1.56*u),.058)
   q.Position=LAB+V(x+k*(.21+.53*(1-ramp(u,0,.27)))+v[4],lip+.082-length*u*u,1.914)
  end
  return LAB+buoy,LAB+V(.75,lip,1.735),LAB+V(.75,h,1.735),h-lip,power
 end
end
local experiment=buildTank()
