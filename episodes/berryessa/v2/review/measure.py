"""Compare published project files at the same scale. No social video downloads."""
import csv, json, subprocess, sys
from pathlib import Path
from statistics import median
import numpy as np
import soundfile as sf

D=Path(__file__).resolve().parent
V2=D.parent
V1=V2.parent
sys.path.insert(0,str(V1.parents[1]/'analysis'/'engineering-mysteries'))
import analyze as a

def write(file, rows):
    with (D/file).open('w', newline='', encoding='utf8') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

def value(x):
    return round(float(x),3)

def rms(x):
    return 10*np.log10(np.maximum(1e-15,np.mean(x.astype('float64')**2)))

def decode(path, args):
    return subprocess.check_output(['ffmpeg','-v','error','-threads','3','-i',str(path),*args.split(),'-'])

def word_conflict(t,ver):
    # Same badge gate as measure() in the two finish.py scripts.
    a,b,span=(27.04,28.41,.17) if ver==1 else (16.92,18.31,.29)
    u=np.clip((t-a)/span,0,1)
    return (t<b)&(u*u*(3-2*u)>.53)

comparisons=[]
sounds=[]
for ver,folder,name in [(1,V1,'Giant-Drain.mp4'),(2,V2,'Giant-Drain-V2.mp4')]:
    f=np.loadtxt(folder/'framing.csv',delimiter=',')
    audit=json.loads((folder/'audit.json').read_text())
    words=list(csv.DictReader((folder/'words.csv').open(encoding='utf8')))
    t=f[:,1]
    vpath=folder/'assets'/name
    pixels=np.frombuffer(decode(vpath,'-an -vf scale=54:96 -pix_fmt rgb24 -f rawvideo'),np.uint8).reshape(-1,96,54,3)
    assert len(t)==len(pixels)==1350
    diff=np.mean(np.abs(np.diff(pixels.astype('int16'),axis=0)),axis=(1,2,3))
    cuts=1+np.where(diff>28)[0]
    assert cuts.tolist()==audit['large_picture_changes_at_frames']
    runs=np.diff(np.r_[0,cuts,len(t)])/30
    tracks={'encoded_stereo':np.frombuffer(decode(vpath,'-vn -ac 2 -ar 48000 -f f32le'),'<f4').reshape(-1,2)[:2160000]}
    for key,stem in [('effects','effects'),('voice','dialogue'),('score','score' if ver==1 else 'bed')]:
        tracks[key],rate=sf.read(folder/'assets'/(stem+'.wav'),always_2d=True)
        assert rate==48000 and len(tracks[key])==2160000
    def impact(tag,frame):
        changes={}
        for key,y in tracks.items():
            j=frame*1600
            before,after=[rms(y[i:i+48000]) for i in (j-48000,j)]
            changes[key]=value(after-before)
            sounds.append(dict(version=ver,event=tag,track=key,seconds=value(j/48000),
                pre_dBFS=value(before),post_dBFS=value(after),change_dB=value(after-before)))
        return changes
    k=audit['dry_again_at_frame']
    proof=impact('explanation',k)
    if ver==1: impact('before rain reset',int(np.flatnonzero(f[:,9]<0)[0]))
    impact('opening stop' if ver==2 else 'opening at matched time',32)
    view=(f[:,2]==2) if ver==1 else ((f[:,2]>=4)&(f[:,2]<=8))
    lock=[34,37] if ver==1 else [29.2,32.2]
    p,q=[f[round(s*30)] for s in lock]
    def level(x):
        if ver==1:return 360*(x[7]-x[5])*x[9]/72
        return 640*(x[6]-x[8])
    active=np.zeros_like(t,dtype=bool)
    highlight=active.copy()
    for w in words:
        if '200' in w['caption']:
            mask=(t>=float(w['start']))&(t<float(w['end']))
            active |= mask
            if w['word']=='200': highlight|=mask
    joint=np.where(word_conflict(t,ver)&active)[0]
    opening=np.flatnonzero(f[:,9]<0)[0]
    comparisons.append(dict(version=ver,hard_cuts=len(cuts),median_uninterrupted_s=value(median(runs)),max_uninterrupted_s=value(max(runs)),
        first_negative_head_s=value(opening/30),proof_negative_head_s=value(k/30),first_cut_s=value(runs[0]),side_s=value(sum(view)/30),side_pct=value(100*np.mean(view)),
        authored_caption_units=len(words),units_per_min=value(len(words)*60/45),caption_chunks=audit['caption_chunks'],
        caption_pct=value(100*sum(float(w['end'])-float(w['start']) for w in words)/45),
        first_caption_with_200_and_28=value(t[joint[0]]),last_caption_with_200_and_28=value(t[joint[-1]]),
        frames_with_200_and_28=len(joint),frames_highlighting_200_with_28=int(sum(word_conflict(t,ver)&highlight)),
        below_caption_delay_ms=round((next(float(w['start']) for w in words if w['word']=='below')-k/30)*1000),
        proof_window_start_s=lock[0],proof_window_end_s=lock[1],rim_movement_px=value(abs(q[6]-p[6])*640),
        relative_head_change_px_est=value(abs(level(p)-level(q))),integrated_LUFS=audit['integrated_LUFS'],
        proof_sfx_change_db=proof['effects'],proof_master_change_db=proof['encoded_stereo']))
write('versions.csv',comparisons)
write('sound.csv',sounds)
print(comparisons)
tk=a.prepare('tiktok.csv')
yt=a.prepare('youtube.csv')
screen=[r for r in tk if r['sample']=='profile']
high=lambda r:r['views']>=1000000
all_post=[('TikTok','1M+',[p for p in screen if high(p)]),('TikTok','under 1M',[p for p in screen if not high(p)]),
 ('TikTok','duration 35-55',[p for p in screen if 35<=p['duration_s']<=55]),('TikTok','separate dam example',[p for p in tk if p['sample']=='reference']),
 ('YouTube','selected weekly hits',[p for p in yt if p['weekly_rank']]),('YouTube','paired dam examples',[p for p in yt if p['weekly_rank'] in ['1','10']])]
write('benchmarks.csv',[a.summary(plat,name,rows) for plat,name,rows in all_post])
result=[]
for ch in sorted({p['channel'] for p in screen}):
    hi,lo=([p for p in screen if p['channel']==ch and high(p)==value_] for value_ in [True,False])
    if not hi or not lo:continue
    row=dict(channel=ch,high_n=len(hi),lower_n=len(lo))
    for label,key,num in [('like_pct','likes',100),('shares_per_k','shares',1000),('saves_per_k','saves',1000)]:
        row['high_'+label]=a.med(hi,key,num)
        row['lower_'+label]=a.med(lo,key,num)
    result.append(row)
write('within-creator.csv',result)
print('Within-creator direction, high group above lower group',len(result),
    {m:sum(row['high_'+m]>row['lower_'+m] for row in result) for m in ['like_pct','shares_per_k','saves_per_k']})

# Unaltered frames from the two owned masters, rendered at the same scale.
from PIL import Image, ImageDraw, ImageFont
import os
out=Image.new('RGB',(1200,1030),'#0b1626')
pen=ImageDraw.Draw(out)
def face(sz):
    return ImageFont.truetype(os.getenv('REVIEW_FONT','arialbd.ttf'),sz)
pen.text((32,18),'GIANT DRAIN    /    Where the two cuts differ',font=face(34),fill='#fcfcff')
for j,title in enumerate(['The first line','The early result','Two dimensions','The last sheet','The analogy']):
    pen.text((64+227*j,85),title,font=face(19),fill='#b3c9dc')
for version,path,ids in [
    ('V1',V1/'assets'/'Giant-Drain.mp4',[13,50,820,1101,1265]),
    ('V2',V2/'assets'/'Giant-Drain-V2.mp4',[13,50,530,931,1215])]:
    y=121 if version=='V1' else 571
    col='#a9c0da' if version=='V1' else '#62e7ca'
    pen.text((12,y+3),version,font=face(22),fill=col)
    select='+'.join('eq(n'+chr(92)+','+str(n)+')' for n in ids)
    data=decode(path,'-an -vf select='+select+',scale=216:384 -fps_mode passthrough -pix_fmt rgb24 -f rawvideo')
    sz=216*384*3
    assert len(data)==len(ids)*sz
    for j,n in enumerate(ids):
        x=64+227*j
        out.paste(Image.frombytes('RGB',(216,384),data[j*sz:(j+1)*sz]),(x,y))
        pen.text((x,y+392),f'{n/30:.2f} s',font=face(18),fill=col)
out.save(D/'compare.jpg',quality=94)
