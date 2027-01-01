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
# Give the duck prediction a beat. Match "below" to the zero crossing.
narr=read('vo')
a,b=round(28.08*R),round(31.1*R)
narr[a:b]=np.roll(narr[a:b],round(.215*R),axis=0)
narr*=curve([(0,1),(5.02,1),(5.12,0),(6.37,0),(6.47,1),(31.03,1),(31.16,0),(32.74,0),(32.83,1),(42.9,1),(43,0)])
actor=np.zeros_like(narr)
for source,lo,hi,t in [('maya',0,1.57,4.78),('maya',1.76,3.61,30.99),('pickup',.06,2.07,42.87)]:
 x=read(source)[round(lo*R):round(hi*R)]
 n=len(x)
 fade=np.clip(np.minimum(np.arange(n),np.arange(n)[::-1])/(.025*R),0,1)
 actor[round(t*R):round(t*R)+n]=level(x,-21)*fade[:,None]
save('maya-edits',actor)
v=filt(narr+actor,78,'highpass')
v=v*(.036/(.004+env(v,.48)[:,None]))**.77
v=level(v,-18)
v=.78*np.tanh(v/.78)
v*=curve([(0,1),(28.37,1),(28.55,1.10),(29.62,1.10),(29.74,.88),(31.02,.88),(31.22,1)])
duck=np.clip(env(v,.23)*10,0,1)[:,None]
cue=read('score')
cue[32*R:37*R]+=cue[5*R:10*R]*np.sin(np.linspace(0,np.pi,5*R))[:,None]**2*.63
# Carry the instrumental bed across the original tail with the intro pickup.
cue[41*R:45*R]+=cue[:4*R]*np.minimum(1,np.linspace(0,3,4*R))[:,None]*.44
score=level(cue,-25.5)*(1-.33*duck)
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
# A steady low shoreline under a different perspective for each space.
for t in [0,7.5,15,22.5,30,37.5]:
 take(raw,7,15.3,t,-36,.24)
for t,d,db in [(0,1.44,-24.2),(6.45,3.64,-28.7),(12.94,2.62,-26.7),(19.12,3.9,-28.1),(26.54,3.22,-27),(44.68,.32,-28)]:
 take(raw,1.23,1.23+d,t,db,.12)
for a,d,db,hz in [(0,1.24,-26,292),(1.08,.44,-34,1450),(2.72,.41,-34,1990),(4.04,.57,-32,4980),
 (7.97,.55,-34,1510),(9.96,2.06,-28,328),(12.03,1.54,-32,770),(14.01,3.9,-27,387),
 (17.93,.47,-28,139),(19.41,1.51,-30,4550),(21.03,.7,-33,1965),(24.34,1.81,-35,2100),
 (26.66,3.05,-28.4,420),(32.73,.49,-34,2700),(34.31,.31,-30,242),(34.46,2.49,-34,3890),
 (36.33,2.33,-31,1310),(41.28,.51,-34,591)]:
 wave(a,d,db,hz)
# Shaft compresses to a hollow knock at the turn. Rock contact opens up the stereo splash.
take(read('creek'),0,10.62,14.02,-26.0,.17)
take(raw,19.62,21.13,29.64,-32.6)
take(raw,19,23.41,34.4,-31.7)
take(raw,23.4,25.56,38.02,-34.3)
pip=read('duck')
for a,b,t,db in [(.1,.50,1.59,-26.5),(.08,.5,44.55,-28.2)]:
 take(pip,a,b,t,db,.012)
for t,h in [(1.21,382),(4.21,357),(4.34,763),(8.08,766),(10.07,414),(10.58,387),(12.04,549),
 (15.45,702),(18.03,153),(20.11,394),(24.47,814),(26.12,505),(29.73,550),(34.51,135),(36.55,591),(38.74,698)]:
 plip(t,h,-31.8 if t!=34.51 else -26.1)
plip(31.035,637,-24,.218)
for t in (1.16,4.16,10.69,15.32,19.86,34.56,37.09,38.56):
 for j in range(6):plip(t+j*.053,rng.uniform(173,991),-40,.11)
for d,gain in [(.071,.2),(.164,.135)]:
 f,k,i=15*R,19*R,round(d*R)
 fx[f+i:k+i]+=filt(fx[f:k,::-1],880,'lowpass')*gain
fx*=1-.24*duck
fx*=curve([(0,1),(1.12,1),(1.34,.62),(2.77,.62),(3,1),(29.54,1),(29.74,.565),(30.76,.565),(30.91,1)])
for n,x in [('dialogue',v),('bed',score),('effects',fx)]:save(n,x)
y=v+score+fx
y*=curve([(0,.24),(.018,1),(44.92,1),(45,.13)])
sf.write('work/bus.wav',y,R,subtype='FLOAT')
sp.run(['ffmpeg','-loglevel','error','-y','-i','work/bus.wav','-af','loudnorm=I=-15:LRA=6:TP=-1.8','-ar',str(R),'-t','45','-c:a','pcm_s16le','assets/mix.wav'],check=True)
assert sf.info('assets/mix.wav').frames==N
