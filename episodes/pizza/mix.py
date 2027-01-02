"""The pizza counter. Voice, music, cylinder, mechanical transients and serving tray."""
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
s[n(42.5):]+=s[n(2):n(4.5)]*np.linspace(0,.54,n(2.5))[:,None]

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
def hiss(t,d,db,tag,low=330,hi=6100):
 u=axis(d)
 z=noise(d,low,hi)
 add(tag,t,z*(.68+.32*np.sin(8.31*u))*np.sin(np.pi*u/d)**.55,db)
def chime(t,pitch,tag):
 u=axis(.671)
 a=sum(np.sin(2*np.pi*f*pitch*u)*am*np.exp(-roll*u) for f,am,roll in [(1,1,5.6),(2.01,.44,7),(3.356,.32,8),(6.64,.14,13)])
 add(tag,t,a,-24,fade=.002)
def spin(t,d,db,speed):
 u=axis(d)
 a=np.cumsum((speed+3*np.sin(6*u)+.6*np.cos(13*u))/R)
 hum=np.sin(6.283*a)+.29*np.sin(6.283*a*2.06)+.08*np.sin(6.283*a*5)
 add('bearing',t,(hum+.32*noise(d,200,2110))*(1+.23*np.cos(2*np.pi*2.16*u)),db,fade=.057)
# Room and opening. Short sounds anticipate or land on an in-frame event.
add('kitchen room',0,noise(45,120,1800),-48)
spin(0,2.326,-32,117)
swish(.018,.332,-27,'opening zip',365)
for j in range(10):knock(.157+j*.198,510-j*18,-36,.103,'ratchet')
knock(2.32,115,-24,.324,'comic stop')
u=axis(.41)
add('brake',2.342,np.sin(2*np.pi*(680*u-559*u*u))*np.sin(3.14*u/.41),-32)
swish(3.49,.312,-33,'pull out')
knock(4.188,604,-30,.116,'glove')
swish(5.834,.445,-30,'slice')
chime(6.516,903,'order up')
knock(8.268,427,-28,.149,'deal')
for t in [9.054,9.554,10.054]:knock(t,1213,-32,.081,'stopwatch')
u=axis(.893)
add('slow down',10.23,np.sin(6.283*(384*u-162*u*u))*np.sin(3.14159*u/.893),-32)
swish(10.959,1.29,-34,'camera push',309)
knock(11.881,850,-27,.131,'pointer')
# Ignition and expansion. Keep transients out of the speech band.
u=axis(.644)
add('ignition',12.65,np.exp(-8.1*u)*(np.sin(6.283*(60*u+2.07*(1-np.exp(-53*u))))+.601*noise(.644,122,2092)),-25,fade=.001)
add('spark',12.65,noise(.103,3100,10520)*np.exp(-38*axis(.103)),-28,fade=.001)
hiss(12.71,4.75,-34,'expansion',90,1534)
spin(12.66,7.54,-34,84)
spin(19.87,7.98,-39,67)
spin(27.56,6.24,-34,118)
for t in (13.52,14.846,16.646,17.461,17.866,18.72,19.35,19.934,20.11,22.84,23.995,24.542,25.94,27.64,28.37,29.836,30.732,31.19,31.937,32.4,32.912,33.54):
 knock(t,369+rng.integers(230),-35,.09,'link tick')
knock(17.474,153,-27,.242,'valve opens')
hiss(17.498,2.429,-32,'exhaust',123,4270)
hiss(19.995,11.167,-39,'induction',440,2220)
hiss(27.71,3.447,-33,'air rush',540,6710)
knock(31.18,234,-27,.172,'valve closes')
u=axis(2.366)
add('compression',31.215,(.38*np.sin(6.283*(135*u+78*u*u))+noise(2.366,100,2800))*(.24+u*u),-31,fade=.003)
for i,t in enumerate([19.95,33.60]):
 chime(t,893+216*i,'slice earned')
 knock(t,418,-29,.086,'counter')
swish(20.564,.174,-32,'reaction',665)
swish(26.085,.261,-31,'cut back',508)
for t in (34.63,35.11,36.61,37.61,38.61,39.61,40.61):knock(t,1090,-33,.114,'timer')
swish(39.248,1.983,-34,'wind up',214)
# 60 rev/s, 30 power pulses per second. Model the tonal engine and the serving tray.
u=axis(1)
train=(1-u*30%1)**3
rev=(1.54*np.sin(6.283185307*120*u)+.421*np.sin(6.283185307*300*u)+noise(1,145,2409)*2)*train
add('sixty turns',41.35,rev,-21,fade=.015)
for j in range(60):
 t=41.35+j/60
 k=j%6
 d=.063
 u=axis(d)
 add('slice',t+.337,(noise(d,417,2978)+np.sin(6.283*(155+k*60)*u))*np.exp(-49*u),-31,(k-2.5)*.12,.002)
knock(42.348,158,-23,.213,'timer stop')
hiss(42.311,.355,-30,'vent',900,4910)
knock(43.24,322,-29,.135,'crust')
swish(43.904,.661,-27,'toss',428)
knock(44.638,191,-24,.167,'catch')
knock(44.783,640,-31,.169,'crumb')
env=uniform_filter1d(maximum_filter1d(abs(v[:,0]),size=6801),size=6841)
speech=np.clip(env*6,0,1)
bed=gain(s,-24.4)*((1-.29*speech)*np.interp(np.arange(N)/R,[0,12.52,12.97,19.7,20.15,27,33.55,34,40,41.35,42,45],[1,.83,.94,.76,.89,1,.69,1,.91,.75,.93,1.]))[:,None]
fx*=min(1,.951/np.max(np.abs(fx)))
save('effects',fx);save('bed',bed)
bus=fx+bed+v
bus[-n(.046):]*=np.linspace(1,0,n(.046))[:,None]
sf.write('work/bus.wav',bus,R,subtype='FLOAT')
sp.run(['ffmpeg','-loglevel','error','-y','-i','work/bus.wav','-af','loudnorm=I=-15:LRA=6:TP=-1.8','-ar','48000','-t','45','-c:a','pcm_s16le','assets/mix.wav'],check=True)
with open('effects.csv','w',newline='') as f:
 wr=csv.writer(f,lineterminator='\n')
 wr.writerow(['onset_s','cue','length_s','target_rms_dbfs']);wr.writerows(sorted(events))
print('Cues',len(events),'max fx',np.max(abs(fx)),'master samples',len(read('mix')))
