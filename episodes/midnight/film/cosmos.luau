-- The sky set sits above the street. X right, Y up, Z toward the audience.
do
local cx,cy=563,178
local function F(x,y,z) return at(cx+x,cy+y,z) end
local space=model('Orbit • sky')
local starRng=Random.new(407)
local rr=function(l,h) return starRng:NextNumber(l,h) end
local function dark(p) p.CastShadow=false;return p end
for j=0,31 do
 local c=Color3.fromRGB(8+j*.65,10+.34*j,29+1.73*j)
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
local front=point(space,F(-5,9,14),'C8DEFF',48)
local rim=point(space,F(7,5,-4),'DF46FF',28)
local sea=point(space,F(0,-8,9),'B6EEFF',29)
front.Brightness=.57;rim.Brightness=1.16;sea.Brightness=.37
local sp=model('The midnight spider')
local purple,shade,edge='372150','180E2D','654280'
local shell=model('Midnight • face',sp)
orb(shell,'Carapace',O,11.43,10.39,7.32,purple)
orb(shell,'Abdomen',O*C(0,2.35,-2.53),10.5,8.63,7.79,shade)
for _,s in {-1,1} do
 for k=1,4 do
  part(shell,'Spine',O*C(s*(3.33+k*.46),2.87-.69*k,-.53)*rot(0,0,-s*(k*21)),.37,3.48,.62,edge)
 end
end
local eyes={}
for _,s in {-1,1} do
 for i=1,4 do
  local x,y,z,r=table.unpack(({{1.61,1.69,3.56,1.22},{3.64,2.28,2.51,.67},{4.54,.92,2.16,.55},{2.13,3.89,2.08,.51}})[i])
  local b=O*C(x*s,y,z)
  orb(shell,'Socket',b,2.35*r,2.35*r,1.09*r,shade)
  local eye=orb(shell,'Ember',b*C(0,0,.33*r),2*r,2*r,.83*r,'FFA421',Enum.Material.SmoothPlastic)
  local pupil=orb(shell,'Pupil',b*C(-s*.19*r,-.16*r,.74*r),.94*r,1.39*r,.32*r,'1B1232')
  local glint=orb(shell,'Catchlight',b*C(-.25*r,.19*r,.936*r),.32*r,.32*r,.14*r,white,neon)
  table.insert(eyes,{eye,pupil,glint,b,s,r,i})
 end
end
local brows={}
for _,s in {-1,1} do
 brows[s]=dark(part(sp,'Brow',O,2.91,.45,.51,'170C23'))
end
local lip=orb(sp,'Lip',O,1,1,.63,'BE2446')
local mouth=orb(sp,'Mouth',O,1,1,.59,'0D061C')
local tongue=orb(sp,'Tongue',O,1,1,.16,'EF4361')
local teeth={}
for i=-3,3 do
 for _,s in {-1,1} do
  local tooth=dark(part(sp,'Fang',O,.59,.59,.31,cream))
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
  l[6+k]=dark(part(sp,'Stripe',O,w*1.02,w*1.02,.26,k==3 and 'FF4531' or 'B63362',k==3 and neon or nil))
 end
 legs[i]=l
end
local heat=point(sp,F(0,0,6),'FF4826',17)
local function spider(cf,reach,angry,open,spicy,t)
 shell:PivotTo(cf)
 local clocking=smooth(t,26.6,30.1)
 for _,v in eyes do
  local e,p,g,b,s,r,i=unpack(v)
  e.Color=RGB(angry>.32 and 'FF1200' or spicy>.22 and 'FFE782' or 'FFA421')
  e.Material=angry>.32 and neon or Enum.Material.SmoothPlastic
  local squint=1-.51*angry+.12*spicy
  e.Size=V(2*r,2*r*squint,.83*r)
  p.Size=V((.94-.45*spicy)*r,(1.39-.91*angry-.73*spicy)*r,.32*r)
 end
 local h=.38+open*3.98;local w=4.36+2.45*open
 local b=cf*C(0,-1.66,3.48)
 lip.CFrame=b;lip.Size=V(w+.44,h+.43,.45)
 mouth.CFrame=b*C(0,0,.182);mouth.Size=V(w,h,.38)
 tongue.CFrame=b*C(0,-h*.269,.383);tongue.Size=V(w*.51,h*.27,.13)
 for _,v in teeth do
  local p,i,s=unpack(v)
  local a=i*.27;local u=math.sqrt(1-a*a)
  local sz=(math.abs(i)==2 and .97 or .61)*(.32+.68*open)
  p.CFrame=b*C(a*w*.49,s*(u*h*.49-.135*sz),.43)*rot(0,0,45)
  p.Size=V(sz,sz,.24)
 end
 for s,p in brows do p.CFrame=cf*C(s*1.61,2.85+.43*spicy,4.46)*rot(0,0,s*(5+29*angry-20*spicy)) end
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
 heat.Brightness=spicy*.68;heat.Parent.CFrame=b*C(0,0,2.33)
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
  open=s(30.41,31.54);angry=s(30.16,30.34)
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
   cam(-2.84+.84*u,1.71+1.72*eat,43-9.2*eat-8.6*whisper,0,-1.12+2.13*eat,4,60-3.6*whisper,2*sin(t))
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
 spider(F(X,Y,Z)*rot(0,0,r),reach,angry,open,spicy,t)
 effects(t,7)
end
end
