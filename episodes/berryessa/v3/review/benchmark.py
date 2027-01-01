"""Recompute medians from the same public snapshot as V1 and V2."""
import csv, sys
from pathlib import Path
from statistics import median
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[3]/'analysis'/'engineering-mysteries'))
import analyze as a

def write(file, data):
    with (HERE/file).open('w',encoding='utf8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(data[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(data)

tt=a.prepare('tiktok.csv')
yt=a.prepare('youtube.csv')
profile=[p for p in tt if p['sample']=='profile']
chart=[p for p in yt if p['weekly_rank']]
other=[p for p in yt if not p['weekly_rank'] and p['channel'] in {q['channel'] for q in chart}]
assert (len(profile),len(tt),len(chart),len(other),len(yt))==(71,72,8,78,234)
def split(g):
    return [p for p in g if p['views']>=1000000],[p for p in g if p['views']<1000000]
def matched(g):
    return [p for p in g if 35<=p['duration_s']<=55]
rows=[]
for tag,g in [('profile',profile),('age 24 to under 168 hours',[p for p in profile if 24<=p['age_h']<168])]:
    for suffix,m in zip(['1M+','under 1M'],split(g)):
        rows.append(a.summary('TikTok',tag+' '+suffix,m))
for tag,g in [('profile duration 35-55',matched(profile)),('handpicked dam outside profile',[p for p in tt if p['sample']=='reference']),
              ('everyday',[p for p in profile if p['category']=='everyday']),
              ('infrastructure',[p for p in profile if p['category']=='infrastructure'])]:
    rows.append(a.summary('TikTok',tag,g))
for tag,g in [('weekly picks',chart),('other posts by weekly creators',other),
              ('weekly picks 35-55',matched(chart)),('other posts by weekly creators 35-55',matched(other))]:
    rows.append(a.summary('YouTube',tag,g))
write('benchmarks.csv',rows)
paired=[]
for channel in sorted({p['channel'] for p in profile}):
    hi,lo=split([p for p in profile if p['channel']==channel])
    if not hi or not lo:
        continue
    row=dict(channel=channel,n_high=len(hi),n_lower=len(lo))
    for k in ['shares','saves','likes']:
        row[k+'_higher_per_k']=a.med(hi,k,1000)
        row[k+'_lower_per_k']=a.med(lo,k,1000)
    paired.append(row)
write('paired.csv',paired)
# Dropping each creator in turn tests whether one large account dominates the comparison.
sensitivity=[]
for channel in sorted({p['channel'] for p in profile}):
    hi,lo=split([p for p in profile if p['channel']!=channel])
    row=dict(omitted=channel,n_high=len(hi),n_lower=len(lo))
    for k in ['shares','saves','likes']:
        row[k+'_ratio']=round(median(a.rate(p,k,1000) for p in hi)/median(a.rate(p,k,1000) for p in lo),3)
    sensitivity.append(row)
write('sensitivity.csv',sensitivity)
for k in ['shares','saves','likes']:
    ratios=[r[k+'_ratio'] for r in sensitivity]
    print(k, min(ratios), max(ratios), sum(r[k+'_higher_per_k']>r[k+'_lower_per_k'] for r in paired), len(paired))
