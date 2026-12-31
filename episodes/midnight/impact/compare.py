"""Rebuild comparison from the actual H/L rows and the detector output from both phone encodes."""
from pathlib import Path
from statistics import mean, median
import csv,json
import numpy as np
study=Path("../../../analysis/town70")
posts=list(csv.DictReader((study/"posts.csv").open(encoding="utf-8-sig")))
assert len({p["post_id"] for p in posts})==len(posts)==70
groups={g:[p for p in posts if p["group"]==g] for g in "HL"}
assert all(len(g)==35 for g in groups.values())
old=json.loads(Path("../2027/measurement.json").read_text())
new=json.loads(Path("measurement.json").read_text())
assert old["frames"]==new["frames"]==900
def output(frame):
    return json.loads((Path(frame)/"audit.json").read_text())["framing"]
def percent(vals,q):
    return 100*sum(v<=q for v in vals)/len(vals)
result=[]
for name,mult in {"seconds":1,"cpm":1,"median_hold":1,"hold3_pct":1,"moved_pct":1,"motion50":100,"motion90":100,
                  "residual50":100,"saturation":100,"luma":100,"hook_sat":100,"hook_luma":100,"hook_cuts":1}.items():
    h,l=([float(row[name])*mult for row in groups[g]] for g in "HL")
    v=new[name]*mult
    result.append([name,"median",old[name]*mult,v,median(h),median(l),*np.percentile(h,[25,75]),percent(h,v)])
for name,key in (("group_pct","at_least_two"),("close_est_pct","close")):
    h,l=([float(row[name]) for row in groups[g]] for g in "HL")
    def metric(p):
        stats=output(p)
        return 100*stats[key]/stats['total']
    result.append([name,"mean, unlike sampling",metric("../2027"),metric("."),mean(h),mean(l),*np.percentile(h,[25,75]),None])
for name in ['early_cut','close_hook','readable_face','role_visible','id_marker','shares_per_1000','saves_per_1000']:
    frac=name.endswith('_1000')
    method=median if frac else mean
    h,l=([float(row[name])*(1 if frac else 100) for row in groups[g]] for g in 'HL')
    result.append([name,"median" if frac else "percent",None,None,method(h),method(l),None,None,None])
with Path("comparison.csv").open("w",newline="") as f:
    w=csv.writer(f,lineterminator="\n")
    w.writerow(["metric","cohort_summary","previous","impact","H","L","H_Q1","H_Q3","pct_H_at_or_below_impact"])
    for row in result:
        cells=[round(x,3) if isinstance(x,float) else x for x in row]
        print(*cells)
        w.writerow(cells)
