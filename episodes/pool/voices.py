"""Fit isolated performances to story beats, then drive the three faces independently."""
import csv, numpy as np, soundfile as sf
from pathlib import Path
from scipy.signal import resample, butter,sosfilt
sr=48000
def n(t):return round(t*sr)
def write(f,v):sf.write('assets/'+f+'.wav',v,sr,subtype='PCM_16')
phrases=['Our pool / set sail. / Our boat / didn’t.','My brother / Nico bet me / five bucks / Captain Cheddar / could ring / that bell.','Fifty-fifty?','Deal.','Nico built / a backyard / in a box. / The mouse / brought his / own ship.','Two tries. / Water from / below. / Rim stays / on yellow.','Nico flooded / the ground / around the pool.','Wrong ship! / WRONG SHIP!','See that water / underneath? / It pushes up. / An empty pool / can float / like a boat.','Pay up.','One try left.','Nico swapped / the plug / for a / one-way valve.','Same flood. / Watch the floor.','Some real pools / have these. / Groundwater / flows in. / Now it pushes / down from / inside, too.','Still on yellow. / Come on, / Captain…','Hey! We said / fifty-fifty!','You get / the pool.']
cuts=[('rae',.24,2.52),('rae',3,7.4),('cap',.22,1.35),('nico',.55,1.42),('rae',7.9,11.52),('rae',12,15.15),('rae',15.51,18.12),('cap',1.74,4.71),('rae',18.62,24.03),('rae',24.41,25.62),('nico',1.76,2.9),('rae',26.06,29.41),('nico-pickup',.6,3.55),('rae',29.97,35.36),('rae',35.78,39.24),('nico',6,8.36),('cap-pickup',.22,2.42)]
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
 scale=min(1.046 if key=='rae' else 1.105 if key=='nico' else 1.,1.4)
 y=resample(y,min(round(len(y)/scale),n(b-a-.045)))
 ramp=np.linspace(0,1,n(.008))
 y[:len(ramp)]*=ramp;y[-len(ramp):]*=ramp[::-1]
 y*=.116/np.sqrt(np.mean(y*y))
 j=n(a+.023+min(.12,max(0,(b-a-len(y)/sr-.08)/4)))
 stems[key][j:j+len(y)]=np.tanh(y)
 lines.append(f"{key}|{a}|{b}|"+line.replace("’","'"))
Path('lines.txt').write_text('\n'.join(lines)+'\n',encoding='utf8')
stems['cap'][n(44.81):]=0
env=[]
for k,x in stems.items():
 write(k+'-timed',x)
 vol=np.sqrt(np.mean(x.reshape(2700,800)**2,axis=1))
 v=np.rint(9*np.clip(np.convolve(vol,[.18,.54,.28],'same')/.149,0,1))
 env.append(k+'="'+''.join(str(int(z)) for z in v)+'"')
Path('envelopes.luau').write_text('local voices={'+','.join(env)+'}\nlocal function speak(k,t) return ((voices[k]:byte(math.clamp(math.floor(t*60+.5)+1,1,2700)) or 48)-48)/9 end\n')
write('dialogue',np.tile(sum(stems.values())[:,None],(1,2)))
