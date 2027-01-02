"""CTC emission to acoustic onset. Inspect unstable entries in timing.csv before encoding."""
from pathlib import Path
import numpy as np, soundfile as sf, csv
voice=sf.read('assets/dialogue.wav')[0][:,0]
env=np.sqrt(np.mean(voice.reshape(-1,240)**2,axis=1))
lines=Path('lines.txt').read_text(encoding='utf8').splitlines()
rows=list(csv.DictReader(open('alignment.csv',encoding='utf8')))
timing=[]
audit=[]
for i,line in enumerate(lines):
    who,a,b,script=line.split('|')
    lo=round(float(a)*200)
    hi=round(float(b)*200)
    words=[r for r in rows if int(r['line'])==i]
    starts=[]
    for j,r in enumerate(words):
        x=round(float(r['first_emission_s'])*200)
        start=max(lo,x-6)
        # When a distinct attack is visible, use the end of the preceding quiet interval.
        edges=[]
        for k in range(max(x-17,lo+2),min(x+1,hi-2)):
            if max(env[k-2:k])<.009 and max(env[k:k+3])>.015:
                edges.append(k)
        if edges:start=edges[-1]
        if j==0:
            idx=np.where(env[lo:hi]>.009)[0]
            if len(idx) and abs(idx[0]+lo-x)<30:start=int(idx[0])+lo
        if starts:start=max(start,starts[-1]+6)
        starts.append(start)
        audit.append([r['id'],r['word'],round(x/200,3),start/200,(start-x)*5])
    stop=min(hi,max(starts[-1]+6,lo+int(np.where(env[lo:hi]>.008)[0][-1])+6))
    timing.append(' '.join(f'{s/200:.3f}' for s in starts)+'|'+f'{stop/200:.3f}')
Path('onsets.txt').write_text('\n'.join(timing)+'\n')
with open('timing.csv','w',newline='') as fp:
    w=csv.writer(fp,lineterminator='\n')
    w.writerow(['word_id','token','ctc','onset_s','adjustment_ms'])
    w.writerows(audit)
