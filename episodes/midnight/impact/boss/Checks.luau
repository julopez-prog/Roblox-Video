-- Edit-mode smoke test. No Players, uploads, remote firing or game start required.
return function()
 local motion=require(script.Parent.Motion)
 local pool=require(script.Parent.Pool)
 assert(type(require(script.Parent.Server).enter)=="function")
 assert(type(require(script.Parent.Client).start)=="function")
 local y,_,_,duck=motion.pose(0)
 assert(y==22 and math.abs(20*math.log10(duck)+12)<1e-5)
 assert(math.abs(motion.pose(.165)-19.25)<.001)
 assert(motion.pose(.25)==0 and motion.pose(.2949)==0)
 assert(motion.pose(.34)>0 and motion.pose(1.2)==0)
 for i=0,72 do
  local t=i/60
  assert(motion.offset(t,true)==CFrame.identity)
  if t<.25 or t>=.85 then assert(motion.offset(t,false)==CFrame.identity) end
 end
 local tmp=Instance.new("Folder")
 local v=pool.new(tmp)
 local count=#tmp:GetDescendants()
 for cycle=1,2 do
  for i=0,72 do
   local _,cue,wave=motion.pose(i/60)
   v:draw(CFrame.identity,i/60,cue,wave,false)
   if i==15 then v:burst() end
  end
  v:reset()
  assert(#tmp:GetDescendants()==count)
  for _,p in tmp:GetChildren() do assert(p.Transparency==1) end
 end
 tmp:Destroy()
 return "Passed: timing, duck, offset, reduced motion, pool reset x2, instances "..count
end
