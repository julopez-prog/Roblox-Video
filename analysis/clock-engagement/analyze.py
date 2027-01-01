"""Recompute from the saved, de-duplicated snapshots with Python 3.12 and NumPy."""
from collect import read,write,ROOT
from recent import candidates,age
import numpy as np
import json,math
from datetime import datetime
from statistics import median
owner=json.loads((ROOT/'owner.json').read_text())
anchor=owner['last_chart_hour']
V=owner['views']
fields=['likes','comments','shares','saves']
def rates(r):
    pct={k+'_pct':100*r[k]/r['views'] for k in fields}
    pct['lcs_pct']=sum(pct[k+'_pct'] for k in fields[:3])
    pct['lcss_pct']=pct['lcs_pct']+pct['saves_pct']
    return pct
target={'views':V,**rates(owner)}
def load(name):
    rows=read(name+'.csv')
    for r in rows:
        r['handle']=r['url'].split('/')[3]
        for k in fields+['views','seconds']:
            r[k]=int(r[k])
            assert r[k]>=0
        assert r['views']>0 and r['seconds']>0 and r['url'].endswith(r['post_id'][3:])
        r['age_hours']=float(r['age_hours'])
        dt=(datetime.fromisoformat(r['checked_utc'])-datetime.fromisoformat(r['posted_utc'])).total_seconds()/3600
        assert abs(r['age_hours']-dt)<.002
        r['followers']=int(r['followers']) if r['followers'] else None
        r.update(rates(r))
    return rows
archive=load('archive')
raw=load('recent')
recent=[r for r in raw if r['age_hours']<24 and r['age_hours']>=0 and r['roblox_text']=='1']
allposts=archive+recent
assert len(set(r['post_id'] for r in archive+raw))==len(archive)+len(raw)
assert len(archive)==123
assert all(r['post_id'] in {x['post_id'] for x in candidates()} for r in raw)
def unique(g):
    result={}
    for r in sorted(g,key=lambda r:(abs(r['age_hours']-anchor),r['post_id'])):
        result.setdefault(r['handle'],r)
    return list(result.values())
def within(g,field,a,b):
    return [r for r in g if a<=r[field]<b]
age_peers=within(recent,'age_hours',6,14)
groups={
    'first_day':recent,
    '6_to_14h':age_peers,
    '8_to_12h':within(recent,'age_hours',8,12),
    'one_per_creator':unique(recent),
    'one_per_creator_6_to_14h':unique(age_peers),
    '60_to_90s':within(recent,'seconds',60,91),
    '60_to_90s_6_to_14h':within(age_peers,'seconds',60,91),
    'town_in_caption':[r for r in recent if r['town_text']=='1'],
    'half_to_double_views':within(recent,'views',35,139),
    'at_most_500_views':within(recent,'views',1,501),
    'over_500_views':within(recent,'views',501,10**12),
    'first_day_14_to_24h':within(recent,'age_hours',14,24),
    'first_day_0_to_6h':within(recent,'age_hours',0,6),
    'under_1000_followers':[r for r in recent if r['followers'] is not None and r['followers']<1000],
    'under_5000_followers':[r for r in recent if r['followers'] is not None and r['followers']<5000],
    'under_5000_followers_6_to_14h':[r for r in age_peers if r['followers'] is not None and r['followers']<5000],
    'archive':archive,
    'archive_extra':[r for r in archive if r['source']=='extended'],
    'original_high':[r for r in archive if r['source']=='original' and r['band']=='H'],
    'original_low':[r for r in archive if r['source']=='original' and r['band']=='L'],
    'combined_descriptive_only':allposts
}
def summary():
    rows=[]
    for name,g in groups.items():
        if not g:continue
        for metric,point in target.items():
            v=np.array([r[metric] for r in g])
            q1,m,q3=np.percentile(v,[25,50,75])
            rows.append(dict(group=name,n=len(g),creators=len(unique(g)),metric=metric,
                owner=round(point,5),min=round(float(min(v)),5),p25=round(float(q1),5),
                median=round(float(m),5),p75=round(float(q3),5),max=round(float(max(v)),5),
                below=int(sum(v<point)),tied=int(sum(v==point)),above=int(sum(v>point)),
                pct_strictly_below=round(float(np.mean(v<point)*100),2)))
    write('benchmarks.csv',rows)
    context=[]
    for name,g in groups.items():
        if not g:continue
        follows=[r['followers'] for r in g if r['followers'] is not None]
        context.append(dict(group=name,posts=len(g),creators=len(unique(g)),median_age_h=median(r['age_hours'] for r in g),
            median_seconds=median(r['seconds'] for r in g),known_followers=len(follows),median_followers=median(follows) if follows else '',
            zero_share_posts=sum(r['shares']==0 for r in g),zero_save_posts=sum(r['saves']==0 for r in g),
            neither=sum(r['shares']==r['saves']==0 for r in g),
            creator_field_present=sum(bool(r['creator_flag']) for r in g) if all('creator_flag' in r for r in g) else ''))
    write('context.csv',context)
    write('rates.csv',[dict(post_id=r['post_id'],sample=r['source'],**{k:round(r[k],6) for k in target}) for r in allposts])
    write('groups.csv',[dict(group=k,post_id=r['post_id']) for k,g in groups.items() for r in g])
def uncertainty():
    # Independent-view illustrations only. Cluster resampling for reference medians.
    z=1.959964
    p=owner['likes']/V
    den=1+z*z/V
    c=(p+z*z/(2*V))/den
    w=z*math.sqrt(p*(1-p)/V+z*z/(4*V*V))/den
    notes={'like_wilson_pct':[100*(c-w),100*(c+w)],'zero_one_sided_upper_pct':100*(1-0.05**(1/V)),
           'reported_mean_pct_of_duration':100*owner['average_seconds_displayed']/owner['seconds'],
           'time_divided_by_views':owner['play_seconds_displayed']/V}
    rng=np.random.default_rng(2075)
    for k in ['first_day','6_to_14h','original_high','original_low']:
        g=groups[k]
        if not g:continue
        blocks=[np.array([[r[m] for m in ['views','likes_pct','lcs_pct','shares_pct','saves_pct']] for r in g if r['handle']==h])
                for h in sorted(set(r['handle'] for r in g))]
        idx=rng.integers(len(blocks),size=(5000,len(blocks)))
        b=np.array([np.median(np.concatenate([blocks[i] for i in s]),axis=0) for s in idx])
        info={m+'_median_bootstrap_95':np.percentile(b[:,i],[2.5,97.5]).tolist() for i,m in enumerate(['views','likes_pct','lcs_pct','shares_pct','saves_pct'])}
        for m in ['shares','saves']:
            rate=median(r[m]/r['views'] for r in g)
            info[m+'_expected_at_69']=V*rate
            info[m+'_p_zero_at_69']=(1-rate)**V
            info[m+'_observed_zeros']=sum(r[m]==0 for r in g)
        notes[k]=info
    (ROOT/'uncertainty.json').write_text(json.dumps(notes,indent=2)+'\n',encoding='utf8')
if __name__=='__main__':
    summary()
    uncertainty()
    for k,g in groups.items():
        if g:print(k,len(g),len(unique(g)),*[round(median(r[m] for r in g),3) for m in target],sum(r['likes_pct']<target['likes_pct'] for r in g))
