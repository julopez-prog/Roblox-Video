-- Custom cards for held, readable emotional changes. The lens and soot layers are already drawn.
 if look=='Side' or look=='Dead' or look=='Grin' then
  local dead=look=='Dead'
  for _,s in {-1,1} do
   local x=300+118*s
   if dead then
    mark(x,198,123,33,ink,0)
    mark(x+5,222,42,34,ink,0)
   else
    mark(x,200,152,135,ink)
    mark(x,200,130,113,white)
    mark(x+(look=='Grin' and -s*21 or 30),210,57,78,ink)
    mark(x+18,187,15,18,white)
   end
   if id~=1 or s==-1 then mark(x,102+(s+1)*7,141,26,ink,dead and -1 or s*18) end
   if id==1 then mark(x,285,60,24,'8E4230',-15) end
  end
  if look=='Grin' then
   mark(300,351,260,119,ink,-4,.38)
   mark(300,341,229,68,white,-4,.29)
   for j=-2,2 do mark(300+j*36,340-3*j,4,55,'8A7C87',-5) end
  elseif dead then mark(300,352,143,20,ink,-2)
  else mark(300,351,134,65,ink,7,.4);mark(303,365,69,21,'FF7593',6) end
  if id==3 then
   mark(237,306,172,60,'4E2B25',-16);mark(363,306,172,60,'4E2B25',16)
  end
  return g
 end
