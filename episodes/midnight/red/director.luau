-- Initialize parked props at their own sets, including when a saved copy is imported.
film.space(29.4)
normalDay()
film.school(10.2)
film.office(20.1)
film.street(43.5)
film.rewindTown(0)
normalDay()
resetCast()
-- Playback seconds, first and last source time. Hard changes happen on the ends of lines.
local edit={
 {0,2.2,0,5.63},{2.2,3.5,8.5,11.633},{3.5,4.27,11.65,14.495},
 {4.27,5.17,15.49,17.24},{5.17,6.39,17.24,18.895},{6.39,6.8,18.895,19.48},
 {6.8,8.73,19.54,25.56},{8.73,11.8,25.62,32.99},{11.8,12.94,33.1,36.56},
 {12.94,14.62,36.62,41.28},{14.62,15.36,43.39,47.19},
 {15.36,16.63,47.2,49.89},{16.63,17.73,49.89,51.55},{17.73,19.43,51.55,54.58},
 {19.43,20.11,54.73,57.07},{20.11,21.06,57.11,59.17},{21.06,22.96,59.19,61.79},
 {22.96,23.61,61.8,63.42},{23.61,24.53,63.42,64.91},{24.53,25.25,64.91,66.01},
 {25.25,25.99,66.01,67.37},{25.99,27.01,67.37,68.99}
}
local function retime(v)
 for _,r in edit do if v<r[2] then return r[3]+(v-r[1])*(r[4]-r[3])/(r[2]-r[1]) end end
 return 68.99
end
local function cutIn(a,k,tilt)
 if k==0 then return end
 local p=a.head:GetPivot().Position
 local target=p+V(0,-.24,0)
 local v=p+V(tilt,.57,3.71)
 cam.CFrame=cam.CFrame:Lerp(CFrame.lookAt(v,target),k)
 cam.Focus=cam.Focus:Lerp(C(target),k)
end
local function frame(v)
 local t=retime(v)
 film.mask=nil
 film.rewindTown(t)
 normalDay();resetCast()
 if t<8.5 then opening(t)
 else
  if t<65.92 then clock(t) end
  if t<19.5 then film.school(t)
  elseif t<25.6 or (t>=33 and t<36.6) or (t>=54.6 and t<57.1) then film.office(t)
  elseif t>=61.8 then film.finale(t)
  elseif (t>=36.6 and t<41.3) or (t>=42.83 and t<47.2) then film.street(t)
  else film.space(t) end
 end
 film.people(t)
 if t<8.5 then
  cutIn(kid,1-smooth(v,.38,.76),.12)
 elseif t<11.64 then
  local u=(t-8.5)/3.14
  camera(142-1.24+2.78*u,11.98-1.68*u,28.63-5.46*u,142,5.48,-1,59,-1+1.84*u)
 elseif t>14.51 and t<19.5 then
  cutIn(eric,1-smooth(v,4.805,5.135),-.84)
  cutIn(kid,smooth(v,6.39,6.63),.56)
 elseif t>33 and t<36.6 then
  local head=kid.head:GetPivot()
  kid.head:PivotTo(head*rot(0,-17*(1-smooth(v,12.28,12.62)),0))
  cutIn(kid,1-smooth(v,12.28,12.62),1.54)
 end
 local s=report(v)
 local z=0
 if film.mask then
  local q,inView=cam:WorldToViewportPoint(film.mask)
  if inView then z=10.64/(2*q.Z*math.tan(rad(cam.FieldOfView*.5))) end
 end
 return s..','..z
end
return {frame=frame}
