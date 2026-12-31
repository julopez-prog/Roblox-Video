-- Every time is absolute to the narration. Animate in a separate, reversible set.
local cam=workspace.CurrentCamera
local function camera(x,y,z,ax,ay,az,fov,roll)
 cam.CameraType=Enum.CameraType.Scriptable;cam.Focus=at(ax,ay,az)
 cam.FieldOfView=fov or 59
 cam.CFrame=CFrame.lookAt(at(x,y,z).Position,cam.Focus.Position)*rot(0,0,roll or 0)
end
local function hop(t,a,b,h)
 local u=math.clamp((t-a)/(b-a),0,1);return h*4*u*(1-u)
end
local function point(m,cf,col,range)
 local o=part(m,'Fill',cf,.14,.14,.14,col);o.Transparency=1
 local p=Instance.new("PointLight");p.Range=range;p.Color=RGB(col);p.Brightness=0;p.Shadows=false;p.Parent=o;return p
end
local function shape(m,b,n,w,h,d,c) return part(m,n,b,w,h,d,c) end
local function room(x,title,w,col,skirt,ground)
 local m=model(title)
 box(m,'Floor',x,-.17,0,w+7,.34,58,ground,Enum.Material.WoodPlanks)
 box(m,'Back wall',x,8,-9,w,16,.4,col)
 box(m,'Wainscot',x,2.22,-8.74,w,4.44,.28,skirt)
 box(m,'Rail',x,4.45,-8.56,w,.18,.25,cream)
 for _,s in {-1,1} do
  local dx=x+s*w/2
  box(m,'Side',dx,8,7,.34,16,32,col)
  box(m,'Panel',dx,2,6,.54,4.35,31,skirt)
  for j=0,4 do pane(m,at(dx-s*.26,7,-5+j*5)*rot(0,-s*90,0),4.28,8,'97DCFF') end
 end
 return m
end
local actors={kid,eric,seller}
local function newcast(id,name,skin,coat,legs,hair)
 local a=actor(id,name,skin,coat,legs,hair,{'Smirk','Cheer','Yell','Oops','Accuse','Oh'})
 table.insert(actors,a);return a
end
local function clean(m,names)
 for _,p in m:GetChildren() do if table.find(names,p.Name) then p:Destroy() end end
end
local function extra(a,id,looks)
 for _,n in looks do if not a.cards[n] then a.cards[n]=card(a.head,id,n) end end
end
extra(kid,1,{'Accuse','Smirk'})
kid.cards.Clean=card(kid.head,0,'Smirk');kid.cards.Surprise=card(kid.head,0,'Yell')
extra(eric,2,{'Oops','Yell','Oh'});extra(seller,3,{'Oops','Yell'})
local function blazer(a,col)
 clean(a.torso,{'Patch','Zip','Vest','Apron','Hood','Cord','Staff','Apron strap'})
 box(a.torso,'Dress shirt',0,.32,.508,.83,1.24,.05,cream)
 box(a.torso,'Tie',0,.12,.564,.242,1.12,.07,col)
 part(a.torso,'Knot',at(0,.66,.562)*rot(0,0,45),.295,.295,.09,col)
 for _,s in {-1,1} do part(a.torso,'Lapel',at(s*.451,.49,.577)*rot(0,0,s*-23),.26,1.12,.076,'304266') end
 box(a.torso,'Pin',.72,.28,.58,.23,.21,.09,gold)
 clean(a.head,{'Cup','Band','Ear defender','Headband'})
end
local function playActor(a,x,y,z,yaw,lean,turn,pitch,rl,ll,face,step,ra,la)
 pose(a,at(x,y,z),yaw,lean,turn,pitch,ra or -12,rl,la or -15,ll,face,step or 0)
end
local function showBurst(id,...)
 local b=burst(...);b.show=id
end
local function report(t)
 local screen=cam.ViewportSize
 local n,largest=0,0
 for _,a in actors do
  local pos,visible=cam:WorldToViewportPoint(a.head:GetPivot().Position)
  local h=(a.headSize or 1.42)/(pos.Z*2*math.tan(rad(cam.FieldOfView*.5)))
  local x=(pos.X-screen.X*.5)/(screen.Y*9/16)+.5
  if visible and h>.018 and x>h*8/9 and x<1-h*8/9 then n+=1;largest=math.max(largest,h) end
 end
 return table.concat({t,cam.FieldOfView,cam.CFrame.Y-O.Y,n,largest},',')
end
local function clock(t)
 for _,h in hands do
  h[1].CFrame=h[2]*rot(0,0,(h[3]==1 and .6 or 6)*(1-smooth(t,62.15,63.25)))*C(0,h[4]*.5-.16,0)
 end
end
local function resetCast()
 for _,a in actors do for _,m in a.model:GetChildren() do if m:IsA('Model') then m:PivotTo(at(0,-80,0)) end end end
 tucked:PivotTo(at(0,-50,0));paddle:PivotTo(at(0,-50,0))
 for _,p in smoke do p.Transparency=1 end
end
local function normalDay()
 L.ClockTime=12.4;L.OutdoorAmbient=RGB('9794A0');L.Ambient=RGB('787486')
end
local film={}
