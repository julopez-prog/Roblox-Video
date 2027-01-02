"""Decode delivery rather than relying on renderer cue records alone."""
import csv,json,re,math,subprocess as sp
from pathlib import Path
from hashlib import sha256
from functools import lru_cache
import cv2, numpy as np, soundfile as sf
from scipy.signal import correlate
import xml.etree.ElementTree as ET
from titles import words,timeline,phrases,FPS
from finish import layout,layer,src,H
p=Path('assets/One-Second-of-Pizza.mp4')
def pipe(*args):
 return sp.check_output(['ffmpeg','-v','error','-xerror','-threads','4','-i',str(p),*args,'-'])
streams=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(p)]))['streams']
v,a=streams
assert v['avg_frame_rate']=='60/1' and v['nb_frames']=='2700' and (v['width'],v['height'])==(1080,1920)
assert a['channels']==2 and a['sample_rate']=='48000'
assert all(float(x['start_time'])==0 and abs(float(x['duration'])-45)<.0001 for x in streams)
assert len(src)==2700 and np.array_equal(src[:,0],np.arange(2700))
master=np.frombuffer(pipe('-vn','-ac','2','-ar','48000','-f','f32le'),dtype='<f4').reshape(-1,2)[:2160000]
def db(x):return 10*np.log10(max(1.e-15,np.mean(x.astype(float)**2)))
def read(n):
 x,hz=sf.read('assets/'+n+'.wav',always_2d=True)
 assert x.shape==(2160000,2) and hz==48000
 return x
mix=read('mix')
fx=read('effects')
def floor(audio):return round(float(10*np.log10(np.mean(audio.reshape(450,4800,2)**2,axis=(1,2))).min()),3)
lag=[]
for i in range(45):
 s=slice(i*48000,(i+1)*48000)
 lag.append(int(np.argmax(correlate(master[s,0],mix[s,0],mode='full',method='fft'))-47999))
assert max(map(abs,lag))<=48,lag
meter=sp.run(['ffmpeg','-hide_banner','-nostats','-i',str(p),'-af','ebur128=peak=true','-f','null','-'],text=True,capture_output=True,check=True).stderr.split('Summary:')[-1]
def getnum(key):return float(re.search(key+r'\s+([-.\d]+)',meter)[1])
# Verify yellow word interiors in every captioned picture decoded from the H.264 stream.
@lru_cache(None)
def indices(phrase,index,offset):
 size,pos=layout(phrase)
 box=np.array(layer(phrase.split()[index],size,True))[:,:,:3]
 inside=cv2.erode(((box[:,:,0]>224)&(box[:,:,1]>174)&(box[:,:,2]<95)).astype('uint8'),np.ones((6,6),np.uint8))
 yy,xx=np.where(inside)
 assert len(xx)>5
 return (xx[::6]+pos[index][0])//3,(yy[::6]+offset)//3
r=sp.Popen(['ffmpeg','-loglevel','error','-threads','4','-i',str(p),'-an','-vf','scale=360:640','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE)
matches=[[] for _ in words]
wrong=[];levels=[];spots=[];lights=[]
for i,w in enumerate(timeline):
 im=np.frombuffer(r.stdout.read(360*640*3),np.uint8).reshape(640,360,3)
 levels.append(float(im.mean()))
 if 1000<=i<=1197 or 1668<=i<=2016:
  x,y=round(360*src[i,1]),round(640*src[i,2])
  patch=im[y-7:y+8,x-7:x+8].astype(int)
  red=(patch[:,:,0]>130)&(patch[:,:,0]-patch[:,:,1]>63)&(patch[:,:,0]-patch[:,:,2]>48)
  spots.append((i,int(red.sum())))
 if i in (1100,1197,1890,2016):
  marks=[]
  for xc in (259,305):
   q=im[419:461,xc-18:xc+18].astype(int)
   marks.append(int(((q[:,:,1]>170)&(q[:,:,1]-q[:,:,0]>46)&(q[:,:,2]>115)).sum()))
  lights.append([i,*marks])
 if not w:continue
 pos=w['index']
 for j,word in enumerate(w['phrase'].split()):
  shift=round(11*math.sin(math.pi*min(1,(i-w['start_frame'])/7))) if j==pos else 0
  xx,yy=indices(w['phrase'],j,round(w['lane']*H)-74-shift)
  pix=im[yy,xx].astype(int)
  vote=float(np.mean((pix[:,0]>177)&(pix[:,1]>150)&(pix[:,2]<148)))
  if (j==pos)!=(vote>.55):wrong.append((i,word,round(vote,3)))
  if j==pos and vote>.55:matches[w['id']].append(i)
assert not r.stdout.read() and r.wait()==0
print('Word test',len(matches),'mismatches',len(wrong),wrong[:6],flush=True)
print('Marker evidence',len(spots),min(px for _,px in spots),lights,flush=True)
assert len(spots)==547 and all(px>=5 for _,px in spots)
assert [[a>70,b>70] for _,a,b in lights]==[[False,False],[True,False],[True,False],[True,True]]
assert not wrong
assert all(ms==list(range(w['start_frame'],w['end_frame'])) for w,ms in zip(words,matches))
with open('caption-check.csv','w',encoding='utf-8',newline='') as fp:
 writer=csv.writer(fp,lineterminator='\n')
 writer.writerow(['id','word','edited_audio_onset_s','first_yellow_frame','last_yellow_frame','rounding_ms'])
 for w,ms in zip(words,matches):writer.writerow([w['id'],w['word'],w['onset_s'],ms[0],ms[-1],w['snap_ms']])
assert min(levels)>24 and floor(master)>-58
thumb=np.frombuffer(pipe('-an','-vf','scale=54:96','-pix_fmt','rgb24','-f','rawvideo'),np.uint8).reshape(-1,96,54,3)
d=np.abs(np.diff(thumb.astype(np.int16),axis=0)).mean((1,2,3))

assert d.size==2699 and d.min()>0
# Check the captured controller trace against the slider-crank constraint.
i0=759
idx=src[i0:2017]
assert idx[0,5]==0 and idx[-1,5]==2 and np.all(np.diff(idx[:,5])>0)
cross=[i0+int(np.flatnonzero(idx[:,5]>=limit)[0]) for limit in (1,2)]
assert cross==[1197,2016]
for lo,hi in [(1000,1198),(1668,2017)]:
 assert np.max(np.ptp(src[lo:hi,3:5],axis=0))<.0001
 assert np.min(src[lo:hi,1:3])>.035 and np.max(src[lo:hi,1:3])<.94
for i in cross:
 assert abs(src[i,1]-src[i,3])<.003 and src[i,2]>src[i,4]
angle=src[:,5]*2*np.pi
pred=1.43+.776*np.cos(angle)+np.sqrt(2.19**2-(.776*np.sin(angle))**2)
residual=float(np.max(abs(pred-src[:,6])))
assert residual < .0001
assert np.all(src[:2481,9]==0) and np.array_equal(src[2481:2541,9],np.arange(1,61)) and np.all(src[2541:,9]==60)
events=list(csv.DictReader(open('effects.csv')))
assert [round(float(x['onset_s'])*60) for x in events if x['cue']=='slice earned']==cross
# The early sample slice also has a swish. Only the 60 deliveries hit the tray.
hits=[float(x['onset_s']) for x in events if x['cue']=='slice' and float(x['onset_s'])>=41.35]
assert len(hits)==60 and np.allclose(hits,41.35+.337+np.arange(60)/60,rtol=0,atol=.00001)
place=ET.parse('assets/OneSecondOfPizza.rbxlx')
modules=[m for m in place.iter('Item') if m.attrib.get('class')=='ModuleScript' and m.findtext("./Properties/string[@name='Name']")=='Film']
assert len(modules)==1
film=modules[0].findtext("./Properties/ProtectedString[@name='Source']")
source='\n'.join(Path(f+'.luau').read_text(encoding='utf-8-sig') for f in ('scene','envelopes','siblings','captain','engine','counter','direct'))
assert source.strip()==film.strip()
report={
 'movie':p.name,'frame_count':len(src),'fps':60,'duration_seconds':45,
 'source_capture_wh':[456,812],'delivery_wh':[1080,1920],'streams':[v['codec_name'],a['codec_name']],
 'words':len(words),'phrases':len(phrases),'wrong_yellow_frames':len(wrong),
 'max_rounding_from_selected_onset_ms':max(abs(w['snap_ms']) for w in words),
 'min_adjacent_frame_difference_rgb_54x96':round(float(d.min()),6),
 'isolated_foley_events':sum(1 for i in csv.DictReader(open('effects.csv'))),
 'max_abs_aac_to_mix_offset_samples_1s_windows':max(map(abs,lag)),
 'sample_rate_hz':48000,'quietest_100ms_dBFS':floor(master),'integrated_LUFS':getnum('I:'),'dBTP':getnum('Peak:'),
 'verified_red_dot_frames':len(spots),'indicator_pixel_counts_frame_left_right':lights,
 'spark_frame':i0, 'turn_crossings':cross, 'turns_per_cycle':2, 'crank_error_max_studs':round(residual,7),
 'rush_first_frame':2481,'slices_dispensed':60,'slice_landing_cues':60,
 'studio_source_verified':True}
print(json.dumps(report,indent=2))
Path('audit.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf8',newline='\n')
with open('manifest.csv','w',encoding='utf8',newline='') as file:
 writer=csv.writer(file,lineterminator='\n')
 writer.writerow(['asset','bytes','sha256'])
 for f in sorted(Path('assets').glob('*')):
  if f.is_file():writer.writerow([f.as_posix(),f.stat().st_size,sha256(f.read_bytes()).hexdigest()])
