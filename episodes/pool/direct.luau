set('Pirate payday',O)
local chest,saved=enter('Treasure box')
box('Coffer','852E16',0,0,0,1.71,.81,.948,M.Wood)
for _,s in {-1,1} do box('Bands','FFBD24',s*.58,0,0,.138,.857,1.017,M.Metal) end
box('Lock','FFF278',0,.17,.52,.33,.29,.08)
group=saved
local lid=enter('Lid')
box('Lid','AE4C19',0,.11,.49,1.76,.284,1.033,M.Wood)
box('Trim','FFC638',0,.017,.49,1.795,.081,1.071)
group=saved
local net=enter('Skimmer')
box('Stick','F0BB78',0,-.37,0,.061,.861,.081)
for i=1,14 do
 local a=i*2*pi/14
 box('Hoop','E93D37',.258*cos(a),.209+.25*sin(a),0,.044,.145,.05,nil,A(0,0,a))
end
for i=-2,2 do box('Web','A7EEFB',i*.071,.209,0,.018,.39,.023) end
group=saved
local function payout(t)
 local v=win(t,2.31,2.81,4.86,5.39)
 local pay=ramp(t,40.82,41.52)
 local pull=ramp(t,41.96,42.59)
 local tuck=ramp(t,42.63,42.96)
 local cx,cy,cz=-3.43,3.988,1.989
 chest:PivotTo(C(O+V(cx,cy,cz)))
 local open=win(t,41.04,41.55,42.76,42.99)
 lid:PivotTo(C(O+V(cx,cy+.411,cz-.46))*A(-1.64*open,0,0))
 for j,m in bills do
  local d=j-3
  local pos=V(-9.4,3.7,2.7):Lerp(V(-.80+.63*d,4.39-.112*d*d,2.19-.055*abs(d)),v)
  if t>40 then
   pos=V(8.23,4.2,2.72):Lerp(V(1.417+.515*d,4.227-d*d*.08,2.11-d*.062),pay)
   pos=pos:Lerp(V(cx+d*.118,5.086+.082*sin(j),cz),pull):Lerp(V(cx,cy-.057,cz),tuck)
  end
  m:PivotTo(C(O+pos)*A(-1.4*tuck,0,-.22*d*(v+pay-pull)+.084*sin(t*8+j)))
 end
 local fling=ramp(t,43.39,44.47)
 net:PivotTo(C(O+V(-3.4+4.93*fling,4.45+sin(fling*pi)*1.09+.5*fling,2.19))*A(0,0,-.65+fling*6.76))
end
-- A segment stores look centre, visible vertical span, yaw and elevation at both ends.
local shots={
 {0,2.25, -.82,1.794,4.49,-.24,.058, -.23,2.94,17.8,.065,.128},
 {2.25,5.42, -1.04,4.73,12.47,-.21,.045, .29,4.59,14.61,.11,.035},
 {5.42,6.42, .579,4.47,7.6,.095,.017, .512,4.62,6.44,-.08,.08},
 {6.42,7.71, -.81,1.66,5.66,.225,.09, -.407,1.41,5.044,-.04,.05},
 {7.71,11.22,-1.14,1.38,15.44,-.42,.53,0,2.22,18.93,.11,.31},
 {11.22,13.51, -1.75,5.01,10.99,-.14,.04, 0,3.68,19.34,0,.092},
 {13.51,17.1,0,3.68,19.34,0,.092,0,3.68,19.34,0,.092},
 {17.1,19.51,0,3.19,9.7,.08,.09,-.732,3.29,6.002,-.103,.013},
 {19.51,21.24,0,1.93,11.85,-.154,.01,0,1.61,9.5,.082,.021},
 {21.24,24.72,0,2.94,18.5,.11,.122,0,3.24,18.66,-.13,.134},
 {24.72,26.75,-.34,5.31,11.28,-.1,.02,.56,5.182,11.01,.12,.069},
 {26.75,29.63,-2.263,.671,6.43,-.18,.463,-2.811,.317,4.45,.13,.56},
 {29.63,30,-2.811,.317,4.45,.13,.56,0,3.49,18.96,0,.092},
 {30,40.96,0,3.49,18.96,0,.092,0,3.49,18.96,0,.092},
 {40.96,41.92, .05,4.914,13.8,.104,.123,-.03,4.75,13.42,.037,.099},
 {41.92,43.39,-.03,4.75,13.42,.037,.099,-1.336,4.704,10.683,-.016,.074},
 {43.39,44.38,-1.336,4.704,10.683,-.016,.074,.08,4.98,13.75,.065,.086},
 {44.38,45,.08,4.98,13.75,.065,.086,.203,5.1,12.883,.064,.096}
}
local cam=workspace.CurrentCamera
local function frame(t)
 t=math.clamp(t,0,44.99999)
 runRae(t);runNico(t)
 local lift,water,h,y,q=flood(t)
 payout(t);gestures(t)
 for j,g in flags do g[1].CFrame=g[2]*A(.19*sin(t*2+j),0,.12*sin(t*3+j*.79)) end
 local s=shots[1]
 for _,r in shots do if t>=r[1] then s=r end end
 local alpha=ramp(t,s[1],s[2])
 local function at(i) return mix(s[i],s[i+5],alpha) end
 local target=O+V(at(3),at(4),0)
 local fov=33
 local D=.5*at(5)/math.tan(math.rad(fov*.5))
 local cf=C(target)*A(0,at(6),0)*A(-at(7),0,0)*C(0,0,D)
 cam.CameraType=Enum.CameraType.Scriptable;cam.FieldOfView=fov
 cam.CFrame=cf;cam.Focus=C(target)
 local function screen(v)
  local p=cf:PointToObjectSpace(O+v)
  return .5+p.X*D/(-p.Z*at(5)*.5625),.5-p.Y*D/(-p.Z*at(5))
 end
 local a,b=screen(V(mastX-.52,5.03,0))
 local x,z=screen(V(-2.71,.114,.91))
 return string.format('%.5f,%.5f,%.5f,%.5f,%.4f,%.4f,%.4f,%.4f,%.4f,%.4f',a,b,x,z,lift,water,h,y,q,at(5))
end
return {frame=frame}
