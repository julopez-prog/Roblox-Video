"""Re-time the approved takes and insert the two new dry performances."""
from pathlib import Path
import numpy as np
import soundfile as sf
from scipy.signal import resample_poly
import subprocess
from math import gcd
R=48000
src,r=sf.read('../bite/assets/dialogue.wav')
assert r==R
out=src.copy()
old=[line.split('|') for line in Path('../bite/lines.txt').read_text().splitlines()]
changes={28:(37.73,39.76),29:(39.82,40.57),30:(40.66,41.41),39:(52.94,54.37),40:(54.54,55.94),41:(56.1,57.48),42:(58.99,60.43),43:(61.10,62.33),44:(62.4,63.69)}
for a,b in [(11.95,12.38),(37.69,41.43),(52.93,63.8)]: out[round(a*R):round(b*R)]=0
def fit(y,n,rate=1):
    buf=subprocess.check_output(['ffmpeg','-v','error','-ar',str(R),'-ac','2','-f','f32le','-i','-','-af',f'asetrate={round(R*rate)},aresample={R},atempo={len(y)/n/rate:.6f},apad','-t',str(n/R),'-ar',str(R),'-ac','2','-f','f32le','-'],input=y.astype('<f4').tobytes())
    return np.frombuffer(buf,'<f4').reshape(-1,2).astype(float)[:n]
def rms(y):return np.mean(y*y)**.5
def crop(y):
    t=np.where(np.abs(y).max(1)>.006)[0]
    return y[max(0,t[0]-600):t[-1]+1450]
new,sr=sf.read('assets/pickups.wav',always_2d=True)
new=resample_poly(np.broadcast_to(new,(len(new),2)),R,sr,axis=0)
script=[]
for i in range(1,len(old)+1):
    row={39:40,40:41,41:42,42:39}.get(i,i)
    oa,ob,who,line=old[row-1]
    a,b=changes.get(i,(float(oa),float(ob)))
    if i==28: line='Everybody grabbed somebody to hug and cry to!'
    if i in changes or i==9:
        y=src[round(float(oa)*R):round(float(ob)*R)]
        level=rms(y)
        if i==28:y=crop(new[:round(3.49*R)]);level=.107
        if i==9:y=crop(new[round(3.49*R):]);level=.14
        start=round(a*R)
        f=fit(y,round(b*R)-start,1.208 if i==28 else 1.12 if i==9 else 1.)
        f*=min(level/rms(f),.83/np.max(np.abs(f)))
        if i==9:f+=.18*src[start:start+len(f)]
        f[:120]*=np.linspace(0,1,120)[:,None]
        f[-390:]*=np.linspace(1,0,390)[:,None]
        out[start:start+len(f)]+=f
    script.append(f'{a:g}|{b:g}|{who}|{line}')
Path('lines.txt').write_text('\n'.join(script)+'\n',encoding='utf8')
Path('script.txt').write_text('\n'.join(row.split('|')[-1] for row in script if not row.endswith('|'))+'\n',encoding='utf8')
sf.write('assets/dialogue.wav',out,R,subtype='PCM_24')
