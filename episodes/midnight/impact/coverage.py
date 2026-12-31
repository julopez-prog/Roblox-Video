"""Local shot checks. These are separate from the public visual detector."""
from pathlib import Path
import csv,json,math,subprocess
import numpy as np
import cv2
import soundfile as sf
actors=list(csv.DictReader(Path("acting.csv").open()))
levels={}
for bus in ("effects","music","dialogue"):
    x,r=sf.read(f"assets/{bus}.wav",always_2d=True)
    assert r==48000 and len(x)==3600000
    levels[bus]=10*np.log10(np.maximum(1.e-12,np.mean(x.reshape(750,4800,2)**2,axis=(1,2))))
def read(path):
    cmd=['ffmpeg','-loglevel','error','-threads','3','-i',str(path),'-an','-vf','fps=12,scale=108:192','-pix_fmt','bgr24','-f','rawvideo','-']
    a=np.frombuffer(subprocess.check_output(cmd),np.uint8).reshape(-1,192,108,3)
    assert len(a)==900
    b=np.array([[cv2.cvtColor(v,cv2.COLOR_BGR2HSV)[:,:,1].mean(),cv2.cvtColor(v,cv2.COLOR_BGR2GRAY).mean()] for v in a])/2.55
    return b
a=read('../2027/assets/Watch-the-Clock-2027-Phone.mp4')
b=read('assets/Watch-the-Clock-Impact-Phone.mp4')
framing=np.loadtxt("framing.csv",skiprows=1,delimiter=",")
def summary(start,end):
    frames=framing[(framing[:,0]>=start)&(framing[:,0]<end)]
    ts=np.arange(900)/12
    take=(ts>=start)&(ts<end)
    mask=(np.arange(750)*.1>=start)&(np.arange(750)*.1<end)&(levels["dialogue"]>-35)
    prior,current=[np.round(np.median(s[take],axis=0),2).tolist() for s in (a,b)]
    return dict(seconds=[start,end],people_2plus_pct=round(float(np.mean(frames[:,3]>=2))*100,2),
                close_pct=round(float(np.mean(frames[:,4:].max(1)>=.30))*100,2),
                previous_sat_luma=prior,impact_sat_luma=current,
                with_speech=int(mask.sum()),louder_effects=int((levels["effects"][mask]>levels["dialogue"][mask]).sum()))
sections=dict(hook=[0,2.2],classroom=[10.066,14.36],restroom=[14.36,18.9],rocket=[18.9,22.94],arrival=[33,34.89],
              hug=[37.73,39.76],flinch=[43.39,44.01],swallow=[47.9,51.45],press=[54.54,55.94],palate=[57.58,58.96],finale=[70,75])
counts=dict(voice_beats=len(actors),named_states=len(set(v[k] for v in actors for k in ['first','landing'])),
            change_beats=sum(v["first"]!=v["landing"] for v in actors))
result=dict(acting=counts,sections={n:summary(*span) for n,span in sections.items()})
Path('coverage.json').write_text(json.dumps(result,indent=2)+'\n')
print(counts)
for name,segment in result["sections"].items():
    print(name,segment['previous_sat_luma'],segment['impact_sat_luma'],segment['louder_effects'],segment['with_speech'])
