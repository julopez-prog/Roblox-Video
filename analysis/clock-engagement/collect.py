"""Read only public post statistics. No cookies, media, comments, or page archives."""
from pathlib import Path
from datetime import datetime, timezone
import json, csv, re, urllib.request, time
ROOT=Path(__file__).resolve().parent
def read(name):
    with (ROOT/name).open(encoding='utf-8-sig') as f: return list(csv.DictReader(f))
def write(name,rows):
    with (ROOT/name).open('w',encoding='utf8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
def fetch(pair):
    source,url=pair
    id=url.split('/')[-1]
    base=dict(source=source,post_id='tt-'+id,url=url)
    try:
        time.sleep(1)
        with urllib.request.urlopen(url,timeout=12) as res:
            html=res.read().decode('utf8','replace')
        match=re.search('<script[^>]+id="__UNIVERSAL_DATA_FOR_REHYDRATION__"[^>]*>(.*?)</script>',html)
        a=json.loads(match[1])['__DEFAULT_SCOPE__']['webapp.video-detail']['itemInfo']['itemStruct']
        if a['id']!=id: raise ValueError('mismatched ID')
        s=a['statsV2'] if 'statsV2' in a else a['stats']
        now=datetime.now(timezone.utc).replace(microsecond=0)
        then=datetime.fromtimestamp(int(a['createTime']),timezone.utc)
        views=int(s['playCount'])
        if views<=0: raise ValueError('no views')
        desc=a.get('desc','').lower()
        return dict(**base,checked_utc=now.isoformat(),posted_utc=then.isoformat(),
            age_hours=round((now-then).total_seconds()/3600,3),seconds=a['video']['duration'],
            followers=a.get('authorStats',{}).get('followerCount',''),views=views,likes=int(s['diggCount']),
            comments=int(s['commentCount']),shares=int(s['shareCount']),saves=int(s['collectCount']),
            roblox_text=int('roblox' in desc),town_text=int(bool(re.search(r'in[ #_-]*this[ _-]*town',desc))),
            creator_flag=a.get('aigcLabelType',''),moderation_flag=a.get('moderationAigcLabelType',''))
    except Exception as e:return dict(**base,error=type(e).__name__)
