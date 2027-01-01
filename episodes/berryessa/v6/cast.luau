-- Cast. Rig pivots use the same positive-Z facing as the field camera.
local function ovalPart(n,c,d,p,m)
 local q=part(n,c,d,p,m)
 local mesh=Instance.new("SpecialMesh");mesh.MeshType=Enum.MeshType.Sphere;mesh.Parent=q;q.CastShadow=false
 return q
end
local function model(n,p)
 local m=Instance.new('Model');m.Name=n;m.Parent=p or group;m.WorldPivot=C(origin);return m
end
local function toy(title,scale)
 local saved=group;local m=model(title);group=m
 ovalPart('Float','FFB000',V(4,2.55,2.8),V(0,0,0))
 ovalPart('Crown','FFD51B',V(2.48,2.3,2.39),V(.94,1.47,0))
 ovalPart('Bill','FF590C',V(1.66,.48,1.62),V(2.42,1.25,0))
 ovalPart('Bill lower','E94710',V(1.23,.29,1.26),V(2.46,1.06,0))
 ovalPart('Tail','FFCA07',V(.9,1.46,1.34),V(-1.58,.59,0))
 for _,k in {-1,1} do
  ovalPart('Wing','FF9500',V(1.98,1.24,.57),V(-.45,.21,1.21*k))
  ovalPart('Eye','121429',V(.61,.69,.41),V(1.36,1.75,1.038*k))
  ovalPart('Catchlight','FFFFFF',V(.19,.19,.14),V(1.46,1.86,1.235*k),M.Neon)
  ovalPart('Cheek','FF8028',V(.46,.23,.18),V(.97,1.29,1.168*k))
 end
 m:ScaleTo(scale);group=saved
 return m
end
local function ripples(count)
 local pool={}
 for j=1,count do
  pool[j]={}
  for i=1,28 do
   local q=part('Wake','A9F5FF',V(1,1,1),V(0,0,0));q.CastShadow=false
   pool[j][i]=q
  end
 end
 return function(point,t,size,tilt)
  for j,row in pool do
   local u=(.71*t+j/count)%1
   local r=(2+u*2.35)*size
   for i,q in row do
    local function endPoint(k)
     local a=k*pi/14;return point+V(cos(a)*r*.98,tilt*sin(a)*r,sin(a)*r*.88)
    end
    rod(q,endPoint(i),endPoint(i+1),size*.071)
    q.Transparency=.38+.62*u
   end
  end
 end
end
set('Survey pontoon',O)
local floatDuck=toy('Pip | lake buoy',2.73)
local wake=ripples(3)
local function engineer()
 local rig=group
 local torso=model('Maya | safety vest');group=torso
 local function block(n,c,x,y,z,w,h,d)
  return part(n,c,V(w,h,d),V(x,y,z))
 end
 block('Coveralls','143D67',0,0,0,2.01,2.2,1.1)
 for _,k in {-1,1} do
  block('Safety vest','FF5911',.622*k,.01,.02,.8,2.16,1.17)
  block('Reflective tape','FFE343',.67*k,.26,.622,.19,1.67,.04)
  block('Reflective tape','FFFBE4',.62*k,-.34,.64,.81,.24,.04)
 end
 block('Radio','202634',-.55,.5,.72,.39,.55,.26)
 block('Antenna','192032',-.68,.92,.72,.071,.34,.11)
 block('Signal','61FFD9',-.55,.6,.867,.22,.09,.04)
 block('Belt','15243D',0,-.96,.02,2.12,.36,1.2)
 block('Buckle','D9EBE8',0,-.96,.65,.44,.29,.13)
 local legs,arms,wrists={},{},{}
 for _,sign in {-1,1} do
  local g=model('Boot',rig);group=g
  block('Denim','193868',0,-.98,0,.93,1.92,.95)
  block('Rubber boot','152137',0,-1.84,.1,1,.64,1.28)
  block('Sole','FFB234',0,-2.15,.1,1,.13,1.28);legs[sign]=g
  g=model('Arm',rig);group=g
  block('Sleeve','1768AF',0,-.283,0,.79,1.142,.86)
  ovalPart('Shoulder','1768AF',V(.791,.542,.861),V(0,.224,0))
  arms[sign]=g
  g=model('Cuffed glove',rig);group=g
  block('Sleeve','165592',0,-.145,0,.735,.662,.806)
  ovalPart('Elbow','165592',V(.738,.729,.803),V(0,.017,0))
  block('Cuff','FFCC1E',0,-.416,0,.762,.19,.839)
  block('Palm','FFBC6B',0,-.742,0,.655,.557,.697)
  ovalPart('Fingers','FFBC6B',V(.656,.462,.697),V(0,-.966,0))
  ovalPart('Thumb','FFBC6B',V(.337,.468,.415),V(-.308*sign,-.715,.094))
  wrists[sign]=g
 end
 -- A rounded toy head with a broad front for the moving features.
 local head=model('Maya | face and hard hat',rig);group=head
 local skin,ink,hair='FFC073','211834','4C2131'
 local function bead(n,c,x,y,z,w,h,d,r)
  local q=ovalPart(n,c,V(w,h,d),V(x,y,z))
  if r then q.CFrame*=A(0,0,r) end
  return q
 end
 local function roundBox(n,c,x,y,z,w,h,d,r)
  local X,Y,Z=w*.5-r,h*.5-r,d*.5-r
  block(n,c,x,y,z,w,2*Y,2*Z)
  block(n,c,x,y,z,2*X,h,2*Z)
  block(n,c,x,y,z,2*X,2*Y,d)
  for _,i in {-1,1} do for _,j in {-1,1} do
   cyl(n,c,V(2*X,2*r,2*r),V(x,y+i*Y,z+j*Z),C())
   cyl(n,c,V(2*Y,2*r,2*r),V(x+i*X,y,z+j*Z))
   cyl(n,c,V(2*Z,2*r,2*r),V(x+i*X,y+j*Y,z),A(0,pi/2,0))
   for _,k in {-1,1} do ball(n,c,V(2*r,2*r,2*r),V(x+i*X,y+j*Y,z+k*Z)) end
  end end
 end
 roundBox('Rounded cheeks',skin,0,.015,0,2.265,1.982,1.91,.509)
 bead('Hair cap',hair,0,.22,-.45,2.5,2.17,1.66)
 local braids={}
 for _,k in {-1,1} do
  bead('Temple',hair,k*1.01,.32,.42,.43,1.3,.75,k*.18)
  bead('Lock','692E2A',k*1.011,.297,.682,.285,1.117,.425,k*.15)
  bead('Earmuffs','10223F',k*1.205,-.055,-.085,.49,1.014,1.024)
  bead('Inset','F37612',k*1.342,-.055,-.085,.363,.811,.852)
  bead('Cup','FFD144',k*1.42,-.04,-.055,.207,.63,.705)
  bead('Stud','FFDD52',k*1.08,-.435,.292,.148,.162,.148)
  local m=model('Swing braid',rig);braids[k]=m;group=m
  for i=0,3 do
   local w=.58-.061*i
   bead('Twist',i%2==0 and '592533' or '78342A',k*.085*(-1)^i,-i*.324,0,w,.595-i*.041,w)
   bead('Chestnut sheen','9D4830',k*.085*(-1)^i-.062,-i*.324+.024,w*.438,w*.35,.238,.063,.46)
  end
  cyl('Hairband','00DBB9',V(.169,.41,.41),V(0,-1.204,0))
  bead('Tuft',hair,0,-1.408,0,.347,.346,.425,.17*k)
  group=head
 end
 -- Side-swept fringe under a double-lipped hard hat.
 bead('Fringe',hair,-.614,.733,.864,1.122,.457,.34,.442)
 bead('Fringe light','893A2A',-.622,.792,1.007,.923,.256,.075,.448)
 bead('Part',hair,.742,.73,.881,.773,.404,.285,-.51)
 cyl('Hard hat lining','B65112',V(.12,2.698,2.698),V(0,.859,.042))
 cyl('Hard hat','FFAD0D',V(.445,2.636,2.636),V(0,1.088,0))
 bead('Crown','FFBE14',0,1.238,0,2.631,1.344,2.631)
 cyl('Peak','FF9A0A',V(.126,3.011,3.011),V(0,.957,.132))
 cyl('Bright edge','FFD33E',V(.055,3.012,3.012),V(0,1.021,.132))
 for _,k in {-1,1} do
  bead('Moulded ridge','FFCF24',k*.403,1.602,0,.142,.625,1.907)
  for j=0,2 do block('Vent','C36416',k*1.308,1.177,-.224+.225*j,.036,.116,.118) end
 end
 block('Mount',ink,0,1.352,1.203,.711,.534,.268)
 cyl('Torch trim','394261',V(.159,.586,.586),V(0,1.357,1.346),A(0,pi/2,0))
 cyl('Glass','FFF1AC',V(.088,.422,.422),V(0,1.357,1.454),A(0,pi/2,0))
 bead('Light','FFFFEE',-.047,1.414,1.497,.195,.182,.054)
 -- An articulated cheek, eyelid and eyebrow rig. Gaze targets change with the trial.
 local function stroke(n,col,count)
  local list={}
  for i=1,count do
   local q=block(n,col,0,0,0,.1,.1,.1);q.CastShadow=false;list[i]=q
  end
  return list
 end
 local eyes={}
 for _,k in {-1,1} do
  local e={}
  for i,color in {ink,'FFF9EA','231A34','228B96','161331','FFFFFF','97FAEF'} do
   e[i]=bead('Eye '..i,color,k*.41,0,.96,.1,.1,.1)
  end
  e.brow=stroke('Brow','472030',6)
  e.lid=stroke('Smile crease',ink,9)
  e.lash=stroke('Lashes',ink,2)
  e.blush=bead('Warm cheek','FD825F',.726*k,-.274,.958,.304,.149,.064)
  for j=0,2 do
   bead('Freckle','B84B36',k*(.593+j*.086),-.238+.05*(j%2),.991,.042,.042,.033)
  end
  eyes[k]=e
 end
 -- Each vertical slice follows the same curves, so a grin can curl up at the corners.
 local count=24
 local mouth={stroke('Lip','38162C',count),stroke('Smile','FFF9EA',count),stroke('Tongue','FF6079',count)}
 local function faceLine(q,p1,p2,w,hide)
  q.Transparency=hide and 1 or 0
  if hide then return end
  rod(q,p1,p2,w,w)
  q.Size+=V(0,0,w*.32)
 end
 local function emote(t,face,shock,check,smirk,happy,speech,confident,worry,focus,look)
  local giggle=ramp(t,41,41.34)*(1-ramp(t,42.09,42.29))+ramp(t,43.12,43.29)*(1-ramp(t,43.77,43.91))+ramp(t,44.36,44.52)
  local blink=0
  for _,ti in {3.77,6.58,21.6,24.42,28.88,35.91,39.33,42.84} do
   blink=math.max(blink,sat(1-abs(t-ti)*12))
  end
  local wink=ramp(t,34.66,34.79)*(1-ramp(t,35.16,35.29))
  local function pt(x,y,z) return face:PointToWorldSpace(V(x,y,z)) end
  for _,k in {-1,1} do
   local e=eyes[k]
   local close=math.max(blink,giggle,k==1 and wink or 0)
   local x=k*.427
   local y=.064+.063*happy-.058*worry+.026*shock
   local openness=math.max(.02,1-close)
   local h=(.642+.159*shock+.088*happy-.12*focus-.113*confident)*openness
   local w=.576+.092*shock+.075*happy
   local px=x+look*(.086-.039*happy)
   local py=y-(.105*check+.062*focus+.045*worry-.04*happy)*openness
   local radius=(.162-.074*shock+.03*happy-.019*focus)
   local function shape(i,cx,cy,z,sx,sy,hide)
    local a=e[i]
    a.Transparency=(hide or close>.65) and 1 or 0
    a.CFrame=face*C(cx,cy,z)
    a.Size=V(sx,math.max(.01,sy),.046)
   end
   shape(1,x,y,.981,w,h,false)
   shape(2,x,y-.009,1.009,w-.089,h*.845,false)
   shape(3,px,py,1.039,radius*2,radius*2.32*openness,false)
   shape(4,px,py-.016,1.066,radius*1.71,radius*1.99*openness,false)
   shape(5,px,py+.019,1.093,radius*1.39,radius*1.77*openness,false)
   shape(6,px-radius*.34,py+radius*.45*openness,1.121,radius*.65,radius*.7*openness,false)
   shape(7,px+radius*.403,py-radius*.507*openness,1.118,radius*.3,radius*.3*openness,shock>.6)
   local by=.497+.112*shock+.064*happy+.074*k*smirk-.045*focus+.06*worry
   local tilt=.014+.047*confident+.096*focus-.151*worry-.093*happy-.088*shock
   local function arc(u,isBrow)
    if isBrow then return pt(x+k*.268*u,by+tilt*u+.067*(1-u*u),1.015) end
    return pt(x+k*.268*u,y-.069+(.032+.153*math.max(giggle,wink))*(1-u*u),1.036)
   end
   for i,v in e.brow do faceLine(v,arc((i-1)/3-1,true),arc(i/3-1,true),.095-.005*i,false) end
   for i,v in e.lid do faceLine(v,arc(2*(i-1)/9-1,false),arc(2*i/9-1,false),.087,close<=.65) end
   for i,v in e.lash do
    local a=(close>.65 and y-.041 or y+.126*h)
    faceLine(v,pt(x+k*.244,a,1.006),pt(x+k*(.343+i*.02),a+.17-.076*i,1.007),.055,shock>.62)
   end
   e.blush.Size=V(.302+.127*happy,.13+.087*happy,.078)
  end
  local round=shock*(1-happy)
  local width=.61+.323*happy+.17*smirk+.099*confident-.282*round+.17*speech
  local smile=.106+.039*confident+.054*happy+.018*smirk-.18*worry-.11*round-.052*focus
  local opening=.055+.186*confident+.313*happy+.063*smirk+.291*round+.181*speech-.036*focus
  local stride=width/count
  for i=1,count do
   local u=(i-.5)/count*2-1
   local x=width*u*.5+.076*smirk
   local y=-.402+smile*u*u+smirk*.07*u+.037*happy+.068*speech
   local shape=1-u*u
   local a=math.max(.022,opening*(shape^(.77-.31*round)))
   local top=y+.036+a*.13
   local bot=y-.028-a*.87
   local function stripe(q,lo,hi,z)
    q.Transparency=(hi-lo<.008) and 1 or 0
    q.CFrame=face*C(x,(hi+lo)*.5,z)
    q.Size=V(stride+.003,math.max(.006,hi-lo),.028)
   end
   stripe(mouth[1][i],bot,top,.986)
   stripe(mouth[2][i],top-.044-math.max(0,math.min(a*.47,.111)*(1-round)*sat((shape-.26)*4)),top-.044,1.019)
   stripe(mouth[3][i],bot+.038,bot+.038+math.min(.155,a*.46)*sat((shape-.45)*2)*(1-.7*round),1.049)
  end
 end
 group=rig
-- Maya audio envelope from envelope.py. Gaps are silent.
local peaks={
 [289]="0000000000000000001224678875310000012445566554444334689999988766666664334679999999887766665543322221000000000000000000",
 [1240]="000000000000000124578999876555568888888877631000000000000000",
 [2027]="000000000000000000111247899875553323347899875433477421012344689999986422233333347888543223444322222211247888899886434677777666555554321100000000000000000000000",
 [2414]="0000000000000000000112357888764200000000125553211002479999999999998643455677666543211111111000000000000000000000",
}
local function syllable(t)
 local i=math.floor(t*60+.5)
 for a,values in peaks do
  local p=i-a+1
  if p>=1 and p<=#values then return (string.byte(values,p)-48)/9 end
 end
 return 0
end
 -- Blend acting poses against the recorded Maya syllables.
 return function(t,base)
  local function between(a,b,c,d) return ramp(t,a,b)*(1-ramp(t,c,d)) end
  local check=between(25.67,26.13,26.57,26.93)
  local shock=between(25.75,26.18,27.41,27.84)
  local worry=between(24.49,25.29,25.89,26.14)+between(27.53,27.91,29.55,30.37)
  local shrug=between(26.45,26.98,27.88,28.72)
  local smirk=between(29.64,30.85,36.45,36.87)
  local focus=between(4.32,4.91,6.21,6.58)+between(21.49,21.89,22.08,22.59)+between(35.91,36.49,37.33,37.96)
  local confident=between(1.5,1.86,4.5,5.04)+between(6.29,6.65,7.78,8.03)+between(18.4,19.49,21.31,21.54)+between(22.34,22.8,23.74,24.73)+between(37.39,38.29,39.08,39.56)
  local happy=ramp(t,39.89,40.56)
  local dance=ramp(t,40.56,41.12)
  local poke=between(35.51,36.25,37.16,37.65)
  local hold=1-ramp(t,5.92,6.57)
  local reach=between(20.75,21.43,22.13,22.63)
  local point=between(4,4.53,5.37,6)+reach+poke
  local wave=between(1.63,2.26,2.84,3.51)
  local bo=sin(5*t)
  -- Feet shift weight on alternate beats. The body leads, then the hat and braids follow.
  local phase=(t-41.145)*pi/.407
  local side=sin(phase)
  local up=math.max(0,sin(phase*2+.17))
  local bounce=(.035+.294*up-.13*math.max(0,-sin(phase*2)))*dance
  local leap=between(40.46,40.81,40.9,41.18)
  local offset=.547*dance*side
  local roll=.033*bo-.187*side*dance+.109*smirk+.084*shrug
  local c=base*C(-.24*check+offset,3.316+.534*leap-.412*poke-.345*check+.042*bo-.12*shrug+bounce,0)*A(-.031,.25*dance*math.cos(phase),roll)
  torso:PivotTo(c)
  local glance=between(2.64,3.02,3.46,3.76)+between(4.62,5.13,7.69,7.97)+between(18.37,18.79,20.3,20.92)+between(21.98,22.41,26.34,27.06)+between(37.64,38.32,40.54,41.12)
  local look=.052*bo-.911*glance+.91*point*(1-.87*hold)+.41*smirk-.43*dance*side
  local face=c*C(0,2.024+.046*bo,0)*A(.056+.188*check+.093*glance+.102*point-.105*happy,.24*look-.062+.072*bo-.143*dance*side,.095*shrug+.056*bo-.235*smirk-.122*math.sin(phase-.63)*dance)
  head:PivotTo(face)
  for _,k in {-1,1} do
   braids[k]:PivotTo(face*C(k*1.147,-.44,.145)*A(-.12-.20*dance*up,0,k*.273+.30*dance*math.sin(phase-.89)+.057*bo))
   local kick=math.max(0,k*side)*dance
   legs[k]:PivotTo(base*C(k*.52+.22*offset,2.2+.27*kick+.44*leap,.04*k)*A(.62*kick,0,k*.158*kick))
   local raise=shrug*1.8+(k>0 and wave*(2.39+.381*sin(t*12)) or 0)+.111*sin(5*t+k)
   if k<0 then raise+=hold*.51 end
   if k>0 then raise+=poke*.38+reach*(-.21+.86*ramp(t,21.65,22.07)) end
   local pitch=-.18*shock-(k<0 and 1.39*hold or 1.05*point+.34*reach)
   local victory=1.81+.68*math.sin(phase+.46)*k+.32*up
   local clap=between(42.19,42.38,42.43,42.59)+between(43.81,44.01,44.07,44.21)
   local a=mix(.18+raise,mix(2.53,victory,dance),happy)
   local elbow=(.07+.36*shrug+.22*wave+.166*focus)*(1-happy)+happy*(.42+.54*up+.28*k*side)
   pitch=mix(mix(pitch,-.43+.19*k*side,happy),-1.27,clap)
   a=mix(a,-.595,clap)
   local shoulder=c*C(1.365*k,.773,0)*A(pitch,0,k*a)
   arms[k]:PivotTo(shoulder)
   wrists[k]:PivotTo(shoulder*C(0,-.857,0)*A(-.247*elbow,0,k*mix(elbow,-.393,clap)))
  end
  emote(t,face,shock,check,smirk,happy,syllable(t),confident,worry,focus,look)
 end
end
local act=engineer()
local LAB=V(-2600,800,0)
act(0,C(LAB+V(.1,1.08,-2.44)))
local function pontoon(t,h)
 local u=ramp(t,0,1.41)*(1-ramp(t,43.1,44.70))
 local radius=66-19*(1-(1-u)^2)+34*ramp(t,12,13)*(1-ramp(t,16,19))
 local x=-13+5*u
 local p=O+V(x+.58*sin(t*2.6),h+.53+.193*sin(t*5),radius)
 floatDuck:PivotTo(C(p)*A(.081*sin(5*t),.30+.46*u+.21*sin(4*t),.105*sin(4*t)))
 wake(V(p.X,O.Y+h+.27,p.Z),t,2.35,0)
end
