"""Play the assembled film in a visible Windows Studio edit viewport.
Run from this folder with the film already loaded. Only the local computer plays the audio.
"""
import time, json, winsound
import soundfile as sf
from record import luau,p,ROOT
from captions import cues
cues=[
 (0,.9,'In this town','town'),(.94,2.05,'on New Year’s Eve','Eve'),
 (2.09,2.84,'it’s illegal','illegal'),(2.84,3.31,'to set off','off'),(3.31,4.11,'fireworks.','fireworks.'),
 (4.47,5.36,'That’s my fault.','fault.'),(5.82,6.46,'They used to be','used'),(6.46,7.24,'everywhere.','everywhere.'),
 (7.34,8.37,'In the street.','street.')]+cues
table=json.dumps([[a,b,c.replace(d,'<font color="#FFDA45">'+d+'</font>')] for a,b,c,d in cues],ensure_ascii=False)
src="""local movie=workspace.WatchTheClockFilm
local frame=require(movie.Film).frame
local camera=workspace.CurrentCamera
local lines=game:GetService('HttpService'):JSONDecode([==[LINES]==])
local part=Instance.new('Part')
part.Name='Temporary preview captions'
part.Anchored=true;part.CanQuery=false;part.CanCollide=false;part.Transparency=1;part.CastShadow=false
local surface=Instance.new('SurfaceGui')
surface.Face=Enum.NormalId.Back;surface.AlwaysOnTop=false;surface.LightInfluence=0
surface.SizingMode=Enum.SurfaceGuiSizingMode.FixedSize;surface.CanvasSize=Vector2.new(1600,210);surface.Parent=part
local line=Instance.new('TextLabel')
line.RichText=true;line.BackgroundTransparency=1;line.Size=UDim2.fromScale(1,1);line.Font=Enum.Font.GothamBlack
line.TextColor3=Color3.new(1,1,1);line.TextScaled=true;line.Parent=surface
local stroke=Instance.new('UIStroke');stroke.Color=Color3.fromRGB(18,14,32);stroke.Thickness=11;stroke.Parent=line
frame(0);part.Parent=movie
movie:SetAttribute('PreviewState','Running')
local playAt=os.clock()+1.4
task.spawn(function()
 local count=0
 local ok,err=pcall(function()
  repeat task.wait() until os.clock()>=playAt
  repeat
   local t=os.clock()-playAt;frame(t)
   local h=8*math.tan(math.rad(camera.FieldOfView*.5))
   part.Size=Vector3.new(.452*h,.057*h,.027);part.CFrame=camera.CFrame*CFrame.new(0,-.29*h,-4)
   local words=''
   for _,cue in lines do if t>=cue[1] and t<cue[2] then words=cue[3];break end end
   if words~=line.Text then line.Text=words end
   count+=1;task.wait()
  until os.clock()-playAt>=69
 end)
 part:Destroy()
 frame(2.56);camera.CameraType=Enum.CameraType.Fixed
 movie:SetAttribute('PreviewState',if ok then 'Played '..count..' frames' else tostring(err))
end)
return playAt-os.clock()""".replace('LINES',table)
try:
 y,r=sf.read(ROOT/'assets/mix.wav')
 f=ROOT/'work/audition.wav';sf.write(f,y,r,subtype='PCM_16')
 delay=float(luau(src))
 time.sleep(max(0,delay-.04))
 print('Starting live mix',flush=True)
 winsound.PlaySound(str(f),winsound.SND_FILENAME|winsound.SND_NODEFAULT)
 for i in range(20):
  status=luau("return workspace.WatchTheClockFilm:GetAttribute('PreviewState')")
  if status!='Running':break
  time.sleep(.5)
 print(status)
 luau("workspace.WatchTheClockFilm:SetAttribute('PreviewState',nil)")
finally:p.stdin.close()
