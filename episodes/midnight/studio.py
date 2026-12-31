"""StudioMCP capture driver. Select edit place by id, never by window order."""
from pathlib import Path
import base64, io, json, os, subprocess, sys, time
from PIL import Image,ImageDraw
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'work';OUT.mkdir(exist_ok=True)
exe=os.environ.get('STUDIO_MCP') or max((Path(os.environ['LOCALAPPDATA'])/'Roblox/Versions').glob('*/StudioMCP.exe'),key=lambda p:p.stat().st_mtime)
p=subprocess.Popen([exe],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=(OUT/'studio.log').open('w'))
seq=0
def send(msg):
 p.stdin.write((json.dumps(dict(msg,jsonrpc="2.0"))+'\n').encode())
 p.stdin.flush()
def rpc(method,params):
 global seq
 seq+=1;send(dict(id=seq,method=method,params=params))
 while True:
  b=p.stdout.readline()
  if not b:raise RuntimeError("Studio connection ended")
  msg=json.loads(b)
  if msg.get('id')==seq:
   if 'error' in msg:raise RuntimeError(msg['error'])
   return msg['result']
def call(name,**kwargs):
 r=rpc('tools/call',dict(name=name,arguments=kwargs))
 if r.get('isError'):raise RuntimeError(str(r)[:500])
 return next((item for item in r['content'] if item['type']=='image'),r['content'][0])
rpc('initialize',dict(protocolVersion="2025-03-26",capabilities={},clientInfo=dict(name='ClockCapture',version="1")))
send(dict(method='notifications/initialized'))
instances=json.loads(call('list_roblox_studios')['text'])['studios']
chosen=[s['id'] for s in instances if str(s.get('placeId'))==os.environ.get('CLOCK_PLACE','136397166602808') and s['mode']=='Edit']
if len(chosen)!=1:raise RuntimeError("Expected exactly one matching place open for editing")
opts=dict(studio_id=chosen[0],datamodel_type='Edit')
def luau(code):return call('execute_luau',**opts,code=code)['text']
def capture():
 r=call('screen_capture',**opts,capture_id='Clock_'+str(seq))
 if 'data' not in r:raise RuntimeError(str(r)[:500])
 im=Image.open(io.BytesIO(base64.b64decode(r['data']))).convert('RGB')
 w,h=im.size
 x=round((w-h*9/16)/2)
 if x<0:raise ValueError('Viewport too narrow')
 return im.crop((x,0,w-x,h))
LOAD="""-- Keep only this set under our named local folder. Never touch a different scene.
local prev=workspace:FindFirstChild("WatchTheClock")
if prev then
 assert(prev:GetAttribute("Production")=="ClockOpening_v1","Name in use")
end
local folder=Instance.new('Folder');folder.Name="WatchTheClock";folder:SetAttribute("Production","ClockOpening_v1")
local mod=Instance.new('ModuleScript');mod.Name='Opening';mod.Source=[==[SOURCE]==];mod.Parent=folder;folder.Parent=workspace
local ok,controller=pcall(require,mod)
if not ok then folder:Destroy() error(controller) end
if prev then prev:Destroy() end
return controller.frame(0)"""
def pose(t):
 return luau(f"return require(workspace.WatchTheClock.Opening).frame({t:.7f})")
def sheet(images,path,n=5,w=210):
 h=round(w*16/9)
 grid=Image.new('RGB',(n*w,((len(images)+n-1)//n)*(h+20)),'#141722')
 for k,(t,im) in enumerate(images):
  x=k%n*w;y=k//n*(h+20)
  grid.paste(im.resize((w,h),Image.Resampling.LANCZOS),(x,y))
  ImageDraw.Draw(grid).text((x+8,y+h+2),f'{t:.2f}s',fill='white')
 grid.save(path,quality=95)
def main(mode):
 if mode=='load' or mode=='stills':
  src=(ROOT/'Opening.luau').read_text(encoding='utf-8-sig')
  print(luau(LOAD.replace('SOURCE',src)))
 if mode=='load':return
 if mode=='play':
  print(luau("""local f=require(workspace.WatchTheClock.Opening).frame
  task.spawn(function() local start=os.clock() while os.clock()-start<8.5 do f(os.clock()-start) task.wait() end
  f(2.55) workspace.CurrentCamera.CameraType=Enum.CameraType.Fixed end) return 'Playing 8.5s in edit view'"""))
  return
 if mode not in ('render','stills'):raise ValueError('Use load, stills, render, or play')
 print(luau('settings().Rendering.EditQualityLevel=Enum.QualityLevel.Level21 return tostring(workspace.CurrentCamera.ViewportSize)'))
 pose(0);capture()
 if mode=='stills':
  frames=[]
  for t in [i/4 for i in range(12)]+[3.5,4.15,4.55,5.17,5.64,6.3,6.78,7.15,7.59,7.99,8.25,8.47]:
   pose(t);time.sleep(.054);frames.append((t,capture()))
  sheet(frames,OUT/'stills.jpg',6)
  return
 framepath=OUT/'frames';framepath.mkdir(exist_ok=True)
 t0=time.monotonic()
 with (OUT/'layout.csv').open('w') as fp:
  print('sec,fov,eye_height,kid_x,kid_y,kid_h,eric_x,eric_y,eric_h,seller_x,seller_y,seller_h',file=fp)
  for i in range(255):
   name=framepath/f'{i:04d}.png'
   for attempt in range(5):
    try:
     r=pose(i/30)
     if len(r.split(','))!=12:raise RuntimeError(r[:200])
     if not name.exists() or (len(sys.argv)==4 and int(sys.argv[2])<=i<=int(sys.argv[3])):
      time.sleep(.04)
      im=capture()
      if im.getextrema()[1][1]<65:raise RuntimeError("Blank viewport")
      im.save(name,compress_level=1)
     print(r,file=fp,flush=True);break
    except Exception:
     if attempt>=4:raise
     time.sleep(.24)
   if i%15==0:print(i,round(time.monotonic()-t0,1),flush=True)
if __name__=='__main__':
 mode=sys.argv[1]
 previous=luau("return settings().Rendering.EditQualityLevel.Name")
 try:main(mode)
 finally:
  if mode!='play':
   if previous.isalnum():luau(f'settings().Rendering.EditQualityLevel=Enum.QualityLevel.{previous}')
   luau('local f=workspace:FindFirstChild("WatchTheClock") if f then require(f.Opening).frame(2.56) end workspace.CurrentCamera.CameraType=Enum.CameraType.Fixed')
  p.stdin.close()
