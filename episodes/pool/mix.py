"""The workbench. Dry voice, instrumental underscore, water recording and contact Foley."""
import numpy as np,soundfile as sf, subprocess as sp, csv
from scipy.signal import butter,sosfilt
from scipy.ndimage import maximum_filter1d, uniform_filter1d
R=48000
N=45*R
rng=np.random.default_rng(884)
def n(t):return round(t*R)
def read(f):
 x,h=sf.read('assets/'+f+'.wav',always_2d=True)
 assert h==R
 return x
def gain(x,db):return x*10**(db/20)/max(np.sqrt(np.mean(x*x)),1.e-8)
def band(x,l,h):
 return sosfilt(butter(2,[l,h],btype='bandpass',fs=R,output='sos'),x,axis=0)
def save(name,x):sf.write('assets/'+name+'.wav',x,R)
def noise(t,l=260,h=8000):return band(rng.standard_normal(n(t)),l,h)
def axis(t):return np.arange(n(t))/R
s=read('score')
w=read('water')
v=read('dialogue')
fx=np.zeros_like(v)
events=[]
def add(name,t,x,db,pan=0,fade=.014):
 if x.ndim==1:x=np.column_stack((x,x))
 x=x[:N-n(t)].copy()
 if not len(x):return
 k=min(len(x)//2,n(fade))
 x[:k]*=np.linspace(0,1,k)[:,None];x[-k:]*=np.linspace(1,0,k)[:,None]
 x=gain(x,db)
 fx[n(t):n(t)+len(x)]+=x*[1-pan,1+pan]
 events.append([round(t,5),name,round(len(x)/R,4),db])
def knock(t,f=260,db=-26,d=.155,name='hardwood'):
 u=axis(d)
 y=np.exp(-u*6/d)*(np.sin(6.283*f*u)+.51*np.sin(6.283*f*1.63*u)+.29*np.sin(6.283*f*2.83*u))
 add(name,t,y+2.3*noise(d,890,7800)*np.exp(-u*104),db,fade=.001)
def swish(t,d,db,name='paper',freq=660):
 u=axis(d)
 add(name,t,noise(d,freq,9300)*np.sin(np.pi*u/d)**2,db)
def paper(t):
 for j in range(5):
  swish(t+j*.051,.112,-34,'paper fan',1480)
  knock(t+.053+j*.051,700+35*j,-38,.042,'paper crack')
def plop(t,f,db=-27):
 u=axis(.23)
 add('water pop',t,np.sin(6.283*f*(u+5.5*u**2))*np.exp(-u*28),db,fade=.003)
def sample(t,a,b,db,name):
 add(name,t,w[n(a):n(b)],db,fade=min(.15,(b-a)*.14))
def creak(t):
 u=axis(.624)
 add('hull creak',t,(np.sin(u*6.283*(271-126*u)+1.12*np.sin(98*u))+.31*noise(.624))*(.5+.5*np.cos(112*u)), -29.2)
 for j in range(4):knock(t+.063*j,330-j*43,-34,.064)
add('garden air',0,noise(45,125,3600),-50)
sample(0,3.52,5.66,-32,'water rising')
creak(.35);knock(.78,85,-24,.38,'hull lift')
swish(1.91,.36,-34,'camera')
paper(2.84)
knock(6.52,1340,-32,.083,'hook')
knock(7.29,419,-24,.128,'handshake')
swish(7.56,.43,-31,'dig',177)
for j in range(46):knock(8.05+j*.031+rng.uniform(0,.027),rng.integers(209,940),-37,.061,'gravel')
swish(9.26,.604,-31,'shell lowering',102)
knock(10.49,91,-23,.32,'pool seats')
knock(11.12,370,-24,.147,'boat lands')
knock(11.43,640,-28,.11,'try');knock(11.64,842,-28,.11,'try')
knock(13.65,823,-27,.099,'datum')
for t in (14.41,30.39):
 knock(t,478,-25,.121,'inlet')
 plop(t+.077,430)
sample(14.46,1.01,7.54,-28,'flood one')
creak(16.39)
knock(16.71,74,-23,.426,'lift')
for j in range(20):knock(16.92+.105*j,373+30*(j%4),-34,.069,'wheel rattle')
sample(20.08,7,11.46,-31,'groundwater')
for j in range(7):plop(20.06+j*.553,280+rng.integers(70,380),-34)
swish(24.6,.25,-28,'hand')
sample(25.52,5.51,7.05,-26,'return')
knock(26.72,162,-25,.163,'reseat')
plop(27.27,264,-23)
swish(27.31,.28,-31,'plug removal')
knock(28.98,539,-23,.1,'valve seats')
knock(29.08,820,-27,.1,'valve hinge')
swish(29.54,.48,-33,'camera',280)
sample(30.39,1,12.85,-27.5,'flood two')
plop(31.26,466,-27)
for j in range(9):plop(32.08+j*.893,rng.integers(530,823),-35)
creak(37.87)
u=axis(1.42)
bell=sum(np.exp(-u*d)*a*np.sin(2*np.pi*f*u) for f,d,a in [(1096,3,1),(2473,4,.4),(3396,7,.21),(4841,11,.2)])
add('bell',2432/60,bell,-22,fade=.001)
for t in [40.76,41.10]:
 for lag in [0,.014,.023]:add('clap',t+lag,noise(.094,693,5900)*np.exp(-axis(.094)*48),-32,fade=.001)
paper(41.19)
knock(41.97,1704,-29,.084,'hook')
swish(42.03,.512,-29,'swipe',811)
knock(42.98,159,-24,.166,'chest')
swish(43.55,.54,-34,'toss')
knock(44.81,525,-26,.093,'skimmer')
sample(43.13,2.4,4.27,-38,'water tail')
# Withdrawing the music a little under speech keeps quiet consonants intelligible.
env=uniform_filter1d(maximum_filter1d(abs(v[:,0]),size=7801),size=5921)
speech=np.clip(env*5,0,1)
s[n(41.5):]+=s[:n(3.5)]*np.linspace(.23,.89,n(3.5))[:,None]
bed=gain(s,-24.3)*((1-.30*speech)*np.interp(np.arange(N)/R,[0,38.86,40.32,40.61,41.18,43.39,45],[1,1,.51,.57,.82,.67,.65]))[:,None]
fx*=.81
save('effects',fx);save('bed',bed)
bus=fx+bed+v
bus[-n(.046):]*=np.linspace(1,0,n(.046))[:,None]
sf.write('work/bus.wav',bus,R,subtype='FLOAT')
sp.run(['ffmpeg','-loglevel','error','-y','-i','work/bus.wav','-af','loudnorm=I=-15:LRA=6:TP=-1.8','-ar','48000','-t','45','-c:a','pcm_s16le','assets/mix.wav'],check=True)
with open('effects.csv','w',newline='') as f:
 wr=csv.writer(f,lineterminator='\n')
 wr.writerow(['onset_s','cue','length_s','target_rms_dbfs']);wr.writerows(sorted(events))
print('Cues',len(events),'max fx',np.max(abs(fx)),'master samples',len(read('mix')))
