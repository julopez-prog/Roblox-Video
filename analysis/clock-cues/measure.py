"""Generate two independent descriptive studies and the edit's scorecard."""
import csv, json, statistics as stats, hashlib
from pathlib import Path

D=Path(__file__).resolve().parent
B=D.parents[1]/'episodes/midnight/bite'

def rows(p):
    return list(csv.DictReader(p.open(encoding='utf8')))
def save(p,items):
    with (D/p).open('w',encoding='utf8',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=items[0].keys(),lineterminator='\n')
        writer.writeheader()
        writer.writerows(items)

# Purposeful selection of short voices and effects, not a random feed sample.
pick=[2,3,4,5,8,9,10,14,15,16,17,18,21,23,24,26,28,32,33,34,36,37,39,41,42,44,46,47,48,49,50,51,52,54,55,57,59,60,61,62,67,68,69,71,72,73,74,76,80,81,83,85,87,88,90,93,94,95,96,97,98,105,106,107,108,109,110,124,131,133]
clips=rows(D/'clips.csv')
assert len(clips)==len({(x['tag'],x['page_slot']) for x in clips})==70
measures={}
for tag in ['reaction','lol','shocked','celebrate','combined']:
    x=[float(r['listed_seconds']) for r in clips if r['tag']==tag or tag=='combined']
    measures[tag]=dict(n=len(x),median_s=stats.median(x),max_s=max(x),under_6=sum(k<6 for k in x))
fx=[]
for row in rows(B/'library.csv'):
    if int(row['number']) not in pick:continue
    x= B /'assets/library'/ (row['number']+'.mp3')
    assert hashlib.sha256(x.read_bytes()).hexdigest()==row['audio_sha256']
    fx.append({k:v for k,v in row.items() if k!='audio_sha256'})
assert len(fx)==len(set(pick))==len({r['source'] for r in fx})==70
save('audio70.csv',fx)
first=[float(r['first_active_s']) for r in fx]
peak=[float(r['loudest_s']) for r in fx]
cues=rows(B/'sound-cues.csv')
assert all(int(c['id']) in pick for c in cues)
duration=[round(float(c['cut_out'])-float(c['cut_in']),4) for c in cues]
measures['supplied_audio']=dict(n=len(fx),median_first_s=stats.median(first),over_200ms=sum(a>.2 for a in first),median_peak_s=stats.median(peak),median_seconds=stats.median(float(r['duration_s']) for r in fx))
measures['edit']=dict(events=len(cues),distinct_files=len({r['id'] for r in cues}),median_selected_s=stats.median(duration),sum_selected_s=round(sum(duration),2),under_1s=sum(v<1 for v in duration))
(D/'summary.json').write_text(json.dumps(measures,indent=2)+'\n')
print(measures)
if (B/'measurement.json').is_file():
    rows70={r['measure']:r for r in rows(D.parent/'town70/comparison.csv') if r['subset']=='all'}
    arg=json.loads((B.parent/'arg/measurement.json').read_text())
    new=json.loads((B/'measurement.json').read_text())
    out=[]
    for m in ('cpm','median_hold','hold3_pct','moved_pct','motion50','saturation','hook_sat'):
        f=100 if m in ('saturation','hook_sat') else 1
        out.append(dict(measure=m,higher_like=rows70[m]['H'],lower_like=rows70[m]['L'],ARG=round(f*arg[m],5),Bite=round(f*new[m],5)))
    save('compare.csv',out)
