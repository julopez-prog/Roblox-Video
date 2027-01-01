"""Screen new posts on age and topic, independent of engagement."""
from collect import *
def age(r):
    # Timestamp estimate used for discovery, checked against post time afterward.
    return (datetime.fromisoformat(r['discovered_utc']).timestamp()-(int(r['post_id'][3:])>>32))/3600
def candidates():
    return sorted([r for r in read('discovery.csv') if r['eligible']=='1' and r['roblox']=='1' and 0<=age(r)<24],key=age)
def get_recent():
    rows=[]
    failures=[]
    consecutive=0
    for r in candidates():
        a=fetch(('recent','https://www.tiktok.com/@'+r['handle']+'/video/'+r['post_id'][3:]))
        if 'error' in a:
            consecutive+=1
            failures.append(a)
            write('recent-missing.csv',failures)
        else:
            consecutive=0
            rows.append(a)
            write('recent.csv',rows)
        if (len(rows)+len(failures))%20==0:print(len(rows),len(failures),flush=True)
        if consecutive==6:break
if __name__=='__main__':get_recent()
