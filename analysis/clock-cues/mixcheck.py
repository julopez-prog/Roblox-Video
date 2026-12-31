"""Compare speech to the separate beds and test the delivered audio after AAC encoding."""
import json,hashlib,csv,subprocess as sp
from pathlib import Path
import numpy as np
import soundfile as sf

root=Path(__file__).resolve().parent
film=root.parents[1]/'episodes/midnight/bite'
a=film/'assets'
def power(name):
    y,r=sf.read(a/(name+'.wav'))
    assert y.shape==(3600000,2) and r==48000
    return np.mean(y.reshape(750,4800,2)**2,axis=(1,2))

v,m,s=map(power,['dialogue','music','effects'])
with (root/'speech.csv').open('w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('start,end,active_bins,voice_over_music_db,voice_over_effects_db'.split(','))
    times=np.arange(750)/10
    for t,u in [(0,75),(0,33),(33,75),(11.9,12.4),(53,54.5),(58.5,59.9),(70.2,74.6),(73.9,74.5)]:
        keep=(v>10**-3.5)&(times>=t)&(times<u)
        w.writerow([t,u,int(keep.sum())]+[round(10*np.log10(v[keep].mean()/x[keep].mean()),2) for x in (m,s)])

def audio(src):
    return np.frombuffer(sp.check_output(['ffmpeg','-v','error','-i',str(src),'-vn','-ac','1','-ar','16000','-f','f32le','-']),'<f4')[:75*16000]
check={}
for k,d in json.loads((film/'delivery.json').read_text()).items():
    assert hashlib.sha256((a/k).read_bytes()).hexdigest()==d['sha256']
    x=audio(a/k)
    db=10*np.log10(1e-12+np.mean(x.reshape(-1,320)**2,axis=1))
    check[k]=dict(windows=len(db),minimum_dbfs=round(float(db.min()),3),zero_windows=int((db<=-119).sum()),longest_quiet_s=round(float((np.diff(np.flatnonzero(np.r_[True,db>-40,True]))-1).max())*.02,3))
for row in csv.DictReader((film/'library.csv').open()):
    assert hashlib.sha256((a/'library'/(row['number']+'.mp3')).read_bytes()).hexdigest()==row['audio_sha256']
framing=np.loadtxt(film/'framing.csv',delimiter=',',skiprows=1)
assert np.allclose(framing[:,0],np.arange(2250)/30,atol=1.e-6)
check['stage_frames']=dict(total=len(framing),groups=int(sum(framing[:,3]>=2)),close=int(sum(framing[:,4:].max(axis=1)>=.30)))
(root/'audit.json').write_text(json.dumps(check,indent=2)+'\n')
print(check)
