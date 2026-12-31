-- A small street inside the mouth. The same geometry returns with the shoe.
do
 local u=model('Upper jaw',pod)
 local caught=tower:Clone()
 caught.Name='Clock caught between molars'
 caught.Parent=pod
 caught.WorldPivot=at(1.74,0,-54)
 caught:ScaleTo(.255)
 for _,p in caught:GetChildren() do
  if p.Name=='Hand' then p.CFrame=at(1.74,0,-54)*C(0,6.42,1.30) end
 end
 for j=-5,5 do
  local x=2.9*j
  local z=-7.3+.048*x*x
  local y=(j%2)*.44
  ellipsoid(u,'Ivory',at(x,9+y,z)*rot(0,0,-j*4),3.24,6.2,3.13,'FFF6DF')
  box(u,'Enamel',x,10+y,z,2.89,2.3,2.1,'FFF8DF')
  ellipsoid(pod,'Lower tooth',at(515+x,-1.82+y,z+.4),3.12,7.7,3.75,'FFF3D5')
  if j~=0 then
   local b=at(515+.86*x,1.36,z+1.93)*rot(0,-j*4,j*4)
   part(pod,'Row house',b,2.03,2.72,1.78,j%2==1 and 'F6AB64' or '78ADB9')
   part(pod,'Roof',b*C(0,1.34,0),2.2,.34,2.06,navy)
   for k=-1,1 do part(pod,'Window',b*C(k*.52,.5,.905),.34,.63,.06,cream) end
  end
 end
 ellipsoid(pod,'Uvula',at(512.55,6.34,-9.57),1.36,3.69,1.37,'EB5471')
 for j=1,4 do
  local x=({-4.43,-.28,3.49,5.49})[j]
  ellipsoid(u,'Gloss',at(x,5.29,-6.03),.13,2.45,.13,'FFDAD9')
  ellipsoid(u,'Drop',at(x,4.16,-6.03),.28,.45,.28,'FFEAE8')
 end
 for j=-1,1,2 do
  for k=0,8 do
   local z=1+k*.72
   ellipsoid(pod,'Tongue ridge',at(515+j*(2.5+.2*k),-.7,z),3.2,1.82,1.2,'EC6884')
  end
 end
 local arm=model('Get back!',pod)
 local sleeve=box(arm,'Sleeve',0,1.65,0,1,2.65,.98,'327AEA')
 box(arm,'Wrist',0,.29,0,1.04,.37,1.04,'FFE494')
 box(arm,'Grip',0,-.22,0,.96,.72,.97,'FFB84C')
 function acting.bite(t)
  local shut=smooth(t,.79,1.48)-.35*smooth(t,1.63,2.49)
  local drag=smooth(t,1.81,2.67)
  local tip=smooth(t,1.72,2.45)-smooth(t,2.57,2.95)
  local bump=hop(t,3.19,3.79,.36)
  u:PivotTo(at(515,1.26-2.04*shut,-.4))
  caught:PivotTo(at(515.02,.09-.68*shut,-4.75)*rot(0,-9,-11-6*shut))
  local foot=at(515.76-.65*drag,.39+bump+.17*tip,3.83+1.31*drag)*rot(-14*bump,8-13*drag,4+8*tip)
  shoe:PivotTo(foot)
  if tip>.001 then
   local shoulder=kid.la:GetPivot()
   local grip=(shoulder*C(0,-1.54,0)).Position:Lerp((foot*C(-.52,1.03,-.19)).Position,tip)
   local top=shoulder.Position
   kid.la:PivotTo(at(0,-82,0))
   arm:PivotTo(CFrame.lookAt(grip,top)*rot(-90,0,0))
   sleeve.Size=V(.91,(grip-top).Magnitude,.92)
   sleeve.CFrame=CFrame.lookAt((grip+top)*.5,top)*rot(-90,0,0)
  else arm:PivotTo(at(0,-78,0)) end
  if t<.82 then
   camera(515.12,5.01,3.83+.32*t,514.98,4.68,.4,54)
  elseif t<1.82 then
   local f=smooth(t,.82,1.65)
   camera(513.21+.51*f,3.9+.27*f,9.72,515.37,4.61,-3,57)
  else
   local f=smooth(t,1.92,3.58)
   camera(515.42,6.88+.72*f,11.43-.56*f,514.84,3.72-2.56*f,1.2+3.51*f,62)
  end
 end
end
-- Tear the order over the first garage and then pull the door.
do
 local strips={}
 for _,s in {-1,1} do
  local m=model(s<0 and 'BAN' or 'REVOKED')
  box(m,'Border',0,0,0,1.61,1.26,.082,'E63444')
  label(box(m,'Notice',0,0,.058,1.55,1.13,.04,cream),s<0 and 'FIREWORKS' or 'BANNED','A81128')
  strips[s]=m
 end
 function acting.tear(t)
  for s,m in strips do
   if t>=45.18 and t<47.4 then
    local rip=smooth(t,45.5,45.78)
    local k=smooth(t,45.79,47.25)
    m:PivotTo(at(390.94+s*(.81+.56*rip+3*k),3.02+.4*rip-5*k*k,4.67+1.2*k)*rot(12*k,6*s,-s*(rip*21+330*k)))
   else m:PivotTo(at(0,-82,0)) end
  end
 end
end
-- A scorched web foreshadows the town's defense.
do
 local m=model('Fire drill')
 local b=at(142.72,7.86,-7.49)*rot(0,0,7)
 part(m,'Paper',b,2.92,3.08,.08,'FFE6AB')
 label(part(m,'Legend',b*C(0,-1.38,.075),2.78,.79,.05,red),'DEFENSE',white)
 for j=0,3 do part(m,'Silk',b*C(0,.41,.08)*rot(0,0,45*j),.06,2.55,.06,navy) end
 for j=0,7 do part(m,'Web',b*C(0,.41,.1)*rot(0,0,45*j)*C(0,.88,0),.79,.073,.039,navy) end
 disk(m,'Spider',b*C(0,.41,.13),.82,.1,navy)
 part(m,'Burn',b*C(0,.41,.24)*rot(0,0,42),.27,3.22,.12,red)
end
-- Keep a separate stock of original posed citizens outside the camera path.
do
 local stock=model('Reserve company')
 local palette={'FD7738','008F94','EE3663','6E4AE6','2692E4','72AF3D','DB9E24','CE426F'}
 for i,title in {'Baker','Bus driver','Nurse','Coach','Crossing guard','Fire marshal','Skater','Florist','Band leader','Mechanic','Vendor','Goalie','Cafeteria cook','Bell ringer','Painter','Reporter'} do
  local color=palette[(i-1)%8+1]
  local a=actor(2,title,({'FFBE69','B57142','F9D085','895039'})[i%4+1],color,navy,({'482A25','F1BD6A','302743'})[i%3+1],{'Grin','UwU','KO','Tiny','Gasp','Sus'})
  a.model.Parent=stock
  clean(a.head,{'Band','Cup','Headband','Ear defender'})
  box(a.head,'Brim',0,.78,.18,1.91,.18,1.83,color)
  box(a.head,'Crown',0,1,0,1.57,.31+.18*(i%3),1.47,color)
  label(box(a.torso,'Badge',0,.1,.641,1.73,.58,.07,navy),string.upper(title),cream)
  pose(a,at(-118+(i-1)%8*4.2,0,142-9*math.floor((i-1)/8)),0,0,0,0,-7,-8,-11,14,({'Grin','UwU','Tiny','Gasp','Sus'})[i%5+1],0)
 end
end
