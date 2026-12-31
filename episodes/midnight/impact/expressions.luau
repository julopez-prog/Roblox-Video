-- Flat art, authored at the same resolution as the native face cards.
 if table.find({'UwU','KO','Starlit','Gulp','Sob','Glare','Gasp','Focus','Wink','Tiny','Dizzy','Guilty','Rage','Proud','Sus'},look) then
  if id==1 then
   for i=1,11 do mark(103+(i*17)%76,220+(i*41)%116,28+(i*23)%32,19+i%6*7,'80432D',-31) end
   for i=1,5 do mark(431+(i*41)%59,300+i%4*21,22+i%3*6,14,'934D23',18) end
  end
  for _,s in {-1,1} do
   local x=300+118*s
   if look=='KO' then
    for _,a in {-44,44} do mark(x,199,156,37,ink,a) end
   elseif look=='UwU' or look=='Wink' and s==1 or look=='Proud' then
    for j=-3,3 do mark(x+j*18,198+(look=='Proud' and -1 or 1)*(23-j*j*3.8),34,24,ink,-j*13) end
    mark(x,278,100,33,'F47579',s*6)
   elseif look=='Dizzy' then
    for j=1,32 do local a=j*.4;mark(x+2*j*cos(a),203+2*j*sin(a),25,24,ink) end
   elseif look=='Sus' or look=='Glare' or look=='Focus' then
    mark(x,207,149,78,ink);mark(x,204,129,57,white)
    mark(x+(look=='Sus' and 36 or -s*12),206,36,56,ink)
    mark(x,165+(look=='Sus' and s*18 or 0),182,35,ink,look=='Sus' and 8 or -s*19)
   else
    local h=look=='Tiny' and 74 or 159
    mark(x,196,166,h+19,ink);mark(x,196,139,h-4,white)
    if look=='Starlit' then
     mark(x,196,117,138,ink)
     for _,r in {0,45} do mark(x,196,62,62,gold,r,.04) end
     mark(x-21,164,20,20,white)
    else
     local dx=look=='Guilty' and 35 or look=='Gulp' and 20 or -s*13
     local y=look=='Gulp' and 155 or 203
     local k=look=='Gasp' and 28 or look=='Sob' and 98 or 51
     mark(x+dx,y,k,k,ink)
     if look=='Sob' then
      mark(x-18,185,33,33,white);mark(x+24,225,21,21,white)
      mark(x+14*s,302,44,109,'68D8FF');mark(x+34*s,361,46,23,'68D8FF')
     end
    end
    if id~=1 or s==-1 then mark(x,83,129,23,ink,look=='Rage' and -s*25 or s*18) end
   end
   if look=='UwU' or look=='Wink' then
    for j=-1,1 do mark(x+j*21,269,9,35,'E25472',23) end
   elseif look=='Guilty' or look=='Gulp' or look=='KO' then
    mark(x,296,66,15,'84422E',s*12)
   end
  end
  if look=='UwU' or look=='Starlit' then
   if id==1 then
   for i=1,11 do mark(103+(i*17)%76,220+(i*41)%116,28+(i*23)%32,19+i%6*7,'80432D',-31) end
   for i=1,5 do mark(431+(i*41)%59,300+i%4*21,22+i%3*6,14,'934D23',18) end
  end
  for _,s in {-1,1} do for j=-3,3 do mark(300+36*s+12*j,350-3*j*j,22,19,ink,-j*12) end end
  elseif look=='KO' then
   mark(300,343,175,26,ink,5);mark(340,375,71,80,'ED6683',6);mark(348,365,6,39,'9A1E4D',6)
  elseif look=='Gasp' or look=='Gulp' or look=='Sob' then
   mark(300,365,look=='Gulp' and 68 or 154,look=='Gulp' and 65 or 126,ink)
   if look~='Gulp' then mark(300,396,89,39,'FD7991') end
  elseif look=='Rage' or look=='Guilty' or look=='Wink' or look=='Proud' then
   mark(300,354,225,91,ink,-6,.4);mark(300,350,198,62,white,-6,.32)
   for j=-2,2 do mark(300+31*j,350-j*3,4,56,'8E7886',-6) end
  else mark(309,343,134,23,ink,look=='Sus' and 12 or 0) end
  if id==3 then mark(247,299,143,46,'4E2B25',-14);mark(353,299,143,46,'4E2B25',14) end
  return g
 end
