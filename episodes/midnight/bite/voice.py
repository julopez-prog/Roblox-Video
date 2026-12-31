"""Conform new MC performances to the 75 s score while preserving the supporting cast."""
import json,subprocess as sp
from pathlib import Path
import numpy as np
import soundfile as sf
from scipy.signal import butter,sosfilt
R=48000
x,sr=sf.read('assets/mc.wav')
y,r=sf.read('../full75/assets/dialogue.wav')
assert sr==r==R
takes=iter(json.loads(Path('narration.json').read_text()))
# Keep the support cast. Give the President a silent look in the old question window.
for line in Path('../full75/lines.txt').read_text().splitlines():
 a,b,n,w=line.split('|')
 if n=='mc' or float(a)==26.12:
  y[round(float(a)*R):round(float(b)*R)]=0
support=y.copy()
y[round(63.8*R):]=0
def retake(a,b,t,end):
 v=support[round(a*R):round(b*R)]
 idx=np.where(abs(v).max(axis=1)>.004)[0]
 v=v[max(0,idx[0]-840):idx[-1]+1950]
 count=round(end*R)-round(t*R)
 rate=max(1,len(v)/count)
 raw=sp.check_output(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','2','-i','-','-af',f'atempo={rate}','-f','f32le','-'],input=v.astype('float32').tobytes())
 z=np.frombuffer(raw,'<f4').reshape(-1,2)[:count].copy()
 z[:240]*=np.linspace(0,1,240)[:,None]
 z[-480:]*=np.linspace(1,0,480)[:,None]
 y[round(t*R):round(t*R)+len(z)]=z
for q in [(66,66.88,64.82,65.24),(66.88,67.82,65.28,65.69),(67.82,68.49,65.73,66.12),(68.87,69.95,66.34,67.29)]:retake(*q)
zlast,srlast=sf.read('assets/ending.wav')
assert srlast==R
alternate=json.loads(Path('ending.json').read_text())
original=json.loads(Path('narration.json').read_text())
for i,row in enumerate(Path('lines.txt').read_text().splitlines(),1):
 a,b,n,w=row.split('|')
 if n!='mc':continue
 src=x
 if i in (45,50,51,52,53):
  take=alternate[[45,50,51,52,53].index(i)]
  src=zlast
 elif i>=48:take=next(q for q in original if q['text'].endswith(w))
 else:take=next(takes)
 assert w==take['text'].split('] ')[-1]
 v=src[max(0,round((take['start']-.245)*R)):round((take['end']+.205)*R)]
 idx=np.where(abs(v).max(axis=1)>.004)[0]
 v=v[max(0,idx[0]-790):idx[-1]+1930]
 t=round(float(a)*R)
 count=round(float(b)*R)-t
 factor=2**(1.26/12)
 rate=max(.89,len(v)/count/factor)
 buf=sp.check_output(['ffmpeg','-loglevel','error','-f','f32le','-ar','48000','-ac','2','-i','-','-af',f'asetrate={round(R*factor)},aresample=48000,atempo={rate:.6f},highpass=f=82','-f','f32le','-'],input=v.astype('float32').tobytes())
 z=np.frombuffer(buf,'<f4').reshape(-1,2).astype(float)
 if len(z)>count:
  axis=np.linspace(0,len(z)-1,count)
  z=np.stack([np.interp(axis,np.arange(len(z)),q) for q in z.T],1)
 db={1:-22.8,2:-22.1,5:-24.8,6:-19.9,7:-20,16:-24,18:-18.6,20:-19,24:-21,26:-19.2,28:-23,31:-20,32:-20.8,34:-19,35:-18.8,37:-22,38:-24.8,41:-22.6,43:-19.6,45:-20.1,49:-23.1,50:-20.2,51:-20,52:-18.3,53:-17.6}.get(i,-21.2)
 z=.63*np.tanh(z*10**(db/20)/np.mean(z**2)**.5/.63)
 z[:245]*=np.linspace(0,1,245)[:,None]
 z[-384:]*=np.linspace(1,0,384)[:,None]
 y[t:t+len(z)]+=z
# Restore the class's leading consonant at its natural pitch.
boom,rr=sf.read('../full75/assets/class2.wav',always_2d=True)
assert rr==R
boom=boom[round(.46*R):round(.943*R)]
boom=boom*.119/np.sqrt(np.mean(boom**2))
a=round(11.939*R)
y[a:round(12.58*R)]=0
y[a:a+len(boom)]=np.clip(boom,-.77,.77)
for k in [730,1295]:
 y[a+k:a+k+len(boom)]+=.105*boom
sf.write('assets/dialogue.wav',y,R,subtype='PCM_24')
