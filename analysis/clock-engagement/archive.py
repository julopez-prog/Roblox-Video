from collect import *
import sys
def build(folder):
    orig=read('../town70/posts.csv')
    old={r['post_id']:r for r in orig}
    rows=[]
    for r in read('../town70/screen.csv'):
        if r['screen']=='review-excluded':continue
        pid=r['post_id']
        a=json.loads((Path(folder)/(pid[3:]+'.json')).read_text(encoding='utf-8-sig'))
        assert a['id']==pid[3:] and a['likes']==int(r['likes']) and a['views']>0
        if pid in old:
            assert all(int(old[pid][k])==a[k] for k in ('likes','comments','shares','saves','views'))
        t=a.get('title','').lower()
        rows.append(dict(source='original' if pid in old else 'extended',post_id=pid,url=r['post'],checked_utc=r['checked'],
            posted_utc=datetime.fromtimestamp(a['created'],timezone.utc).isoformat(),
            age_hours=round(float(r['age_hours']),3),seconds=a['duration'],followers=r['followers_approx'],
            **{k:a[k] for k in ('views','likes','comments','shares','saves')},roblox_text=int('roblox' in t),
            town_text=int(bool(re.search('in[ #_-]*this[ _-]*town',t))),band=r['group']))
    assert len(rows)==123 and len(old)==70
    write('archive.csv',rows)
if __name__=='__main__':build(sys.argv[1])
