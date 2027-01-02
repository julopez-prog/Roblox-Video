-- Finger insert at the handshake, plug handoff and payoff. One wrist leads each move.
local function insert()
 set('Bench inserts',O)
 box('Bracket','234771',-3.482,3.545,1.85,1.894,.122,1.58)
 box('Shelf strut','1E5178',-4.054,1.64,2.48,.135,3.8,.139)
 local hand,back=enter('Nico | reach')
 box('Cuff','B4F722',1.221,.114,0,.31,.73,.768)
 box('Sleeve','1753B4',2.22,.114,0,1.87,.736,.76)
 box('Palm','F7AE66',.806,.091,0,.65,.683,.653)
 box('Finger','F7AE66',.261,.026,0,.633,.214,.262)
 dot('Fingertip','F7AE66',-.046,.024,0,.234,.222,.256)
 dot('Thumb','F7AE66',.653,.214,.269,.311,.32,.288)
 group=back
 local burst={}
 for i=1,84 do
  local c=box('Celebration',({'FFAC12','FF304C','1CCCE5','92F941','FEF3C9'})[i%5+1],0,0,0,.127,.308,.06)
  c.CastShadow=false
  burst[i]={c,rnd(-6,6),rnd(0,.65),rnd(1.7,4.3),rnd(7,11)}
 end
 return function(t)
  local a=win(t,6.79,7.26,7.53,7.77)
  local b=win(t,26.72,27.17,27.25,27.81)
  local c=win(t,28.4,28.97,29.16,29.65)
  local target=C(O+V(19,-22,0))
  if a>0 then target=C(O+V(-.019+4*(1-a),1.634+.026*sin(t*35),.513))*A(0,-.28,.37)
  elseif b+c>0 then target=C(O+V(-2.707+1.41*(1-b-c),.202+6.1*(1-b-c),.216))*A(.22,.31,.971) end
  hand:PivotTo(target)
  for i,v in burst do
   local age=t-40.52-v[3]
   if age<0 or age>2.8 then v[1].Transparency=1 else
    v[1].Transparency=ramp(age,1.6,2.6)
    v[1].CFrame=C(O+V(v[2]+sin(i+age*3),4+age*(v[5]-4.5*age),-v[4]))*A(4*age,i,age*7+i)
   end
  end
 end
end
local gestures=insert()
