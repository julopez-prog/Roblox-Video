import soundfile as sf, numpy as np, scipy.signal as sig
from pathlib import Path
S=48000
wav=np.zeros((75*S,2))
def rd(n):
 y,s=sf.read('work/'+n+'.wav',always_2d=True)
 if s!=S:y=sig.resample_poly(y,S,s)
 return y.mean(axis=1)
fx=rd('FX')
def add(t,y,level,pan=0,rate=1,vox=False):
 if rate!=1:y=np.interp(np.arange(0,len(y)-1,rate),np.arange(len(y)),y)
 y=y.copy();N=len(y);k=min(int(.012*S),N//4)
 y[:k]*=np.linspace(0,1,k);y[-k:]*=np.linspace(1,0,k)
 if vox:
  y=sig.sosfilt(sig.butter(2,85,fs=S,btype='highpass',output='sos'),y)
  z=abs(y);rms=np.sqrt(np.mean(y[z>z.max()*.051]**2))
  y=.74*np.tanh(y/rms*.312)*level
 else:y=y/max(1e-6,abs(y).max())*level
 for delay,g,pp in [(0,1,pan),(.052,.063,-pan),(.123,.031,pan)]:
  i=int((t+delay)*S);n=min(N,S*75-i)
  if n>0:wav[i:i+n,:]+=g*y[:n,None]*np.sqrt([1-pp,1+pp])
def speak(n,cues,pan=0,rate=1):
 arr=rd(n)
 for i,(t,a,b) in enumerate(cues):add(t,arr[round(a*S):round(b*S)],1,pan,rate,True)
speak('Kit',[(.02,0,2.61),(2.565,2.82,4.22),(4.12,4.5,5.78)],.07,1.04)
speak('AriB',[(8,0.15,1.75),(10.24,2,5.57),(13.98,6.13,7.25),(26.86,7.79,8.271),(27.65,8.58,9.88),(30.32,10.34,11.53),(32.18,11.9,14.37),(39.65,14.63,16.25),(59.19,16.52,18.11),(63.92,18.58,19.62),(68,19.91,21.87),(73.13,22.25,23.76)],-.065)
speak('Row',[(23.48,.43,1.59)],-.2,1.15)
speak('PhotoB',[(20.29,.06,1.89),(35.47,1.93,3),(38.17,3.27,4.4),(42.02,4.77,7.84),(61.85,8.03,9.97),(65.55,10.1,11.44),(69.94,11.57,13.4),(71.77,13.6,14.87)],.085,1.035)
sf.write('work/lines.wav',wav,S)
def cue(t,a,z,lv=.22,pan=0,rate=1):
 add(t,fx[int(a*S):int(z*S)],lv,pan,rate)
def pop(t,lv=.21,pan=0,rate=1):cue(t,10.01,10.167,lv,pan,rate)
def swipe(t,lv=.16,pan=0,rate=1):cue(t,7.47,8.12,lv,pan,rate)
def clk(t,lv=.18,pan=0,rate=1):cue(t,2.42,2.65,lv,pan,rate)
def snap(t):cue(t-.038,0,.84,.394);cue(t+.32,.84,1.8,.196)
def bonk(t,lv=.27,pan=0,rate=1):cue(t,5.54,6.1,lv,pan,rate)
def squeak(t,lv=.14,pan=0,rate=1):cue(t,5,5.53,lv,pan,rate)
def beep(t,rate=1,lv=.106):cue(t,12.38,12.695,lv,.05,rate)
def ping(t,lv=.2,pan=0,rate=1):cue(t,.83,1.64,lv,pan,rate)
swipe(.01,.10,-.36,1.39);bonk(.488,.134,-.3,1.4)
for a in [.06,2.55,4.1,8.05]:pop(a,.172,.06,1.26)
clk(1.85,.16,-.3);clk(2.11,.14,-.3,1.24);swipe(5.23,.12);snap(5.5);squeak(7.235,.11,.21,1.73)
swipe(8.44,.138,-.3,1.34);cue(9.17,8.43,9.19,.136)
for j,a in enumerate([10.44,11.12,11.84,12.5,13.18,13.81,14.59]):pop(a,.162,-.32+j*.108,.86+.072*j)
beep(14.7,.57);clk(15.43);swipe(15.57,.14,.26,.69);cue(16.64,8.43,9.36,.167,-.2,.52);cue(17.03,2.4,4.44,.118,.2,1.07)
for j in range(4):pop(21.04+.096*j,.071,-.12+j*.08,.72+j*.105)
squeak(22.23,.12,-.2,.83);clk(23.22,.09)
for j in range(6):clk(25.17+j*.55,.158,.05,.87+.082*j)
beep(28.25,.45,.169);bonk(28.91,.168,.19)
squeak(29.41,.126,-.1,.76);squeak(31.06,.161,.1,.88)
swipe(34,.135);clk(34.71);swipe(34.92,.18,.3,1.61);pop(35.5,.14)
squeak(37.52,.095,.15,.76);bonk(38.71,.145,0,.73)
clk(41.48);pop(41.81,.14);clk(44.78);swipe(45.05,.22)
for j in range(10):beep(44.95+j,1 if j<7 else 1.165,.115 if j<9 else .156)
cue(45.19,2.385,4.4,.281,-.2,1.03);squeak(47.22,.219,.26,.73);bonk(47.94,.401,.15,.83);swipe(48.1,.271,-.5,.79)
for j in range(6):pop(48.81+j*.545,.241,-.24+.081*j,.76+j*.093)
ping(49.89,.12);bonk(52.28,.31,-.07,.95);swipe(52.49,.168,.19,1.28);clk(53.27,.267);ping(54.21,.171)
snap(55);clk(58.31);swipe(58.32,.145,.15,1.53);pop(58.65,.19)
pop(61.74,.123,.23,1.58);swipe(64.91,.213,-.23,.92);squeak(66.65,.138,.21,1.73)
cue(67.9,2.41,4.4,.085,.27,1.71);clk(71.68);pop(71.86,.12);clk(74.23);swipe(74.31,.206,.12)
# quiet outdoor air, matched ends
rng=np.random.default_rng(47);bed=sig.sosfilt(sig.butter(2,[120,2900],fs=S,btype='bandpass',output='sos'),rng.standard_normal((75*S,2)),axis=0)
wav+=bed*.00215
wav[:1000]*=np.linspace(0,1,1000)[:,None];wav[-3000:]*=np.linspace(1,0,3000)[:,None]
out=np.tanh(wav*1.39)*.95
print(np.max(abs(out)),np.sqrt(np.mean(out**2)))
sf.write('work/Court.wav',out,S)

