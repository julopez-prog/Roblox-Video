"""Play the assembled film in a visible Windows Studio edit viewport.
Run from this folder with the film already loaded. Only the local computer plays the audio.
"""

import time, json, winsound
import soundfile as sf
from record import luau, p, ROOT
from titles import words, rich
table=json.dumps([[w['start_frame'],w['end_frame'],rich(w['phrase'],w['index']),w['lane']] for w in words])
src = """local movie=workspace.OneSecondOfPizza
local frame=require(movie.Film).frame
local camera=workspace.CurrentCamera
local lines=game:GetService('HttpService'):JSONDecode([==[LINES]==])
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
frame(0);part.Parent=movie
movie:SetAttribute('PreviewState','Running')
local playAt=DateTime.now().UnixTimestampMillis/1000+1.7
task.spawn(function()
 local count=0
 local ok,err=pcall(function()
  repeat task.wait() until (DateTime.now().UnixTimestampMillis/1000)>=playAt
  repeat
   local t=(DateTime.now().UnixTimestampMillis/1000)-playAt
   frame(t)
   local h=3.2*math.tan(math.rad(camera.FieldOfView*.5))
   local level=-.31
   local words=''
   local i=math.floor(t*60)
   for _,cue in lines do
    if i>=cue[1] and i<cue[2] then
     words=cue[3]
     level=.5-cue[4]
     break
    end
   end
   part.Size=Vector3.new(.452*h,.054*h,.027)
   part.CFrame=camera.CFrame*CFrame.new(0,level*h,-1.6)
   if words~=line.Text then line.Text=words end
   count+=1;task.wait()
  until (DateTime.now().UnixTimestampMillis/1000)-playAt>=45
 end)
 part:Destroy()
 frame(35.15);camera.CameraType=Enum.CameraType.Fixed
 movie:SetAttribute('PreviewState',if ok then 'Played '..count..' frames in 45 seconds' else tostring(err))
end)
return playAt""".replace("LINES", table)
try:
    y, r = sf.read(ROOT / "assets/mix.wav")
    f = ROOT / "work/audition.wav"
    sf.write(f, y, r, subtype="PCM_16")
    play_at = float(luau(src))
    time.sleep(max(0,play_at-time.time()))
    print("Starting live mix", flush=True)
    winsound.PlaySound(str(f), winsound.SND_FILENAME | winsound.SND_NODEFAULT)
    for i in range(20):
        status = luau("return workspace.OneSecondOfPizza:GetAttribute('PreviewState')")
        if status != "Running":
            break
        time.sleep(0.5)
    print(status)
    luau("workspace.OneSecondOfPizza:SetAttribute('PreviewState',nil)")
finally:
    p.stdin.close()
