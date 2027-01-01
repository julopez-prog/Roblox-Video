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
# Keep V5's original dialogue take and frame clock.
narr=read('narrator')
actor=np.zeros_like(narr)
for source,lo,hi,t in [('maya',0,1.73,4.96),('maya',1.88,2.6,20.81),('maya',2.88,5.16,33.98),('maya',5.33,7.04,40.35)]:
 x=read(source)[round(lo*R):round(hi*R)]
 n=len(x)
 fade=np.clip(np.minimum(np.arange(n),np.arange(n)[::-1])/(.025*R),0,1)
 actor[round(t*R):round(t*R)+n]=level(x,-21)*fade[:,None]
save('maya-edits',actor)
v=filt(narr+actor,78,'highpass')
v=v*(.036/(.004+env(v,.48)[:,None]))**.77
v=level(v,-18)
v=.78*np.tanh(v/.78)
v*=curve([(0,1),(25.57,1),(25.77,.25),(26.16,.25),(26.25,1),(42,1),(42.26,.94)])
duck=np.clip(env(v,.18)*10,0,1)[:,None]
cue=read('score')
cue[41*R:45*R]+=cue[:4*R]*np.minimum(1,np.linspace(0,3,4*R))[:,None]*.88
score=level(cue,-24.6)*(1-.37*duck)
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
for t,d,db in [(0,1.28,-23),(6.56,.52,-29),(9.39,2.24,-27),(12.55,2.01,-25),(16.65,1.82,-25),(22,2.68,-26),(36.7,3.85,-27),(44.69,.31,-25)]:
 take(raw,1.23,1.23+d,t,db,.09)
for a,d,db,hz in [(0,1.05,-27,338),(1.33,.31,-31,2220),(4.68,.58,-33,1900),(6.31,.32,-30,776),
 (6.54,.6,-29,4130),(7.77,1.85,-28,327),(9.31,.61,-33,770),(11.53,.94,-31,483),
 (13,2.8,-26,388),(15.63,.47,-26,138),(17,1.45,-30,4700),(18.33,.36,-30,1965),(21.66,.35,-30,2200),
 (22,2.65,-29,450),(24.69,1.06,-27,1620),(27.11,.39,-33,2380),(31.54,.22,-30,242),(31.74,2.19,-34,3890),
 (34.13,.22,-34,1310),(36.29,1.18,-27,266),(39.9,.6,-31,620)]:
 wave(a,d,db,hz)
take(filt(raw,530,'lowpass'),6,7.59,7.80,-28)
take(read('creek'),0,5.94,12.5,-26.0,.17)
take(raw,19.62,21.13,24.25,-31.8)
take(raw,19,21.51,31.64,-31)
take(raw,23.40,25.56,37.8,-32.8)
for t in (1.17,6.6,41.928,44.77):
 take(read('duck'),.1,.51,t,-25.5,.012)
for t,h in [(.87,380),(5.45,618),(6.61,520),(7.83,398),(9.49,414),(10.71,480),(13.26,702),
 (15.73,133),(17.53,398),(21.74,251),(22.02,175),(22.53,701),(23.15,516),(24.17,568),(25.33,604),
 (27.78,803),(31.59,134),(32.32,594),(37.07,699),(38.12,460),(39.3,405)]:
 plip(t,h,-31 if t not in (15.73,22.02,31.59) else -25)
for t in (6.61,7.98,13.29,17.51,22.14,31.76,32.7,37.43,39.65):
 for j in range(6):plip(t+j*.053,rng.uniform(173,991),-40,.11)
for d,gain in [(.071,.24),(.164,.15)]:
 f,k,i=13*R,17*R,round(d*R)
 fx[f+i:k+i]+=filt(fx[f:k,::-1],880,'lowpass')*gain
fx*=1-.24*duck
fx*=curve([(0,1),(.83,1),(1.12,.39),(1.39,.56),(1.65,1),(24.95,1),(25.57,.6),(25.75,.19),(26.54,.19),(27.1,.75),(28.15,1)])
score*=curve([(0,1),(.84,1),(1.06,.58),(1.58,1),(25.41,1),(25.72,.34),(26.28,.34),(26.54,1),(36.34,1),(36.49,.33),(36.76,1),(40.15,1),(40.49,.32),(40.74,1)])
plip(26.014,729,-25.1,.181)
# Rapid paper snaps on the deal, then the identical flourish to pay Pip.
def rustle(t,db,seed):
 x=np.arange(int(.19*R))/R
 for j in range(3):
  a=np.maximum(x-(.021+.021*seed)*j,0)
  gate=(a>0)*np.exp(-a*(64+51*j))
  z=filt(filt(rng.normal(size=(len(a),2)),720+280*seed,'highpass'),5950,'lowpass')
  z[:,0]*=1.18-.26*seed
  z[:,1]*=.92+.26*seed
  add(t,z*gate[:,None],db-2.2*j,.002)
for start in (2.29,42.02):
 for j in range(5):rustle(start+.135*j+.19,-35 if start<5 else -34,j/4)
 # Short register drawer catch followed by the spring-loaded brass bell.
 a=start+.784
 wave(a,.073,-27.8,980,144)
 wave(a+.046,.05,-30.1,4100,260)
 x=np.arange(int(.506*R))/R
 tone=sum(amp*np.sin(2*np.pi*p*x)*np.exp(-x*r) for p,amp,r in [(1537,.83,7.6),(1542,.38,6),(2586,.65,9.4),(4320,.28,20)])
 add(a+.056,tone,-31.4,.001)
# Latch clicks, an impact at the stop and two hand claps on Maya's contact frames.
for when in (21.65,22.056,36.493,37.37,40.535):
 x=np.arange(int(.131*R))/R
 z=np.sin(2*np.pi*(266*x-570*x*x))*np.exp(-x*35)
 add(when,z,-27.4,.002)
 wave(when,.037,-29.2,3910,1050)
for when in (42.379,44.012):
 x=np.arange(int(R*.165))/R
 g=sum(np.exp(-np.maximum(0,x-u)*r)*(x>=u) for u,r in [(0,91),(.009,84),(.018,120),(.026,86)])
 z=filt(filt(rng.normal(size=(len(x),2)),618,'highpass'),6900,'lowpass')
 add(when,z*g[:,None],-30,.001)
for when in (40.76,42.96):
 wave(when,.1,-29,2070)
 wave(when+.031,.32,-36,5990,1600)
# Locally supplied Watch the Clock accents, cut from the source recordings.
for when,lib,start,end,db in [(1.096,"boom",.282,1.04,-26),(6.57,"0061",.53,.91,-28),
 (15.723,"boom",.282,1.13,-25),(26.55,"0060",.01,.86,-31),
 (36.46,"boom",.282,1.18,-25),(40.485,"0061",.53,.93,-28),(41.35,"yay",1.447,2.49,-31)]:
 folder='2027/assets/inputs' if lib.isalpha() else 'bite/assets/library'
 source=Path('../../midnight')/folder/(lib+'.mp3')
 samples=sp.check_output(['ffmpeg','-v','error','-i',str(source),'-ac','2','-ar','48000','-f','f32le','-'])
 take(np.frombuffer(samples,np.float32).reshape(-1,2),start,end,when,db,.015)
# Lift the effects, with a little extra midrange presence for small speakers.
# Keep the water under speech quieter than the attack of the gate and the bell.
band=filt(filt(fx,670,'highpass'),4480,'lowpass')
fx=(fx+.25*band)*1.521
fx*=curve([(0,.95),(.99,.98),(1.17,1.17),(1.55,1),(9,1),(12,.91),(15.1,.87),(18,.92),(18.6,1.08),(23,1.03),(25.3,1.19),(25.83,1),(26.28,.81),(27.13,.99),(34,1),(36,.96),(40,1),(42,1.1),(43,1.14),(44.8,1.05)])
# Leave room for consonants on the creek name and in the first splash.
speech_zone=curve([(0,0),(6.67,0),(6.78,.74),(7.15,0),(12.8,0),(13.32,.49),(15.09,.49),(15.58,0),(16.59,0),(16.72,1),(18.28,1),(18.43,0)])
fx*=1-.184*speech_zone*duck
fx=.76*np.tanh(fx/.76)
for n,x in [('dialogue',v),('bed',score),('effects',fx)]:save(n,x)
y=v+score+fx
y*=curve([(0,.24),(.018,1),(44.92,1),(45,.13)])
sf.write('work/bus.wav',y,R,subtype='FLOAT')
sp.run(['ffmpeg','-loglevel','error','-y','-i','work/bus.wav','-af','loudnorm=I=-15:LRA=6:TP=-1.8','-ar',str(R),'-t','45','-c:a','pcm_s16le','assets/mix.wav'],check=True)
assert sf.info('assets/mix.wav').frames==N
