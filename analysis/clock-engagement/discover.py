"""Discover companion posts via public TikTok creator embeds. Do not choose on engagement."""
from collect import *
import concurrent.futures
from recent import age
def items(a):
    if isinstance(a,list):
        for x in a:yield from items(x)
    elif isinstance(a,dict):
        if 'playCount' in a and 'authorUniqueId' in a:yield a
        else:
            for x in a.values():yield from items(x)
def creator(handle):
    time.sleep(.9)
    try:
        with urllib.request.urlopen('https://www.tiktok.com/embed/@'+handle,timeout=12) as r:
            h=r.read().decode('utf8','replace')
        d=json.loads(re.search('<script id="__FRONTITY_CONNECT_STATE__"[^>]+>(.*?)</script>',h)[1])
        rows=[]
        for a in items(d['source']):
            if a.get('privateItem') or handle.lower()!=a['authorUniqueId'].lower():continue
            desc=a.get('desc','').lower()
            rows.append(dict(handle=handle,post_id='tt-'+a['id'],roblox=int('roblox' in desc),
                town=int(bool(re.search(r'in[ #_-]*this[ _-]*town',desc))),
                story=int(bool(re.search(r'stor(y|ies)|animat',desc))),
                embed_views=a['playCount'],discovered_utc=datetime.now(timezone.utc).replace(microsecond=0).isoformat()))
        return rows
    except Exception:return []
if __name__=='__main__':
    seed=read('../town70/screen.csv')
    handles=sorted(set(r['handle'] for r in seed if r['screen']!='review-excluded'))
    with concurrent.futures.ThreadPoolExecutor(2) as pool:
        batches=list(pool.map(creator,handles))
    allrows={a['post_id']:a for b in batches for a in b}
    print(len(handles),sum(bool(x) for x in batches),len(allrows))
    seen={r['post_id'] for r in seed}
    for row in allrows.values():
        row['eligible']=int(row['post_id'] not in seen and (row['town'] or (row['roblox'] and row['story'])))
    subset=[r for r in allrows.values() if r['eligible'] and r['roblox'] and 0<=age(r)<24]
    if subset:write('discovery.csv',subset)
    print(sum(r['eligible'] for r in allrows.values()))
