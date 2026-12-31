-- The witnesses return to the same desk three times. The button is present from the start.
do
local x=302
local m=room(x,'Executive office',27,'F2CF8C','8F462D','99613E')
box(m,'Wall crown',x,20,-9,27,8,.4,'F2CF8C')
local prez=newcast(2,'08 • President','F4A84B','1C3153','192340','EADCD3')
blazer(prez,'ED263D')
part(prez.head,'Silver quiff',at(-.22,.91,.27)*rot(0,0,14),1.49,.57,.91,'FFF0E2')
for _,s in {-1,1} do
 box(prez.head,'Temple',s*.8,.29,-.23,.24,.87,.75,'A8AEC4')
 local dx=x+s*7.55
 pane(m,at(dx,7.03,-8.14),5.56,8.29,'88CBF8')
 for _,q in {-1,1} do
  for j=1,3 do box(m,'Velvet',dx+q*(2.5+.38*j),7.45,-7.91+.29*j,.61,9.15,.46,j%2==1 and 'A41532' or 'DE3742') end
  box(m,'Tieback',dx+q*3.26,6.04,-6.84,1.7,.47,.28,gold)
 end
 box(m,'Flagpole',x+s*4.55,4.85,-5.65,.14,9.7,.14,gold)
 ball(m,'Finial',at(x+s*4.55,9.78,-5.65),.56,gold)
 for j=0,4 do box(m,'Flag stripe',x+s*5.64,9.13-j*.63,-5.65,2.15,.65,.15,j%2==0 and 'D52C40' or cream) end
 box(m,'Flag canton',x+s*5.19,8.57,-5.46,1.34,1.75,.27,navy)
 disk(m,'Star',at(x+s*5.21,8.59,-5.28),.59,.097,gold)
end
for j,c in {gold,navy,gold,'285689'} do disk(m,'Seal',at(x,8.25,-8.29+j*.16),5.82-j*.39,.18,c) end
for j=1,12 do
 local f=at(x,8.25,-7.54)*rot(0,0,j*30)*C(0,1.76,0)
 part(m,'Star',f*rot(0,0,45),.2,.2,.12,cream)
end
for _,s in {-1,1} do
 for j=0,2 do part(m,'Eagle',at(x+s*(.69-j*.11),8.58-j*.29,-7.38)*rot(0,0,18*s),1.29-.2*j,.22,.15,gold) end
end
part(m,'Emblem',at(x,8.2,-7.26)*rot(0,0,45),.82,.82,.17,gold)
box(m,'Rug',x,.03,1.28,15,.056,13,'124D8B')
box(m,'Gold trim',x,.065,1.28,14.48,.026,12.5,gold)
box(m,'Weave',x,.085,1.28,14.25,.024,12.3,'1B4586')
box(m,'Desk',x+.65,1.38,-.75,6.62,2.73,3.63,'723422')
box(m,'Writing surface',x+.65,2.81,-.76,7.11,.29,4.14,'AE5F37')
box(m,'Inlay',x+.65,1.42,1.09,5.96,1.89,.08,gold)
label(box(m,'Office',x+.65,1.42,1.15,5.8,1.7,.1,navy),'PRESIDENT',cream)
local pad=box(m,'Decree',x-.97,3,-.42,2.53,.08,1.71,cream)
local bx=x+2.18
local function cylinder(n,y,d,h,c) return part(m,n,at(bx,y,-.35)*rot(0,0,90),h,d,d,c,nil,'Cylinder') end
cylinder('Button mount',3.18,1.77,.44,navy)
cylinder('Button rim',3.45,1.61,.16,gold)
local button=cylinder('Panic button',3.8,1.34,.54,'FF1325')
local alarm=point(m,at(bx,4.47,.24),red,8)
local pen=model('Signature')
box(pen,'Fountain pen',0,-.19,0,.12,1.07,.13,navy)
box(pen,'Nib',0,-.8,0,.11,.26,.11,gold)
box(pen,'Cap',0,.28,0,.15,.28,.14,gold)
local strokes={}
for j=1,8 do strokes[j]=part(m,'Ink',at(x-1.9+j*.2,3.055,.03)*rot(0,j%2==0 and -31 or 32,0),.32,.022,.088,navy) end
local plaque=box(m,'Ordinance',x-.92,3.63,.64,2.59,1.16,.16,'BC1430')
label(plaque,'BANNED',white)
function film.office(t)
 local s=function(a,b)return smooth(t,a,b) end
 local defense=t>=33 and t<42
 local final=t>52
 local arrive=s(19.5,20.76);local sign=s(22.16,22.49)-s(23.26,23.55)
 local move=s(22.47,23.27)
 local pointTo=s(34.81,35.09)-s(36.48,36.74)
 local press=s(56.1,56.55)
 local aim=s(23.58,23.98)
 local up=if final then s(54.71,55.69)-press else 0
 local whee=s(56.57,56.84)
 local hand=if final then -59-92*up-17*press-39*whee else -64+7*aim
 local stern=if defense then 'Accuse' elseif final and whee>.2 then 'Cheer' elseif final or sign>.3 then 'Smirk' else 'Accuse'
 local scribble=sin(t*31)*sign
 playActor(prez,x+.66,.53,-2.21,0,-2+3*sign-2*up,-26+23*aim-29*pointTo+14*up,-7+22*sign+8*aim,
  -5+7*scribble-26*pointTo-128*whee,4+4*up,stern,0,-29-38*sign-58*pointTo,hand)
 local pos=(prez.ra:GetPivot()*C(0,-1.42,.42)).Position
 pen:PivotTo(t<23.53 and C(pos)*rot(-11,0,19+16*scribble) or at(x-1.91,3.13,-1.13)*rot(0,0,81))
 for j,p in strokes do p.Transparency=(move*8>=j) and 0 or 1 end
 local stamp=s(23.27,23.51)
 plaque.CFrame=at(x-.92,3.64+.21*hop(t,23.24,23.77,1),.65)*rot(-8,0,3)
 if stamp<.22 then plaque.CFrame=at(x,-12,0) end
 button.CFrame=at(bx,3.8-.33*press,-.35)*rot(0,0,90)
 alarm.Brightness=(final and (.27+.92*up+1.15*press) or .18)
 if not final then
  local ask=s(33.21,33.51)-s(35.09,35.28)
  local step=math.sin(arrive*4*pi)*32
  local look=s(20.56,20.73)
  local face=if defense then (pointTo>.6 and 'Oops' or 'Yell') else (arrive>.9 and 'Accuse' or 'Oops')
  playActor(kid,x-4.36,.11+.085*math.abs(step/32),4.91-arrive*3.41,19+15*look,-6*pointTo,21-16*pointTo,-8+7*pointTo,-13-89*ask,10+64*ask,face,step,-15-step,-14-51*look+step)
 end
 if defense then
  local u=(t-33)/3.6
  camera(x-2.73+3.93*u,7.36-.51*u,17.13-2.12*u,x-1.48+u,4.28,-.56,59)
 elseif final then
  local u=(t-54.6)/2.5
  camera(x+3.25-2.72*u,8.73-.91*u,13.15-2.21*u,x+.81,4,-1,55,-1.8*hop(t,56.5,56.94,1))
 else
  local u=(t-19.5)/6.1
  camera(x-2.4+6.44*u,7.89+2.11*u,17.85-6.42*s(21.4,25.59),x-1.52+1.43*move+.98*aim,4.18,-.47,59-6*u)
 end
 effects(t,4)
end
end
