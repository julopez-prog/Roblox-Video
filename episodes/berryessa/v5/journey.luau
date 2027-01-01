-- Four inserts around the same water path. Use independent local origins
-- so the shot order is deterministic even while scrubbing the edit timeline.
local U=V(0,800,3600)
local D=V(-2600,800,3600)
local X=V(2400,800,3600)

-- Immersed view. The lip is high above the bed, like an inverted bell.
local function buildSubmerged()
 set("Below the surface",U)
 for i=0,39 do
  slab("Deep water",hex('31DBF4'):Lerp(hex('042A5E'),i/39),0,21-6*i,830,6.2,-126,2)
 end
 part("Light above","60DCEA",V(470,1,420),V(0,6,0))
 local glint={}
 for i=1,184 do
  local x,z=rnd(-105,105),rnd(-86,99)
  local q=part("Sun fleck","C5FFFF",V(rnd(3,20),.08,rnd(.7,5)),V(x,5.4,z),M.Neon,A(0,.33*sin(i),0))
  glint[i]=q
 end
 for j=1,10 do
  local q=part("Shaft of sunlight","91FFFD",V(rnd(2.5,8),205,1),V(-105+j*19,-72,-51),M.Neon,A(0,0,-.29))
  q.Transparency=.932;q.CastShadow=false
 end
 for i=0,32 do
  local r=17+20*(1-sqrt(i/32))
  local q=cyl("Cast bell",hex("AADBDD"):Lerp(hex("337A97"),i/32),V(1.31,2*r,2*r),V(0,-i,0),nil,M.Concrete)
  q.CastShadow=false
 end
 cyl("Lip","FFCC1A",V(1.3,75,75),V(0,.1,0),nil,M.Neon)
 for i=0,12 do
  cyl("Inlet pier",hex("488D9C"):Lerp(hex("184376"),i/12),V(10.3,34,34),V(0,-37-10*i,0),nil,M.Concrete)
  cyl("Joint","154464",V(.62,34.5,34.5),V(0,-42-10*i,0))
 end
 local bubbles,shoal={},{}
 for i=1,138 do
  local s=rnd(.13,.87)
  local q=ball("Bubbles","A3F8FF",V(s,s,s),V(0,0,0));q.Transparency=rnd(.36,.82)
  bubbles[i]={q,rnd(-62,62),rnd(0,125),rnd(13,75)}
 end
 for i=1,7 do
  local keep=group;local m=model("Sunfish");group=m
  ovalPart("Body",i==3 and "FFAC17" or "F26B27",V(4.6,2.12,1.57),V(0,0,0))
  part("Fin","FF9126",V(1.59,1.52,.4),V(-2.22,0,0),nil,A(0,0,.7))
  ovalPart("Eye","12263E",V(.48,.5,.2),V(1.4,.22,.66))
  group=keep;shoal[i]=m
 end
 return function(t)
  local v=(t-8.86)/1.79
  for j,q in glint do q.Transparency=.78+.195*sin(j*.9+t*5) end
  for j,b in bubbles do b[1].Position=U+V(b[2]+sin(j+t*2),4-((b[3]-t*11)%125),b[4]) end
  for i,m in shoal do m:PivotTo(C(U+V(-47+i*5+v*51,-39-i*2.9+sin(t*4+i),39+i))*A(0,.33*sin(12*t+i),.081*sin(i+t))) end
 end
end
local underwater=buildSubmerged()

-- Travel inside a 28 ft bore. Noise is convected in fall-time coordinates.
local function buildPlunge()
 set("Free fall | aerated shaft",D)
 local skin=asset:CreateEditableMesh()
 local ids={}
 local N=76
 for j=0,88 do
  ids[j]={}
  local y=2-j*2.35
  for i=1,N do
   local a=2*pi*i/N
   local c=hex("088FB6"):Lerp(hex("E8FEFF"),sat(.32+.32*sin(31*a+j*.048)+.24*sin(17*a)+rnd(-.19,.22)))
   c=c:Lerp(hex("00162F"),sat((j-7)/65))
   local v=skin:AddVertex(pol(14,a,y))
   ids[j][i]={v,skin:AddColor(c,1),cos(a),sin(a),a}
  end
 end
 for j=1,88 do
  for i=1,N do
   local k=i%N+1
   local a,b,c,d=ids[j-1][i],ids[j-1][k],ids[j][k],ids[j][i]
   skin:SetFaceColors(skin:AddTriangle(a[1],c[1],b[1]),{a[2],c[2],b[2]})
   skin:SetFaceColors(skin:AddTriangle(a[1],d[1],c[1]),{a[2],d[2],c[2]})
  end
 end
 local sheet=bake(skin,"Spinning fall",D);sheet.CastShadow=false;sheet.Material=M.SmoothPlastic
 cyl("Vanishing point","011329",V(4,40,40),V(0,-204,0))
 local hair={}
 for i=1,670 do
  local q=part("Entrained air",i%4==0 and "44CAEB" or "D1FBFF",V(1,1,1),V(0,0,0))
  q.CastShadow=false
  hair[i]={q,rnd(0,2*pi),rnd(0,3.14),rnd(.77,1.13),rnd(.055,.276),rnd(10.1,13.4)}
 end
 return function(t)
  local a=t-14.94
  for j=0,88 do
   local y=2-j*2.35
   local phase=math.sqrt(j*.141)
   for _,v in ids[j] do
    local r=13.45+.42*sin(13*v[5]+8*(phase-a))+.34*sin(v[5]*8+12*phase-9*a)+.32*sin(7*v[5]+phase*3)
    skin:SetPosition(v[1],V(v[3]*r,y,v[4]*r))
   end
  end
  for i,v in hair do
   local u=(a*v[4]+v[3])%3.14
   local q=v[1]
   local function pos(r)
    return D+pol(v[6]+.26*sin(r*7+i),v[2]+r*.087,-r*(12+16.11*r))
   end
   rod(q,pos(u),pos(u+.014+.012*sin(i)),v[5])
   q.Transparency=.18+.73*ramp(u,1,3.1)
  end
  return D+V(2*sin(a*2),-a*(12+16.11*a),-11.73)
 end
end
local plunge=buildPlunge()

-- Putah Creek. The jet advects towards the boulder, then breaks into spray.
local function buildCreek()
 set("Downstream | splash",X)
 part("Water","0A9DC3",V(560,4,375),V(0,-2.75,113),M.SmoothPlastic)
 for k=-1,1,2 do
  for j=1,45 do
   local p=V(k*rnd(60,81),rnd(-7,2),j*3)
   part("Slope",j%2==0 and "74684D" or "9A835F",V(25,rnd(15,29),14),p,M.Rock,A(.35,j,.33))
   if j%2==0 then tree(p+V(0,10,0),rnd(2,4)) end
  end
 end
 part("Apron","B09E89",V(211,110,12),V(0,37,-8),M.Concrete)
 for j=-4,4 do
  part("Joint","8A8076",V(.35,102,.5),V(j*22,37,-1.8))
  part("Sill","908472",V(10,6,5),V(12*j,0,-1),M.Rock)
 end
 for i=1,4 do
  local d=({39,36,32,28})[i]
  cyl("Outlet",({"827566","CEC3B2","766C61","02172C"})[i],V(1,d,d),V(0,13.6,-1.6+i*.53),A(0,pi/2,0),M.Concrete)
 end

 for j=1,37 do
  local p=V(rnd(-33,31),rnd(-2.1,-.58),rnd(25,83))
  if j==1 then p=V(-3,1,35) end
  local d=j==1 and 10.7 or rnd(2,6.5)
  if j==1 or abs(p.X)>16 then
   part("Boulder",j%2==1 and "55515B" or "675D54",V(d*1.21,d,.83*d),p,M.Rock,A(.45,1.42*j,.57))

  end
 end
 -- Cluster smaller stones into one irregular obstruction. A wake is visible behind it.
 for n=1,5 do
  local a=2*pi*n/5
  part("Weathered rock",n%2==1 and "624E46" or "867569",V(5.9,6.1,5.7),V(-3+cos(a)*3.61,.56,35+sin(a)*3.33),M.Rock,A(n,.39*n,.26))
 end
 local surf=asset:CreateEditableMesh()
 local ids={}
 -- Each bank gets its own seam. No triangles bridge the boulder.
 local function lane(i) return i<=20 and (i-20.01)/20.01 or (i-20.99)/20.01 end
 local function point(f,z,t)
  local phase=z-t*44
  local amp=feed(t,4.8+.02*z)*(.958+.042*sin(.23*phase))
  local bulge=math.exp(-((z-35)/8)^2)
  local taper=1-abs(f)
  local split=math.sign(f)*7.75*bulge*taper
  local x=f*(12.8+z*.23)+split-3*ramp(z,3,29)*taper
  local crest=math.exp(-((z-29)/3.7)^2)*taper
  local wake=math.exp(-((z-42)/4)^2)*taper
  local y=amp*(10.74-.0104*z*z+.38*sin(phase*.73+f*7)+.29*sin(phase*.51+f*12)-f*f*3)
  y=math.max(-.71,y)+.26*sin(.37*phase+f*22)+crest*2.2+wake*.62
  return V(x,mix(-.77,y,ramp(taper,0,.17)* (1-ramp(z,43,63))),z)
 end
 for j=0,63 do
  ids[j]={}
  for i=0,41 do
   local a=surf:AddVertex(point(lane(i),j,19.8))
   local c=hex("0090BB"):Lerp(hex("3BCAEB"),sat(rnd(.01,.33)+.38*abs(lane(i))+.38*j/48))
   ids[j][i]={a,surf:AddColor(c,1)}
   if i*j>0 and i~=21 then
    local l,b,r,d=ids[j-1][i-1],ids[j][i-1],ids[j][i],ids[j-1][i]
    surf:SetFaceColors(surf:AddTriangle(l[1],b[1],r[1]),{l[2],b[2],r[2]})
    surf:SetFaceColors(surf:AddTriangle(l[1],r[1],d[1]),{l[2],r[2],d[2]})
   end
  end
 end
 bake(surf,"Breaking jet",X).CastShadow=false
 local flume,drops={},{}
 for j=1,355 do
  local q=ovalPart("Whitewater",j%3==0 and "77EBFF" or "D6FFFF",V(1,1,1),V(0,0,0))
  q.CastShadow=false;flume[j]={q,rnd(-1,1),rnd(0,1),rnd(.11,.341),rnd(.7,1.25)}
 end
 for j=1,510 do
  local d=rnd(.14,.64)
  drops[j]={ball("Spindrift",j%4==0 and "67DFFF" or "EDFFFF",V(d,d,d),V(0,0,0)),rnd(0,1),rnd(0,6.28),rnd(.1,1),rnd(.6,1.4)}
 end
 for i=1,385 do
  part("Ripple",i%4==0 and "C2FAFE" or "45CAE2",V(rnd(.15,.7),.17,rnd(.4,5)),V(rnd(-50,50),-.71,rnd(4,100)),M.SmoothPlastic,A(0,.18*sin(i),0))
 end
 return function(t)
  for j,row in ids do
   for i,v in row do surf:SetPosition(v[1],point(lane(i),j,t)) end
  end
  for i,b in flume do
   local z=62*((t*b[5]+b[3])%1)
   local q=b[1]
   rod(q,X+point(b[2],z,t)+V(0,.19,0),X+point(b[2],z+.24+b[4]*1.66,t)+V(0,.19,0),b[4])
   q.Transparency=.09+.6*(1-ramp(z,0,28))
  end
  for i,b in drops do
   local q,u,a,k=b[1],(t*b[5]+b[2])%1,b[3],b[4]
   local pressure=feed(t-.55*u,5.32)
   local r=1+pressure*k*11*u
   local x=-3+math.sign(cos(a))*(r*abs(cos(a))+8*u)
   q.Position=X+V(x,4.08*(1-u)+4*u*(1-u)*k*8*pressure,29+r*sin(a)*.39+u*12)
   q.Transparency=1-sat(pressure*2-b[2])*(1-u*u)
  end
  return X+point(-.069,1+39*sat((t-18.9)/1.24),t)+V(0,1.2,0)
 end
end
local outlet=buildCreek()
