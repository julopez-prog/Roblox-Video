"""Robustness checks without new data or any assumptions about the owner's follower count."""
from itertools import combinations
from math import comb
from statistics import median
from analyze import recent,groups,owner,V
from collect import write

# Choose a single pair per account by age alone. Use the strictest of the
# exploratory gaps (1, 2, 4, 6 hours) and publish all four specifications.
pairs=[]
summary=[]
for gap in [1,2,4,6]:
    comparisons=[]
    for handle in sorted({r['handle'] for r in recent}):
        pool=[r for r in recent if r['handle']==handle]
        possible=[p for p in combinations(pool,2) if abs(p[0]['age_hours']-p[1]['age_hours'])<=gap]
        if not possible:continue
        chosen=min(possible,key=lambda p: sum(abs(r['age_hours']-owner['last_chart_hour']) for r in p))
        high,low=sorted(chosen,key=lambda r:r['views'],reverse=True)
        if high['views']==low['views']:continue
        comparisons.append((high,low))
        pairs.append(dict(gap_limit_h=gap,higher_views_id=high['post_id'],lower_views_id=low['post_id'],
                          signed_age_gap_h=round(high['age_hours']-low['age_hours'],3)))
    for k in ['likes_pct','comments_pct','shares_pct','saves_pct']:
        differences=[a[k]-b[k] for a,b in comparisons]
        summary.append(dict(gap_limit_h=gap,metric=k,creators=len(comparisons),
                            higher=sum(x>0 for x in differences),equal=sum(x==0 for x in differences),
                            lower=sum(x<0 for x in differences),median_delta_pp=round(median(differences),5)))
write('pairs.csv',pairs)
write('paired-results.csv',summary)

# Mixture of fixed-rate binomials. This describes count noise, not a test
# of whether the current upload will eventually reach a particular audience.
def tail(p):
    return sum(comb(V,j)*p**j*(1-p)**(V-j) for j in range(owner['likes'],V+1))
rows=[]
for name,g in groups.items():
    if not g:continue
    probs=[tail(r['likes']/r['views']) for r in g]
    rows.append(dict(group=name,n=len(g),mean_probability_nine_or_more=round(sum(probs)/len(g),6)))
write('small-sample.csv',rows)
