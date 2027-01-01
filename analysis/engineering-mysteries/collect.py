"""Snapshot public YouTube Shorts metadata. No media files, page caches or credentials."""
import csv
import json
import re
import sys
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

SOURCES = [
    'channel/UC6WbEGVLnIQJX48gVn9Q3cQ', '@TheB1M', '@RealEngineering',
    '@PrimalSpace', '@JaredOwen', '@EngineeringExplained', '@BranchEducation',
    '@Animagraffs', '@PracticalEngineeringChannel',
]
# Recheck the published IDs, or discover a separate set with the original caps.
WEEKLY = [
    'channel/UCd7HBA278g3HVbwURlJmU1g', 'channel/UC3VR7BA3A5JynAzPpXLwvig',
    'channel/UCgDmRHgSW6wG9Je-woYBCDQ', 'channel/UCHyRPJnO8IucBwl7CCJCeuQ',
    'channel/UCaGkU6L8_t3G4v-myRjOS8w', 'channel/UCF-8OE6iQotSt7YXKnFjilA',
    'channel/UC8w6piRQ3OrgvVCloAxwLJA',
]


def page(path):
    url = 'https://www.youtube.com/' + path
    req = urllib.request.Request(url, headers={'Accept-Language':'en-US,en;q=0.9'})
    with urllib.request.urlopen(req, timeout=15) as response:
        return response.read().decode('utf8','replace')


def listed(html):
    found = {}
    for m in re.finditer(r'"shortsLockupViewModel":', html):
        obj = json.JSONDecoder().raw_decode(html[m.end():])[0]
        key = obj['onTap']['innertubeCommand']['reelWatchEndpoint']['videoId']
        found.setdefault(key, len(found)+1)
    return list(found.items())[:20]


def detail(key, source, slot):
    html = page('shorts/'+key)
    data = json.JSONDecoder().raw_decode(html.split('ytInitialPlayerResponse = ',1)[1])[0]
    video = data['videoDetails']
    meta = data['microformat']['playerMicroformatRenderer']
    assert key == video['videoId'] == meta['externalVideoId']
    assert meta['isShortsEligible']
    now = datetime.now(timezone.utc).replace(microsecond=0)
    published = datetime.fromisoformat(meta['publishDate']).astimezone(timezone.utc)
    return dict(id=key,source=source,slot=slot,channel=video['author'],
                url='https://www.youtube.com/shorts/'+key, title=video['title'],
                posted_utc=published.isoformat(),checked_utc=now.isoformat(),
                duration_s=int(video['lengthSeconds']),views=int(meta['viewCount']),
                likes=meta.get('likeCount',''))


def save(file, data):
    with file.open('w',encoding='utf-8',newline='') as f:
        writer = csv.DictWriter(f,fieldnames=list(data[0]))
        writer.writeheader()
        writer.writerows(data)


def main(folder, discover=False):
    folder.mkdir(exist_ok=True,parents=True)
    if discover:
        items = []
        for source in SOURCES + WEEKLY:
            limit = 20 if source in SOURCES else 12
            ids = listed(page(source+'/shorts'))[:limit]
            items += [(key, source, slot) for key, slot in ids]
            time.sleep(0.75)
    else:
        with Path(__file__).with_name('youtube.csv').open(encoding='utf8') as f:
            items = [(r['id'],r['source'],r['slot']) for r in csv.DictReader(f)]
    save(folder/'pool.csv',[dict(id=x,source=s,slot=j) for x,s,j in items])
    results, fails = [], []
    consecutive = 0
    for key,source,j in items:
        try:
            results.append(detail(key,source,j))
        except (KeyError, ValueError, AssertionError, IndexError, OSError) as e:
            fails.append(dict(id=key,reason=type(e).__name__))
            save(folder/'unavailable.csv',fails)
            consecutive += 1
            if consecutive >= 4:
                break
        else:
            save(folder/'observed.csv',results)
            consecutive = 0
        time.sleep(0.75)
    print('matched',len(results),'missing',len(fails),'total',len(items))


if __name__ == '__main__':
    main(Path(sys.argv[1]), '--discover' in sys.argv[2:])
