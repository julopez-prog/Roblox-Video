"""Build a dialogue-led, 48 kHz stereo mix from the three original recordings."""
from pathlib import Path
import subprocess as sp,json
import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt,resample_poly
R=48000
A=Path('assets');W=Path('work');W.mkdir(exist_ok=True)
def read(n):
 y,r=sf.read(A/(n+'.wav'),always_2d=True)
 assert r==R
 return y
def normal(y,db):
 return y*10**(db/20)/(np.mean(y*y)**.5+1e-8)
voice=read('narration')
voice=sosfilt(butter(2,85,'highpass',fs=R,output='sos'),voice,axis=0)
voice=normal(voice,-21.7)
voice=.53*np.tanh(voice/.53)
fx=read('foley')
bus=normal(read('street'),-44)
def hit(t,a,b,db,pan=0,speed=1,rev=False):
 y=fx[round(R*a):round(R*b)].copy()
 if rev:y=y[::-1]
 if speed!=1:y=resample_poly(y,100,round(speed*100),axis=0)
 i=round(t*R);y=normal(y,db)[:len(bus)-i]
 y[:160]*=np.linspace(0,1,160)[:,None]
 fade=min(len(y)//4,3600)
 y[-fade:]*=np.linspace(1,0,fade)[:,None]
 bus[i:i+len(y)]+=y*np.array([1-max(0,pan),1+min(0,pan)])
# Initial card reaction. Clock on New Year's Eve. Two pieces of the same stamp.
hit(.155,.07,.34,-33,-.1,1.18)
hit(.93,1.99,4.35,-32,.18,1.09)
hit(2.20,.47,1.23,-27,-.07,.87)
hit(2.243,.075,.34,-31,.2)
# Hide, then reveal the rocket. Adults turn. Hold off on effects during the confession.
hit(3.14,.09,.43,-39,.44,1.34,True)
hit(4.205,.47,.86,-34,.15,1.32)
hit(4.307,.09,.32,-37,-.24,.88)
# Wind the clock backwards just before the flashback.
hit(5.23,2.04,3.33,-32,0,1.96,True)
for j,t in enumerate([5.35,5.52,5.65,5.75,5.83]):
 hit(t,.079,.235,-40+j,-.19+j*.1,1.08+.13*j)
# Flight, crackle, distant group response, four bursts and a low body to each.
hit(6.02,5.11,6.6,-33,-.27,1.72)
hit(6.825,6.65,9.05,-27,-.29,1.08)
hit(6.942,10.69,13.64,-30,.15,1.08)
for i,(t,p) in enumerate([(6.86,-.4),(7.28,.32),(7.72,-.15),(8.12,.31)]):
 hit(t-.027,.482,1.06,-30,p,.6+.08*i)
 hit(t-.027,6.665,7.19,-29,p,.97+.09*i)
bus[-6200:]*=np.linspace(1,0,6200)[:,None]
bus[:1150]*=np.linspace(0,1,1150)[:,None]
sf.write(A/'effects.wav',bus,R,subtype='PCM_24')
sf.write(W/'pre.wav',voice+bus,R,subtype='PCM_24')
def meter(p):
 out=sp.run(['ffmpeg','-nostats','-i',str(p),'-af','loudnorm=I=-15:TP=-1.8:LRA=8:print_format=json','-f','null','-'],stderr=sp.PIPE).stderr.decode(errors='ignore')
 return json.loads(out[out.rfind('{'):out.rfind('}')+1])
m=meter(W/'pre.wav')
gain=-15-float(m['input_i'])
sp.run(['ffmpeg','-v','error','-y','-i',str(W/'pre.wav'),'-af',f'volume={gain:.2f}dB,aresample=192000,alimiter=limit=0.804:attack=4:release=67:level=0:latency=1,aresample=48000','-c:a','pcm_s24le',str(A/'mix.wav')],check=True)
print(meter(A/'mix.wav'))
