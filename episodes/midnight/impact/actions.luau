-- Performance is driven by dialogue, with separate cues for listeners and props.
do
 local cues=CUE_TABLE
 local energy=ENERGY_TABLE
 local actorsByName={mc=kid,eric=eric,aria=aria,james=james,president=film.prez,teacher=film.teacher,principal=film.dean}
 local nameByActor={}
 for name,a in actorsByName do
  nameByActor[a]=name
  extra(a,a.id,{'Side','Grin','Dead'})
  for _,m in {'UwU','KO','Starlit','Gulp','Sob','Glare','Gasp','Focus','Wink','Tiny','Dizzy','Guilty','Rage','Proud','Sus','Pucker','Rattle','Delight','Bawl','Doubt'} do a.cards[m]=card(a.head,a==kid and (table.find({'Guilty','Gulp','Gasp','Sob','KO','Dizzy','Rage'},m) and 1 or 0) or a.id,m) end
 end
 for _,m in {'Ash','AshKO','Blink','Sputter','Dazed','Crispy','Fuming'} do kid.cards[m]=card(kid.head,1,m) end
 kid.cards.SideClear=card(kid.head,0,'Side')
 kid.cards.Joy=card(kid.head,0,'Grin')
 for _,a in actorsByName do
  for _,g in a.cards do
   g.Parent.CFrame=a.head:GetPivot()*C(0,0,.699)
  end
 end
 local cur=nil
 local function window(t,start,finish)
  return t>=start and t<finish
 end
 function acting.update(v,now)
  acting.time=v
  acting.now=now
  v=now
  acting.volume=energy[math.clamp(math.floor(60*v+.5)+1,1,#energy)]
  cur=nil
  for _,c in cues do
   if v<c[1] then break end
   if v<c[2]+.13 then cur=c end
  end
 end
 -- Warp action within each beat. The derivative is 1.82 at contact,
 -- and position returns to the exact timeline at both boundaries.
 local beats={{.43,1.22},{3.19,3.79},{4.04,5.28},{7.1,7.74},{11.96,12.46},{15.43,15.88},{17.31,17.83},{19.53,19.86},{22.18,22.58},{24.18,24.72},{27.33,28.01},{31.64,32.42},{33.05,33.75},{38.03,38.57},{38.62,39.04},{42.14,43.11},{43.26,44.12},{45.4,46.52},{50.46,51.36},{55.28,56.19},{57.25,58.11},{60.35,61.56},{68.25,68.65},{70.08,70.4},{71.97,72.39},{73.39,73.95}}
 function acting.retime(t)
  if t<5.6 or t>=10 and t<23 or t>=32 and t<35 or t>=50 and t<62 or t>=68 then return t end
  for _,b in beats do
   if t>=b[1] and t<b[2] then
    local span=b[2]-b[1]
    return t-.36*span*sin(2*pi*(t-b[1])/span)/(2*pi)
   end
  end
  return t
 end
 local function reaction(t,a,face)
  if acting.now>=70.52 then return face end
  if a==kid and t>=22.38 and t<28.05 then
   if t<23 then return 'AshKO' end
   if window(t,23.57,23.68) or window(t,26.39,26.51) then return 'Blink' end
   if t<23.81 then return 'Ash' end
   if t<24.37 then return 'Sputter' end
   if t<24.98 then return 'Dazed' end
   if t<25.4 then return 'Crispy' end
   if t<26.08 or window(t,26.94,27.54) then return 'Fuming' end
   return 'Ash'
  elseif a==eric then
   if window(t,21.37,22.9) then return 'Rattle' end
   if window(t,38.61,39.83) then return 'Bawl' end
   if window(t,5.52,6.28) then return 'Wink' end
   if window(t,6.28,7.42) then return 'UwU' end
   if window(t,7.42,7.98) then return 'Dizzy' end
   if window(t,19,19.92) or window(t,68.7,70.48) then return 'Proud' end
   if window(t,70.48,72.18) then return 'Gasp' end
   if window(t,45.18,47.90) then return 'Starlit' end
   if window(t,7.98,9.35) then return 'Starlit' end
   if window(t,20.39,21.48) then return 'Side' end
   if window(t,21.48,22.53) then return 'Oops' end
   if window(t,38.64,39.23) then return 'Yell' end
   if window(t,70,70.61) then return 'Oops' end
  elseif a==kid then
   if t<.43 then return 'Guilty' end
   if t<1.17 then return 'Gulp' end
   if t<2.54 then return 'Gasp' end
   if t<4 then return 'Sob' end
   if window(t,20.49,21.36) then return 'Sus' end
   if window(t,22.41,23.34) then return 'KO' end
   if window(t,23.34,24.63) then return 'Dizzy' end
   if window(t,24.63,26.05) then return 'Rage' end
   if window(t,31.24,32.13) then return 'Tiny' end
   if window(t,36.36,36.94) then return 'Glare' end
   if window(t,38.62,39.82) then return 'Bawl' end
   if window(t,45.18,45.57) then return 'Focus' end
   if window(t,45.57,47.49) then return 'Proud' end
   if window(t,70.16,72.14) then return 'Wink' end
   if window(t,21.98,22.94) then return 'Yell' end
   if window(t,22.94,25.11) then return 'Oops' end
   if window(t,36.5,37.25) then return 'Dead' end
   if window(t,37.25,37.77) then return 'Oops' end
   if window(t,51.45,52.94) then return (t<52.22 and 'Yell' or 'Dead') end
   if t>=73.55 then return 'Joy' end
  elseif a==film.prez then
   if window(t,23.83,24.43) then return 'Side' end
   if window(t,24.45,25.45) then return 'Gasp' end
   if window(t,26.1,26.94) then return 'Doubt' end
   if window(t,55.4,57.6) then return 'Delight' end
   if window(t,25.45,26.1) then return 'Dead' end
   if window(t,34.89,35.76) then return 'Side' end
   if window(t,35.76,36.34) then return 'Dead' end
   if window(t,56.35,57.36) then return 'Grin' end
   if window(t,57.36,58.48) then return 'Cheer' end
  elseif a==james then
   if window(t,16.05,16.74) then return 'Sus' end
   if window(t,17.33,18.02) then return 'Bawl' end
   if window(t,18.02,18.9) then return 'Rage' end
   if window(t,62.16,63.8) then return 'Dead' end
   if window(t,16.74,17.3) then return 'Yell' end
   if window(t,38.1,38.66) then return 'Oops' end
   if window(t,39.46,40.52) then return 'Side' end
   if t>=73.65 then return t<74.21 and 'Yell' or 'Dead' end
  elseif a==aria then
   if window(t,28.88,29.84) then return 'Side' end
   if window(t,31.43,31.74) then return 'Sus' end
   if window(t,31.74,32.97) then return 'Rattle' end
   if window(t,66.03,66.83) then return 'Starlit' end
   if window(t,66.83,67.8) then return 'Grin' end
   if window(t,67.8,68.72) then return 'Cheer' end
  elseif a==film.dean then
   if window(t,11.42,12.04) then return 'Dead' end
   if window(t,12.04,12.62) then return 'Oops' end
   if window(t,12.83,13.81) then return 'Dead' end
   if t>73.89 then return 'Grin' end
  end
  return face
 end
 function acting.apply(a,pos,yaw,tilt,headYaw,nod,rx,rz,lx,lz,face,step)
  local t=acting.time
  local name=nameByActor[a]
  local lead=name and cur and cur[3]==name and acting.now<cur[2]+.13
  local rate=1.82
  local beat=t*rate*.58
  local phase=a.phase
  local f=sin(beat*4.45+phase)
  local sway=sin(beat*2.51+phase*2.53)
  local bounce=math.abs(cos(beat*4.45+phase))
  local hit=0
  if lead then
   local t=acting.now
   local start,stop=cur[1],cur[2]
   local mood=t<cur[5] and cur[4] or cur[6]
   if mood~='Base' and a.cards[mood] then face=mood end
   hit=hop(t,start,start+math.min(.46,stop-start),1)+hop(t,cur[5]-.05,math.min(stop+.09,cur[5]+.37),.79)
   local energy=acting.volume
   nod+=5.3*hit-4*energy+3.1*f
   headYaw+=6.3*sway-4*hit
   tilt+=3.2*f+1.7*hit
   if a~=film.prez and a~=james then
    rx-=12*hit+6.4*energy
    rz-=14*hit+8*sway
    lz+=10*(1+f)+13*hit
    lx-=8*energy
   elseif a==james then
    lx-=15*hit
    lz+=13*hit+10*f
   else
    rz-=14*hit
    rx-=13*energy
   end
  end
  if name then face=reaction(t,a,face) end
  local strength=name and .51 or .45
  local lift=.016*bounce
  if a==aria and window(t,31.43,32.16) then headYaw+=28*smooth(t,31.43,31.79);nod+=8*smooth(t,31.52,31.89) end
  if a==eric and window(t,5.72,7.36) then
   headYaw+=11*sin(beat*3)
   lz+=22*sin(beat*7.9);lx-=18*sway
   lift+=hop(t,6.03,6.49,.42)+hop(t,6.55,6.99,.27)
  elseif a==kid and t<4 then
   local tip=hop(t,1.99,3.45,1)
   rz-=tip*48;rx-=tip*33;nod+=tip*13;headYaw+=tip*9
  elseif a==aria and window(t,28.05,32.76) then
   local glance=hop(t,29.13,29.84,1)
   headYaw-=glance*39;nod-=glance*18
   lz+=31*hop(t,30.29,31.64,1)
  elseif a==film.prez and window(t,36.28,37.77) then
   rz-=35*hop(t,36.3,37.49,1)
   headYaw-=8*hop(t,36.5,37.42,1)
  elseif a==james and window(t,62.16,63.8) then
   tilt+=13*sway;rz-=24*f;lz+=18*f;step+=20*f
  elseif a==james and t>=73.67 then
   headYaw+=16*hop(t,74.12,74.94,1)
   tilt+=6*hop(t,73.7,74.23,1)
  elseif not name then
   lift+=.041*(.5+.5*f);rz-=6*bounce;lz+=8*bounce
  end
  -- Leave the shoe, clock, grip and countdown contacts in world space.
  pos=pos+V(.038*sway*strength,lift,0)
  return pos,yaw+1.9*sway,tilt+1.75*sway*strength,headYaw+1.75*f,nod+.87*sway,rx+3.4*f,rz-3.1*sway,lx-4.1*f,lz+3.6*sway,face,step
 end

 -- The incoming shot already follows the action. Orbit about its sight line,
 -- or take a second angle on the speaker without stopping the action clock.
 local function orbit(depth,pan,tilt,roll,shift)
  local b=cam.CFrame
  cam.CFrame=b*C(0,0,-depth)*rot(tilt,pan,0)*C(0,0,depth+shift)*rot(0,0,roll)
  cam.Focus=b*C(0,0,-depth)
 end
 local function angle(x,y,z,tx,ty,tz,fov,roll)
  camera(x,y,z,tx,ty,tz,fov,roll)
 end
 function acting.camera(t)
  local d=12
  local pan=3.1*sin(t*2.9)+1.75*sin(t*4.32)
  local pitch=1.57*cos(t*3.57)
  local roll=1.16*sin(t*3.33)
  local push=.22*sin(t*3.2)
  if t<4 then
   d=3.38+6.7*smooth(t,.78,2.53)
   pan=6.1*cos(t*2.43)-2.1
   push=.13*sin(t*4.2)
  elseif t<10.066 then
   d=15-10*(smooth(t,5.59,7.18)-smooth(t,7.5,8.39))
   pan=4.2*sin(t*2)
   if t>=8.66 then
    local u=.36+.28*glide(t,8.66,10.066)
    angle(-6.3+7.7*u,4.19+4.75*u,14.96+1.34*u,.29,6.44+4.12*u,-1-5.4*u,63,3-6*u)
    d=16
   end
  elseif t<14.36 then
   d=21
   if window(t,10.98,11.94) then
    local u=.36+.28*glide(t,10.98,11.94)
    angle(143.25-2.98*u,8.65-.57*u,9.21-.97*u,141.41,7.55,-4.54,56,1-3*u)
    d=13
   elseif window(t,12.85,13.58) then
    local u=.36+.28*glide(t,12.83,13.79)
    angle(140.2+3*u,7.41+1.9*u,7.66-1.37*u,144.06,7.91,-3.93,56,-4+5*u)
    d=10
   end
   if t>13.81 then pan*=1-smooth(t,13.81,14.25);pitch=0;push=0 end
  elseif t<18.9 then
   d=23-15*smooth(t,16,17.65)
   if window(t,16.14,16.53) then
    local u=.36+.28*glide(t,15.76,16.53)
    angle(209.5+4.4*u,2.47+.87*u,11.87-.7*u,213,2.53,1,62,4-7*u)
    d=10
   end
  elseif t<22.94 then
   if window(t,21.35,22.08) then
    local b=tucked:GetPivot().Position
    local u=glide(t,21.35,22.08)
    cam.CFrame=CFrame.lookAt(b+V(-1.86+2.4*u,1.61-.79*u,4.9-1.4*u),b+V(0,.38,0))*rot(0,0,4-9*u)
    cam.FieldOfView=51; d=4
   elseif t>22.25 then d=4
   elseif window(t,19.81,21.02) then d=14;pan=2*sin(t*4);push=.35*sin(t*3) end
  elseif t<28.05 then
   d=7
   if window(t,25,26.96) then d=4;pan=7.6*cos(t*4.12) end
   if window(t,26.96,27.51) then
    local u=.36+.28*glide(t,26.96,27.51)
    angle(300.21-1.52*u,5.75,7.75-1.35*u,297.73,4.45,1.37,50,2-5*u)
   end
  elseif t<33 then
   d=11-7*(smooth(t,28.53,28.91)-smooth(t,30.14,30.7))
   pan=7.22*sin((t-28.12)*2.53)
   if window(t,30.75,32.09) then
    local u=.2+.6*glide(t,30.75,32.09)
    playActor(kid,3.54,17.91,-44.55,-20,4*sin(t*11),-7,-4-12*u,-30,24,t<31.55 and 'Side' or 'Smirk',0,-23,-15)
    angle(4.91-5.89*u,22.87+1.31*u,-32.26,1.8,22.45+.24*u,-44.57,58,0)
    d=13
   end
   if t>31.2 then d=14;pan*=1-smooth(t,31.2,32.99);pitch*=1-smooth(t,32.58,32.99);push=-1.41*hop(t,31.81,33,1) end
  elseif t<34.89 then
   d=18;pan=6.2*sin((t-33)*4.2);push=-.3*sin((t-33)*5)
  elseif t<37.77 then
   d=17
   if t>=36.31 then
    local u=.36+.28*glide(t,36.31,37.77)
    angle(298.51+3.7*u,5.62+2.34*u,14.98-1.12*u,300.04+.39*u,4.49,-1,58,-1+3*u)
    d=15
   end
  elseif t<41.47 then
   d=14-10*smooth(t,39.54,40.92)
   if window(t,38.73,39.51) then
    local u=.36+.28*glide(t,38.73,39.51)
    angle(6.46-3.1*u,4.27+2.1*u,.33-1*u,3.5,3.95,-8.41,57,-4+5*u)
    d=8
   end
  elseif t<44.16 then
   d=19
   if t>=43.03 then
    angle(563.9,180.3,26.8,563.25,182.1,0,57)
   end
  elseif t<45.18 then
   d=4;pan=7*sin(t*3)
  elseif t<47.90 then
   d=18;pan=5.24*sin((t-45.18)*2)
  elseif t<51.45 then
   d=19;pan=7.35*sin((t-47.90)*2.23)
   if window(t,49.29,49.97) then
    local u=.36+.28*glide(t,49.29,49.97)
    orbit(17,-16+14*u,5,-4+7*u,-1.45)
   end
  elseif t<52.94 then d=4+6*smooth(t,51.72,52.52)
  elseif t<54.78 then d=17;pan=7.8*sin((t-53)*3.14)
  elseif t<58.48 then
   d=5+6*smooth(t,55.67,56.49)
   if window(t,56.8,57.7) then
    local u=.36+.28*glide(t,56.8,57.7)
    angle(305.98-1.9*u,8.39+.94*u,4.95-.9*u,304.05,4.04,-.56,55,6-9*u);d=6
   end
  elseif t<63.8 then d=t<62.16 and 19 or 8;pan=5.23*sin((t-58.48)*2.53)
  elseif t<68.73 then
   d=15;pan=4.9*sin(t*2.29)
   if window(t,66.94,67.86) then
    local u=.36+.28*glide(t,66.94,67.86)
    angle(3.42-3.17*u,4.18+1.86*u,13.2-.7*u,.33,4,2.97,58,4-6*u)
    d=10
   end
  elseif t<70.16 then d=4;pan=6.9*sin(t*3.46)
  elseif t<73.67 then d=16;pan=2*cos(t*2.84);pitch=.61*sin(t*4)
  else
   d=20;push=-3*smooth(t,73.73,74.99);pan=8.5*sin((t-73.67)*2.31)
  end
  if window(t,5.57,6.21) then
   angle(-1.21,6.1,16.2,.29,4.36,0,61)
  elseif window(t,6.21,7.56) then
   angle(.62+.36*glide(t,6.21,7.56),5.28,6.68,1.16,4.52,0,56)
  elseif window(t,28.83,30.74) then
   local k=glide(t,28.83,30.74)
   angle(.99-.41*k,22.9,-38.53-.24*k,.23,22.41,-44.5,53)
  elseif window(t,34.92,36.29) then
   local k=glide(t,34.92,36.29)
   angle(297.33+.55*k,5.78,14.64,300.6,4.03,-.54,54)
  elseif window(t,43.03,44.16) then
   angle(563.9,180.3,27.48,563.25,182.1,0,57)
  elseif t>=45.18 and t<46.1 then
   local u=smooth(t,45.18,46.1)
   angle(391-.86*u,4.33,10.47+1.29*u,390.96,3.79,3.88,53)
  elseif t>=46.1 and t<47.90 then
   angle(392.3,6.35,23.66,393,6.22,0,61)
  elseif window(t,53.04,54.78) then
   angle(561.4,179,28.8,563.38,183.41,0,52)
  elseif window(t,65.51,66.94) then
   angle(-1.11,6.11,17.6,.05,4.56,2.6,59)
  elseif t>=69.05 and t<69.97 then
   focus(eric,.98,.65,.42,3.89)
  end
  if (t>=4 and t<51.45) or t>=52.94 then orbit(d,pan*.28,pitch*.22,0,push*.37) end
  -- Keep the horizon stable when the editor's camera controller resumes.
  local cf=cam.CFrame
  cam.CFrame=CFrame.lookAt(cf.Position,cf.Position+cf.LookVector)
 end
end
