-- Film effects are analytical functions of edit time. No new instances during capture.
do
 local fx=model('Impact â€¢ contact and persistent damage')
 local off=at(0,-95,0)
 local function node(name,x,y,z,color,mat)
  return part(fx,name,off,x,y,z,color,mat)
 end
 local function lamp(cf,col,r) return point(fx,cf,col,r) end
 local chalk=rocket("Chalk comet",gold)
 local tail={}
 for i=1,10 do tail[i]=ball(fx,'Fuse',off,.27-i*.018,i%2==1 and 'FF7830' or 'FFF178',neon) end
 local function roomDressing(x,w,col)
  local tiles,pendants,coals={},{},{}
  for j=0,8 do for i=-4,4 do
   local width=w/9
   local b=at(x+i*width,13.58,-7.2+j*3.86)
   local p=part(fx,'Ceiling',b,width+.006,.38,3.87,col)
   local seam=part(fx,'Grout',b*C(0,-.191,-1.88),width,.025,.064,'A7ACB6')
   local cross=part(fx,'Joint',b*C(.5*width-.03,-.191,0),.038,.025,3.87,'A7ACB6')
   if math.abs(i)<4 and j>0 and j<8 and (math.abs(i)<3 or j%2==0) then
    table.insert(tiles,{p,b,seam,cross,i,j})
   end
  end end
  for _,side in {-1,1} do
   local b=at(x+side*w*.37,13.35,1.4)
   local c=node('Pendant',.07,1.6,.07,navy)
   local d=node('Brass hood',1.83,.34,.86,'AA7246')
   local p=node('Softbox',1.62,.23,.73,'FFF2D0',neon)
   table.insert(pendants,{b,side,c,d,p})
  end
  for i=1,13 do
   local s=i%2==0 and -1 or 1
   local b=at(x+s*(1.16+i%5*1.35),.13,4.2+(i*2.36)%6)
   table.insert(coals,{b,node('Cinder',1.12,.22,.8,'54414C'),node('Ember',.81,.11,.62,'FF661A',neon),
    ellipsoid(fx,'Flame',off,1,1,1,'FF541C'),ellipsoid(fx,'Inner',off,1,1,1,'FFCC26')})
   coals[i][4].Material=neon;coals[i][5].Material=neon
  end
  return {tiles,pendants,coals,lamp(at(x,6.8,4),'FFF2D9',19),lamp(at(x,10.4,-1.1),'FF9F45',24)}
 end
 local mathRoom=roomDressing(142,27,'F1E7DA')
 local wash=roomDressing(213,22,'DEF2FF')
 local function damage(room,t,e)
  local tiles,pendants,coals,key,fire=unpack(room)
  key.Brightness=room==mathRoom and .94 or .54;fire.Brightness=e<0 and 0 or 1.3*math.exp(-7*e)+.21
  for k,v in tiles do
   local p,b,seam,cross,i,j=unpack(v)
   local a=math.max(0,e-.024*math.abs(j-2)-.013*math.abs(i))
   local u=glide(a,0,.72+.038*(k%6))
   local w=.47+.17*(k%3)
   -- A detached panel rotates into the floor, then settles once. Leave the edges attached.
   local pos=b.Position+V((i*.38+1.62*sin(k*8))*u,(-13.39*u*u+7*u*(1-u)),(2.24*cos(k)+.5-j*.55)*u)
   local f=smooth(u,.14,.51)
   p.Size=V((seam.Size.X)*(1-.66*f),.38-.095*f,3.87*(1-.74*f))
   p.CFrame=C(pos)*rot(180*(k%2+1)*u,95*u*cos(k),w*360*u*(1-u))
   seam.CFrame=(a>0 and off or b*C(0,-.191,-1.88));cross.CFrame=(a>0 and off or b*C(.5*seam.Size.X-.03,-.191,0))
  end
  for _,v in pendants do
   local b,s,c,d,p=unpack(v)
   local a=math.max(0,e)
   b*=rot(0,0,s*39*sin(19*a)*math.exp(-1.8*a))
   c.CFrame=b*C(0,-.8,0);d.CFrame=b*C(0,-1.6,0);p.CFrame=b*C(0,-1.83,0)
  end
  for i,v in coals do
   local b,c,d,r,y=unpack(v)
   local u=smooth(e,.66+.019*(i%5),.89+.025*(i%5))
   if u>0 then
    local h=(.67+.28*(i%4)+.19*sin(t*21+i))*u
    c.CFrame=b*rot(0,i*76,0);d.CFrame=c.CFrame*C(0,.11,0)
    r.Size=V(.57,h,.6);r.CFrame=b*C(0,.18+.43*h,0)*rot(0,0,24*sin(i+t*9))
    y.Size=V(.36,.61*h,.4);y.CFrame=b*C(.1,.21+.21*h,.21)
   else c.CFrame=off;d.CFrame=off;r.CFrame=off;y.CFrame=off end
  end
 end
 local dust,rocks,grit,rings,wet={},{},{},{},{}
 for i=1,34 do
  local p=ball(fx,'Chalk dust',off,1,'D7BFA5');p.CastShadow=false;dust[i]=p
  rocks[i]=node('Chip',.13+.09*(i%4),.19,.27,'7C6D64')
  grit[i]=node('Grit',.046,.049,.047,'FFD599',neon)
  for j=1,2 do
   table.insert(rings,node('Pressure arc',.3,.07,.07,j==1 and 'FF2048' or 'FFDA92',neon))
   table.insert(wet,node('Wet grout',.22,.025,.056,'ACF6FF',neon))
  end
 end
 local function concussion(b,e,kind)
  for i,p in dust do
   local a=i*2.39996
   local u=glide(e,.014*(i%4),.72+.18*(i%4))
   local w=1.4+3.7*u
   local r=kind==1 and 1.7 or 2.7
   local base=b*rot(0,math.deg(a),0)
   if e>=0 and u<1 then
    p.CFrame=base*C(0,.18+1.64*u,-(r+i%4+3.4*u))
    p.Size=V(w,w*.69,w);p.Transparency=.59+.41*u
    rocks[i].CFrame=base*C(0,.13+(10+i%7)*u*math.max(0,.85-u),-r-i%5-2.5*u)*rot(540*u,223*u,109*u)
    grit[i].CFrame=base*C(0,.31+i%4+3.76*u,-r-i%6+u)
   else p.CFrame=off;rocks[i].CFrame=off;grit[i].CFrame=off end
  end
  for i,p in rings do
   local q=wet[i]
   local a=360*(i%34)/34
   if kind==1 and e>=-.25 and e<.6 then
    local u=e<0 and 1-(1-glide(e,-.25,-.17))^2 or 1-(1-glide(e,0,.56))^2
    local r=e<0 and 2.8*u or 2.75+9*u
    r+=i>34 and -.17 or 0
    p.CFrame=b*rot(0,a,0)*C(0,0,-r);p.Size=V(.193*math.abs(r),.095,.14)
    p.Transparency=e<0 and .1 or u
   else p.CFrame=off end
   if kind==2 and e>=0 and e<1.2 then
    local u=glide(e,i>34 and .135 or 0,1.2)
    local r=(.2+u*3.61)*(1+.063*sin(a))
    q.CFrame=b*rot(0,a,0)*C(0,.038,-r);q.Size=V(.28*r,.025,.043);q.Transparency=u
   else q.CFrame=off end
  end
 end
 local function shake(e,boss)
  if root:GetAttribute('ReducedMotion') or e<0 or e>=(boss and .60 or 1.2) then return end
  local w=math.exp(-(boss and 6.7 or 3.8)*e)
  local x=math.noise(30*e,3.32,9.4)*1.4*w
  local y=math.noise(30*e,5.18,3.2)*w
  local roll=math.clamp(4*math.noise(30*e,2.04,1.21),-2,2)*w
  if not boss then
   x*=.56;y=e<.03332 and -.79 or .43*math.exp(-24*(e-.0333))+.09*y
  end
  cam.CFrame*=C(x,y,0)*rot(not boss and e<.03332 and -2.7 or 0,0,roll)
 end
 local office={}
 for _,x in {301.32,305.32} do
  local b=at(x,3.52,-.65)
  part(fx,'Beacon plinth',b,1.14,.25,.98,navy)
  local shell=ellipsoid(fx,'Red glass',b*C(0,.56,0),.92,1.29,.92,'DE0B14');shell.Transparency=.48
  local bulb=ball(fx,'Beacon',b*C(0,.58,0),.68,'FF6311',neon)
  table.insert(office,{bulb,lamp(b*C(0,1,0),'FF1616',16)})
 end
 local flash=lamp(at(1.74,32,-35),'FF6344',29)
 local function alert(t)
  for j,v in office do
   local k=(t>=55.27 and t<57.58) and (.59+.41*cos((t-55.27)*14+(j-1)*.65)) or 0
   v[1].Transparency=1-k;v[2].Brightness=k*10
  end
 end
 local placards={}
 local leaves={}
 for _,p in set:GetDescendants() do
  if p:IsA("BasePart") and (p.Name=='Subject' or p.Name=='Door sign') then
   table.insert(placards,{p,p.CFrame,p.Name=='Subject'})
  elseif p:IsA("BasePart") and p.Name=='Linden' then
   table.insert(leaves,{p,p.CFrame})
  end
 end
 local pool=ellipsoid(fx,"Wet tile",at(213,.019,6),7.72,.04,5.73,'65ADBD')
 pool.Transparency=.51
 local function school(t)
  local cl=t<14.36
  local e=t-(cl and 12.1 or 15.8)
  damage(cl and mathRoom or wash,t,e)
  for _,v in placards do
   local p,b,isClass=unpack(v)
   if isClass==cl then
    local a=math.max(0,e)
    p.CFrame=b*C(0,.64,0)*rot(0,0,19*math.exp(-2.45*a)*sin(a*22))*C(0,-.64,0)
   end
  end
  L.Ambient=RGB('ADA7B3');L.OutdoorAmbient=RGB('A8B2CD')
  if cl then
   local u=glide(t,11.53,12.1)
   local start=film.teacher.la:GetPivot()*C(0,-1.37,.55)
   local p=C(start.Position):Lerp(at(141.1,11.47,-1.5),u*(.38+.62*u))
   chalk:PivotTo(e<0 and p*rot(0,0,-10*(1-u)) or off)
   for i,q in tail do q.CFrame=e<0 and u>0 and p*C(.08*sin(t*41+i),-.56-i*.24,0) or off end
   if t<10.98 then
    local d=glide(t,10.06,10.98)
    camera(140+2*d,8.65,22-3*d,142,5.19,-1,57)
   elseif t<12.85 then
    local k=smooth(t,11.53,12.11);local h=smooth(t,12.12,12.85)
    camera(142.4-1.61*k,8.7+1.25*k,7.15+9.31*k+4.52*h,141.3,7.73+1.73*k-4.54*h,-3.3,50+9*k)
   elseif t>=13.58 then
    camera(143.4,8.26,19.7-4*glide(t,13.58,14.36),142,5.34,1,61)
   end
  elseif t<16.74 then
   local h=smooth(t,15.2,15.8);local f=smooth(t,15.88,16.74)
   camera(211.5+2*h+2*f,7.5+1.2*h-3.32*f,23-2.4*h-5*f,213+1.78*f,5.35+2.19*h-4.59*f,-1+4*f,56+5*h)
  end
  concussion(cl and at(142,.01,6) or at(213,.01,6),e,cl and 0 or 2)
  shake(e,false)
 end
 local function sight(t)
  local u=smooth(t,19.79,20.38)-smooth(t,20.76,21.22)
  local v=smooth(t,21.28,21.68)-smooth(t,21.71,22.23)
  local w=smooth(t,21.77,22.36)
  local x,y,z=0,4.51,0
  local head=O:PointToObjectSpace(kid.head:GetPivot().Position)
  local pos=O:PointToObjectSpace(tucked:GetPivot().Position)
  if pos.Y>0 then x+=pos.X*v;y+=(pos.Y-4.01)*v;z+=pos.Z*v end
  x=x*(1-w)+head.X*w;y=y*(1-w)+head.Y*w
  camera(.41-1.31*u+1.44*v-1.59*w,4.93+4.22*u+3.1*v,14.73-8*u-6.25*v-8.32*w,x+1.74*u,y+19.55*u,z-49*u,57-42.8*u-9*v-6*w)
 end
 local sprites={}
 local font={H={17,17,17,31,17,17,17},A={14,17,17,31,17,17,17},P={30,17,17,30,16,16,16},Y={17,17,10,4,4,4,4},N={17,25,25,21,19,19,17},E={31,16,16,30,16,16,31},W={17,17,17,21,21,21,10},R={30,17,17,30,20,18,17},['2']={14,17,1,2,4,8,31},['0']={14,17,19,21,25,17,14},['7']={31,1,2,4,8,8,8}}
 local function sparks(word,hex,x,y,size,delay)
  for i=1,#word do for row,bits in font[word:sub(i,i)] do for col=0,4 do
   if bit32.btest(bits,2^(4-col)) then
    local p=ball(fx,'Skywriting',off,.1,hex,neon)
    p.CastShadow=false
    local border=ball(fx,'Smoke edge',off,.1,'140D25')
    border.CastShadow=false
    table.insert(sprites,{p,x+(6*(i-1)+col)*size,y+(4-row)*size,size,delay+.013*i+.004*row,border})
   end
  end end end
 end
 sparks('HAPPY','E21324',-.168,.109,.012,0)
 sparks('NEW','136BFF',-.208,.015,.0099,.05)
 sparks('YEAR','9C39ED',-.01,.015,.0099,.1)
 sparks('2027','FFCD16',-.152,-.104,.0138,.16)
 -- Let the camera pass under the hanging message for Aria's close shot.
 local function greeting(t)
  local pass=smooth(t,71.67,71.98)-smooth(t,73.58,73.99)
  local f=smooth(t,70.75,72.26);local close=smooth(t,73.24,74.84)
  local d=3.65-1.64*f-.71*close
  local h=2*d*math.tan(rad(cam.FieldOfView*.5))
  local scale=.53+.31*f+.24*close
  for i,v in sprites do
   local p,x,y,z,delay,border=unpack(v)
   local u=smooth(t-delay,70.49,71.04)
   if u==0 then p.CFrame=off;border.CFrame=off
   else
    local a=scale*u
    local k=z*h*a*(.96+.048*sin(10*t+i))
    p.Size=V(k,k,k)
    p.CFrame=cam.CFrame*C(h*(x*a+.22*(1-u)*sin(i)),h*(.307+.447*pass-.034*close+y*a+.14*(1-u)*cos(i)),-d)
    border.Size=V(k*1.62,k*1.62,k*.54);border.CFrame=p.CFrame*C(0,0,-k*.44)
   end
  end
 end
 local street={}
 for _,m in set:GetChildren() do
  local wall=m:FindFirstChild('Facade')
  if wall and m.Name~='FIREWORKS' and m.Name~='SHAWARMA' then
   for i=-2,2 do
    local p=ellipsoid(fx,'Window fire',off,1,1,1,'FF4D11');p.Material=neon
    local q=ellipsoid(fx,'Window core',off,1,1,1,'FFC22B');q.Material=neon
    table.insert(street,{wall.CFrame*C(i*wall.Size.X*.17,1.2,5.7),p,q})
   end
  end
 end
 local ended=false
 local function foliage(t)
  local a=0
  for _,hit in {71.31,72.03,73.61,74.14,74.57} do
   local e=math.max(0,t-hit)
   a+=16*sin(e*28)*math.exp(-5*e)
  end
  for i,v in leaves do
   v[1].CFrame=v[2]*C(.028*a,0,0)*rot(.53*a,0,a*(.76+.18*sin(i)))
  end
 end
 local function finale(t)
  if t<70.5 and not ended then return end
  ended=t>=70.5
  foliage(t)
  greeting(t)
  for i,v in street do
   local b,p,q=unpack(v)
   local u=smooth(t,71.5+.13*(i%5),72.44+.18*(i%5))
   local r=u*(5.5+1.87*sin(t*18+i))
   p.CFrame=u>0 and b*C(0,.41*r,0)*rot(0,0,14*cos(t*11+i)) or off
   q.CFrame=u>0 and b*C(0,.17*r,.36) or off
   p.Size=V(2*u,r,1.3*u);q.Size=V(1.27*u,.54*r,1.34*u)
  end
 end
 local previous=false
 function acting.impact(t)
  local active=(t>=10.066 and t<18.9) or (t>=33 and t<34.89) or (t>=58.38 and t<59.61)
  if previous and not active then concussion(off,2,0) end
  previous=active
  alert(t);flash.Brightness=0
  if t>=10.066 and t<18.9 then school(t)
  elseif t>=19.79 and t<22.91 then sight(t)
  elseif t>=33 and t<34.89 then
   local e=t-33.25
   concussion(at(1.74,24,-48)*rot(90,0,0),e,1)
   flash.Brightness=e>=0 and 4.7*math.exp(-14*e) or 0
   shake(e,true)
  elseif t>=58.38 and t<59.61 then
   local e=t-58.3833
   concussion(cam.CFrame*C(0,3.4,-11)*rot(-90,0,0),e,3)
   shake(e,false)
  elseif t>=47.9 and t<51.45 then
   local f=smooth(t,47.9,51.45)
   cam.CFrame*=C(.1*sin(t*5),.08*cos(t*4),-.86*f)*rot(0,0,1.9*sin(t*3)*f)
  end
  finale(t)
 end
end
