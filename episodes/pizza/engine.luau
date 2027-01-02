-- Single cylinder cutaway. Clockwise angles measured from top dead center.
local engineX=-1.14
local crankY=1.43
local rad=.776
local rodLength=2.19
local function faceDisc(n,c,x,y,z,d,th,m) return cyl(n,c,V(th,d,d),V(x,y,z),Z,m) end
local function build()
 set('Four strokes | cutaway',O)
 local X=engineX
 local Y=crankY
 local dark='102D49'
 local sky='26CCF4'
 local steel='B8DAE5'
 local trim='F5AA26'
 box('Cast foot',dark,X,-.126,0,3.54,.339,1.94,M.Metal)
 box('Inset','1F8EA8',X,-.065,.991,3.28,.118,.057)
 box('Barrel',dark,X,4.082,-.406,2.277,2.746,.391)
 box('Liner','153D5A',X,4.09,-.163,1.685,2.59,.15,M.Metal)
 for _,s in {-1,1} do
  box('Shell','255374',X+s*1.026,4.054,0,.332,2.72,.561,M.Metal)
  box('Rail','D8F3F7',X+s*.866,4.069,.363,.078,2.62,.233,M.Metal)
  for j=0,8 do
   box('Fins','5594A9',X+s*1.15,3.138+.223*j,.076,.516,.102,.65,M.Metal)
  end
  box('Web','113653',X+1.14*s,1.467,-.5,.368,2.781,.38,M.Metal,A(0,0,.065*s))
  local col=s==-1 and sky or 'F78243'
  box('Port',col,X+.946*s,5.49,0,1.283,.394,.478,M.Metal)
  box('Port lining',dark,X+.946*s,5.49,.271,1.158,.174,.044)
  box('Clamp',steel,X+1.438*s,5.49,0,.159,.517,.617,M.Metal)
 end
 box('Head','2E5672',X,5.267,.21,2.463,.135,.32)
 box('Plug','FCF0D7',X,5.63,.25,.186,.741,.212)
 for j=1,4 do box('Porcelain','FDFFEB',X,5.66+j*.084,.25,.278,.061,.241) end
 box('Electrode','FFB32F',X,5.292,.453,.093,.364,.129,M.Metal)
 local valves={}
 for j=-1,1,2 do
  local m,g=enter(j==-1 and 'Inlet' or 'Exhaust')
  box('Stem',steel,0,.318,0,.083,.686,.095,M.Metal)
  box('Seat',j==-1 and sky or 'FF833B',0,0,0,.5,.087,.127)
  box('Spring cap',trim,0,.69,0,.319,.092,.177)
  for k=1,4 do box('Spring','A4C9DB',0,.29+k*.072,0,.248,.042,.143,nil,A(0,0,-.181)) end
  valves[j]=m;group=g
 end
 local piston,g=enter('Piston')
 box('Skirt','83ABC5',0,0,0,1.581,.599,.713,M.Metal)
 box('Face','D1E7ED',0,.094,.329,1.592,.314,.087,M.Metal)
 for j=0,1 do box('Compression ring',dark,0,.127+j*.094,.393,1.596,.044,.069) end
 box('Crown',steel,0,.28,0,1.613,.067,.865,M.Metal)
 faceDisc('Wrist',dark,0,-.058,.49,.375,.125)
 faceDisc('Pin',trim,0,-.058,.585,.231,.102)
 group=g
 local charge=box('Charge','FFB620',X,4.6,.043,1.622,.5,.216,M.Neon)
 local crank,g0=enter('Flywheel | rotating')
 faceDisc('Rim','112943',0,0,.19,3.096,.626,M.Metal)
 faceDisc('Brass',trim,0,0,.533,2.998,.13,M.Metal)
 faceDisc('Rim highlight','FFE098',0,0,.62,2.806,.056)
 faceDisc('Well','0C2940',0,0,.663,2.581,.092)
 faceDisc('Blue well','175979',0,0,.716,2.31,.085,M.Metal)
 for i=0,5 do
  local a=i*pi/3
  box('Spoke','4396B3',.738*sin(a),.738*cos(a),.78,.234,1.12,.114,M.Metal,A(0,0,-a))
  faceDisc('Bolt',steel,1.39*sin(a+.522),1.39*cos(a+.522),.671,.091,.053)
 end
 faceDisc('Hub',dark,0,0,.84,.759,.194)
 faceDisc('Axle',steel,0,0,.938,.502,.118)
 faceDisc('Lock',dark,0,0,1.014,.235,.136)
 box('Crank','FF9723',0,.48,.976,.361,.74,.093,M.Metal)
 faceDisc('Big end',dark,0,rad,1.144,.482,.208)
 faceDisc('Bearing','F8DC91',0,rad,1.276,.332,.111)
 faceDisc('Pin',dark,0,rad,1.345,.158,.049)
 faceDisc('Spot outline','660F2D',0,1.39,1.441,.535,.152)
 faceDisc('Spot white','FFFFFF',0,1.39,1.541,.455,.071)
 faceDisc('Spot red','FF1320',0,1.39,1.6,.357,.085)
 faceDisc('Glint','FFF2C6',-.063,1.46,1.653,.075,.034)
 group=g0
 local bar=box('Rod',steel,X,Y,1,.18,1,.13,M.Metal)
 local core=box('Rod inlay','356991',X,Y,1,.13,1,.08)
 local pointer={}
 for i=-1,1,2 do
  pointer[i]=box('Fixed pointer','FFDE26',X+.121*i,Y+1.916,1.7,.397,.115,.141,M.Neon,A(0,0,.726*i))
 end
 local gas={}
 for i=1,25 do
  gas[i]=ball('Flow','7FCFE9',V(.098,.098,.098),V(0,0,0),M.Neon)
 end
 local spark={}
 for i=1,9 do spark[i]=box('Flame','FFCA27',X,5.1,.391,.075,.14,.064,M.Neon) end
 -- At 3600 RPM one revolution lands on each video frame. Integrate the spot
 -- over the full turn for the fast shot to avoid a false frozen marker.
 local sweep={}
 for j=1,36 do
  local alpha=j*pi/18
  sweep[j]=box('Streak','FF3A1C',X+1.39*sin(alpha),Y+1.39*cos(alpha),1.684,.263,.124,.047,M.Neon,A(0,0,-alpha))
 end
 -- Slow the middle of the intake to hear Nico. Never reverse the crank.
 local function turns(t)
  if t<3.55 then return (t*.66)%1 end
  if t<10.22 then return .92+ramp(t,3.56,6.3)*.08-1 end
  if t<12.65 then return 0 end
  if t<17.47 then return .5*((t-12.65)/4.82)^.82 end
  if t<19.95 then return .5+.5*(t-17.47)/2.48 end
  if t<27.65 then return 1+.118*(t-19.95)/7.7 end
  if t<31.19 then return 1.118+.382*(t-27.65)/3.54 end
  if t<33.6 then return 1.5+.5*(t-31.19)/2.41 end
  -- Freeze the teaching model on the second crossing.
  if t<41.35 then return 2 end
  return 2+math.clamp(t-41.35,0,1)*60
 end
 return function(t)
  local n=turns(t)
  local a=n*2*pi
  local rush=t>=41.35 and t<42.35
  for _,r in sweep do r.Transparency=if rush then .14 else 1 end
  local spin=a
  crank:PivotTo(C(O+V(X,Y,0))*A(0,0,-spin))
  local dx=rad*sin(spin)
  local by=Y+rad*cos(spin)
  local py=by+sqrt(rodLength^2-dx^2)
  piston:PivotTo(C(O+V(X,py+.058,0)))
  local b=O+V(X+dx,by,1.119)
  local p=O+V(X,py,.489)
  rod(bar,b,p,.249,.165)
  rod(core,b+V(0,0,.095),p+V(0,0,.095),.084,.059)
  local power=t>=12.65 and t<17.47
  local exhaust=t>=17.47 and t<19.95
  local inlet=t>=19.95 and t<31.19
  local press=t>=31.19 and t<33.6
  local top=py+.37
  charge.Size=V(1.61,math.max(.035,5.218-top),.244)
  charge.CFrame=C(O+V(X,(top+5.218)/2,.135))
  charge.Color=hex(if power or rush then 'FF9515' elseif exhaust then 'AFB5CA' elseif press then '4ADFC5' else '2ECAFA')
  charge.Transparency=if power or rush then .13+.163*sin(t*13) elseif exhaust then .54 elseif inlet or press then .41 else .72
  for j=-1,1,2 do
   local lift=if j==-1 and inlet then sin((n-1)*pi*2) elseif j==1 and exhaust then sin((n-.5)*pi*2) else 0
   valves[j]:PivotTo(C(O+V(X+.488*j,5.213-.235*lift,.473)))
  end
  for j,q in gas do
   local u=(j/25+t*.911)%1
   local u2=math.min(1,u*1.67)
   local d=math.max(0,(u-.6)*2.5)
   local px=if exhaust then X+.43+u2*2.65 else X-2.36+u2*1.91+d*.41
   local yy=if exhaust then 5.46+.221*sin(13*j)*u+.68*u^3 else 5.48-d*(5.38-top)+.066*sin(j*5)
   if power or rush then
    px=X+.681*sin(j*14.17+t)
    yy=top+.062+(5.13-top)*u
   end
   q.CFrame=C(O+V(px,yy,.66))
   local sz=if exhaust then .091+.301*u elseif power or rush then .106+.072*sin(j+t) else .089
   q.Size=V(sz,sz,sz)
   q.Color=hex(if exhaust then 'CFDDE8' elseif power or rush then 'FFEE83' else '8AFBFF')
   q.Transparency=if exhaust then .34+.56*u elseif power or inlet or rush then .08 else 1
  end
  local blast=win(t,12.64,12.68,12.79,13.18)
  for j,q in spark do
   local x=j*2*pi/9
   q.CFrame=C(O+V(X+.512*sin(x)*blast,5.079+.499*cos(x)*blast,.797))*A(0,0,-x)
   q.Size=V(.077,.424*blast+.01,.058)
   q.Transparency=1-blast
  end
  return n,py,V(X+1.39*sin(spin),Y+1.39*cos(spin),1.625),V(X,Y+1.8,1.71)
 end
end
local motor=build()
task.wait()
