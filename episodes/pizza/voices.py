"""Fit isolated performances to story beats, then drive the three faces independently."""
import csv, numpy as np, soundfile as sf
from pathlib import Path
from scipy.signal import resample, butter,sosfilt
sr=48000
def n(t):return round(t*sr)
def write(f,v):sf.write('assets/'+f+'.wav',v,sr,subtype='PCM_16')
phrases=["I paid / this mouse / by the turn.","Big mistake.","My brother / Nico built / a tiny / four-stroke engine.","One slice / per turn?","Deal. / You get / one second.","Slow motion. / Watch the / red dot.","Boom! / Burning gas / pushes the / piston down. / The crank / spins that / heavy flywheel.","Back up. / Exhaust out.","One!","Wait. / The spark’s / gone. / What’s keeping / it moving?","The spinning / flywheel / stores energy. / It keeps / the crank / turning.","Down again. / It pulls in / air and fuel.","Up. / Squeeze it / tight.","Two!","Two turns / between sparks.","Thirty-six / hundred turns / a minute.","That’s sixty / slices a / second!","He even / tipped me.","Keep the crust."]
cuts=[["rae",0.17,3.22],["rae",3.3,4.87],["rae",4.95,8.64],["cap",0.17,2.22],["rae",8.72,11.31],["nico",0.17,3.05],["rae",11.39,16.93],["rae",17.01,19.9],["cap",2.3,3.61],["rae",19.98,23.8],["nico",3.13,7.53],["rae",23.88,27.9],["rae",27.98,30.98],["cap",3.69,4.94],["rae",31.06,33.79],["nico",7.61,10.85],["rae",33.87,36.52],["rae",36.6,38.47],["cap",5.02,6.72]]
rows=[r for r in csv.DictReader(open('cues.csv',encoding='utf8')) if r['dialogue']]
stems={k:np.zeros(n(45)) for k in ['rae','nico','cap']}
lines=[]
for i,(r,(file,start,stop),line) in enumerate(zip(rows,cuts,phrases,strict=True)):
 assert r['dialogue']==line.replace(' / ',' ')
 a,b=float(r['in_s']),float(r['out_s'])
 key=file.split('-')[0]
 y,f=sf.read('assets/'+file+'.wav',always_2d=True)
 assert f==sr
 y=y[n(start):n(stop)].mean(1)
 ids=np.where(abs(y)>np.max(abs(y))*.017)[0]
 y=y[max(0,ids[0]-n(.044)):ids[-1]+n(.065)]
 y=sosfilt(butter(2,85,btype='highpass',fs=f,output='sos'),y)
 scale=min(1.018 if key=='rae' else 1.027 if key=='nico' else 1.01,1.4)
 y=resample(y,min(round(len(y)/scale),n(b-a-.045)))
 ramp=np.linspace(0,1,n(.008))
 y[:len(ramp)]*=ramp;y[-len(ramp):]*=ramp[::-1]
 y*=.116/np.sqrt(np.mean(y*y))
 j=n(a+.023+min(.12,max(0,(b-a-len(y)/sr-.08)/4)))
 stems[key][j:j+len(y)]=np.tanh(y)
 lines.append(f"{key}|{a}|{b}|"+line.replace("’","'"))
Path('lines.txt').write_text('\n'.join(lines)+'\n',encoding='utf8')

env=[]
for k,x in stems.items():
 write(k+'-timed',x)
 vol=np.sqrt(np.mean(x.reshape(2700,800)**2,axis=1))
 v=np.rint(9*np.clip(np.convolve(vol,[.18,.54,.28],'same')/.149,0,1))
 env.append(k+'="'+''.join(str(int(z)) for z in v)+'"')
Path('envelopes.luau').write_text('local voices={'+','.join(env)+'}\nlocal function speak(k,t) return ((voices[k]:byte(math.clamp(math.floor(t*60+.5)+1,1,2700)) or 48)-48)/9 end\n')
write('dialogue',np.tile(sum(stems.values())[:,None],(1,2)))
