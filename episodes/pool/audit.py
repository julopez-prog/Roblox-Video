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
p=Path('assets/Our-Pool-Set-Sail.mp4')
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
wrong=[];levels=[]
for i,w in enumerate(timeline):
 im=np.frombuffer(r.stdout.read(360*640*3),np.uint8).reshape(640,360,3)
 levels.append(float(im.mean()))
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
strike=int(np.flatnonzero(src[:,5]>=2.18)[0])
assert strike==2432 and max(src[1800:,8])==0 and max(src[:1800,7])==0
# The outside level is still rising at 18.33 seconds. Check the settled height and the full response.
assert np.allclose(src[1200:1480,8],1.5,atol=.001)
simulation=np.loadtxt('hydro.csv',delimiter=',',skiprows=1)
assert np.max(abs(src[:,[6,7,8,9]]-simulation[:,[1,2,3,5]]))<.00011
assert np.max(abs(src[:,5]-simulation[:,3]-simulation[:,4]))<.00016
assert np.max(abs(np.diff(src[1800:2433,1:5],axis=0)))<.00001
assert src[1140,6]==src[2510,6]==2.5

place=ET.parse('assets/OurPoolSetSail.rbxlx')
modules=[m for m in place.iter('Item') if m.attrib.get('class')=='ModuleScript' and m.findtext("./Properties/string[@name='Name']")=='Film']
assert len(modules)==1
film=modules[0].findtext("./Properties/ProtectedString[@name='Source']")
source='\n'.join(Path(f+'.luau').read_text(encoding='utf-8-sig') for f in ('scene','states','envelopes','siblings','ship','tank','hands','direct'))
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
 'trial_1_shell_max_studs':float(src[870:1500,8].max()),'trial_1_interior_depth_max_studs':float(src[870:1500,7].max()),
 'trial_2_shell_max_studs':float(src[1800:,8].max()),'trial_2_boat_lift_at_strike_studs':float(src[strike,5]),
 'bell_frame_zero_based':strike,'bell_seconds':round(strike/FPS,6),
 'studio_source_verified':True}
print(json.dumps(report,indent=2))
Path('audit.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf8',newline='\n')
with open('manifest.csv','w',encoding='utf8',newline='') as file:
 writer=csv.writer(file,lineterminator='\n')
 writer.writerow(['asset','bytes','sha256'])
 for f in sorted(Path('assets').glob('*')):
  if f.is_file():writer.writerow([f.as_posix(),f.stat().st_size,sha256(f.read_bytes()).hexdigest()])
