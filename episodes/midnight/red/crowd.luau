-- Neighbors reappear at the party, the evacuation and the tower. The first six also fill the desks.
do
local neighbors={}
local colors={
 {'8186F3','603728','FFCA73'}, {'0D958F','241932','D48750'},
 {'F1783D','C6873F','FFBB58'}, {'EB5487','341F23','EEA059'},
 {'248DD1','971D29','C87536'}, {'F6AC28','4A241F','FCCE81'},
 {'A765D6','321E2D','CB7744'}, {'60AE4F','603214','FFD079'},
 {'134D82','C89745','F0B16B'}, {'BD376A','42232C','DB834D'} }
for j,style in colors do
 local a=actor(2,('Neighbor %02d'):format(j),style[3],style[1],j%2==1 and '293154' or '49355C',style[2],{'Smirk','Cheer','Oops'})
 a.model=cast:FindFirstChild(('Neighbor %02d'):format(j))
 clean(a.head,{'Cup','Band','Ear defender','Headband'})
 clean(a.torso,{'Patch','Zip','Vest'})
 box(a.torso,'Trim',0,.3,.53,2.02,.34,.075,j%3==0 and gold or cream)
 if j%3==0 then
  ball(a.head,'Bun',at(0,1.05,-.36),1.18,style[2])
 elseif j%3==1 then
  box(a.head,'Band',0,.86,.09,1.99,.28,1.76,style[1])
  box(a.head,'Visor',0,.78,.99,1.89,.096,.59,style[1])
 else
  for _,s in {-1,1} do box(a.head,'Locks',s*.89,-.18,-.47,.27,1.96,.98,style[2]) end
 end
 table.insert(actors,a);table.insert(neighbors,a)
end
local stands={{-6.74,-8.21},{6.92,-8.44},{-2.28,-10.1},{2.31,-10.44},{-4.43,-15.6},{4.78,-15.4},{0,-16.3},{7.5,-21.4},{-7.29,-20.93},{.36,-22}}
function film.people(t)
 local class=t>=8.5 and t<11.64
 local street=t<8.5 or (t>=14.51 and t<19.5) or (t>=36.6 and t<41.3) or t>=61.8
 if not class and not street then return end
 for i,a in neighbors do
  local side=i%2==1 and -1 or 1
  local d=(i%3)*.042
  if class and i<=6 then
   local row=math.floor((i-1)/2)
   local j=hop(t,9.31+d,9.99+d,.43)+hop(t,10.81+d,11.43+d,.5)
   local yes=smooth(t,9.33+d,9.65+d)
   local z=.13+row*4.38
   local x=142+side*(6.33-row*.73)
   playActor(a,x,j,z,-side*(14+row*5),side*4*yes,-side*8,-8-13*yes,-11-109*yes,12+119*yes,yes>.31 and 'Cheer' or 'Smirk',5*j,-17,-21)
  elseif street then
   local x,z=unpack(stands[i])
   if t>36.59 and t<41.3 and side<0 then x=x+12.22;z=z-9.73 end
   local flash=(t<8.5 and 6.68 or t<19.5 and 18.78 or t<41.3 and 39.17 or 65.94)
   local u=smooth(t,flash+d,flash+.21+d)
   local panic=t>36.59 and t<41.3
   local alarm=(t<5.55 or (t>18.8+d and t<19.5) or (panic and u<.5) or t>65.96+d)
   local look=panic and -28*u or -side*(7+9*u)
   local jump=hop(t,flash+d,flash+.74+d,.67)+hop(t,flash+.83+d,flash+1.46+d,.46)
   local joy=(t<5.6 and .12 or (.39+.58*u))
   if t>61.8 and t<65.9 then joy=.84 end
   local tilt=sin(t*3+i)*3
   playActor(a,x,jump,z,-side*11,tilt,look,-8-21*u,-13-109*joy,9+((i%3==0 and 42 or 115)*joy),alarm and 'Oops' or joy>.64 and 'Cheer' or 'Smirk',12*jump)
  end
 end
end
end
