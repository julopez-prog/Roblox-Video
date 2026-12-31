-- The sky set sits above the street. X right, Y up, Z toward the audience.
do
local cx,cy=563,178
local function F(x,y,z) return at(cx+x,cy+y,z) end
local space=model('Orbit • sky')
local starRng=Random.new(407)
local rr=function(l,h) return starRng:NextNumber(l,h) end
local function dark(p) p.CastShadow=false;return p end
for j=0,31 do
 local c=Color3.fromRGB(19+j*2.64,3+.19*j,13+.64*j)
 dark(part(space,'Night',F(0,64-4*j,-39),172,4.01,.35,c:ToHex(),neon))
end
for i=1,444 do
 local x,y,z=rr(-43,43),rr(-50,53),rr(-34,-12)
 local r=rr(.034,.16)
 local col=({'6FC4FA','F0F6FF','C89CFF','FFFBD7'})[i%4+1]
 dark(ball(space,'Star',F(x,y,z),r,col,neon))
 if i%17==0 then
  dark(part(space,'Glint',F(x,y,z),r*.36,r*4.7,r*.32,col,neon))
  dark(part(space,'Glint',F(x,y,z),r*3.3,r*.36,r*.33,col,neon))
 end
end
local function orb(m,n,b,w,h,d,col,mat)
 local p=dark(part(m,n,b,w,h,d,col,mat))
 local u=Instance.new('SpecialMesh');u.MeshType=Enum.MeshType.Sphere;u.Parent=p
 return p
end
local earth=model('Earth • coastlines')
local ocean=dark(ball(earth,'Ocean',O,8.01,'097EE7'))
local world={
'         ######      ##       ######       ',
'   #####  ####   ###   #####   ##########  ',
'  ###########       ##   ##################',
'#############       ###################### ',
'  ###########       ##   ###############   ',
'     ########         ###  #############   ',
'      ######         #######  ####   #     ',
'      ###            ########  ## ####     ',
'       ##  ###       ########      ##      ',
'         #######       ######         ###  ',
'          #######      #####      ######   ',
'           ######       ###  #    #######  ',
'           #####        ##   #     #   ##  ',
'           ####                          # ',
'           ###                             ',
'           ##                              ',
'        ##    #          ##   ###    ##    '}
for j,row in world do
 local lat=(9-j)*9.8
 for i=1,#row do if row:sub(i,i)=='#' then
  local lon=(i-18.55)*360/43
  local cf=O*rot(0,lon,0)*rot(-lat,0,0)*C(0,0,4)
  local c=if math.abs(lat)>64 then 'F4FDFF' elseif i>20 and i<30 and j<9 and j>=7 then 'F2C05E' else ({'37B76C','60C951','81DC50'})[(i+j)%3+1]
  dark(part(earth,'Land',cf,.617*math.cos(rad(lat)),.73,.169,c))
 end end
end
for j=1,22 do
 local b=O*rot(0,rr(-180,180),0)*rot(rr(-53,53),0,0)*C(0,0,4.21)
 orb(earth,'Cloud',b,rr(.59,1.63),.19,.17,'D2EBFF')
end
local moon=model('The moon')
dark(ball(moon,'Moon',O,8.66,'E8E7D7'))
for j=1,29 do
 local b=O*rot(0,rr(-81,81),0)*rot(rr(-67,71),0,0)*C(0,0,4.31)
 local r=rr(.29,1.29)
 dark(disk(moon,'Crater',b,r,.082,j%2==0 and 'B7B3B6' or 'B2B7C5'))
 dark(disk(moon,'Crater rim',b*C(-r*.06,-r*.071,.044),r*.74,.069,'CACAD0'))
end
local front=point(space,F(-5,9,14),'FFDBBE',48)
local rim=point(space,F(7,5,-4),'FF180B',28)
local sea=point(space,F(0,-8,9),'B6EEFF',29)
front.Brightness=1.12;rim.Brightness=1.16;sea.Brightness=.37
local sp=model('Midnight • the red mask')
local purple,shade,edge='9F0B17','140F1D','B51F26'
local shell=model('Mask',sp)
-- Draw raised web seams directly on the curved mask, with a dark welt around each eye.
orb(shell,'Crimson fabric',O,10.48,10.64,8.38,'BD0B13')
orb(shell,'Nape',O*C(0,-3.71,-2),6.25,5.7,5.07,'780D18')
local function skin(x,y,z)
 return O*C(x,y,4.19*math.sqrt(math.max(.001,1-(x/5.24)^2-(y/5.32)^2))+z)
end
local function stitch(a,b,col,width)
 local v,u=a.Position,b.Position
 dark(part(shell,'Seam',CFrame.lookAt(.5*(v+u),u),width,width,(u-v).Magnitude+width*.6,col))
end
local function web(a,r)
 return skin(5.20*r*math.cos(a),5.26*r*math.sin(a)+.67*(1-r),.038)
end
for i=0,11 do
 local a=i*pi/6
 for j=1,14 do stitch(web(a,(j-1)*.071),web(a,j*.071),'510817',.069) end
 for j=1,5 do
  local function scallop(f) return web(a+f*pi/6,(j*.175+.08)*(1-.063*sin(f*pi))) end
  for k=1,4 do stitch(scallop((k-1)/4),scallop(k/4),'630819',.076) end
 end
end
local eyes={}
for _,s in {-1,1} do
 local x,y=s*2.08,.49
 local b=skin(x,y,0)*rot(-5,s*13,s*6)
 orb(shell,'Wine shadow',b,3.56,3.39,.82,'680B1B')
 orb(shell,'Bruise',b*C(0,.04,.23),3.21,3.04,.76,'300519')
 orb(shell,'Abyss',b*C(0,.08,.43),2.97,2.68,.74,'08050B')
 for j=1,10 do
  local function line(k) return skin(x+.055*sin(k*.27)+s*.033*k,-.39-.205*k,.101) end
  stitch(line(j-1),line(j),'290717',.315-.024*j)
 end
 local e=orb(shell,'White iris',b*C(0,.06,.80),1.42,1.02,.29,'FEF3E4')
 local p=orb(shell,'Vacant pupil',b*C(-s*.047,.055,.939),.621,.568,.15,'050408')
 table.insert(eyes,{e,p,b,s})
end
local lip=orb(sp,'Lip',O,1,1,.63,'690812')
local mouth=orb(sp,'Void',O,1,1,.59,'0B0209')
local teeth={}
for i=-5,5 do
 for _,s in {-1,1} do
  local tooth=dark(part(sp,'Broken porcelain',O,.59,.59,.31,cream))
  table.insert(teeth,{tooth,i,s})
 end
end
local legs={}
for i=1,8 do
 local l={}
 for k=1,3 do
  local w=1.12-(k-1)*.19
  l[k]=dark(part(sp,'Leg '..i,O,w,w,2,k==2 and purple or shade))
  l[3+k]=dark(ball(sp,'Joint',O,w*1.32,edge))
  l[6+k]=dark(part(sp,'Stripe',O,w*1.02,w*1.02,.26,k==3 and 'FF4132' or '9F1415',k==3 and neon or nil))
 end
 legs[i]=l
end
local heat=point(sp,F(0,0,6),'FF4826',17)
local function spider(cf,reach,angry,open,spicy,t)
 local twitch=hop(t,29.68,30.45,1)-hop(t,48.34,48.96,1)
 cf=cf*rot(3*sin(t*2.7)-7*open,11*cos(t*2.3)+9*twitch,2+7*twitch)
 shell:PivotTo(cf)
 for _,v in eyes do
  local e,p,b,s=unpack(v)
  e.Size=V(1.39+.28*angry,1.03+.32*angry+.19*spicy,.28)
  p.Size=V(.62-.26*angry,.55-.21*angry,.165)
  e.Material=Enum.Material.SmoothPlastic
  e.Color=RGB(angry>.45 and 'FFB399' or 'FEF3E4')
 end
 local h=.105+4.14*open
 local w=2.63+3.47*open
 local b=cf*C(0,-2.12-.43*open,4.03)
 lip.CFrame=b;lip.Size=V(w+.33,h+.26,.44)
 mouth.CFrame=b*C(0,0,.21);mouth.Size=V(w,h,.39)
 for _,v in teeth do
  local p,i,s=unpack(v)
  local a=i*.174;local u=math.sqrt(1-a*a)
  local sz=.07+(.36+.096*cos(7*i+s))*open
  p.CFrame=b*C(a*w*.48,s*(u*h*.47-.27*sz),.41)*rot(0,0,8*sin(3*i))
  p.Size=V(.135+.29*open,sz,.166)
  p.Transparency=1-smooth(open,.34,.63)
 end
 for i,l in legs do
  local s=i<=4 and -1 or 1
  local j=(i-1)%4
  local wave=sin(t*3.8+j*1.74+.24*s)
  local tuck=math.clamp(reach*1.72-.17*j,0,1)
  local a=cf:PointToWorldSpace(V(s*4.18,2.29-j*1.59,-.8))
  local d=cf:PointToWorldSpace(V(s*(7.75+.73*j),6.81-j*3.13+.68*wave,-.4))
  local k=cf:PointToWorldSpace(V(s*(11.56+.47*wave-2.6*tuck),4.14-j*4.31-1.36*tuck,1.92+4.6*tuck))
  local tip=cf:PointToWorldSpace(V(s*(9.4-6.63*tuck-j*.34),1.96-4.7*j+wave*.59,4.2+5.29*tuck))
  if tuck>0 then tip=tip:Lerp(F(s*({3.9,3.55,2.87,1.91})[j+1],2.66-j*2.12,11.53).Position,tuck) end
  local pts={a,d,k,tip}
  for q=1,3 do
   local v,u=pts[q],pts[q+1]
   local p=l[q];local size=p.Size
   p.Size=V(size.X,size.Y,(u-v).Magnitude+.19)
   p.CFrame=CFrame.lookAt((v+u)*.5,u)
   l[q+3].CFrame=C(u);l[q+6].CFrame=p.CFrame*C(0,0,p.Size.Z*.27)
  end
 end
 heat.Brightness=spicy*.36;heat.Parent.CFrame=b*C(0,0,2.33)
end
local function large(t,x,y,z,r,col,n,delay,sx,sy,sz)
 showBurst(7,t,cx+x,cy+y,z,r,col,n,delay,V(cx+sx,cy+sy,sz))
end
large(41.91,-3.27,3.37,5,3.86,'FFE055',23,.84,-8,-11,14)
for i=1,11 do
 local s=i%2==0 and -1 or 1
 large(47.57+i*.143,s*rr(3.1,8.81),rr(1.8,9.72),4,rr(2,4.04),({'04CCFF','FFC038','FF3267'})[i%3+1],16,rr(.52,.99),s*2,-8,7)
end
for i=1,5 do
 large(59.06+i*.19,rr(-3.6,3.6),rr(-1,2.75),5,rr(2.43,4.8),({'FFD760','FF3311','FFA218'})[i%3+1],19,.21,0,-3,4)
end
local rockets={}
for i=-1,1 do
 local m=model('Cartoon warhead')
 local function can(n,y,len,d,c) dark(part(m,n,O*C(0,y,0)*rot(0,0,90),len,d,d,c,nil,'Cylinder')) end
 can('Hull',0,6.36,2.22,ice);can('Band',1.83,.54,2.26,navy)
 can('Booster',-2.61,1.29,2.34,red);can('Nozzle',-3.54,.69,1.64,navy)
 for j=1,9 do can('Nose',3.1+j*.24,.26,2.38-j*.24,red) end
 for _,s in {-1,1} do part(m,'Fin',O*C(s*1.36,-2.64,0)*rot(0,0,s*22),.76,1.78,.24,red) end
 disk(m,'Badge',O*C(0,.07,1.14),1.95,.144,gold)
 for j=1,3 do part(m,'Warning',O*C(0,.07,1.23)*rot(0,0,j*120)*C(0,.597,0),.58,.55,.13,navy) end
 disk(m,'Center',O*C(0,.07,1.32),.36,.14,navy)
 local flame=orb(m,'Exhaust',O*C(0,-5.43,0),1.25,4.33,1.28,'FF852D',neon)
 rockets[i]={m,flame}
end
function film.space(t)

 L.Ambient=RGB('6C6394');L.OutdoorAmbient=RGB('8886A4');L.ClockTime=1.25
 local s=function(a,b)return smooth(t,a,b) end
 local function cam(x,y,z,tx,ty,tz,fov,r)camera(cx+x,cy+y,z,cx+tx,cy+ty,tz,fov,r)end
 local X,Y,Z,r,reach,angry,open,spicy=0,4.65,0,0,0,0,.1,0
 local gx,gy,gz,scale=0,-7.92,6.5,.84
 local a=s(25.62,28.19)
 local h=s(27.6,29.81)
 local slide=s(29.98,31.51)
 if t<33 then
  reach=h*(1-slide)
  Y=24.21-17.68*s(26.91,28.79)-2.36*slide
  open=s(30.7,31.35);angry=s(30.3,30.65)
  moon:PivotTo(F(-21*slide,.03+.29*sin(t*2)-7*slide,8.18)*rot(0,(t-26)*11,0))
  gy=-23+15.4*slide;gz=9;scale=1.01
  cam(2.38-4.86*a,1+1.9*h,26.86+14.2*a+5.21*slide,0,1.61+1.03*h-3.6*slide,3,57,-3*slide)
 else
  moon:PivotTo(F(-40,-32,-30))
  if t<43 then
   local u=(t-41.3)/1.55;local flinch=hop(t,41.9,42.59,1)
   X=2.5*flinch;Y=3.54+1.7*flinch;r=-16*flinch
   open=.68-.52*flinch;spicy=flinch;gy=-24
   cam(1.1+u*2,2.2,35.93-4*u,0,3.38,0,62,-2*flinch)
  elseif t<54.6 then
   local u=t-47.2
   local eat=s(49.93,51.06)
   local gulp=s(50.75,51.17)
   local close=s(51.06,51.31)
   local whisper=s(52.41,52.81)
   angry=s(48.36,48.95)-s(51.22,51.69)
   spicy=whisper
   X=.49*sin(t*3.7);Y=5.22-4.9*eat+1.83*close;r=sin(t*3.8)*3-7*whisper
   open=.11+.86*s(49.61,50.19)-.89*close+whisper*(.27+.14*sin(t*12))
   gy=-7.92+6.99*eat;gx=.2*cos(t*4);gz=7.1+2.2*eat;scale=.93-.918*gulp
   if t>=51.18 then gy=-47 end
   cam(-2.84+.84*u,1.71+1.72*eat,43-6.8*eat-13.3*whisper,0,-1.12+2.13*eat,4,60-3.6*whisper,2*sin(t))
   local rage=s(48.05,48.42)-s(49.51,49.88)
   if rage>0 then
    local mid=F(X,Y,Z)
    cam(0,1.71+1.72*eat,43-6.8*eat-13.3*whisper-23*rage,0,-1.12+2.13*eat+6*rage,4,60-3.6*whisper,2*sin(t)-10*rage)
   end
  elseif t<59.18 then
   local u=t-57.1;local v=s(57.13,59.41)
   for i,obj in rockets do
    local y=-6+22*v-math.abs(i)*2.51
    obj[1]:PivotTo(F(i*(3.6+1.23*v),y,i==0 and 4 or 0)*rot(0,0,-i*7))
    obj[2].Size=V(1.37,4.8+.62*sin(t*39),1.37)
   end
   gy=-14-8*v;scale=1.56;Y=60
   cam(-3+2.21*u,-3+14*v,28.74-3.26*v,0,-3.76+13.1*v,1,55,-6+3.67*u)
  else
   local u=t-59.18
   local sneeze=s(59.84,60.18)
   local fall=s(60.15,61.35)
   Y=3.3+1.71*hop(t,59.25,59.97,1)-2.05*sneeze+3.91*fall
   r=-13*sin(u*4);open=.39+.6*sneeze-.83*fall;spicy=1-fall
   local travel=s(59.94,61.7)
   scale=.02+1.27*s(59.97,60.65);gx=-2.18*sin(pi*travel);gy=Y-1.38-10.7*travel;gz=6+12*travel
   cam(1.41-1.9*fall,1-3*fall,31.84+12*fall,0,1.29-7.21*fall,3,60,4*hop(t,59.95,60.49,1))
  end
 end
 if t<57.1 or t>=59.18 then for i,obj in rockets do obj[1]:PivotTo(F(0,-67,0)) end end
 earth:ScaleTo(math.max(.01,scale))
 earth:PivotTo(F(gx,gy,gz)*rot(9,24*sin((t-47.1)*.53),-9))
 film.mask=Y<=20 and F(X,Y,Z).Position or nil
 spider(F(X,Y,Z)*rot(0,0,r),reach,angry,open,spicy,t)
 effects(t,7)
end
end
