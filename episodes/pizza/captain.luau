set('Captain Cheddar | race official',O)
local saved=group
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
local hook=enter('Hook')
for i=0,10 do
 local r=-pi+i*.418
 box('Hook','E6F7FE',.133*cos(r),.133*sin(r),0,.052,.076,.066,M.Metal,A(0,0,r))
end
box('Socket','FFBB2C',-.175,-.048,0,.142,.165,.183)
group=saved
local arms={box('Uniform','53269A',0,0,0,.186,.186,.45),box('Uniform','53269A',0,0,0,.186,.186,.45)}
local palm=dot('Glove',linen,0,0,0,.192,.211,.229)
local function captainAt(t,pivot)
 local w=win(t,19.86,20.12,20.54,20.88)+win(t,33.53,33.69,34.3,34.61)+win(t,41.35,41.63,42.37,42.64)
 local talk=speak('cap',t)
 local pitch=sin(t*5.31)
 local turn=win(t,5.55,6.3,7.57,8.12)+win(t,41.15,41.72,42.75,43.37)
 local peek=win(t,19.6,20.21,23.8,24.27)
 local z=sin(t*14)

 local body=pivot*C(-.269,.548,-.019)*A(.113*peek,.115*turn,.065*pitch+.114*z*w)
 mouse:PivotTo(body)
 local face=body*C(0,1.216+.034*pitch+.036*talk,.061+peek*.216)*A(.217*peek-.17*turn,-.09-.37*turn+.11*pitch+.171*w*z,.072*pitch-.131*turn+.194*w*sin(t*17))
 cheeks:PivotTo(face)
 local raise=win(t,41.35,41.75,42.24,42.56)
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
 local tip=win(t,43.19,43.57,44.12,44.46)
 local point=win(t,10.76,11.39,18.36,18.85)+win(t,28.25,29.2,32.87,33.12)
 palm.CFrame=pivot*C(-.904-.23*point,1.086+.158*pitch+.68*w+.57*point,.33)
 rod(arms[1],(body*C(-.365,.575,0)).Position,palm.Position,.18)
 local target=pivot*C(.446+.097*turn+.174*tip,1.132+.12*pitch+.59*turn+.66*w+.943*tip,.565+.44*tip)
 hook:PivotTo(target*A(0,0,-.18+.16*z))
 rod(arms[2],(body*C(.372,.562,0)).Position,(target*C(-.167,0,0)).Position,.18)
 return target.Position
end
task.wait()
