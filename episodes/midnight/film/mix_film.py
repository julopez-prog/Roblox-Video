"""Dry dialogue, ambience, timed Foley and two-pass master. All clips are local recordings."""
import numpy as np, soundfile as sf, subprocess as sp,json
from pathlib import Path
from scipy.signal import butter,sosfilt,resample_poly
A=Path('assets'); B=Path('../assets'); W=Path('work'); W.mkdir(exist_ok=True)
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
voice=np.zeros((69*R,2))
sound=np.zeros_like(voice)
def dialogue(t,src,a=0,b=40,d=-22,pan=0):
 y=read(src)[round(a*R):round(b*R)]
 y=sosfilt(butter(2,85,'highpass',fs=R,output='sos'),y,axis=0)
 y=taper(.53*np.tanh(norm(y,d)/.53),.016)
 mix(voice,y,t,pan)
 return y
dialogue(0,'_narration',d=-21.7)
dialogue(8.5,'class',d=-21.4)
dialogue(25.6,'panic',d=-21.45)
dialogue(45.3,'space',d=-21.25)
dialogue(15.71,'eric',0,1.4,-23.3,.105)
dialogue(63.27,'eric',2.54,3.92,-23.8,.105)
w=dialogue(52.83,'spider',0,1.76,-22)
for j in range(1,4):mix(voice,w*(.32**j),52.83+.085*j,.29*(-1)**j)
sound[:round(8.5*R)]=read('_effects')
bed=read('_street')
for start,end,level in [(8.5,11.65,-45),(11.65,14.53,-48),(14.53,19.51,-40),(19.51,25.57,-50),(33,36.6,-51),(36.61,41.4,-43),(42.83,47.2,-43),(54.6,57.09,-50),(61.79,69,-40)]:
 mix(sound,taper(norm(bed[:round((end-start)*R)],level),.09),start)
files={k:read(n) for k,n in [('F','foley'),('C','cosmos'),('A','_foley')]}
def cue(t,k,a,b,db,pan=0,speed=1,rev=False):
 y=files[k][round(a*R):round(b*R)].copy()
 if rev:y=y[::-1]
 if speed!=1:y=resample_poly(y,100,round(100*speed),axis=0)
 y=taper(norm(y,db),.013)
 mix(sound,y,t,pan)
# Class, countdown, whistle and impact
cue(8.48,'F',.07,1.61,-33,-.25)
cue(8.66,'A',5.17,7.77,-34,-.21,1.99)
cue(9.72,'A',5.1,8.15,-37,.31,2.11)
cue(10.77,'F',.09,.61,-32,.22,1.45)
cue(10.84,'A',.44,.95,-29,.22)
cue(11.78,'F',2.74,5.21,-33,.13)
for j in range(3):cue(12.12+j*.68,'A',.068,.315,-34,0,.81+.19*j)
cue(14.44,'F',5.35,5.89,-32,.25,1.31)
cue(16.39,'A',2,3.42,-32)
cue(17.35,'A',5.12,6.58,-32,.19)
cue(18.33,'F',5.37,6.96,-25,-.28,1.1)
cue(18.825,'C',4.06,4.57,-27,-.19,.96)
cue(18.84,'A',6.64,7.54,-32)
# Stamp, paper movement and ticking
cue(19.53,'F',13.55,13.97,-32)
cue(20.46,'A',.09,.37,-34,-.35)
cue(21.69,'A',.45,1.06,-29,0,.96)
cue(22.35,'F',15.21,16.15,-37,.1,1.47)
cue(23.27,'A',.45,.99,-29,-.3,1.12)
cue(24.69,'F',11.7,12.15,-39,.29,1.04)
# Moon, creature, goodbye
cue(25.28,'C',.4,4.21,-31,0,.92)
cue(25.66,'A',1.93,4.21,-29,0,.79)
cue(27.95,'C',4.12,6.97,-31,-.2,1.37)
cue(30.16,'C',7.84,10.65,-32,.18)
cue(32.12,'C',4.11,4.56,-29,0,.67)
cue(33.06,'F',11.69,12.87,-37,.37,.77)
cue(34.69,'F',5.34,5.97,-34,.25,1.27)
cue(35.3,'A',.47,.99,-31)
cue(36.38,'C',.7,4.09,-38,0,.91)
cue(37.14,'A',.46,1.17,-34,0,1.18)
cue(38.91,'F',15.13,17.97,-28,-.21,.95)
cue(40.15,'A',5.09,7.76,-30,-.12,.87)
cue(41.85,'C',4.07,4.54,-24,.3,.73)
cue(41.93,'C',7.86,8.62,-30,0,1.27)
# Garage and volley
cue(43.86,'F',24,25.66,-30,0,1.19)
cue(45.26,'F',25.67,26.43,-35)
cue(45.21,'A',10.67,13.09,-35)
cue(45.82,'C',18.22,21.61,-33,-.22,1.51)
for j in range(5):cue(47.52+j*.29,'A',6.64,7.61,-36,(-1)**j*.41,.86+j*.17)
cue(48.71,'C',8.51,10.1,-32)
cue(49.96,'C',11.33,12.39,-30)
cue(50.93,'C',4.1,4.59,-25,0,.57)
cue(51.27,'A',.47,.82,-34,0,.73)
# Button, missiles and sneeze
cue(54.79,'F',11.66,13.21,-38,.34,.96)
cue(56.39,'F',13.54,14.07,-26,.09)
cue(56.44,'A',.45,1.15,-28,.09,.83)
cue(56.88,'C',18.03,22.08,-31,0,1.59)
cue(58.99,'A',6.6,8.58,-32)
cue(59.11,'C',14.78,17.41,-30,0,1.36)
cue(60.12,'F',5.33,5.99,-30,.18,.73)
cue(60.27,'C',1.99,4.11,-33,0,1.48,True)
# Return of the bell and Eric
cue(61.78,'A',1.98,4.32,-30)
cue(62.55,'A',6.65,8.85,-32)
cue(62.61,'A',10.71,12.53,-37)
cue(64.71,'A',5.11,7.42,-30,.27,1.31)
cue(65.87,'C',21.32,24.93,-28,-.06,1.61)
cue(65.91,'F',24.01,26.43,-31,.21,1.58)
cue(66.52,'A',2,4.09,-32,.21,.82)
cue(67.14,'A',10.83,13.11,-34)
cue(67.29,'A',.46,1.15,-30,0,1.13)
cue(68.15,'A',6.63,7.71,-33)
sound[-8000:]*=np.linspace(1,0,8000)[:,None]
for name,y in [('dialogue',voice),('effects',sound)]:
 sf.write(A/(name+'.wav'),y,R,subtype='PCM_16')
sf.write(W/'pre.wav',voice+sound,R,subtype='PCM_24')
def meter(p):
 out=sp.run(['ffmpeg','-nostats','-i',str(p),'-af','loudnorm=I=-15:TP=-1.8:LRA=8:print_format=json','-f','null','-'],stderr=sp.PIPE).stderr.decode(errors='ignore')
 return json.loads(out[out.rfind('{'):out.rfind('}')+1])
m=meter(W/'pre.wav')
gain=-15-float(m['input_i'])
sp.run(['ffmpeg','-v','error','-y','-i',str(W/'pre.wav'),'-af',f'volume={gain:.2f}dB,aresample=192000,alimiter=limit=0.804:attack=4:release=67:level=0:latency=1,aresample=48000','-c:a','pcm_s24le',str(A/'mix.wav')],check=True)
print(meter(A/'mix.wav'))
