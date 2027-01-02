local function sibling(rae)
 local rig=group
 local torso=model(rae and 'Lifeguard' or 'Inventor');group=torso
 local function block(n,c,x,y,z,w,h,d)
  return part(n,c,V(w,h,d),V(x,y,z))
 end

 local cloth=rae and 'EA3040' or '1862B7'
 local trim=rae and 'FFF1D4' or 'BFE92F'
 local shade=rae and 'B41934' or '103F82'
 block('Tee',cloth,0,0,0,2.01,2.2,1.1)
 block('Collar',trim,0,.93,.01,1.2,.21,1.15)
 if rae then
  block('Rescue cross','FFFDEA',.50,.36,.57,.53,.17,.05)
  block('Rescue cross','FFFDEA',.50,.36,.57,.17,.53,.05)
  for _,k in {-1,1} do beam('Whistle cord','162436',.052,V(.39*k,.98,.62),V(-.14,-.24,.66)) end
  dot('Whistle','DFEFF9',-.15,-.31,.68,.32,.32,.2)
  block('Mouthpiece','576277',.02,-.24,.70,.28,.13,.16)
 else
  for _,k in {-1,1} do
   block('Strap','1A3151',.72*k,.04,.6,.29,2.07,.12)
   block('Buckle',trim,.72*k,.29,.68,.35,.23,.09)
   block('Pouch','8EC414',.68*k,-.79,.73,.59,.57,.27)
   block('Flap',trim,.68*k,-.62,.87,.59,.2,.06)
  end
 end
 block('Belt',trim,0,-.93,.02,2.12,.39,1.25)
 block('Buckle','1C293F',0,-.93,.68,.49,.29,.13)
 local skin,ink,hair=rae and 'D7915C' or 'F7AE66','211834',rae and '321C36' or '69281C'
 local legs,arms,wrists={},{},{}
 for _,sign in {-1,1} do
  local g=model('Boot',rig);group=g
  block('Denim','193868',0,-.98,0,.93,1.92,.95)
  block('Rubber boot','152137',0,-1.84,.1,1,.64,1.28)
  block('Sole','FFB234',0,-2.15,.1,1,.13,1.28);legs[sign]=g
  g=model('Arm',rig);group=g
  block('Sleeve',cloth,0,-.283,0,.79,1.142,.86)
  ovalPart('Shoulder',cloth,V(.791,.542,.861),V(0,.224,0))
  arms[sign]=g
  g=model('Cuffed glove',rig);group=g
  block('Sleeve',shade,0,-.145,0,.735,.662,.806)
  ovalPart('Elbow',shade,V(.738,.729,.803),V(0,.017,0))
  block('Cuff',trim,0,-.416,0,.762,.19,.839)
  block('Palm',skin,0,-.742,0,.655,.557,.697)
  ovalPart('Fingers',skin,V(.656,.462,.697),V(0,-.966,0))
  ovalPart('Thumb',skin,V(.337,.468,.415),V(-.308*sign,-.715,.094))
  wrists[sign]=g
 end
 -- A rounded toy head with a broad front for the moving features.
 local head=model('Face',rig);group=head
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

 for _,k in {-1,1} do
  bead('Ear',skin,k*1.117,-.05,0,.399,.56,.39)
  bead('Sideburn',hair,k*1.026,.35,.36,.4,1,.8,k*.13)
 end
 if rae then
  bead('Ponytail',hair,-1.05,.18,-1.1,1.24,1.82,.97,-.44)
  bead('Band','FCDB36',-.85,.7,-.96,.69,.48,.89)
  cyl('Visor','CA1D36',V(.418,2.59,2.59),V(0,.958,0))
  bead('Visor brim','FF4244',0,.782,.858,2.89,.20,1.61)
  bead('Crop',hair,0,1.13,-.122,2.27,1,2.34)
  block('Cross','FFFFFF',0,.973,1.302,.154,.337,.052)
  block('Cross','FFFFFF',0,.973,1.302,.348,.118,.052)
  for _,k in {-1,1} do bead('Stud','FFD151',k*1.21,-.205,.18,.162,.162,.12) end
 else
  for i=-2,2 do
   box('Messy locks',i%2==0 and '77331B' or '8E391D',i*.44,.95+.09*sin(i*3),.19,.75,.84,1.84,nil,A(.13,.03*i,.28+.12*i))
   bead('Curl','6B2918',i*.45,.944,.924,.72,.62,.53,.44)
  end
  box('Cowlick','85331A',.235,1.39,0,.96,.47,1,nil,A(.04,.09,.45))
  beam('Pencil','FFC231',.15,V(1.202,.1,.41),V(1.456,1.011,-.39))
  dot('Eraser','FF6666',1.45,1.04,-.397,.19,.2,.19)
 end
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
 local count=17
 local mouth={stroke('Lip','38162C',count),stroke('Smile','FFF9EA',count),stroke('Tongue','FF6079',count)}
 local function faceLine(q,p1,p2,w,hide)
  q.Transparency=hide and 1 or 0
  if hide then return end
  rod(q,p1,p2,w,w)
  q.Size+=V(0,0,w*.32)
 end
 local function emote(t,face,shock,check,smirk,happy,speech,confident,worry,focus,look)
  local giggle=happy*win(t,40.54,40.75,41.13,41.3)
  local blink=0
  for _,ti in {3.77,6.58,12.8,15.1,21.6,24.42,28.88,35.91,39.33,42.84} do
   blink=math.max(blink,sat(1-abs(t-ti-(rae and .14 or 0))*12))
  end
  local wink=not rae and win(t,25.8,25.91,26.12,26.25) or 0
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

 return function(t)
  local k=rae and -1 or 1
  local t1=t+.31*k
  local shock=win(t,16.37,16.64,19.5,19.91)+win(t,41.55,41.83,44.5,44.99)*(rae and 0 or 1)
  local smug=win(t,2.25,2.68,5.85,6.4)+win(t,23.7,24.36,25.72,26.15)
  local worry=win(t,15.2,16.23,17.86,19.31)+win(t,37.4,38.32,40.43,40.58)
  local happy=win(t,40.43,40.64,rae and 45 or 41.47,rae and 46 or 41.78)
  local dance=rae and 0 or happy
  local wave=win(t,11.09,11.37,12.13,12.5)*(rae and 1 or 0)+win(t,25.27,25.8,26.54,26.83)*(rae and 0 or 1)
  local lean=win(t,4.64,5.85,7.65,8.4)+win(t,12.3,13.3,18.7,20.4)+win(t,26.23,26.99,29.9,31.44)+win(t,36.2,39.3,40.42,40.81)
  local lookAtOther=win(t,2.22,2.6,3.55,3.91)+win(t,23.97,24.5,26.53,27.08)
  local look=-k*(.5+.32*lookAtOther+.16*lean)+.088*sin(4*t1)
  local z=sin(t1*5.6)
  local jump=dance*math.max(0,sin((t-40.53)*6.16))
  local x=2.39*k-k*.18*lean+.085*sin(t1*3.23)+dance*.31*z
  local base=C(O+V(x,.72+.055*z-.29*lean+.79*jump,-3.28+.38*lean))*A(0,-.23*k,0)
  local c=base*C(0,3.71,0)*A(.13*lean,.19*lookAtOther*look,.05*z+.09*k*lean+.185*jump)
  torso:PivotTo(c)
  local face=c*C(0,2.045,0)*A(.105+.16*lean+.056*sin(7*t1)-.15*shock,.16*look+.051*z,.063*sin(4*t1)+k*.106*smug-.131*shock)
  head:PivotTo(face)
  for _,s in {-1,1} do
   legs[s]:PivotTo(base*C(s*.525,2.24,0)*A(jump*s*.52,0,.078*s))
   local clap=not rae and (win(t,40.57,40.76,40.79,40.93)+win(t,40.93,41.1,41.14,41.32)) or 0
   local point=(s==-k and math.max(lean,smug)*.9 or 0)
   local raise=wave*(s==k and 1 or 0)
   local a=.17+.1*sin(5*t+s)+.59*shock+raise*2.1+.91*happy
   local pitch=-.33-1.02*point-.55*shock-.44*jump
   local arm=c*C(s*1.365,.74,0)*A(mix(pitch,-1.5,clap),0,s*mix(a,-.58,clap))
   arms[s]:PivotTo(arm)
   wrists[s]:PivotTo(arm*C(0,-.89,0)*A(-.22-.32*point,0,s*mix(.117+.21*raise,-.39,clap)))
  end
  emote(t1,face,shock,lean,smug,happy,speak(rae and 'rae' or 'nico',t),smug,worry,lean,look)
 end
end
set('Rae | lifeguard',O)
local runRae=sibling(true)
set('Nico | builder',O)
local runNico=sibling(false)
task.wait()
set('Five singles',O)
local bills={}
 for j=1,5 do
  local m=model("Rae | dollar "..j)
  local saved=group;group=m
  local note=box("Banknote","114C3B",0,0,0,1.468,.773,.052)
  note.CastShadow=false
  for _,side in {Enum.NormalId.Back,Enum.NormalId.Front} do
   local canvas=Instance.new("SurfaceGui")
   canvas.Face=side;canvas.LightInfluence=.08;canvas.Brightness=1.19
   canvas.SizingMode=Enum.SurfaceGuiSizingMode.FixedSize
   canvas.CanvasSize=Vector2.new(376,198);canvas.Parent=note
   local function patch(x,y,w,h,c,round,text)
    local p=Instance.new(text and "TextLabel" or "Frame")
    p.Size=UDim2.fromOffset(w,h);p.Position=UDim2.fromOffset(x,y)
    p.BackgroundColor3=hex(c);p.BorderSizePixel=0
    if text then
     p.BackgroundTransparency=1;p.TextColor3=hex(c);p.Text=text
     p.Font=Enum.Font.GothamBlack;p.TextScaled=true
    end
    if round then
     local r=Instance.new("UICorner");r.CornerRadius=UDim.new(0,round);r.Parent=p
    end
    p.Parent=canvas
   end
   patch(0,0,376,198,"103932")
   patch(8,8,360,182,"94FF9D",7)
   patch(18,18,340,162,"117454",10)
   patch(28,28,320,142,"55D868",15)
   for _,x in {34,261} do
    for r=0,3 do patch(x,68+r*19,81,7,"B8FFA5",3) end
   end
   patch(105,15,166,168,"D1FFAC",84)
   patch(115,25,146,148,"09653D",74)
   patch(126,28,124,138,"E4FFB4",nil,"$")
   patch(20,21,59,57,"0A5839",nil,"1")
   patch(301,119,59,57,"0A5839",nil,"1")
  end
  group=saved;bills[j]=m
 end
