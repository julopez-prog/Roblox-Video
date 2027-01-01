"""Read all five delivered edits. Use editorial breaks rather than counting V5 recoil frames as cuts."""
import csv, json, re, subprocess as sp
from pathlib import Path
import numpy as np
import soundfile as sf
from PIL import Image,ImageDraw,ImageFont
here=Path(__file__).resolve().parent
root=here.parents[1]
rows=[]
def db(x):return 10*np.log10(np.mean(x.astype(float)**2))
def rnd(x):return round(float(x),3)
def decode(*args):
 return sp.check_output(['ffmpeg','-v','error','-threads','4','-i',str(movie),*args,'-'])
def board(w,h):
 return Image.new('RGB',(w,h),'#111b2b')
try:font=ImageFont.truetype('arialbd.ttf',16)
except OSError:font=ImageFont.load_default(size=16)
def label(im,x,y,s):
 ImageDraw.Draw(im).text((x,y),s,font=font,fill='#ffdc28')
shots=board(5*202,3*383)
for v,base in enumerate([root]+[root/f'v{k}' for k in range(2,6)],1):
 movie=base/'assets'/('Giant-Drain'+('' if v==1 else f'-V{v}')+'.mp4')
 log=np.loadtxt(base/'framing.csv',delimiter=',')
 a=json.loads((base/'audit.json').read_text())
 rate=60 if v==5 else 30
 words=list(csv.DictReader((base/'words.csv').open(encoding='utf-8-sig')))
 frames=np.frombuffer(decode('-an','-vf','scale=54:96','-pix_fmt','rgb24','-f','rawvideo'),np.uint8).reshape(-1,96,54,3)
 assert len(frames)==len(log)==rate*45
 delta=np.abs(np.diff(frames.astype(np.int16),axis=0)).mean((1,2,3))
 jumps=(np.flatnonzero(delta>28)+1).tolist()
 assert jumps==a['large_picture_changes_at_frames']
 cuts=a.get('camera_cuts',a.get('authored_shot_boundaries',jumps))
 assert set(cuts)<=set(jumps)
 runs=np.diff([0]+cuts+[len(frames)])/rate
 first=int(np.flatnonzero(log[:,9]<0)[0])
 proof=(a['dry_again_at_frame'] if v<=3 else a['first_below_rim_tank_frame'] if v==4 else 1543)
 assert log[proof,9]<0<=log[proof-1,9]
 stereo=np.frombuffer(decode('-vn','-ac','2','-ar','48000','-f','f32le'),'<f4').reshape(-1,2)[:2160000]
 fx,hz=sf.read(base/'assets'/'effects.wav',always_2d=True)
 assert len(fx)==len(stereo) and hz==48000
 s=proof*(48000//rate)
 def dif(x):return rnd(db(x[s:s+48000])-db(x[s-48000:s]))
 summary=sp.run(['ffmpeg','-hide_banner','-nostats','-i',str(movie),'-vn','-af','ebur128','-f','null','-'],capture_output=True,text=True,check=True).stderr.split('Summary:')[-1]
 lufs=float(re.search(r'I:\s+([-.\d]+)',summary)[1])
 rim=next(w for w in words if 'rim' in w['word'].lower())
 rows.append(dict(version=v,fps=rate,cuts=len(cuts),detector_jumps=len(jumps),first_cut_s=rnd(cuts[0]/rate),
 median_shot_s=rnd(np.median(runs)),longest_shot_s=rnd(max(runs)),first_below_s=rnd(first/rate),
 first_spoken_rim_cue_s=rnd(rim.get('start',rim.get('onset_s'))),proof_s=rnd(proof/rate),
 tokens=len(words),tokens_per_min=rnd(len(words)/.75),lufs=lufs,proof_fx_db=dif(fx),proof_mix_db=dif(stereo)))
 for j,n in enumerate([int(1.2*rate),int(2.4*rate),proof]):
  im=Image.frombytes('RGB',(198,352),sp.check_output(['ffmpeg','-loglevel','error','-ss',f'{n/rate:.6f}','-i',str(movie),'-frames:v','1','-vf','scale=198:352','-pix_fmt','rgb24','-f','rawvideo','-']))
  shots.paste(im, (202*(v-1)+2,j*383+2))
  label(shots,202*(v-1)+8,j*383+358,f'V{v}    {n/rate:05.2f} s')
 print(rows[-1],flush=True)
shots.save(here/'openings.jpg',quality=94,subsampling=0)
with (here/'versions.csv').open('w',newline='') as f:
 out=csv.DictWriter(f,list(rows[0]),lineterminator='\n')
 out.writeheader()
 out.writerows(rows)
# Use sequential decode for the frames before and after four highlight changes.
names=['Maya','Berryessa\'s','Putah','bottom!']
transitions=[next(int(w['start_frame']) for w in words if w['word']==name) for name in names]
picks=[j for i in transitions for j in [i-1,i]]
ims=decode('-an','-vf',r'+'.join([r'eq(n\,%d)'%i for i in picks]).join(['select=',',scale=360:640']),'-fps_mode','passthrough','-pix_fmt','rgb24','-f','rawvideo')
strip=board(4*364,2*330)
for k,i in enumerate(picks):
 im=Image.frombytes('RGB',(360,640),ims[k*360*640*3:(k+1)*360*640*3])
 x,y=(k//2)*364,(k%2)*330
 top=0 if k<6 else 340
 strip.paste(im.crop((0,top,360,top+300)),(x+2,y+2))
 label(strip,x+6,y+305,f'Frame {i}   /   {i/60:.3f} s')
strip.save(here/'sync.jpg',quality=96,subsampling=0)
