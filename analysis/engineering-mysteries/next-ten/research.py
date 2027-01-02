"""Recheck public post metadata or search results without altering published observations."""
import csv
import json
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote_plus

root = Path(__file__).resolve().parent
sys.path.insert(0, str(root.parent))
import collect as yt
import tiktok as tt


def read(path):
    with path.open(encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))


def save(path, rows):
    if not rows:
        raise ValueError(f'No observations for {path.name}')
    with path.open('w', newline='', encoding='utf8') as f:
        out = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        out.writeheader()
        out.writerows(rows)


def tiktok(r):
    observed = tt.detail(r['channel'], r['id'][3:])
    del observed['followers']
    return dict(archive_topic=r['topic'], id=observed.pop('id'),
                url=observed.pop('url'), creator=observed.pop('channel'), **observed)


def search(term):
    """Read up to 20 unique Shorts with English view counts per search page."""
    html = yt.page('results?search_query=' + quote_plus(term + ' #shorts'))
    seen = set()
    for token in re.finditer(r'"shortsLockupViewModel":', html):
        try:
            card = json.JSONDecoder().raw_decode(html[token.end():])[0]
            vid = card['onTap']['innertubeCommand']['reelWatchEndpoint']['videoId']
            if vid in seen:
                continue
            info = card['overlayMetadata']
            title = info['primaryText']['content']
            views = info['secondRow']['metadataParts'][0]['text']['content']
            approx = re.search(r'([\d,.]+)([KMB]?) views', views)
            if not approx:
                continue
            scale = {'':1, 'K':1000, 'M':1e6, 'B':1e9}[approx[2]]
            n = round(float(approx[1].replace(',', '')) * scale)
        except (TypeError, KeyError, IndexError, ValueError):
            continue
        seen.add(vid)
        yield dict(term=term, slot=len(seen), id=vid, title=title, approx=n)
        if len(seen) >= 20:
            break


def refresh(mode, out):
    if mode in ('search', 'angle'):
        source = 'queries.csv' if mode == 'search' else 'angle_queries.csv'
        for q in read(root/source):
            try:
                results = list(search(q['query']))
                print(q['key'], len(results))
                if results:
                    save(out/(q['key'] + '.csv'), results)
            except (OSError, ValueError) as e:
                print(q['key'], type(e).__name__)
            time.sleep(.65)
        return

    if mode == 'tt':
        source = [r for r in read(root.parent/'tiktok.csv') if int(r['views']) >= 900000]
    elif mode == 'yt':
        source = read(root/'selected.csv')
    else:
        source = read(root/'angle_check.csv')
    data = []
    for r in source:
        try:
            if mode == 'tt':
                obs = tiktok(r)
            else:
                time.sleep(.65)
                obs = yt.detail(r['id'], r.get('key', r.get('source')), r['slot'])
            data.append(obs)
            print(obs['id'], obs['views'])
        except (OSError, AssertionError, KeyError, ValueError, TypeError, IndexError) as e:
            print(r['id'], type(e).__name__)
    save(out/(mode + '.csv'), data)
    print('Matched', len(data), 'of', len(source))


if __name__ == '__main__':
    if len(sys.argv) != 2 or sys.argv[1] not in ('tt', 'yt', 'search', 'angle', 'verify-angle'):
        raise SystemExit('python research.py [tt | yt | search | angle | verify-angle]')
    folder = root/'work'/datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S_%f')
    folder.mkdir(parents=True)
    refresh(sys.argv[1], folder)
