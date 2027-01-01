"""Recheck three owned masters and the engineering counter snapshot. No web scraping."""
from pathlib import Path
import csv, json, os, re, subprocess, sys
from statistics import median

import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
V1 = HERE.parents[1]
V2, V3 = V1/'v2', V1/'v3'
sys.path.insert(0, str(V1.parents[1]/'analysis'/'engineering-mysteries'))
import analyze as counters

def write(name, rows):
    with (HERE/name).open('w', newline='', encoding='utf8') as out:
        w = csv.DictWriter(out, fieldnames=list(rows[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

def decode(path, args):
    return subprocess.check_output(['ffmpeg','-v','error','-threads','4','-i',str(path),*args,'-'])

def db(x):
    return float(10*np.log10(np.maximum(1e-15,np.mean(np.square(x,dtype='float64')))))

def r(x):
    return round(float(x), 3)

def runs(mask):
    edges = np.flatnonzero(np.diff(np.r_[False,mask,False]))
    return edges.reshape(-1,2)

def loudness(path):
    p = subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',str(path),'-af','ebur128=peak=true','-f','null','-'],
                       capture_output=True, text=True, check=True)
    return float(re.search(r'I:\s+([-.\d]+)',p.stderr.split('Summary:')[-1])[1])

versions, sounds, shots, points, movies = [],[],[],[],[]
for v,base in enumerate([V1,V2,V3],1):
    name = 'Giant-Drain'+('' if v==1 else '-V'+str(v))+'.mp4'
    movie = base/'assets'/name
    movies.append(movie)
    log = np.loadtxt(base/'framing.csv',delimiter=',')
    check = json.loads((base/'audit.json').read_text())
    words = list(csv.DictReader((base/'words.csv').open(encoding='utf-8-sig')))
    frames = np.frombuffer(decode(movie,'-an -vf scale=54:96 -pix_fmt rgb24 -f rawvideo'.split()),
                           dtype=np.uint8).reshape(-1,96,54,3)
    assert len(log)==len(frames)==1350 and np.allclose(log[:,1],np.arange(1350)/30,atol=.00001)
    change = np.mean(np.abs(np.diff(frames.astype('int16'),axis=0)),axis=(1,2,3))
    cuts = 1+np.flatnonzero(change>28)
    assert cuts.tolist()==check['large_picture_changes_at_frames']
    boundaries = np.r_[0,cuts,len(log)]
    times = np.diff(boundaries)/30
    for a,b in zip(boundaries,boundaries[1:]):
        shots.append(dict(version=v,first_frame=a,end_exclusive=b,start_s=r(a/30),run_s=r((b-a)/30),
                          delta_at_start=r(change[a-1]) if a else ''))
    t = np.arange(len(log))/30
    mode = log[:,2].astype(int)
    side = np.isin(mode, {1:[2],2:[4,5,6,7,8],3:[5,7,8,11]}[v])
    neg = log[:,9]<0
    proof = int(np.flatnonzero(neg & (t>28))[0]) if v!=1 else int(np.flatnonzero(neg & (t>33))[0])
    assert proof==check['dry_again_at_frame']
    first = int(np.flatnonzero(neg)[0])
    pre,post = log[proof-45],log[proof+45]
    def head(p):
        if v==1:
            return 360*(p[7]-p[5])*p[9]/72
        return 640*(p[6]-p[8])
    below = next(float(w['start']) for w in words if w['word']=='below')
    # Use decoded stereo output, not the mix file. Compare equal 1s windows.
    stereo = np.frombuffer(decode(movie,'-vn -ac 2 -ar 48000 -f f32le'.split()),'<f4').reshape(-1,2)[:2160000]
    tracks = {'master':stereo}
    for key,stem in [('effects','effects'),('voice','dialogue'),('music','score' if v==1 else 'bed')]:
        tracks[key],hz = sf.read(base/'assets'/(stem+'.wav'),always_2d=True)
        assert hz==48000 and len(tracks[key])==2160000
    deltas = {}
    for event,k in [('narrated',proof),('first_crossing',first)]:
        j = k*1600
        for key,y in tracks.items():
            a,b = [db(y[i:i+48000]) for i in [j-48000,j]]
            sounds.append(dict(version=v,event=event,frame=k,seconds=r(k/30),track=key,
                               before_dBFS=r(a),after_dBFS=r(b),delta_dB=r(b-a)))
            deltas[event,key] = r(b-a)
    rim = next(float(w['start']) for w in words if w['word'].lower().strip('.,?!')=='rim')
    # Track caption position changes in the middle of each phrase.
    def level(u):
        if v==1:
            return .207 if 23.43<=u<29.65 or 40<=u<43.48 else .747
        if v==2:
            return .177 if u<1.93 or 3.36<=u<7.15 or 19.45<=u<24.61 or 37.06<=u<39.47 or u>=42.63 else .777
        if u<2.83 or 6.57<=u<10 or 17.36<=u<23.95 or 31.24<=u<39.2 or u>=41.36:
            return .165
        return .5 if 39.2<=u<41.36 else .774
    positions = np.array([level(u) for u in t])
    labels = np.array([next((w['caption'] for w in words if float(w['start'])<=u<float(w['end'])),'') for u in t])
    jumps = np.flatnonzero((np.diff(positions)!=0)&(labels[1:]==labels[:-1])&(labels[1:]!=''))+1
    versions.append(dict(version=v,frames=len(log),cuts=len(cuts),median_run_s=r(median(times)),longest_run_s=r(max(times)),
                  first_cut_s=r(times[0]),first_below_s=r(first/30),
                  hold_after_first_s=r((cuts[0]-first)/30) if first<cuts[0] else '',
                  first_spoken_rim_cue_s=rim,proof_s=r(proof/30),caption_minus_crossing_ms=round((below-proof/30)*1000),
                  proof_rim_drift_px=r(abs(pre[6]-post[6])*640),relative_level_change_px=r(abs(head(post)-head(pre))),
                  section_s=r(sum(side)/30),section_pct=r(100*side.mean()),longest_section_s=r(max(b-a for a,b in runs(side))/30),
                  caption_units=len(words),units_min=r(len(words)/.75),phrases=sum(int(w['index'])==0 for w in words),
                  caption_pct=r(100*sum(float(w['end'])-float(w['start']) for w in words)/45),
                  caption_position_change_within_phrase_s=' '.join(str(r(i/30)) for i in jumps),
                  LUFS=loudness(movie),proof_effects_dB=deltas['narrated','effects'],proof_mix_dB=deltas['narrated','master']))
    if v==3:
        for k in [521,572]:
            p,q=log[k-1,3:5],log[k,3:5]
            points.append(dict(frame=k,seconds=r(k/30),prior_x_pct=r(100*p[0]),next_x_pct=r(100*q[0]),
                               prior_y_pct=r(100*p[1]),next_y_pct=r(100*q[1]),
                               phone_distance_px=r(np.linalg.norm((q-p)*[360,640]))))
        drop = (t>=27.20)&(t<29.66)
        assert not np.any(mode[drop]==2)
        assert np.all(mode[drop]==8)
        lab=runs(mode==2)
        assert len(lab)==4
        # Match the time gates in the V3 scene files. Signal if a future edit changes them.
        assert '4.04-.823*ramp(t,27.2,29.66)' in (base/'bench.luau').read_text()
        assert 'feed(t-.55*u,5.32)' in (base/'journey.luau').read_text()
        assert '3+3*ramp(t,10,11.93)' in (base/'surface.luau').read_text()
        details = dict(lab_intervals_s=[[r(a/30),r(b/30)] for a,b in lab],
                       workshop_s=r(sum(mode==2)/30),workshop_absence_s=r((lab[1,0]-lab[0,1])/30),
                       model_fall_frames=int(drop.sum()),model_fall_seen_in_lab=int((drop&(mode==2)).sum()),
                       visible_outlet_frames=int(sum(mode==10)),earliest_outlet_spray_input_s=r(t[mode==10][0]-.55-5.32),
                       full_discharge_from_s=11.93,full_discharge_until_s=27.60,
                       start_of_visible_lake_fall_s=27.6,spoken_prediction_end_s=28.17,
                       time_from_bet_end_to_first_rim_s=r(rim-5.07),split_s=r(sum((t>=39.20)&(t<41.36))/30))
        (HERE/'experiment.json').write_text(json.dumps(details,indent=2)+'\n')
write('versions.csv',versions)
write('audio.csv',sounds)
write('shots.csv',shots)
write('tracker.csv',points)
