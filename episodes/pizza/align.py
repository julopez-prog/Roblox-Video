"""Optional local forced alignment. Emits an editable cue report, no speech leaves the PC."""
import re,csv,json,urllib.request
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import resample_poly
import onnxruntime as ort

url='https://huggingface.co/Xenova/wav2vec2-base-960h/resolve/a19f851b3d42865797e410752b4c570c871e4825/'
base=Path('work')
base.mkdir(exist_ok=True)
for suffix in ['vocab.json','onnx/model.onnx']:
    target=base/Path(suffix).name
    if not target.exists(): urllib.request.urlretrieve(url+suffix,target)
vocab=json.loads((base/'vocab.json').read_text())
o=ort.SessionOptions()
o.intra_op_num_threads=3
session=ort.InferenceSession('work/model.onnx',sess_options=o,providers=['CPUExecutionProvider'])
voice,hz=sf.read('assets/dialogue.wav')
assert hz==48000
x=resample_poly(voice.mean(1),1,3).astype('float32')
def predict(sample):
    wav=(sample-sample.mean())/(sample.std()+1e-7)
    args={'input_values':wav[None,:]}
    if len(session.get_inputs())>1:args['attention_mask']=np.ones((1,len(wav)),np.int64)
    return session.run(None,args)[0][0]
def decode(logits,letters):
    # CTC trellis with blanks at even states. No merging repeated letters.
    t=np.zeros(2*len(letters)+1,dtype=int)
    t[1::2]=[vocab[ch] for ch in letters]
    skip=(t!=0)&(t!=np.roll(t,2))
    skip[:2]=False
    prev=np.full(len(t),-np.inf)
    prev[0]=0
    trace=[]
    for row in logits:
        c=np.array([prev,np.roll(prev,1),np.roll(prev,2)])
        c[1,0]=-np.inf
        c[2,~skip]=-np.inf
        trace.append(c.argmax(0))
        prev=c.max(0)+row[t]
    j=len(t)-2+prev[-2:].argmax()
    path=[]
    for step in trace[::-1]:
        path.append(j)
        j-=step[j]
    return np.asarray(path[::-1])
out=[]
rows=Path('lines.txt').read_text(encoding='utf-8-sig').strip().splitlines()
for n,row in enumerate(rows):
    who,a,b,text=row.split('|')
    a,b=float(a),float(b)
    tokens=text.replace(' / ',' ').split()
    norm=[re.sub("[^A-Z'|]","",w.upper().replace('-','|')) for w in tokens]
    # Pad with silence rather than injecting adjacent speech.
    sig=x[round(a*16000):round(b*16000)]
    blob=np.pad(sig,2560)
    candidates=[]
    for off in [0,80,160,240]:
        y=predict(blob[off:])
        p=decode(y,'|'.join(norm))
        cursor=0
        obs=[]
        for token in norm:
            active=np.where((p>=1+2*cursor)&(p<2*(cursor+len(token))))[0]
            obs.append([a-.16+off/16000+.0125+.02*i for i in (active[0],active[-1])])
            cursor+=len(token)+1
        candidates.append(obs)
    starts=np.median(candidates,axis=0)
    for k,word in enumerate(tokens):
        out.append([len(out),n,who,word,*np.round(starts[k],4),round(float(np.ptp(np.array(candidates)[:,k,0])),4)])
with open('alignment.csv','w',newline='',encoding='utf8') as f:
    w=csv.writer(f)
    w.writerow(['id','line','voice','word','first_emission_s','last_emission_s','onset_range_s'])
    w.writerows(out)
print(len(out),'words aligned')
