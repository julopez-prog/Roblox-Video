 -- Replacement ink on the same 600 x 480 face surface as the original rig.
 if table.find({'Ash','Sputter','Blink','Crispy','Fuming','Dazed','AshKO'},look) then
  mark(300,239,586,464,'2A242F',0,.24)
  for j=1,17 do
   mark(300+252*cos(j*1.47),238+191*sin(j*1.47),56+(j%4)*8,42+j%5*7,j%2==1 and '39303A' or '171723',j*22)
  end
  for _,s in {-1,1} do
   local x=300+120*s
   mark(x,190,212,202,'615563')
   mark(x,190,192,182,'201D27')
   local shut=look=='Blink'
   local h=shut and 11 or look=='Fuming' and 93 or look=='Dazed' and 46 or look=='Crispy' and (95+43*s) or 159
   local tilt=look=='Fuming' and -s*23 or look=='Dazed' and s*11 or 0
   if look=='AshKO' then
    for _,a in {-44,44} do mark(x,193,163,34,white,a) end
   else
    mark(x,192,157,h,white,tilt)
    if not shut then
     mark(x+(look=='Dazed' and 24 or -9*s),look=='Fuming' and 209 or 196,look=='Ash' and 17 or 31,math.min(h-4,44),ink)
    end
   end
   mark(x+84*s,298,29,9,'FFA946',-28)
  end
  mark(300,191,51,16,'675D66',7)
  mark(470,234,64,7,'D1C7D8',52);mark(478,272,35,8,white,-47)
  if look=='Dazed' then
   mark(303,349,211,64,ink,-14);mark(310,334,186,33,'FFE9CE',-14)
  elseif look=='Fuming' then
   mark(299,353,225,132,'0B0912');mark(299,320,186,34,white);mark(305,390,137,42,'EA4660')
  elseif look=='Crispy' then mark(296,348,165,25,white,8)
  else
   mark(310,357,look=='Sputter' and 62 or 132,103,'090712')
   mark(312,389,look=='Sputter' and 49 or 88,31,'CA526B')
  end
  return g
 elseif table.find({'Pucker','Rattle','Delight','Bawl','Doubt'},look) then
  for _,s in {-1,1} do
   local x=300+120*s
   if look=='Delight' or look=='Bawl' then
    for j=-1,1 do mark(x+48*j,183+29*j*j,81,27,ink,44*j) end
    if look=='Bawl' then mark(x+40*s,240,47,156,'56CEFF',-5*s);mark(x+33*s,233,10,117,'ABF8FF',-5*s) end
   else
    local d=look=='Doubt' and s*44 or 0
    mark(x,198,160,151+d,ink);mark(x,198,137,129+d,white)
    mark(x+(look=='Doubt' and -31 or -s*8),198,look=='Rattle' and 17 or 51,look=='Rattle' and 18 or 68,ink)
    mark(x,101-d*.6,141,21,ink,s*(look=='Pucker' and -20 or 12))
   end
   if look=='Pucker' or look=='Delight' then mark(x+53*s,280,101,42,'FF8990',s*7) end
  end
  if look=='Pucker' then
   for _,d in {-1,1} do mark(300,328+d*17,74,22,ink,-d*24) end
  elseif look=='Doubt' then mark(305,334,126,25,ink,11)
  elseif look=='Rattle' then
   for j=-4,4 do mark(300+24*j,334+(j%2)*8,41,21,ink,j%2==0 and 32 or -32) end
  else
   mark(300,343,205,135,ink);mark(300,310,166,41,white);mark(302,376,142,50,'FE6075')
  end
  return g
 end
