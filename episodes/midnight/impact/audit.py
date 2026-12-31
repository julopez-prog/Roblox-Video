"""Final checks on actual encoded streams, timing, input assets and pose continuity."""
from pathlib import Path
import csv,hashlib,json,subprocess as sp
import numpy as np
import soundfile as sf
from captions import active,rows
A=Path('assets')
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def bins(src):
    x,r=sf.read(src)
    assert r==48000 and x.shape==(3600000,2)
    return np.mean(x.reshape(750,4800,2)**2,axis=(1,2))
def db(v):
    return 10*np.log10(1e-13+v)
v,m,s=[bins(A/(n+'.wav')) for n in ('dialogue','music','effects')]
t=np.arange(750)*.1
report={}
check={}
for name,d in json.loads(Path('delivery.json').read_text()).items():
    path=A/name
    assert digest(path)==d['sha256']
    data=sp.check_output(['ffmpeg','-v','error','-i',str(path),'-vn','-ac','1','-ar','16000','-f','f32le','-'])
    x=np.frombuffer(data,'<f4')[:1200000].reshape(-1,320)
    rms=db(np.mean(x**2,axis=1))
    check[name]=dict(windows_20ms=len(x),silent=int((rms<=-75).sum()),quietest_dbfs=round(float(min(rms)),2),longest_at_or_below_minus_40_seconds=round(float(max(np.diff(np.flatnonzero(np.r_[True,rms>-40,True]))-1))*.02,3))
    assert check[name]['silent']==0 and len(x)==3750
report['delivered_audio']=check
def margin(a,b):
    k=(t>=a)&(t<b)&(db(v)>-35)
    return dict(active_bins=int(sum(k)),speech_over_music_db=round(float(db(v[k].mean()/m[k].mean())),2),speech_over_effects_db=round(float(db(v[k].mean()/s[k].mean())),2),effects_louder_bins=int(sum(v[k]<s[k])))
report['speech_100ms']={str(a)+'-'+str(b):margin(a,b) for a,b in [(0,75),(0,70),(70,75),(54.5,56),(61.1,62.3)]}
fr=np.loadtxt('framing.csv',delimiter=',',skiprows=1)
assert np.allclose(fr[:,0],np.arange(4500)/60,atol=1e-6)
report['framing']=dict(total=len(fr),at_least_two=int(sum(fr[:,3]>=2)),close=int(sum(fr[:,4:].max(axis=1)>=.30)))
starts=np.arange(4500)/60
h=np.zeros(4500)
for a,b,line,(index,color) in active:
    k=(starts>=a)&(starts<b)
    if color=='#ff343b':
        assert all((33<=x<34.89 or 47.90<=x<51.45) for x in starts[k])
    h[k]+=1
assert h.max()==1
for _,_,a,b,*_ in rows:
    assert sum(h[(starts>=a)&(starts<b)])>0
report['captions']=dict(words=len(rows),frames_with_highlight=int(sum(h)),red_frames=sum(int(sum((starts>=a)&(starts<b))) for a,b,l,(n,c) in active if c=='#ff343b'))
catalog={r['number']:r for r in csv.DictReader(Path('../bite/library.csv').open())}
files=set()
for r in csv.DictReader(Path('sound-cues.csv').open()):
    key=r['id']
    file=(Path('../2027/assets/inputs') if key.isalpha() else Path('../bite/assets/library'))/(key+'.mp3')
    if key in catalog:assert digest(file)==catalog[key]['audio_sha256']
    files.add(file)
report['cue_source_files']=len(files)
Path('audit.json').write_text(json.dumps(report,indent=2)+'\n')
with Path('manifest.csv').open('w',newline='',encoding='utf8') as f:
    writer=csv.writer(f,lineterminator='\n')
    writer.writerow(['path','bytes','sha256'])
    for p in sorted(files|set(A.rglob('*'))|{Path(i) for i in ['../2027/assets/pickups.wav','../2027/assets/dialogue.wav','../bite/assets/dialogue.wav','../arg/assets/music.wav','../full75/assets/effects.wav','../assets/street.wav','../assets/foley.wav','../film/assets/foley.wav','../film/assets/cosmos.wav']}):
        if p.is_file():writer.writerow([p.as_posix(),p.stat().st_size,digest(p)])
print(json.dumps(report))
