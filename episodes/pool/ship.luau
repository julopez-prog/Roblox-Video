-- Captain Cheddar. All moving pieces have their own pivots, including the hook.
set('Captain Cheddar | the Gouda',O)
local hull,saved=enter('Cork sloop')
for i=0,3 do
 local w=2.42+i*.292
 box('Cork','C36C2B',0,.08+i*.133,0,w,.16,.97+i*.086,M.Wood)
 box('Stripe',i==3 and 'FFE75C' or i==1 and '104981' or '78311D',0,.13+i*.136,.496+i*.043,w+.018,.086,.045)
end
for _,k in {-1,1} do
 box('Raised bow','95371D',k*1.48,.61,0,.52,.32,1.21,M.Wood,A(0,0,k*.29))
 box('Gunwale','FFCD49',k*1.48,.8,0,.56,.071,1.23,nil,A(0,0,k*.29))
end
for j=-2,2 do
 cyl('Porthole','FFAC35',V(.064,.217,.217),V(j*.53,.325,.652),Z)
 cyl('Pane','132943',V(.068,.145,.145),V(j*.53,.325,.679),Z)
end
local mastX=1.015
box('Mast','703521',mastX,1.625,0,.097,2.48,.097,M.Wood)
dot('Striker','FFC222',mastX,2.761,0,.178,.178,.178)
box('Spar','7E351B',1.365,1.245,0,.966,.075,.08)
local sail=part('Cheese sail','FFCC18',V(.12,1.177,.803),V(1.453,1.888,0),nil,A(0,-pi/2,0),Enum.PartType.Wedge)
for _,p in {{1.2,2.057,.092},{1.309,1.577,.116},{1.61,1.43,.057},{1.19,1.783,.048}} do
 dot('Cheese hole','E47E0D',p[1],p[2],.065,2*p[3],2*p[3],.025)
end
group=saved
local mouse=enter('Captain | coat')
box('Coat','5029AC',0,.41,0,.791,.77,.571)
box('Shirt','FFF1D1',0,.52,.299,.29,.622,.042)
box('Sash','E62842',0,.251,.32,.841,.155,.066)
box('Buckle','FFD341',0,.256,.356,.171,.161,.031)
for _,s in {-1,1} do
 dot('Epaulette','FFBB31',s*.42,.69,0,.33,.167,.543)
 for i=1,3 do dot('Stud','FFD341',s*.254,.31+i*.124,.319,.061,.061,.033) end
end
group=saved
local cheeks=enter('Mouse | windup pirate')
local linen='FFE9BA'
local gray='9196B1'
local ink='1A1032'
dot('Head',gray,0,0,0,1.28,1.077,1.013)
local eyes={}
for _,k in {-1,1} do
 dot('Ear rim','666282',k*.627,.296,-.053,.712,.732,.32)
 dot('Shell','C0BDD1',k*.625,.3,.012,.666,.676,.307)
 dot('Pink','FF98A1',k*.648,.294,.111,.489,.48,.185)
 dot('Rose','F95776',k*.662,.269,.192,.27,.273,.067)
 dot('Muzzle',linen,k*.147,-.157,.419,.477,.33,.399)
 local tab={}
 for i,c in {ink,'FFFDEF','311C3E','FFFFFF'} do tab[i]=dot('Iris',c,0,0,.5,.1,.1,.05) end
 tab[5]=box('Brow',ink,0,0,0,.307,.061,.061)
 for j=-1,1,2 do beam('Whisker','41273E',.018,V(k*.27,-.171,.578),V(k*.744,-.165+.096*j,.46)) end
 eyes[k]=tab
end
dot('Nose','361936',0,-.102,.651,.236,.149,.151)
dot('Glint','FFF3E9',-.045,-.071,.714,.069,.038,.019)
local jaw=dot('Shout',ink,0,-.308,.458,.324,.2,.098)
local tongue=dot('Tongue','FF6087',0,-.358,.521,.2,.078,.039)
for _,k in {-1,1} do box('Ivory', 'FFFFFF',k*.059,-.291,.576,.1,.141,.081) end
group=saved
local hat=enter('Purple tricorn')
dot('Felt','3C1585',0,.096,-.063,1.467,.86,1.28)
dot('Trim','FFB122',0,-.047,0,1.863,.138,1.39)
for _,k in {-1,1} do
 box('Wing','4F1989',k*.424,.126,.3,.94,.362,.72,nil,A(0,0,k*.221))
 box('Brass piping','FFBE32',k*.424,.314,.31,.956,.063,.752,nil,A(0,0,k*.221))
end
dot('Badge','381770',0,.179,.563,.674,.643,.321)
dot('Skull',linen,0,.191,.734,.328,.26,.077)
box('Skull',linen,0,.057,.726,.192,.093,.058)
for _,k in {-1,1} do dot('Socket',ink,k*.068,.168,.779,.074,.093,.024) end
dot('Plume','FC335F',.776,.48,.14,.229,.593,.199,-.56)
group=saved
local wheel=enter('Wheel')
for i=0,11 do
 local r=i*pi/6
 box('Walnut','813114',cos(r)*.322,sin(r)*.322,0,.068,.201,.074,M.Wood,A(0,0,r))
 if i%2==0 then
  box('Spoke','B95D1D',.208*cos(r),.208*sin(r),0,.5,.058,.065,M.Wood,A(0,0,r))
  dot('Handle','FFBA51',.46*cos(r),.46*sin(r),0,.093,.093,.093)
 end
end
cyl('Hub','FFBB31',V(.151,.183,.183),V(0,0,.02),Z)
group=saved
local hook=enter('Hook')
for i=0,10 do
 local r=-pi+i*.418
 box('Hook','E6F7FE',.133*cos(r),.133*sin(r),0,.052,.076,.066,M.Metal,A(0,0,r))
end
box('Socket','FFBB2C',-.175,-.048,0,.142,.165,.183)
group=saved
local arms={box('Uniform','53269A',0,0,0,.186,.186,.45),box('Uniform','53269A',0,0,0,.186,.186,.45)}
local palm=dot('Glove',linen,0,0,0,.192,.211,.229)
local function sailAt(t,pivot)
 local w=win(t,16.37,16.72,19.34,19.62)+1-ramp(t,1.85,2.23)
 local talk=speak('cap',t)
 local pitch=sin(t*5.31)
 local turn=win(t,5.55,6.3,7.57,8.12)+win(t,41.15,41.72,42.75,43.37)
 local peek=win(t,19.6,20.21,23.8,24.27)
 local z=sin(t*14)
 hull:PivotTo(pivot)
 local body=pivot*C(-.269,.548,-.019)*A(.113*peek,.115*turn,.065*pitch+.114*z*w)
 mouse:PivotTo(body)
 local face=body*C(0,1.216+.034*pitch+.036*talk,.061+peek*.216)*A(.217*peek-.17*turn,-.045+.362*turn+.11*pitch+.171*w*z,.072*pitch-.131*turn+.194*w*sin(t*17))
 cheeks:PivotTo(face)
 local raise=win(t,38.4,39.38,40.7,41.15)
 hat:PivotTo(face*C(-.086,.398+.243*raise,0)*A(.061+.156*raise,0,-.11+.211*raise))
 local open=.068+.18*talk+.092*w
 jaw.CFrame=face*C(0,-.271-open*.48,.453);jaw.Size=V(.335-.078*w,open,.132)
 tongue.CFrame=face*C(0,-.25-open*.811,.51);tongue.Size=V(.183,.052*open/.15,.064)
 for k,e in eyes do
  local x=k*.249
  local b=math.max(0,1-abs((t+.51)%3.14-1.57)*14)
  local h=(.415+.092*w)*(1-.94*b)
  for j,q in e do
   if j<5 then
    local shift=j>2 and (.061*turn+.041*sin(t*4)+w*z*.051) or 0
    q.CFrame=face*C(x+shift-(j==4 and .031 or 0),.082+(j>2 and -.032*peek+.027*turn or 0)+(j==4 and .044 or 0),.426+j*.04)
    local a=({.36,.299,.159-.045*w,.057})[j]
    q.Size=V(a,h*({1,.857,.51-.205*w,.161})[j],.087)
    q.Transparency=(b>.65 and j>1) and 1 or 0
   else q.CFrame=face*C(x,.306+.061*w+.041*talk,.531)*A(0,0,k*(.222-.636*w)+.115*pitch) end
  end
 end
 local twist=t*.85+sin(t*14)*1.65*w
 local wh=pivot*C(-.924,.883,.676)*A(0,0,twist)
 wheel:PivotTo(wh)
 palm.CFrame=wh*C(0,.338,.041)
 rod(arms[1],(body*C(-.365,.575,0)).Position,palm.Position,.18)
 local target=pivot*C(.398+.211*turn,1.147+.094*pitch+.582*turn,.471)
 local grab=win(t,41.54,41.97,42.6,42.88)
 target=target:Lerp(C(O+V(.34-3.18*ramp(t,41.96,42.59),4.21+.54*ramp(t,41.96,42.57),1.89)),grab)
 hook:PivotTo(target*A(0,0,-.18+.16*z))
 rod(arms[2],(body*C(.372,.562,0)).Position,(target*C(-.167,0,0)).Position,.18)
end
task.wait()
