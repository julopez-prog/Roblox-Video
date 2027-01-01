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
p=Path('assets/Giant-Drain-V6.mp4')
def pipe(*args):
 return sp.check_output(['ffmpeg','-v','error','-xerror','-threads','4','-i',str(p),*args,'-'])
streams=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(p)]))['streams']
v,a=streams
assert v['avg_frame_rate']=='60/1' and v['nb_frames']=='2700' and (v['width'],v['height'])==(1080,1920)
assert a['channels']==2 and a['sample_rate']=='48000'
assert all(float(x['start_time'])==0 and abs(float(x['duration'])-45)<.0001 for x in streams)
assert len(src)==2700 and np.allclose(src[:,1],np.arange(2700)/FPS,atol=.00001)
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
wrong=[];levels=[];probes=[]
for i,w in enumerate(timeline):
 im=np.frombuffer(r.stdout.read(360*640*3),np.uint8).reshape(640,360,3)
 levels.append(float(im.mean()))
 if 22<i/FPS<25.89:
  stripe=im[384:397,37:76].astype(int)
  check=im[417:441,47:99].mean(2)
  probes.append(bool(((stripe[:,:,0]>182)&(stripe[:,:,1]>174)&(stripe[:,:,2]<143)).sum()>39 and (check>173).sum()>150 and (check<92).sum()>170))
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
print('Word test',len(matches),'mismatches',len(wrong),wrong[:6],'tank',sum(probes),len(probes),flush=True)
assert not wrong and all(probes)
assert all(ms==list(range(w['start_frame'],w['end_frame'])) for w,ms in zip(words,matches))
with open('caption-check.csv','w',encoding='utf-8',newline='') as fp:
 writer=csv.writer(fp,lineterminator='\n')
 writer.writerow(['id','word','edited_audio_onset_s','first_yellow_frame','last_yellow_frame','rounding_ms'])
 for w,ms in zip(words,matches):writer.writerow([w['id'],w['word'],w['onset_s'],ms[0],ms[-1],w['snap_ms']])
assert min(levels)>24 and floor(master)>-58
thumb=np.frombuffer(pipe('-an','-vf','scale=54:96','-pix_fmt','rgb24','-f','rawvideo'),np.uint8).reshape(-1,96,54,3)
d=np.abs(np.diff(thumb.astype(np.int16),axis=0)).mean((1,2,3))
assert d.min()>0
cuts=(1+np.flatnonzero(np.diff(src[:,2]))).tolist()
deltas=(1+np.flatnonzero(d>28)).tolist()
extra=sorted(set(deltas)-set(cuts))
report={}
for name,idx in [('hook',51),('proof',1543),('rematch',2432)]:
 assert src[idx,9]<0<=src[idx-1,9]
 peak=idx*800
 span=min(48000,peak)
 def change(y):return round(float(db(y[peak:peak+span])-db(y[peak-span:peak])),3)
 report[name]=dict(window_per_side_s=span/48000,crossing_s=round(idx/60,4),effects_dB=change(fx),mix_dB=change(master))
locked=src[(src[:,1]>=21.3)&(src[:,1]<26.09)]
assert (locked[:,2]==2).all() and np.ptp(locked[:,6])==0
assert (src[(src[:,2]==2)&(src[:,9]<0),10]==0).all()
def handoff(i):return round(float(np.linalg.norm((src[i,3:5]-src[i-1,3:5])*[360,640])),3)
s=np.abs([w['snap_ms'] for w in words])
report.update(dict(seconds=45,fps=60,frame_count=len(thumb),capture_px=[456,812],output_px=[1080,1920],
 stereo_hz=48000,integrated_lufs=getnum('I:'),peak_dbtp=getnum('Peak:'),quietest_stereo_100ms_dbfs=floor(master),
 quietest_fx_100ms_dbfs=floor(fx),quietest_score_100ms_dbfs=floor(read('bed')),max_master_to_wav_lag_samples_per_second=max(map(abs,lag)),
 words=len(words),phrases=len(phrases),caption_frames=sum(map(len,matches)),yellow_word_frame_mismatches=len(wrong),
 median_cue_rounding_ms=round(float(np.median(s)),4),max_cue_rounding_ms=float(s.max()),
 minimum_mean_rgb=round(min(levels),3),adjacent_duplicates_54x96=int((d==0).sum()),camera_cuts=cuts,
 large_picture_changes_at_frames=deltas,other_large_changes=extra,marker_handoff_px_360x640=[handoff(912),handoff(996)],
 drop_frames=len(probes),drop_with_checker_and_rim_visible=sum(probes),reference_drift_px_640=0,
 water_travel_px_640=round(float(np.ptp(locked[:,8])*640),2),lab_s=round(float((src[:,2]==2).sum()/60),4)))
source='\n'.join(Path(k+'.luau').read_text(encoding='utf-8-sig') for k in 'scene cast surface section flow world bench journey camera'.split())
tree=ET.parse('assets/GiantDrainV6.rbxlx')
mods=tree.findall('.//Item[@class="ModuleScript"]/Properties/ProtectedString[@name="Source"]')
assert len(mods)==1 and mods[0].text==source
report['studio_source_match']=True
names=[n.text or '' for n in tree.findall('.//string[@name="Name"]')]
assert names.count('Prize token')==0 and sum(n.startswith('Maya | dollar ') for n in names)==5
assert names.count('Celebration')==98
assert 'Temporary preview captions' not in names and 'Capture strip' not in names
report['one_dollar_bills']=5
report['celebration_particles']=98
def timing(path):
 with path.open(encoding='utf8') as f:
  return [(q['word'],q['start_frame'],q['end_frame']) for q in csv.DictReader(f)]
assert timing(Path('words.csv'))==timing(Path('../v5/words.csv'))
assert Path('assets/dialogue.wav').read_bytes()==Path('../v5/assets/dialogue.wav').read_bytes()
report['matches_v5_dialogue_and_timing']=True
with open('soundcheck.csv') as sound:
 rows=list(csv.DictReader(sound))
 report['full_stem_gain_db']={k:float(rows[0][k]) for k in ('fx_change_db','bed_change_db')}
assert report['full_stem_gain_db']['fx_change_db']>3
assert sum(src[:,2]==2)==1770
report['studio_workshop_frames']=1770

print(report)
Path('audit.json').write_text(json.dumps(report,indent=2)+'\n')
with open('manifest.csv','w',newline='') as f:
 out=csv.writer(f,lineterminator='\n');out.writerow(['asset','bytes','sha256'])
 for item in sorted(Path('assets').glob('*')):out.writerow([item.as_posix(),item.stat().st_size,sha256(item.read_bytes()).hexdigest()])
