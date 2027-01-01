"""Play the assembled film in a visible Windows Studio edit viewport.
Run from this folder with the film already loaded. Only the local computer plays the audio.
"""

import time, json, winsound
import soundfile as sf
from record import luau, p, ROOT
from titles import words, rich, marks
table=json.dumps([[a,b,rich(c,i)] for a,b,w,c,i in words],ensure_ascii=False)
names=json.dumps([[a,b,'<font color="#FFE040">'+label+'</font>'] for a,b,label in marks],ensure_ascii=False)
src = """local movie=workspace.GiantDrainV4
local frame=require(movie.Film).frame
local camera=workspace.CurrentCamera
local lines=game:GetService('HttpService'):JSONDecode([==[LINES]==])
local names=game:GetService('HttpService'):JSONDecode([==[BADGES]==])
local part=Instance.new('Part')
part.Name='Temporary preview captions'
part.Anchored=true;part.CanQuery=false;part.CanCollide=false;part.Transparency=1;part.CastShadow=false
local surface=Instance.new('SurfaceGui')
surface.Face=Enum.NormalId.Back;surface.AlwaysOnTop=true;surface.LightInfluence=0;surface.Brightness=1
surface.SizingMode=Enum.SurfaceGuiSizingMode.FixedSize;surface.CanvasSize=Vector2.new(1600,210);surface.Parent=part
local line=Instance.new('TextLabel')
line.RichText=true;line.BackgroundTransparency=1;line.Size=UDim2.fromScale(1,1);line.Font=Enum.Font.GothamBlack
line.TextColor3=Color3.new(1,1,1);line.TextScaled=true;line.Parent=surface
local stroke=Instance.new('UIStroke');stroke.Color=Color3.fromRGB(18,14,32);stroke.Thickness=11;stroke.Parent=line
local badge=part:Clone()
badge.Name='Temporary preview labels'
local role=badge.SurfaceGui.TextLabel
role.BackgroundColor3=Color3.fromRGB(16,20,35)
role.BackgroundTransparency=.12
role.UIStroke.Thickness=6
local radius=Instance.new('UICorner')
radius.CornerRadius=UDim.new(.23,0);radius.Parent=role
frame(0);part.Parent=movie;badge.Parent=movie
movie:SetAttribute('PreviewState','Running')
local playAt=os.clock()+1.4
task.spawn(function()
 local count=0
 local ok,err=pcall(function()
  repeat task.wait() until os.clock()>=playAt
  repeat
   local t=os.clock()-playAt
   frame(t)
   local h=3.2*math.tan(math.rad(camera.FieldOfView*.5))
   local level=-.315
   if t<5.55 or (t>=8.86 and t<13.04) or (t>=17.8 and t<21.22) or (t>=32.77 and t<39.08) or (t>=40.92) then level=.353 end
   part.Size=Vector3.new(.452*h,.057*h,.027);part.CFrame=camera.CFrame*CFrame.new(0,level*h,-1.6)
   local tag=''
   for _,cue in names do if t>=cue[1] and t<cue[2] then tag=cue[3];break end end
   if role.Text~=tag then role.Text=tag end
   badge.SurfaceGui.Enabled=tag~=''
   badge.Size=Vector3.new(.312*h,.038*h,.027)
   badge.CFrame=camera.CFrame*CFrame.new(0,if t>=2.84 and t<4.76 then .255*h elseif level>0 then -.322*h else .36*h,-1.6)
   local words=''
   for _,cue in lines do if t>=cue[1] and t<cue[2] then words=cue[3];break end end
   if words~=line.Text then line.Text=words end
   count+=1;task.wait()
  until os.clock()-playAt>=45
 end)
 part:Destroy();badge:Destroy()
 frame(25.16);camera.CameraType=Enum.CameraType.Fixed
 movie:SetAttribute('PreviewState',if ok then 'Played '..count..' frames in 45 seconds' else tostring(err))
end)
return playAt-os.clock()""".replace("LINES", table).replace("BADGES", names)
try:
    y, r = sf.read(ROOT / "assets/mix.wav")
    f = ROOT / "work/audition.wav"
    sf.write(f, y, r, subtype="PCM_16")
    t0 = time.perf_counter()
    delay = float(luau(src))
    time.sleep(max(0, delay - 0.5 * (time.perf_counter() - t0)))
    print("Starting live mix", flush=True)
    winsound.PlaySound(str(f), winsound.SND_FILENAME | winsound.SND_NODEFAULT)
    for i in range(20):
        status = luau("return workspace.GiantDrainV4:GetAttribute('PreviewState')")
        if status != "Running":
            break
        time.sleep(0.5)
    print(status)
    luau("workspace.GiantDrainV4:SetAttribute('PreviewState',nil)")
finally:
    p.stdin.close()
