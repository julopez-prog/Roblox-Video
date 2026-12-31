"""Conform the original performance to Red Minute. Source in/out times always refer to the 69 second film."""
import numpy as np, soundfile as sf, subprocess as sp,json
from pathlib import Path
from scipy.signal import butter,sosfilt,resample_poly
A=Path('assets'); B=Path('../film/assets'); W=Path('work'); W.mkdir(exist_ok=True)
R=48000
def read(n):
 a,r=sf.read((B if n.startswith('_') else A)/(n.strip('_')+'.wav'),always_2d=True)
 assert r==R
 return a
def norm(a,d):
 return a*(10**(d/20)/max(.000001,np.mean(a*a)**.5))
def taper(a,d=.026):
 a=a.copy()
 n=min(round(R*d),len(a)//4)
 a[:n]*=np.linspace(0,1,n)[:,None];a[-n:]*=np.linspace(1,0,n)[:,None]
 return a
def mix(bus,y,t,pan=0):
 i=round(R*t);y=y[:len(bus)-i]
 bus[i:i+len(y)]+=y*np.array([1-max(0,pan),1+min(0,pan)])
voice=np.zeros((27*R,2))
sound=np.zeros_like(voice)
dry=read('_dialogue')
def fit(y,n):
 # Pitch-preserving WSOLA. Leave the release of each phrase intact.
 factor=len(y)/n
 data=sp.check_output(['ffmpeg','-loglevel','error','-f','f32le','-ar',str(R),'-ac','2','-i','-','-af','atempo=%.7f'%factor,'-f','f32le','-'],input=y.astype('float32').tobytes())
 z=np.frombuffer(data,'<f4').reshape(-1,2)
 if len(z)>n:z=resample_poly(z,1000,round(len(z)/n*1000),axis=0)
 return taper(z[:n],.008)
def say(t,end,a,b,gain=1):
 y=dry[round(R*a):round(R*b)]
 mix(voice,gain*fit(y,round((end-t)*R)),t)
# Hook, memory, warning, impact and decree
say(0,.655,0,.91)
say(.655,2.185,2.045,4.16)
say(2.225,3.395,5.76,7.275)
say(3.385,3.618,11.729,12.055)
say(3.607,3.749,7.303,7.574)
say(3.732,4.235,12.729,13.319)
say(4.29,5.148,15.79,17.085,1.10)
say(5.18,6.78,17.13,19.42)
say(6.805,8.68,19.49,22.16)
# Orbit, huddle, fire and volley
say(8.75,9.55,25.598,26.466)
say(9.575,10.994,27.993,30.18)
say(11.03,11.755,31.95,33.02)
say(11.82,12.922,33.075,34.654)
say(12.96,14.588,38.5,40.785)
say(14.66,15.632,47.25,48.55)
say(15.676,16.613,48.65,49.94)
say(16.645,17.766,49.97,51.4)
say(17.921,19.386,52.775,54.6,1.07)
# The punchlines
say(19.45,21.026,57.05,59.22)
say(21.085,22.92,59.3,61.63)
say(22.97,23.609,61.721,62.508)
say(23.638,24.535,15.79,17.085,1.12)
say(24.565,25.72,65.257,66.747)
say(25.754,26.985,67.264,68.956)
# Use stems instead of stretching the original mix. Anchor dry one-shots to the new picture edit.
files={'F':read('_foley'),'A':sf.read('../assets/foley.wav',always_2d=True)[0],'C':read('_cosmos'),'S':sf.read('../assets/street.wav',always_2d=True)[0]}
def cue(t,k,a,b,db,pan=0,speed=1,rev=False):
 y=files[k][round(a*R):round(b*R)].copy()
 if rev:y=y[::-1]
 if speed!=1:y=resample_poly(y,100,round(100*speed),axis=0)
 y=taper(norm(y,db),.013)
 mix(sound,y,t,pan)

for a,b in [(0,2.18),(4.28,6.79),(12.97,15.3),(22.95,27)]:cue(a,'S',0,b-a,-40)
cue(.47,'A',.45,.92,-32)
cue(1.46,'A',5.25,6.44,-37,-.12,1.37,True)
cue(2.19,'F',.07,1.48,-33)
cue(2.37,'A',6.63,7.58,-32,-.2,1.36)
cue(3.13,'A',.44,.92,-30,.24,1.25)
cue(3.47,'F',2.84,3.85,-36,.07,1.23)
for k in range(3):cue(3.55+k*.228,'A',.067,.313,-36,0,1.15+.25*k)
cue(4.36,'A',1.95,3.08,-34)
cue(5.14,'A',5.12,6.58,-31,.23,1.23)
cue(6.025,'F',5.37,6.09,-29,-.16,1.4)
cue(6.345,'C',4.055,4.63,-26,-.08,.86)
cue(6.36,'A',6.61,7.36,-29)
cue(7.61,'F',15.07,15.81,-35,.12,1.32)
cue(7.988,'A',.455,1.12,-27,.12)
# The music changes color a fraction before the mask appears
cue(8.54,'C',.44,3.39,-33,0,1.22)
cue(8.747,'A',1.99,4.16,-30,-.12,.76)
cue(9.57,'C',4.15,5.65,-30,-.17,1.31)
cue(10.73,'C',7.935,9.14,-32,.23,1.04)
cue(11.04,'C',4.11,4.71,-30,0,.67)
cue(12.58,'A',.465,.99,-31)
cue(13.73,'F',15.08,16.89,-29,-.24,1.22)
cue(14.26,'A',5.09,6.55,-34,-.21,1.04)
cue(14.718,'F',24,24.91,-32,.25,1.64)
cue(14.922,'A',10.67,12.03,-34,.22,1.1)
for j in range(5):cue(15.30+j*.154,'A',6.64,7.33,-34,(-1)**j*.42,.88+j*.16)
cue(15.82,'C',8.46,9.32,-29,0,.79)
cue(16.67,'C',11.34,12.31,-33)
cue(17.366,'C',4.16,4.61,-27,0,.69)
cue(17.643,'A',.465,.82,-32,0,.84)
cue(19.86,'F',13.54,14.07,-28,.16,1.1)
cue(19.969,'A',.45,1.15,-32,.09,.83)
cue(20.065,'C',18.03,20.12,-33,0,1.41)
cue(20.95,'A',6.61,7.73,-32)
cue(21.03,'C',14.78,16.74,-33,0,1.41)
cue(21.69,'F',5.33,5.99,-30,.18,.73)
cue(21.83,'C',1.99,3.35,-34,0,1.42,True)
cue(22.911,'A',1.93,3.87,-32)
cue(23.27,'A',10.71,12.34,-34,.05,1.16)
cue(24.42,'A',5.09,6.83,-32,.22,1.76)
cue(25.19,'C',21.31,23.32,-28,-.06,1.52)
cue(25.21,'F',24.01,25.79,-31,.19,1.66)
cue(25.61,'A',2,3.44,-34,.21,.69)
cue(26.04,'A',10.72,12.2,-34,0,1.37)
# Score, reverse bell and a half-speed shadow of our own organ.
score=norm(read('redminute'),-28.4)
x=np.arange(len(score))/R
vol=np.interp(x,[0,2,8,8.7,9.4,11.83,12,14.33,15.75,17.41,17.69,19.24,19.45,22.91,25.15,25.3,26.95,27],[1,.82,1,.4,.76,.77,.55,.93,1.24,1.08,.026,.013,1.0,.71,.83,.32,1.25,0])
score*=vol[:,None]
low=resample_poly(read('redminute')[9*R:14*R],2,1,axis=0)
mix(score,taper(norm(low[:int(9.22*R)],-32.2),.27),8.48)
score=taper(score,.025)
sound[-8000:]*=np.linspace(1,0,8000)[:,None]
for name,y in [('dialogue',voice),('effects',sound),('score',score)]:
 sf.write(A/(name+'.wav'),y,R,subtype='PCM_16')
sf.write(W/'pre.wav',voice+sound+score,R,subtype='PCM_24')
def meter(p):
 out=sp.run(['ffmpeg','-nostats','-i',str(p),'-af','loudnorm=I=-15:TP=-1.8:LRA=8:print_format=json','-f','null','-'],stderr=sp.PIPE).stderr.decode(errors='ignore')
 return json.loads(out[out.rfind('{'):out.rfind('}')+1])
m=meter(W/'pre.wav')
gain=-15-float(m['input_i'])
sp.run(['ffmpeg','-v','error','-y','-i',str(W/'pre.wav'),'-af',f'volume={gain:.2f}dB,aresample=192000,alimiter=limit=0.804:attack=4:release=67:level=0:latency=1,aresample=48000','-c:a','pcm_s24le',str(A/'mix.wav')],check=True)
print(meter(A/'mix.wav'))
