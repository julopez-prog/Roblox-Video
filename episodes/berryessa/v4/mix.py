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
# New continuous narrator take and four inserts from Maya's original V4 session.
narr=np.pad(read('narrator'),((0,R),(0,0)))
actor=np.zeros_like(narr)
for source,lo,hi,t in [('maya',0,2.86,2.68),('maya',2.96,4.41,22.96),('maya',4.53,6.22,32.55),('maya',6.36,8.52,42.83)]:
 x=read(source)[round(lo*R):round(hi*R)]
 n=len(x)
 fade=np.clip(np.minimum(np.arange(n),np.arange(n)[::-1])/(.025*R),0,1)
 actor[round(t*R):round(t*R)+n]=level(x,-21)*fade[:,None]
save('maya-edits',actor)
v=filt(narr+actor,78,'highpass')
v=v*(.036/(.004+env(v,.48)[:,None]))**.77
v=level(v,-18)
v=.78*np.tanh(v/.78)
v*=curve([(0,1),(27.76,1),(27.83,.35),(28.28,.35),(28.39,1.03),(29.04,1)])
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
for t,d,db in [(0,1.41,-23),(8.24,.52,-30),(10.65,2.49,-27.7),(14.73,2.34,-25),(18.91,2.21,-26),(24.12,2.93,-26),(44.69,.31,-26.4)]:
 take(raw,1.23,1.23+d,t,db,.11)
for a,d,db,hz in [(0,1.24,-26,292),(1.08,.44,-34,1450),(2.71,.32,-34,1990),(5.56,1.29,-38,4120),
 (7.85,.46,-33,520),(8.18,.56,-29,4130),(8.84,1.85,-28,327),(10.61,.61,-32,770),(13.05,1.47,-30,483),
 (15.44,2.79,-26,388),(17.94,.47,-26,138),(19.29,1.67,-29,4700),(21.02,.34,-30,1965),(23.73,.45,-32,2200),
 (24.04,2.85,-29.4,450),(28.97,.26,-34,2700),(34.97,.29,-30,242),(35.36,2.49,-33,3890),
 (36.51,2.83,-31,1310),(41.0,.47,-34,591)]:
 wave(a,d,db,hz)
# Submerged perspective, hollow echo at the elbow, then a stereo splash.
take(filt(raw,530,'lowpass'),6,7.79,8.86,-27.8)
take(read('creek'),0,6.33,14.77,-26.0,.17)
take(raw,19.62,21.13,26.32,-32.6)
# A short aerated trickle narrows just before the final drip.
wave(26.64,1.24,-26.4,1620,218)
take(raw,19,23.41,35.36,-31.7)
take(raw,23.4,25.56,38.66,-34.3)
pip=read('duck')
for a,b,t,db in [(.1,.50,1.59,-26.5),(.08,.5,8.28,-28.2),(.08,.5,44.55,-28.2)]:
 take(pip,a,b,t,db,.012)
for t,h in [(1.15,382),(6.84,684),(8.23,494),(8.87,334),(9.66,410),(11.69,715),(15.49,702),
 (18.03,132),(19.85,397),(23.77,253),(24.14,175),(24.46,702),(25.24,525),(26.54,567),(27.19,604),
 (29.66,802),(35.25,157),(36.58,588),(38.9,697)]:
 plip(t,h,-31.8 if t not in (24.14,35.25,18.03) else -25.8)
for t in (1.16,8.23,9.98,15.47,19.78,24.29,35.49,37.05,38.56):
 for j in range(6):plip(t+j*.053,rng.uniform(173,991),-40,.11)
for d,gain in [(.071,.23),(.164,.155)]:
 f,k,i=15*R,19*R,round(d*R)
 fx[f+i:k+i]+=filt(fx[f:k,::-1],880,'lowpass')*gain
fx*=1-.24*duck
fx*=curve([(0,1),(1.09,1),(1.36,.41),(2.74,.48),(3,1),(26.12,1),(27.04,.89),(27.56,.75),(27.86,.16),(28.44,.16),(28.84,.72),(30.78,.72),(31.5,1)])
score*=curve([(0,1),(1,1),(1.27,.53),(2.7,.53),(2.98,1),(27.44,1),(27.75,.46),(28.47,.46),(28.88,1)])
plip(28.15,601,-30,.184)
for n,x in [('dialogue',v),('bed',score),('effects',fx)]:save(n,x)
y=v+score+fx
y*=curve([(0,.24),(.018,1),(44.92,1),(45,.13)])
sf.write('work/bus.wav',y,R,subtype='FLOAT')
sp.run(['ffmpeg','-loglevel','error','-y','-i','work/bus.wav','-af','loudnorm=I=-15:LRA=6:TP=-1.8','-ar',str(R),'-t','45','-c:a','pcm_s16le','assets/mix.wav'],check=True)
assert sf.info('assets/mix.wav').frames==N
