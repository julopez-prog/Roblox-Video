"""The edit, live monitor, subtitles and cue sheet share this integer-frame clock."""
import math,csv,json
from pathlib import Path
FPS=60
def frame(t):return int(math.floor(float(t)*FPS+.5))
def tc(i):
    n=round(i*1000/FPS)
    return f'00:00:{n//1000:02d},{n%1000:03d}'
def lane(line):
    # Select once per spoken line to keep the highlight stable across camera cuts.
    if line in [7,10,11]:return .799
    if line==25:return .847
    if line in [19,21,26]:return .116
    return .144
def rich(text,k):
    return ' '.join('<font color="#FFDC28">'+v+'</font>' if i==k else v for i,v in enumerate(text.split()))
def rows(file):return Path(file).read_text(encoding='utf-8-sig').strip().splitlines()
lines=rows('lines.txt')
onsets=rows('onsets.txt')
assert len(lines)==len(onsets)
words=[];phrases=[];timeline=[None]*(45*FPS)
for n,(line,cues) in enumerate(zip(lines,onsets)):
    who,lo,hi,text=line.split('|')
    raw,stop=cues.split('|')
    a=[float(x) for x in raw.split()]+[float(stop)]
    assert len(a)==len(text.replace(' / ',' ').split())+1 and float(lo)<=a[0] and a[-1]<=float(hi)
    k=0
    for phrase in text.split(' / '):
        tokens=phrase.split()
        phrases.append((frame(a[k]),frame(a[k+len(tokens)]),phrase))
        for j,word in enumerate(tokens):
            start,end=frame(a[k]),frame(a[k+1])
            assert start<end and (not words or words[-1]['end_frame']<=start)
            r=dict(id=len(words),line=n,voice=who,word=word,phrase=phrase,index=j,
                   onset_s=a[k],start_frame=start,end_frame=end,start_s=round(start/FPS,6),
                   end_s=round(end/FPS,6),snap_ms=round(1000*(start/FPS-a[k]),4),lane=lane(n))
            words.append(r)
            timeline[start:end]=[r]*(end-start)
            k+=1
if __name__=='__main__':
    with open('words.csv','w',encoding='utf8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=words[0].keys(),lineterminator='\n')
        w.writeheader();w.writerows(words)
    with open('assets/Giant-Drain-V5.srt','w',encoding='utf8',newline='\n') as f:
        for i,(a,b,c) in enumerate(phrases):
            if i:print(file=f)
            print(i+1,tc(a)+' --> '+tc(b),c,sep='\n',file=f)
    print(len(words),'words',len(phrases),'phrases. Maximum cue quantization in milliseconds',max(abs(w['snap_ms']) for w in words))
