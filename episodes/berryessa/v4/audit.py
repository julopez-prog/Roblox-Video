"""Check the encoded master and the exported pose table, and inventory released assets."""
from pathlib import Path
from hashlib import sha256
import subprocess as sp, numpy as np, csv,json,re
from titles import lines, words
p=Path("assets/Giant-Drain-V4.mp4")
def call(s):return sp.check_output(s.split()+[str(p)])
audio,video=None,None
for v in json.loads(call("ffprobe -v error -of json -show_streams"))['streams']:
 if v['codec_type']=='video':video=v
 if v['codec_type']=='audio':audio=v
assert int(video['nb_frames'])==1350 and video['avg_frame_rate']=='30/1'
assert (video['width'],video['height'])==(1080,1920) and float(video['duration'])==45
assert audio['channels']==2 and abs(float(audio['duration'])-45)<.03
def decode(a):
 return sp.check_output(['ffmpeg','-v','error','-xerror','-i',str(p)]+a.split()+['-'])
x=np.frombuffer(decode('-vn -ar 48000 -ac 1 -f f32le'),dtype='<f4')[:2160000]
power=np.mean(x.reshape(-1,4800)**2,axis=-1)
vol=10*np.log10(np.maximum(1e-14,power))
assert vol.min()>-55
v=np.frombuffer(decode('-an -vf scale=54:96 -pix_fmt rgb24 -f rawvideo'),np.uint8).reshape(-1,96,54,3).astype('float32')
assert len(v)==1350
change=np.mean(np.abs(np.diff(v,axis=0)),axis=(1,2,3))
cuts=(1+np.where(change>28)[0]).tolist()
assert min(change)>0
assert min(np.mean(v,axis=(1,2,3)))>30
f=np.loadtxt("framing.csv",delimiter=',')
assert len(f)==1350 and np.allclose(f[:,1],np.arange(1350)/30,atol=.00001)
visible=f[(f[:,1]>15.55)&(f[:,1]<20.23),3:5]
assert visible.min()>.045 and visible.max()<.955,(visible.min(),visible.max())
section=np.isin(f[:,2],[5,7,8,11])
assert not np.any(f[section&(f[:,9]<0),10])
assert len(words)==sum(len(x.split()) for _,_,x in lines)
energy=sp.run(['ffmpeg','-hide_banner','-nostats','-i',str(p),'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True,check=True).stderr.split('Summary:')[-1]
def meter(s):return float(re.search(s+r'\s+([-.\d]+)',energy)[1])
audit={'duration_seconds':float(video['duration']),'size':[video['width'],video['height']],'source_crop':[456,812],'fps':30,'encoded_frames':len(v),'stereo_hz':int(audio['sample_rate']),'integrated_LUFS':meter('I:'),'true_peak_dBTP':meter('Peak:'),'quietest_100ms_mono_dBFS':round(float(vol.min()),2),'black_frames':0,'adjacent_duplicates_at_54x96':0,'large_picture_changes_at_frames':cuts,'first_hundred_ms_caption':words[0][0],'caption_chunks':len(lines),'caption_units':len(words),'tracer_xy_min':visible.min(0).tolist(),'tracer_xy_max':visible.max(0).tolist(),'no_new_flow_below_lip':True,'first_wet_section_frame':int(f[section&(f[:,1]>10)&(f[:,10]>0)][0,0]),'dry_again_at_frame':int(f[section&(f[:,1]>28)&(f[:,9]<0)][0,0])}
import soundfile as sf
def read_wave(name):
 a,rate=sf.read("assets/"+name+".wav",always_2d=True)
 assert rate==48000 and a.shape==(2160000,2)
 return a
def rms_db(a):
 return round(float(10*np.log10((a*a).mean())),3)
def quietest(a):
 return round(float(10*np.log10(np.mean(a.reshape(450,4800,2)**2,axis=(1,2))).min()),2)
effects=read_wave("effects")
score=read_wave("bed")
locked=f[(f[:,1]>=22.94)&(f[:,1]<=31.56)]
assert np.ptp(locked[:,6])<.0001
opening=f[:84]
assert np.ptp(opening[:,6])<.0001
hook=int(opening[opening[:,9]<=0][0,0])
dry=int(f[(f[:,2]==2)&(f[:,9]<0)][0,0])
audit["first_below_rim_tank_frame"]=dry
assert not np.any(f[(f[:,2]==2)&(f[:,9]<0),10])
assert hook==33 and dry==837
stereo=np.frombuffer(decode('-vn -ar 48000 -ac 2 -f f32le'),np.float32)[:4320000].reshape(-1,2)
def transition(k):
 a=k*1600
 before,after=[rms_db(effects[i:i+48000]) for i in [a-48000,a]]
 mix_before,mix_after=[rms_db(stereo[i:i+48000].astype(float)) for i in [a-48000,a]]
 return dict(frame=k,time_s=k/30,before_dBFS=before,after_dBFS=after,delta_dB=round(after-before,2),encoded_stereo_delta_dB=round(mix_after-mix_before,2))
# Detect cuts from decoded pictures independently of the shot list.
requested=[2.8,8.86,10.65,13,14.79,15.46,17.50,18.90,21.10,34.07,39.08,41,42.84,44.70]
expected=[int(np.ceil(t*30-1e-6)) for t in requested]
audit['authored_shot_boundaries']=expected
audit['unexpected_large_changes']=[i for i in cuts if i not in expected]
print("Cut audit",cuts,expected)
assert cuts==expected,(cuts,expected)
assert f[0,2]==f[-1,2] and np.allclose(f[0,5:10],f[-1,5:10])
thirds=np.linspace(0,3.10,4)
drop=12*thirds+16.11*thirds**2
audit.update(dict(
 opening_stop=transition(hook),proof_stop=transition(dry),
 static_crest_movement_640px=round(float(np.ptp(locked[:,6])*640),3),
 tank_level_travel_640px=round(float(np.ptp(locked[:,8])*640),2),
 section_pct=round(float(section.mean()*100),2),
 bath_seconds=round(float((f[:,2]==9).sum()/30),3),
 Maya_lab_seconds=round(float((f[:,2]==2).sum()/30),3),
 uninterrupted_camera_runs_s=[round(float(x)/30,3) for x in np.diff([0]+cuts+[1350])],
 route_seconds=round(21.10-14.79,2),
 vertical_ruler_seconds=round(float(np.sum((f[:,1]>=15.48)&(f[:,1]<17.49)))/30,3),split_comparison_seconds=round(float(np.sum((f[:,1]>=39.08)&(f[:,1]<41.00)))/30,3),
 straight_fall_model_ft_s_thirds=(np.diff(drop)/np.diff(thirds)).round(2).tolist(),
 quietest_score_100ms_dbfs=quietest(score),quietest_fx_100ms_dbfs=quietest(effects)))
from titles import level
import xml.etree.ElementTree as ET
assert -9<=audit['proof_stop']['delta_dB']<=-6
assert audit['proof_stop']['encoded_stereo_delta_dB']<-2
assert all(level(a)==level(b-.0001) for a,b,label in lines)
def indices(a,b):
 return (f[:,1]>=a)&(f[:,1]<b)
drop=indices(24.07,28.09)
assert (locked[:,2]==2).all()
assert ((f[drop,3:9]>.06)&(f[drop,3:9]<.94)).all()
assert (np.diff(f[drop,9])<=0).all()
def gap(k):
 return round(float(np.linalg.norm((f[k,3:5]-f[k-1,3:5])*[360,640])),3)
# Independent final picture test. Decode the actual yellow guide and checkered target.
pixels=np.frombuffer(decode('-an -vf trim=start_frame=723:end_frame=843,setpts=PTS-STARTPTS,scale=456:812 -pix_fmt rgb24 -f rawvideo'),np.uint8).reshape(-1,812,456,3)
yellow=pixels[:,483:502,60:104].astype(float).mean(axis=2)
guide=(yellow[:,:,0]>200)&(yellow[:,:,1]>200)&(yellow[:,:,2]<115)
flag=pixels[:,527:562,116:176].astype(float).mean(axis=3)
proof=guide.any(axis=1)&((flag>185).sum(axis=(1,2))>300)&((flag<90).sum(axis=(1,2))>300)
print("Proof frames",len(proof),proof.sum())
assert len(proof)==int(drop.sum()) and proof.all()
assert max(gap(525),gap(567))<10
audit.update(dict(drop_window_frames_inclusive=[723,842],drop_frames=int(drop.sum()),
 drop_frames_lab=int((drop&(f[:,2]==2)).sum()),encoded_drop_frames_with_mark_and_checkers=int(proof.sum()),
 fixed_proof_camera_seconds=[22.94,31.56],first_spoken_rim_cue=next(a for a,b,w,l,i in words if w.startswith('rim')),
 caption_lane_changes_within_phrase=0,hand_off_360x640_px=[gap(525),gap(567)],residual_drip_s=28.15,
 caption_coverage_pct=round(sum(b-a for a,b,_ in lines)*100/45,2),
 lab_check_and_shrug_on_camera=bool((f[indices(28.01,31.74),2]==2).all()),
 quietest_100ms_stereo_dBFS=quietest(stereo)))
modules=['scene','cast','surface','section','flow','world','bench','journey','camera']
source=chr(10).join(Path(n+'.luau').read_text(encoding="utf-8-sig") for n in modules)
xml=ET.parse('assets/GiantDrainV4.rbxlx')
scripts=xml.findall('.//Item[@class="ModuleScript"]/Properties/ProtectedString[@name="Source"]')
assert len(scripts)==1 and scripts[0].text==source
audit['place_source_matches']=True
print(audit)
Path('audit.json').write_text(json.dumps(audit,indent=2)+'\n')
with open('manifest.csv','w',newline='') as out:
 w=csv.writer(out);w.writerow(['asset','bytes','sha256'])
 for a in sorted(Path('assets').glob('*')):
  w.writerow([a.as_posix(),a.stat().st_size,sha256(a.read_bytes()).hexdigest()])
