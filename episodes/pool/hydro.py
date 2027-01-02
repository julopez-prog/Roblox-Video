"""Generate a scale-model response at 240 Hz and sample on the master clock."""
from math import sin,cos,pi,sqrt
import csv
from pathlib import Path

def ease(x):
    x=min(1,max(0,x))
    return x*x*(3-2*x)
def sim(k):
    h=y=z=vy=vz=0.
    out=[]
    dt=1/240
    for frame in range(45*240):
        t=frame*dt
        early=t<2.27
        time=15.8+t*1.16 if early else t
        if early:
            outer=2.5*ease((time-14.43)/4.22)
        elif time<30:
            outer=2.5*ease((t-14.43)/4.22)*(1-ease((t-25.48)/1.2))
        else:
            outer=2.5*ease((t-30.32)/10.7)
        if 2.25<=t<14.4 or 26.95<t<30:
            y=z=vy=vz=h=0
        # Net head is water outside minus bottom elevation, water above and valve cracking head.
        head=outer-y-h
        q=k*sqrt(max(0,head-.032)) if t>=30 else 0
        h+=dt*q
        # Normalized balance of hydrostatic lift, weight and drag for the hull and shell.
        for m in (0,1):
            if m==0:
                vy+=(84*(outer-y-h-1)-10.5*vy)*dt
                y+=dt*vy
                if y<0:y=vy=0
            else:
                vz+=(126*(h-z-.25)-13*vz)*dt
                z+=dt*vz
                if z<0:z=vz=0
        if frame%4==0:
            out.append([outer,h,y,z,q])
    return out

# Choose the model orifice coefficient once, keeping the water level boundary fixed.
lo,hi=.12,2.
for n in range(24):
    k=(lo+hi)*.5
    a=sim(k)
    if a[2432][3]<2.18:lo=k
    else:hi=k
assert max(r[2] for r in a[1800:])==0
assert all(row[3]==0 for row in a[:1800])
assert next(i for i,r in enumerate(a) if r[3]>=2.18-1e-6)==2432
with open('hydro.csv','w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow(['frame','outside','inside','shell','hull_above_floor','valve_flux'])
    for i,r in enumerate(a): w.writerow([i]+[round(x,7) for x in r])
# Use packed strings to stay below Luau constant limits.
lines=['-- 60 Hz scale-model states from hydro.py, discharge factor %.8f'%k,'local hydro={']
for j in range(5):
    lines.append('"'+''.join('%05d'%round(r[j]*10000) for r in a)+'",')
lines.append('}')
lines.append("""local function depth(i,t)
 local u=math.clamp(t*60,0,2699)
 local j=math.floor(u)*5+1
 local a=tonumber(hydro[i]:sub(j,j+4))
 local b=tonumber(hydro[i]:sub(j+5,j+9)) or a
 return mix(a,b,u%1)/10000
end""")
Path('states.luau').write_text('\n'.join(lines)+'\n')
print(k, a[2431],a[2432],a[-1])
