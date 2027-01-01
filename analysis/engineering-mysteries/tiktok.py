"""Sample listed posts from ten public profiles surfaced in two TTAnon searches."""
import csv
import json
import re
import time
import sys
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

HANDLES = ['blueprintjake','green.engineer','youbuiltit','jwymbvvdga','inside.in.30',
           'theworlddcd','cut.this.open','selfmade.engineer','autorushfirst','howmachineswork3d']


def items(a):
    if isinstance(a,list):
        for x in a:yield from items(x)
    elif isinstance(a,dict):
        if 'playCount' in a and 'authorUniqueId' in a:yield a
        else:
            for x in a.values():yield from items(x)


def public_data(url, tag):
    time.sleep(0.95)
    with urllib.request.urlopen(url,timeout=12) as response:
        h=response.read().decode('utf8','replace')
    return json.loads(re.search('<script[^>]+id="'+tag+'"[^>]*>(.*?)</script>',h)[1])


def detail(handle, key):
    url='https://www.tiktok.com/@'+handle+'/video/'+key
    obj=public_data(url,'__UNIVERSAL_DATA_FOR_REHYDRATION__')
    a=obj['__DEFAULT_SCOPE__']['webapp.video-detail']['itemInfo']['itemStruct']
    assert a['id']==key and a['author']['uniqueId'].lower()==handle
    s=a.get('statsV2',a['stats'])
    then=datetime.fromtimestamp(int(a['createTime']),timezone.utc)
    now=datetime.now(timezone.utc).replace(microsecond=0)
    return dict(id='tt-'+key,channel=handle,url=url,posted_utc=then.isoformat(),
                checked_utc=now.isoformat(),duration_s=a['video']['duration'],
                views=int(s['playCount']),likes=int(s['diggCount']),comments=int(s['commentCount']),
                shares=int(s['shareCount']),saves=int(s['collectCount']),
                followers=a.get('authorStats',{}).get('followerCount',''))


def save(file,rows):
    with file.open('w',encoding='utf8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def run(folder):
    folder.mkdir(exist_ok=True,parents=True)
    pools=[]
    for handle in HANDLES:
        try:
            d=public_data('https://www.tiktok.com/embed/@'+handle,'__FRONTITY_CONNECT_STATE__')
            feed={a['id']:a for a in items(d['source']) if not a['privateItem']
                  and handle==a['authorUniqueId'].lower()}
            pools.append([dict(channel=handle,key=k) for k in list(feed)[:10]])
            print(handle,len(pools[-1]),flush=True)
        except Exception as e:print(handle,type(e).__name__,flush=True)
    pool=[group[i] for i in range(10) for group in pools if i<len(group)]
    save(folder/'tt-pool.csv',pool)
    rows=[]
    missing=[]
    consecutive=0
    for r in pool:
        try:
            rows.append(detail(r['channel'],r['key']))
            save(folder/'tt-observed.csv',rows)
            consecutive=0
        except Exception as e:
            missing.append(dict(id='tt-'+r['key'],error=type(e).__name__))
            save(folder/'tt-missing.csv',missing)
            consecutive+=1
            if consecutive>=5:break
    print(len(pool),len(rows),len(missing))

if __name__=='__main__':
    run(Path(sys.argv[1]))
