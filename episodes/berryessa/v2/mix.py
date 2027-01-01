"""45-second stereo print. All times below use the picture clock."""
import numpy as np, soundfile as sf, subprocess as sp
from scipy.ndimage import uniform_filter1d
from scipy.signal import butter,sosfilt
from pathlib import Path
R=48000
T=45
N=R*T
rng=np.random.default_rng(440)
def filt(x,hz,mode):
 return sosfilt(butter(2,hz,btype=mode,fs=R,output='sos'),x,axis=0)
def read(n):
 x,r=sf.read('assets/'+n+'.wav',always_2d=True)
 assert r==R
 return x
def level(x,db):
 return x*10**(db/20)/np.sqrt(np.mean(x**2))
def env(x,w):
 return np.sqrt(np.maximum(1e-10,uniform_filter1d((x*x).mean(axis=1),int(R*w))))
def curve(points):
 return np.interp(np.arange(N)/R,*zip(*points))[:,None]
def save(n,y):
 assert abs(y).max()<1
 sf.write('assets/'+n+'.wav',y,R,subtype='PCM_24')
v=filt(read('vo'),78,'highpass')
v=v*(.036/(.004+env(v,.48)[:,None]))**.77
v=level(v,-18)
v=.78*np.tanh(v/.78)
duck=np.clip(env(v,.23)*10,0,1)[:,None]
score=level(read('score'),-24.8)*(1-.35*duck)
raw=read('hydro')
fx=np.zeros_like(v)
def add(t,x,db,fade=.04):
 a=round(R*t);n=min(N-a,len(x))
 x=level(x[:n],db)
 if x.ndim==1:x=x[:,None]
 g=np.minimum(1,np.minimum(np.arange(n),np.arange(n)[::-1])/(R*fade))[:,None]
 fx[a:a+n]+=x*g
def wave(t,d,db,hz,lo=44):
 x=filt(filt(rng.normal(size=(round(R*d),2)),lo,'highpass'),hz,'lowpass')
 a=np.sin(np.linspace(0,np.pi,len(x)))**2
 add(t,x*a[:,None],db)
def plip(t,f0,db,d=.225):
 x=np.arange(round(R*d))/R
 add(t,np.sin(2*np.pi*(f0*x+f0*3*x*x))*np.exp(-18*x),db,.002)

def take(n,a,b,t,db,fade=.035):
 add(t,n[round(a*R):round(b*R)],db,fade)
# Lapping water never cuts to digital zero. Roll the cavern down under the line.
for t in [0,7.5,15,22.5,30,37.5]:
 take(raw,7,15.3,t,-35,.27)
for t in (0,12.38,16.21,20.39,26.21,29.04,42.83):
 dur={0:1.28,29.04:1.87,42.83:2.17}.get(t,4.6)
 take(raw,1.23,1.23+dur,t,-26.3 if t!=29.04 else -28,.14)
for a,d,db,hz in [(0,1.23,-24.4,285),(1.1,.43,-32,1600),(3.27,.56,-34,2200),(5.26,2.24,-31,352),
 (8.21,.57,-31.8,1230),(10,3.7,-31,5830),(12.13,3.45,-29,690),(15.53,3.73,-25.4,270),
 (18.55,1.27,-26,136),(19.01,2.15,-29,1345),(20.72,2.44,-26.4,398),(23.34,1.12,-26,2290),
 (24.64,2.21,-31,5430),(26.72,3.95,-28,286),(33.01,.85,-33,702),(35.28,.5,-31,2750),
 (37.48,.21,-29,195),(37.54,2.58,-31.7,4420),(38.76,3.14,-32,1240),(42.55,2.45,-26,330)]:
 wave(a,d,db,hz)
# Pip, small prop hits and final gurgle
pip=read('duck')
for a,b,t,db in [(.1,.50,1.78,-27.5),(.48,1.2,7.79,-30.1),(.14,.49,10.07,-30.5),(.08,.51,33.02,-29.9),(.53,1.18,35.20,-29.2),(.13,.48,42.19,-29.5)]:
 take(pip,a,b,t,db,.012)
take(raw,19.6,21.23,30.72,-35.3)
take(raw,19,23.41,37.72,-31.2)
take(raw,23.4,25.56,40.45,-34.8)
for t,h in [(1.21,493),(3.38,630),(3.71,990),(8.62,518),(12.08,847),(14.52,695),(15.65,342),(16.85,443),
 (18.8,183),(20.75,762),(22.9,604),(27.45,870),(30.71,541),(31.42,898),(32.88,633),(37.54,148),(39.59,434),(41.77,622),(42.6,313)]:
 plip(t,h,-31.3 if t!=37.54 else -26.1)
for t in (1.28,12.15,15.62,18.9,23.55,37.61,41.91,43):
 for j in range(6):plip(t+j*.053,rng.uniform(173,991),-39,.11)
# Descending pitch and short dark early reflections mark the fall.
z=np.arange(round(3.22*R))/R
add(15.67,np.sin(2*np.pi*(254*z-24*z*z))*np.sin(np.pi*z/3.22)**2,-35)
for a,b in [(15.75,23.55),(30.5,30.74)]:
 for d,s in [(.101,.24),(.229,.145)]:
  f=round(a*R);k=round(b*R);i=round(d*R)
  fx[f+i:k+i]+=filt(fx[f:k,::-1],780,'lowpass')*s
fx*=1-.24*duck
fx*=curve([(0,1),(30.63,1),(30.71,.57),(31.71,.57),(32.06,.82),(33.01,1)])
for n,x in [('dialogue',v),('bed',score),('effects',fx)]:save(n,x)
y=v+score+fx
y*=curve([(0,.24),(.018,1),(44.92,1),(45,.13)])
sf.write('work/bus.wav',y,R,subtype='FLOAT')
sp.run(['ffmpeg','-loglevel','error','-y','-i','work/bus.wav','-af','loudnorm=I=-15:LRA=6:TP=-1.8','-ar',str(R),'-t','45','-c:a','pcm_s16le','assets/mix.wav'],check=True)
assert sf.info('assets/mix.wav').frames==N
