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
v=filt(read('narrator'),78,'highpass')
v=v*(.036/(.004+env(v,.48)[:,None]))**.77
v=level(v,-18)
v=.78*np.tanh(v/.78)
duck=np.clip(env(v,.23)*10,0,1)[:,None]
score=level(read('music'),-24.8)*(1-.35*duck)
raw=read('water')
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
for t in [0,8.7,17.4,26.1,34.8,43.5]:add(t,raw[:R*10],-33.8,.32)
for t in [9.1,17.6,26.1,34.6]:add(t,filt(raw[9*R:18*R],1050,'lowpass'),-33.4,.34)
for t in [18.96,30.51,40.11]:add(t,raw[-R*5:],-32.9,.26)
# Wide-band rush, hydrostatic low end, measurement ticks, bubbles, splash, ceramic drip.
for a,d,db,hz in [(0,2.6,-28,195),(.61,.67,-31,1700),(2.94,.41,-32,3500),(7.58,2.9,-25.5,450),(9.3,.6,-30,118),(17.6,1.61,-30,1080),(19.1,4.1,-32,5800),(21.6,3.2,-30,290),(24.29,4.2,-25,248),(27.49,2.2,-29,1180),(30,3.64,-26,625),(32.34,.73,-26,4300),(35,2.2,-30,395),(39.74,.74,-32,2100),(43.26,1.74,-26,476)]:wave(a,d,db,hz)
for t,h in [(.95,540),(3.16,930),(3.55,590),(9.58,290),(10.72,660),(12.29,450),(14.11,820),(18.91,400),(21.76,520),(22.84,370),(24.5,310),(27.75,420),(28.81,620),(32.06,570),(36.15,430),(38.1,240),(40.21,850),(41.24,370),(43.48,440)]:plip(t,h,-31.7)
for t in (9.6,22.63,26.34,28.39,31.96,40.32,43.41):
 for j in range(6):plip(t+j*.066,rng.uniform(180,980),-39.5,.11)
fx*=1-.29*duck
for n,x in [('dialogue',v),('score',score),('effects',fx)]:save(n,x)
y=v+score+fx
y*=curve([(0,.24),(.018,1),(44.92,1),(45,.13)])
sf.write('work/bus.wav',y,R,subtype='FLOAT')
sp.run(['ffmpeg','-loglevel','error','-y','-i','work/bus.wav','-af','loudnorm=I=-15:LRA=6:TP=-1.8','-ar',str(R),'-t','45','-c:a','pcm_s16le','assets/mix.wav'],check=True)
assert sf.info('assets/mix.wav').frames==N
