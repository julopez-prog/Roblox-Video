-- The hook is time compressed. The two sides of the cut use an independent replay clock.
local function head(t)
 if t<10 then return 3-6.5*ramp(t,.49,1.22)+6.5*ramp(t,8.77,9.91) end
 if t>=44.70 then return 3 end
 if t>=41.00 then return -3.5 end
 return 3+3*ramp(t,10,11.93)-12*ramp(t,27.60,31.7)
end
local function discharge(t) return sat(head(t)/6)^1.5 end
local function wet(t,r)
 return ramp(head(t-.44*sat((36-r)/22)),-.12,1.35)
end
local function profile(t,r,h)
 local w=wet(t,r)
 if r>37 then return h-1.45*(36/r)^3*w end
 local y=r<=14.1 and -85 or -28*(sat((36-r)/22))^2
 return mix(y,elev(r),w)
end
local foamPool={}
for i=1,245 do
 local r=rnd(.09,.43)
 local q=ball('Crest spray',i%4==1 and '99EBFF' or 'E8FFFE',V(r,r,r),V(0,0,0))
 foamPool[i]={q,rnd(0,1),rnd(0,6.283),rnd(0,1)}
end
local prevHeight
local function animateLake(t)
 local h=head(t)
 local a=(t-8.12)*.054
 truck:PivotTo(C(O+V(455*sin(a),0,349-455*cos(a)))*A(0,-a,0))
 if prevHeight~=h or t<2 or t>42 then
  prevHeight=h
  for j,r in radii do
   local w=r<=37 and wet(t,r) or 1
   local bed=hex('182438'):Lerp(hex('F8DFC0'),sat((r-14)/22)^.55)
   local y=profile(t,r,h)
   for i,cell in bases[j] do
    local c=cell[1]
    local v=cell[2]
    if r<=37 then
     local d=bed:Lerp(hex('1C2433'),(i%5==0 and .17 or 0)+abs(v)*.13)
     if r>=35 then d=hex('FFCE38') end
     mesh:SetColor(cols[j][i],d:Lerp(c,w))
    end
    mesh:SetPosition(rings[j][i],V(math.max(0,r)*cell[3],y+w*(v+.17*sin(t*3+r*.56+i*.47)),math.max(0,r)*cell[4]))
   end
  end
 end
 for i,item in flow do
  local q,b,seed,w,len,speed,r=unpack(item)
  if i<=580 then
   local u=(seed+t*speed*.425)%1
   local function loc(v)
    local radius=v<.55 and sqrt(36^2+((.55-v)/.55)*1260) or 14+22*math.exp(-((v-.55)*5+(v-.55)^2*15)/1.9)
    return O+pol(radius,b+.008*sin(b*12+v*2),profile(t,radius,h)+.39+.27*sin(b*15+v*8)),radius
   end
   local f,r0=loc(u);local c=loc(u+.012*len)
   rod(q,f,c,w*(1-.5*u),w*.72)
   q.Transparency=1-.86*wet(t,r0)*math.min(sat(u*6),1-sat((u-.78)*4.65))
  else
   local g=.5+.5*sin(13*seed+speed*t*3.2)
   q.Size=V(len*g+.04,.09,w);q.CFrame=C(O+pol(r-sin(t*.75+seed),b,profile(t,r,h)+.25+.18*g))*A(0,.24*sin(b),0)
   q.Transparency=1-.72*g
  end
 end
 for _,row in foamPool do
  local q,u,a,d=row[1],(t*1.58+row[2])%1,row[3],row[4]
  local r=36-u*(3+8*d)
  q.Position=O+pol(r,a+.014*u,profile(t,r,h)+(.7+d*2.8)*4*u*(1-u))
  q.Transparency=1-wet(t,r)*(1-u)*.83
 end
 pontoon(t,h)
end
