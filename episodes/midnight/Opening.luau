-- Watch the Clock | scene source. Run in Edit, returns a deterministic shot controller.
local C,V,A,RGB,rad= CFrame.new,Vector3.new,CFrame.Angles,Color3.fromHex,math.rad
local pi,sin,cos=math.pi,math.sin,math.cos
local function rot(x,y,z) return A(rad(x),rad(y),rad(z)) end
local O=C(0,130,-300)
local function at(x,y,z) return O*C(x,y,z) end
local root=script.Parent
local L=game:GetService('Lighting')
L.ClockTime=12.4;L.OutdoorAmbient=RGB('9794A0');L.Ambient=RGB('787486')
local set=Instance.new('Model');set.Name='Clock Street';set.Parent=root
local function model(name,par)
 local m=Instance.new("Model");m.Name=name;m.Parent=par or set;m.WorldPivot=O;return m
end
local function part(m,name,cf,x,y,z,color,mat,shape)
 local p=Instance.new("Part");p.Name=name;p.Anchored=true;p.CanCollide=false;p.CanTouch=false
 p.Size=V(x,y,z);p.CFrame=cf;p.Color=RGB(color);p.Material=mat or Enum.Material.SmoothPlastic
 p.TopSurface=Enum.SurfaceType.Smooth;p.BottomSurface=Enum.SurfaceType.Smooth
 if shape then p.Shape=Enum.PartType[shape] end
 p.Parent=m;return p
end
local function box(m,name,x,y,z,w,h,d,col,mat)
 return part(m,name,at(x,y,z),w,h,d,col,mat)
end
local function disk(m,n,cf,d,th,col,mat)
 return part(m,n,cf*rot(0,90,0),th,d,d,col,mat,"Cylinder")
end
local function ball(m,n,cf,d,col,mat) return part(m,n,cf,d,d,d,col,mat,"Ball") end
local function gui(p,w,h)
 local g=Instance.new("SurfaceGui");g.Face=Enum.NormalId.Back;g.CanvasSize=Vector2.new(w,h)
 g.SizingMode=Enum.SurfaceGuiSizingMode.FixedSize;g.LightInfluence=0;g.AlwaysOnTop=false
 g.ClipsDescendants=false;g.Parent=p;return g
end
local function label(p,word,color)
 local g=gui(p,math.floor(96*p.Size.X/p.Size.Y),96)
 local t=Instance.new('TextLabel');t.BackgroundTransparency=1;t.Size=UDim2.fromScale(.95,.86);t.Position=UDim2.fromScale(.025,.07)
 t.Text=word;t.Font=Enum.Font.GothamBlack;t.TextColor3=RGB(color);t.TextScaled=true;t.Parent=g;return t
end
local cream,navy,red,gold,green,glass,ice='FFF2CF','162443','EF3539','FFB72D','138776','25465F','F9FBFF'
local neon,brick,metal=Enum.Material.Neon,Enum.Material.Brick,Enum.Material.Metal
local town=model('Market • New Year')
box(town,'Avenue',0,-.61,-14,180,1.2,182,'596373',Enum.Material.Asphalt)
for _,s in {-1,1} do
 for j=-8,20 do
  box(town,'Flagstone',s*11.25,.11,-j*4,7.46,.25,3.965,'C9C6BE',Enum.Material.Concrete)
  box(town,'Kerb',s*7.62,.125,-j*4,.4,.3,3.94,'F1EDE3')
 end
 box(town,'Yellow line',s*7.13,.005,-18,.175,.015,112,'FFE484')
end
for j=1,10 do box(town,'Road mark',0,.005,-j*8-2,.23,.015,3.4,cream) end
for j=-4,4 do box(town,'Crosswalk',j*1.6,.009,-5.6,.9,.02,2.7,ice) end
local function pane(m,b,w,h,shade)
 part(m,'Trim',b,w+.32,h+.34,.29,cream)
 part(m,'Glass',b*C(0,0,.15),w,h,.14,shade)
 part(m,'Transom',b*C(0,.32*h-.25,.24),w,.12,.08,cream)
 part(m,'Mullion',b*C(0,0,.24),.12,h,.08,cream)
 part(m,'Sill',b*C(0,-h*.5-.18,.11),w+.68,.26,.63,ice)
end
local function shop(b,w,levels,col,accent,word)
 local m=model(word)
 local function P(n,x,y,z,a,h,d,c,mat)return part(m,n,b*C(x,y,z),a,h,d,c,mat) end
 local top=levels*5.8+8.8
 P('Facade',0,top/2,-5,w,top,10,col,brick)
 for i=0,levels do P('Cornice',0,8.3+5.8*i,0,w+.26,.36,.92,cream) end
 P('Parapet',0,top,.1,w+.7,.58,1.38,cream)
 for level=1,levels do
  for i=-1,1 do pane(m,b*C(i*w*.303,5.8*level+5.45,.21),w*.205,3.42,(level+i)%3==0 and 'FFCA73' or glass) end
 end
 for _,s in {-1,1} do
  P('Pier',s*(w/2-.38),4,0,.7,8,1,cream)
  pane(m,b*C(s*w*.3,2.9,.18),w*.26,3.94,glass)
  for i=-1,1 do P('Display',s*w*.30+i*.9,1.56,.44,.59,1.08,.27,({gold,red,green})[i+2]) end
 end
 P('Door',0,2.9,.2,w*.215,5.8,.45,accent)
 P('Door glass',0,3.32,.44,w*.173,3.7,.14,glass)
 P('Handle',1.21,2.7,.61,.14,.66,.14,gold)
 P('Fascia',0,7.04,.54,w*.91,1.97,.64,accent)
 local offset=word=='FIREWORKS' and 1.94 or 0
 label(P('Shop sign',offset,7.04,.88,w*.89-2*offset,1.76,.09,accent),word,cream)
 for j=0,13 do
  local x=w*.92*((j+.5)/14-.5);local color=j%2==0 and accent or cream
  part(m,'Canopy',b*C(x,5.56,1.25)*rot(15,0,0),w*.92/14,.21,2.47,color)
  P('Scallop',x,4.99,2.39,w*.92/14,.55,.2,color)
 end
 return m
end
local store=shop(at(-9.05,0,-18)*rot(0,18,0),14.25,1,'C65F46','CB2735','FIREWORKS')
shop(at(12,0,-19)*rot(0,-23,0),14,2,'5DADC1','10605E','CAFE')
shop(at(-15,0,-35),18,3,'E1AD60','245085','BOOKS')
shop(at(18,0,-39),18,3,'CB7863','8F3440','POST')
for _,s in {-1,1} do
 for j=0,2 do
  shop(at(s*14.3,0,20-13.9*j)*rot(0,-s*90,0),13.8,j%2+2,({'DB9261','CB6A5D','73A88E'})[j+1],s==1 and '216A8D' or 'A3423B',({'BAKERY','GROCER','MARKET'})[j+1])
 end
 for j=0,5 do
  box(town,'Distant roof',s*(10+j*6),7.3,-56+(j%3)*1.2,6,14+7*(j%3),9,j%2==0 and '93ADBB' or '96A5C4')
 end
end
local function lamp(x,z)
 local m=model('Gaslight')
 for _,a in {{.62,1.1,.5},{.24,6.36,3.6},{.75,.25,6.7},{1.25,.18,8.13},{.32,.35,8.36}} do
  part(m,'Iron',at(x,a[3],z)*rot(0,0,90),a[2],a[1],a[1],navy,metal,'Cylinder')
 end
 box(m,'Light',x,7.44,z,.77,1.2,.77,'FFDF86',neon)
 for _,a in {-1,1} do for _,b in {-1,1} do box(m,'Cage',x+a*.4,7.44,z+b*.4,.079,1.26,.079,navy) end end
end
lamp(-10.73,-5);lamp(8.1,-10);lamp(8.1,-29);lamp(-4.9,-25)
local rng=Random.new(147)
for _,v in {{-6.4,-25},{9.2,-13},{-5,-35},{8.5,-27},{-9.5,6},{9,5}} do
 local x,z=unpack(v)
 box(town,'Linden trunk',x,3,z,.72,6,.76,'724539')
 for j=1,7 do
  local cf=at(x+rng:NextNumber(-1.7,1.7),6.5+rng:NextNumber(-1.9,1.8),z+rng:NextNumber(-1,1))
  part(town,'Linden',cf*rot(j*22,j*40,j*13),3.6,3.8,3.4,({'248453','43AD51','7FC543'})[j%3+1],Enum.Material.Grass)
 end
end
local tower=model('Elizabeth Tower • Big Ben')
local stone,shade,roof='D29A55','845239','164444'
local B=at(1.74,0,-54)
local function T(n,x,y,z,w,h,d,col) return part(tower,n,B*C(x,y,z),w,h,d,col) end
T('Brickwork',0,12,0,8.8,24,8.8,stone)
for _,y in {1,2,11,12,19,20,28,29} do T('Gilt ledge',0,y,0,9.55,.39,9.55,y%2==0 and 'F6DA8D' or shade) end
for j=-3,3 do
 T('Recess',j*1.02,10.55,4.419,.68,16.31,.12,shade)
 T('Lancet',j*1.02,10.55,4.5,.36,15.71,.12,navy)
end
for _,x in {-1,1} do for _,z in {-1,1} do
 T('Buttress',x*4.32,14,z*4.33,.55,29.4,.52,'FFE5A0')
 T('Pinnacle',x*4.32,30.85,z*4.33,.25,3.25,.25,roof)
 ball(tower,'Point',B*C(x*4.32,32.54,z*4.33),.54,gold)
end end
T('Dial surround',0,24,0,9.1,7.84,9.1,roof)
local hands={}
for i=0,3 do
 local b=B*rot(0,i*90,0)*C(0,24,4.58)
 disk(tower,'Gilt ring',b,7.95,.19,gold)
 disk(tower,'Midnight',b*C(0,0,.1),7.48,.2,navy)
 disk(tower,'Porcelain',b*C(0,0,.19),6.96,.2,cream)
 for k=1,60 do
  local major=k%5==0
  part(tower,'Index',b*rot(0,0,k*6)*C(0,major and 2.86 or 3.22,.315),major and .21 or .063,major and .85 or .23,.09,navy)
 end
 disk(tower,'Hub',b*C(0,0,.52),.53,.21,gold)
 for j,len in {2.03,2.81} do
  table.insert(hands,{part(tower,'Hand',b,.33,.6+len,.11,navy),b*C(0,0,.34+j*.077),j,len})
 end
end
for j=0,12 do local w=9-j*.44;T('Patina tiles',0,29.49+j*.35,0,w,.36,w,roof) end
T('Belfry',0,35,0,3.56,2.8,3.56,stone)
for i=-1,1 do T('Bell arch',i,35,1.82,.56,2.16,.16,navy) end
for j=0,12 do local w=4.7-j*.35;T('Roof tiles',0,36.49+j*.37,0,w,.38,w,roof) end
T('Spire',0,42,0,.19,3,.19,gold)
ball(tower,'Finial',B*C(0,43.5,0),.67,gold)
for _,z in {-10.5,-23.1} do
 for i=-18,18 do
  local x=i*.68;local y=9.28+.015*x*x
  local b=at(x,y,z)*rot(0,0,x*1.7)
  part(town,'Festoon',b,.73,.045,.055,navy)
  if i%2==0 then ball(town,'Bulb',b*C(0,-.12,0),.23,'FFDEA1',neon)
  else part(town,'Bunting',b*C(0,-.37,0)*rot(0,0,45),.5,.5,.08,({red,gold,green})[i%3+1]) end
 end
end

-- Original vector cards, drawn in a 600 by 480 canvas. Features remain local, with no asset ids.
local cast=model('Cast')
local ink,white='23162A','FFFDF7'
local function card(head,id,look)
 local p=box(head,'Expression • '..look,0,0,.699,1.54,1.23,.018,white)
 p.Transparency=1;p.CastShadow=false
 local g=gui(p,600,480);g.Enabled=false
 local function mark(x,y,w,h,color,angle,radius)
  local f=Instance.new('Frame')
  f.AnchorPoint=Vector2.new(.5,.5);f.Position=UDim2.fromOffset(x,y);f.Size=UDim2.fromOffset(w,h)
  f.BorderSizePixel=0;f.BackgroundColor3=RGB(color);f.Rotation=angle or 0;f.Parent=g
  local c=Instance.new('UICorner');c.CornerRadius=UDim.new(radius or .5,0);c.Parent=f
 end
 local guilt=look=='Oops';local wide=look=='Yell';local laugh=look=='Cheer'
 local smug=look=='Smirk';local scowl=look=='Accuse'
 if id==1 and not laugh then
  for i=1,13 do mark(117+(i*17)%74,213+(i*41)%116,24+(i*23)%32,19+i%6*7,'80432D',-31) end
  for i=1,7 do mark(431+(i*41)%59,300+i%4*21,22+i%3*6,14,'934D23',18) end
 end
 for _,s in {-1,1} do
  local x=300+s*118
  if laugh then
   mark(x-27,194,97,31,ink,-34);mark(x+27,194,97,31,ink,34)
   mark(x,263,61,22,'F5804A',s*10)
  elseif wide or guilt then
   local h=wide and 163 or 120
   mark(x,204,162,h+10,ink);mark(x,204,135,h-16,white)
   mark(x+(guilt and 30 or -s*18),guilt and 208 or 198,wide and 47 or 59,wide and 63 or 73,ink)
   mark(x,wide and 96 or 118,145,31,ink,s*(guilt and 23 or -12))
  else
   mark(x,204,62,109,ink);mark(x-8,181,16,24,white)
   local tilt=(scowl and -26 or smug and -17 or 17)
   mark(x,smug and s==1 and 88 or 124,147,34,ink,s*tilt)
  end
 end
 if wide or laugh then
  mark(300,351,wide and 193 or 253,wide and 188 or 149,ink,0,.42)
  mark(300,wide and 291 or 307,wide and 136 or 191,32,white,0,.25)
  mark(300,wide and 405 or 395,wide and 90 or 107,42,'F65F76')
 elseif guilt then
  mark(300,343,168,67,ink,6,.3);mark(300,340,136,35,white,6,.23)
  mark(468,170,44,76,'39B9F6',-15);mark(460,182,13,25,white)
 elseif smug then
  mark(264,342,122,29,ink,6);mark(369,313,143,29,ink,-29);mark(426,283,52,24,ink,19)
 elseif scowl then mark(300,352,150,32,ink,9)
 else mark(300,341,101,94,ink);mark(300,367,49,23,'EF6380') end
 if id==3 then
  mark(237,306,172,60,'4E2B25',-16);mark(363,306,172,60,'4E2B25',16)
 end
 return g
end
local function actor(id,name,skin,cloth,pants,hair,looks)
 local a={id=id,cards={}};local group=model(name,cast)
 local torso=model("Torso",group);a.torso=torso
 box(torso,'Shirt',0,0,0,2,2,1,cloth)
 box(torso,'Hem',0,-.85,.01,2.025,.18,1.016,id==1 and '214AA6' or cream)
 box(torso,'Collar',0,.91,0,1.08,.22,1.06,skin)
 if id==1 then
  box(torso,'Hood',0,.77,-.41,2.17,.65,.73,'214AA6')
  box(torso,'Kangaroo pocket',0,-.48,.49,1.37,.51,.095,'2754BC')
  for _,s in {-1,1} do
   box(torso,'Cord',s*.38,.54,.526,.066,.65,.08,white)
   box(torso,'Aglet',s*.38,.19,.535,.087,.15,.09,gold)
  end
  part(torso,'Flash',at(0,-.06,.57)*rot(0,0,-27),.45,.45,.08,gold)
 elseif id==2 then
  box(torso,'Vest',0,0,.49,.78,1.7,.08,white)
  box(torso,'Zip',0,0,.549,.09,1.72,.048,navy)
  label(box(torso,'Patch',.66,.31,.529,.54,.58,.069,cream),'E',red)
 else
  box(torso,'Apron',0,-.17,.51,1.57,1.67,.09,'184E4B')
  label(box(torso,'Staff',0,.18,.59,1.29,.44,.08,cream),'BOOM',red)
  for _,s in {-1,1} do box(torso,'Apron strap',s*.62,.8,.524,.19,.41,.1,'184E4B') end
 end
 for _,s in {-1,1} do
  local leg=model(s<0 and 'Right leg' or 'Left leg',group);a[s<0 and 'rl' or 'll']=leg
  box(leg,'Trousers',0,-.83,0,.983,1.66,.96,pants)
  box(leg,'Trainer',0,-1.72,.078,1.012,.43,1.15,id==1 and red or navy)
  box(leg,'Sole',0,-1.925,.08,1.02,.15,1.18,white)
  for j=1,2 do box(leg,'Lace',0,-1.53-j*.115,.66,.57,.051,.03,cream) end
  local arm=model(s<0 and 'Right arm' or 'Left arm',group);a[s<0 and 'ra' or 'la']=arm
  box(arm,'Sleeve',0,-.51,0,.96,1.5,.96,cloth)
  box(arm,'Cuff',0,-1.13,0,.98,.23,.98,id==1 and '214AA6' or cream)
  if id~=3 then box(arm,'Stripe',0,-.31,0,.975,.16,.975,id==1 and gold or white) end
  box(arm,'Hand',0,-1.49,0,.93,.51,.935,skin)
 end
 local head=model('Head',group);a.head=head
 local h=box(head,'Classic',0,0,0,2,1,1,skin)
 local mesh=Instance.new('SpecialMesh');mesh.MeshType=Enum.MeshType.Head;mesh.Scale=V(1.42,1.42,1.42);mesh.Parent=h
 for _,l in looks do a.cards[l]=card(head,id,l) end
 for _,s in {-1,1} do box(head,'Sideburn',s*.746,.26,-.04,.22,.66,.82,hair) end
 box(head,'Hair',0,.633,-.07,1.73,.44,1.39,hair)
 if id==1 then
  for j=-3,3 do
   local x=j*.244
   part(head,'Singed tuft',at(x,.84+.05*(j%3),.061)*rot(9+j*7,0,-j*12),.35,.64+(j%2)*.34,1.17,j%2==0 and '512B20' or hair)
   part(head,'Cinder',at(x*1.19,1.12+(j%2)*.22,.06)*rot(9+j*7,0,-j*12),.285,.19,.73,'2C2030')
  end
  part(head,'Fringe',at(-.47,.6,.58)*rot(0,0,23),.8,.34,.45,hair)
 elseif id==2 then
  for j=-2,2 do part(head,'Fringe',at(j*.31,.6+.055*j,.5)*rot(13,3,25),.45,.46,.65,hair) end
  box(head,'Headband',0,.97,0,1.9,.2,.39,navy)
  for _,s in {-1,1} do
   box(head,'Band',s*.89,.52,0,.12,.88,.28,navy)
   part(head,'Ear defender',at(s*.94,.05,0),.31,.91,.91,navy,nil,'Cylinder')
   part(head,'Cup',at(s*1.12,.05,0),.23,.74,.74,gold,nil,'Cylinder')
  end
 else
  part(head,'Cap',at(0,.8,-.04)*rot(0,0,90),.53,1.91,1.91,green,nil,'Cylinder')
  box(head,'Peak',0,.62,.75,1.78,.12,.64,'184E4B')
  disk(head,'Emblem',at(0,.86,.937),.32,.066,gold)
 end
 return a
end
local kid=actor(1,'01 • The witness','FFB84C','347BEE','293556','713A20',{'Oh','Yell','Oops','Cheer'})
local eric=actor(2,'02 • Eric','FFD261','F13A3D','253555','502720',{'Smirk','Accuse','Cheer'})
local seller=actor(3,'03 • Fireworks seller','ED994E','28A586','47343C','492E25',{'Accuse','Cheer'})
local function pose(a,pos,yaw,tilt,headYaw,nod,rx,rz,lx,lz,face,step)
 local base=pos*rot(0,yaw,0);local t=base*C(0,2,0)*rot(0,0,tilt)*C(0,1,0)
 a.torso:PivotTo(t)
 a.head:PivotTo(t*C(0,1.696,0)*rot(nod,headYaw,0))
 a.ra:PivotTo(t*C(-1.49,.75,0)*rot(rx,0,rz))
 a.la:PivotTo(t*C(1.49,.75,0)*rot(lx,0,lz))
 a.rl:PivotTo(base*C(-.5,2,0)*rot(step,-6,0))
 a.ll:PivotTo(base*C(.5,2,0)*rot(-step,6,0))
 for k,v in a.cards do v.Enabled=k==face end
end

local paddle=model('Ordinance • New Year')
box(paddle,'Grip',0,.49,0,.18,2.74,.18,'623724')
local center=at(0,2.49,.1)
disk(paddle,'Edge',center,2.62,.17,navy)
disk(paddle,'Stop',center*C(0,0,.1),2.54,.14,red)
disk(paddle,'Field',center*C(0,0,.18),2.08,.08,cream)
local rocketIcon=center*C(0,0,.247)*rot(0,0,-34)
part(paddle,'Rocket',rocketIcon,.44,1.04,.07,navy)
part(paddle,'Point',rocketIcon*C(0,.51,0)*rot(0,0,45),.43,.43,.08,navy)
part(paddle,'Tail',rocketIcon*C(0,-.44,0),.78,.19,.09,navy)
part(paddle,'Fizzle',rocketIcon*C(0,-.732,0),.17,.23,.08,'FF771B')
part(paddle,'Illegal',center*C(0,0,.35)*rot(0,0,45),.23,2.39,.08,red)
label(box(paddle,'Ban',0,1.19,.46,2.36,.708,.139,'C81328'),'BANNED',white)
paddle:ScaleTo(.884)
local function rocket(name,col)
 local m=model(name)
 box(m,'Stick',0,-.56,0,.088,2.17,.088,'B2713E')
 part(m,'Wrapper',at(0,.46,0)*rot(0,0,90),1.54,.61,.61,col,nil,'Cylinder')
 for _,v in {0,.47,1.01} do part(m,'Band',at(0,v,0)*rot(0,0,90),.15,.634,.634,cream,nil,'Cylinder') end
 for j=0,5 do local d=.909-j*.145;part(m,'Tip',at(0,1.24+j*.122,0)*rot(0,0,90),.127,d,d,red,nil,'Cylinder') end
 return m
end
local tucked=rocket("Eric's secret",red)
local flare=model('Fireworks • memory')
local fireworks={}
local function burst(t0,x,y,z,r,col,count,delay,start)
 local a={time=t0,endPoint=V(x,y,z),radius=r,delay=delay,start=start,bits={},trail={},shell=rocket("Comet",col)}
 for j=1,count do
  local theta=2*pi*j/count+rng:NextNumber(-.025,.025)
  local length=rng:NextNumber(.68,1.1)
  local dir=V(sin(theta),cos(theta),rng:NextNumber(-.44,.44))*length
  local hue=j%6==0 and cream or col
  for k=1,3 do
   local p=box(flare,'Spark',0,-20,0,.1,.1,.1,k==1 and hue or k==3 and gold or hue,neon)
   p.CastShadow=false
   table.insert(a.bits,{p,dir,k,rng:NextNumber(.84,1.24)})
  end
 end
 for j=1,15 do
  local p=ball(flare,'Tracer',at(0,-24,0),.15,j%2==0 and gold or cream,neon)
  p.CastShadow=false;table.insert(a.trail,p)
 end
 table.insert(fireworks,a)
end
burst(6.86,-5,12.7,-10,4.52,'FF2442',27,.74,V(-4,3,-2.75))
burst(7.28,5.24,13.49,-11,5.7,'1DDCFF',32,.66,V(4.5,3,-2.5))
burst(7.72,-2.1,14,-6.2,3.75,'FFC71C',25,.63,V(-4.5,2.4,-3))
burst(8.12,3,10.5,-7,3.22,'FF3780',23,.55,V(4.5,3,-3))
local lampPart=box(flare,'Light',0,7,3,.1,.1,.1,cream);lampPart.Transparency=1
local flash=Instance.new('PointLight');flash.Color=RGB('FFE0AF');flash.Shadows=false;flash.Range=17;flash.Parent=lampPart
local function smooth(t,a,b)
 local f=math.clamp((t-a)/(b-a),0,1);return f*f*(3-2*f)
end
local function effects(t)
 local glow=0
 for _,a in fireworks do
  local e=t-a.time
  local function trace(dt)
   local f=math.clamp(1+dt/a.delay,0,1)
   return a.start:Lerp(a.endPoint,f)+V(0,1.44*f*(1-f),0)
  end
  local f=trace(e)
  if e>=-a.delay and e<0 then
   a.shell:PivotTo(O*C(f)*rot(0,0,5*(a.start.X-f.X)))
  else a.shell:PivotTo(at(0,-25,0)) end
  for j,p in a.trail do
   local u=e-j*.018
   p.Transparency=(u>=-a.delay and u<=0) and j*.048 or 1
   p.CFrame=O*C(trace(u)+V(.07*sin(j*11),0,.08*cos(j)))
  end
  if e>=0 then glow+=.64*math.exp(-e*6)*smooth(e,0,.09) end
  for _,v in a.bits do
   local p,dir,k,life=unpack(v)
   local f=(e-(k-1)*.036)/life
   if f<0 or f>1 then p.Transparency=1 else
    local o=a.endPoint+a.radius*(1-math.exp(-3.38*f))*dir-V(0,3.5*f*f,0)
    p.CFrame=O*C(o)*rot(0,0,-math.deg(math.atan2(dir.X,dir.Y-f*f*.74)))
    local d=(.258-k*.037)*(1-.42*f)
    p.Size=V(d,d+a.radius*.13*(1-f)^3,d)
    p.Transparency=math.clamp(.015+(k-1)*.23+.99*smooth(f,.39,1),0,1)
   end
  end
 end
 flash.Brightness=glow
end
local smoke={}
for i=1,7 do local p=ball(flare,'Singe',at(0,0,0),.2,'646070');p.CastShadow=false;smoke[i]=p end

-- Timing follows the recorded words in seconds. Camera keys are time, eye xyz, target xy, vertical FOV.
local keys={
 {0,    1.33,5.83,8.08,1,4.54,58},
 {.35, 1.19,5.85,8.62,1.0,4.51,58},
 {1.54,-.53,7,14.78,.12,4.62,60},
 {2.21,-1.28,7.24,16.67,.15,4.72,61},
 {3.12,-1.04,6.67,14.83,.39,4.67,59},
 {4.24,.24,6.69,13.82,.15,4.34,58},
 {5.24,1.51,6.44,14.06,.25,4.03,59},
 {5.67,1.81,6.4,14.35,.31,4.18,59},
 {6.58,2.07,6.13,15.95,.44,5.23,62},
 {7.43,1.03,5.36,17.61,-.2,5.2,63},
 {8.5,-1.29,5.07,16.43,.01,5.12,61}
}
local function shot(t)
 local i=1
 while i<#keys-1 and t>keys[i+1][1] do i+=1 end
 local a,b,c,d=keys[math.max(i-1,1)],keys[i],keys[i+1],keys[math.min(i+2,#keys)]
 local dt=c[1]-b[1];local u=math.clamp((t-b[1])/dt,0,1)
 local function v(k)
  return b[k]+(c[k]-b[k])*u^2*(3-2*u)+dt*u*(1-u)*((1-u)*(c[k]-a[k])/(c[1]-a[1])-u*(d[k]-b[k])/(d[1]-b[1]))
 end
 local cam=workspace.CurrentCamera
 cam.CameraType=Enum.CameraType.Scriptable;cam.FieldOfView=v(7);cam.Focus=at(v(5),v(6),0)
 cam.CFrame=CFrame.lookAt(at(v(2),v(3),v(4)).Position,cam.Focus.Position)
end
local function frame(t)
 local s=function(a,b) return smooth(t,a,b) end
 local up=s(.15,.42)-s(.7,1.08)
 local guilty=s(4.5,4.87)-s(5.69,6.03)
 local memory=s(5.65,6.12)
 local turn=s(4.29,4.44)-s(5.61,5.81)
 local point=s(4.4,4.62)-s(5.67,5.99)
 local cheer=s(6.72,6.95)
 local look=s(6.19,6.42)
 local raise=s(2.01,2.37)+.11*(s(2.26,2.38)-s(2.38,2.62))-s(4.05,4.53)
 local function hop(a,b,h) local u=math.clamp((t-a)/(b-a),0,1);return h*4*u*(1-u) end
 local kJump=hop(6.98,7.42,.88)+hop(7.82,8.22,.58)
 local eJump=hop(6.83,7.29,.93)+hop(7.58,8.12,1.21)
 local vJump=hop(6.9,7.32,.73)+hop(7.61,8.02,.79)
 local sway=sin(t*3)
 local expression=if t<.2 then 'Oh' elseif t<4.46 then 'Yell' elseif t<6.11 then 'Oops' else 'Cheer'
 local glance=s(1.55,1.73)-s(2.41,2.61)
 pose(kid,at(0,kJump,0),-3*up+3*sway,2*sway-1*raise+5*guilty,
  7-11*s(.4,1.52)+25*glance-8*turn-17*look,-8-7*up+18*guilty-16*look,
  -19-33*up-55*guilty-14*cheer,-8-17*up-5*guilty-154*cheer,
  -35-101*(s(.5,1.26)-s(4.02,4.44))-36*raise-10*up+18*memory,6+151*cheer,expression,18*kJump)
 local grip=kid.la:GetPivot()*C(0,-1.48,.02)
 local drop=s(4.09,4.63)
 paddle:PivotTo(C(grip.Position)*rot(-4,0,-4+13*raise+8*(s(.56,1.13)-s(2.02,2.4))-123*drop))
 if t>5.52 and t<5.9 then
  local rewind=s(5.52,5.9)
  paddle:ScaleTo(.884*(1-.96*rewind))
  paddle:PivotTo(C(grip.Position)*rot(0,0,-127+150*rewind))
 else
  if math.abs(paddle:GetScale()-.884)>.001 then paddle:ScaleTo(.884) end
  if t>=5.9 then paddle:PivotTo(at(0,-20,0)) end
 end
 local walk=s(.44,1.84)
 local step=30*sin(4*pi*walk)
 local ew=s(.76,2.13)
 local es=24*sin(4*pi*ew)
 local hide=s(3.21,3.51)-s(4.32,4.66)
 local eLook=s(6.26,6.44)
 local eCheer=s(6.7,6.9)
 pose(eric,at(5.28-1.48*ew+.6*eCheer,eJump+.08*math.abs(es/24),-4.75+2.49*ew),-14-16*point+12*eCheer,
  3+3*turn+2*sway,12-21*turn+19*(s(2.96,3.11)-s(3.62,3.77))-19*eLook,-6-18*eLook,es-14-18*point,-7-65*point-139*eCheer,
  -es-20-11*glance+91*hide,8+9*glance-31*hide+125*eCheer,if t<3.38 then 'Smirk' elseif t<6.27 then 'Accuse' else 'Cheer',es+eJump*24)
 local vLook=s(6.23,6.39)
 local vCheer=s(6.75,6.95)
 pose(seller,at(-4.86+1.08*walk-.3*vCheer,vJump+.09*math.abs(step/30),-6.26+3.7*walk),21+14*point-11*vCheer,
  -3-4*turn+1.5*sway,-15+22*turn+21*vLook,-7-18*vLook,step-10,-7-132*vCheer,
  -step-17-19*point,9+71*point+123*vCheer,vLook>.5 and 'Cheer' or 'Accuse',step-vJump*16)
 local eh=eric.la:GetPivot()*C(0,-1.44,.42)
 tucked:PivotTo(C(eh.Position)*rot(27*hide,0,-14+39*hide-15*eCheer+3*sway))
 for i,p in smoke do
  local u=(i/7+t*.54)%1
  local d=.09+.28*u
  p.CFrame=kid.head:GetPivot()*C(-.39+.21*sin(5*u+t*4)+.18*u,1.24+1.8*u,-.017)
  p.Size=V(d,d,d);p.Transparency=math.min(1,.22+.78*u+s(1.1,1.94))
 end
 local wind=s(5.31,6.12)
 for _,h in hands do
  local p,cf,j,len=unpack(h)
  p.CFrame=cf*rot(0,0,(j==1 and .6 or 6)+(j==1 and 360 or 1080)*wind)*C(0,len*.5-.16,0)
 end
 effects(t)
 shot(t)
 local cam=workspace.CurrentCamera;local screen=cam.ViewportSize
 local info={t,cam.FieldOfView,cam.CFrame.Y-O.Y}
 for _,a in {kid,eric,seller} do
  local pos,visible=cam:WorldToViewportPoint(a.head:GetPivot().Position)
  local x=(pos.X-screen.X*.5)/(screen.Y*9/16)+.5
  local h=1.42/(pos.Z*2*math.tan(rad(cam.FieldOfView*.5)))
  table.insert(info,x);table.insert(info,pos.Y/screen.Y);table.insert(info,h)
 end
 return table.concat(info,',')
end
return {frame=frame}
