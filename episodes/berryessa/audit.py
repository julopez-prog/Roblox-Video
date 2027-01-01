"""Check the encoded master and the exported pose table, and inventory released assets."""
from pathlib import Path
from hashlib import sha256
import subprocess as sp, numpy as np, csv,json,re
from titles import lines, words
p=Path("assets/Giant-Drain.mp4")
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
visible=f[(f[:,1]>=10.67)&(f[:,1]<32.85),3:5]
assert visible.min()>.06 and visible.max()<.94
section=f[:,2]==2
assert not np.any(f[section&(f[:,9]<0),10])
assert len(words)==sum(len(x.split()) for _,_,x in lines)
energy=sp.run(['ffmpeg','-hide_banner','-nostats','-i',str(p),'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True,check=True).stderr.split('Summary:')[-1]
def meter(s):return float(re.search(s+r'\s+([-.\d]+)',energy)[1])
audit={'duration_seconds':float(video['duration']),'size':[video['width'],video['height']],'source_crop':[456,812],'fps':30,'encoded_frames':len(v),'stereo_hz':int(audio['sample_rate']),'integrated_LUFS':meter('I:'),'true_peak_dBTP':meter('Peak:'),'quietest_100ms_mono_dBFS':round(float(vol.min()),2),'black_frames':0,'adjacent_duplicates_at_54x96':0,'large_picture_changes_at_frames':cuts,'first_hundred_ms_caption':words[0][0],'caption_chunks':len(lines),'caption_units':len(words),'tracer_xy_min':visible.min(0).tolist(),'tracer_xy_max':visible.max(0).tolist(),'no_new_flow_below_lip':True,'first_wet_frame_after_rain':int(f[section&(f[:,1]>19)&(f[:,10]>0)][0,0]),'dry_again_at_frame':int(f[section&(f[:,1]>33)&(f[:,9]<0)][0,0])}
print(audit)
Path('audit.json').write_text(json.dumps(audit,indent=2)+'\n')
with open('manifest.csv','w',newline='') as out:
 w=csv.writer(out);w.writerow(['asset','bytes','sha256'])
 for a in sorted(Path('assets').glob('*')):
  w.writerow([a.as_posix(),a.stat().st_size,sha256(a.read_bytes()).hexdigest()])
