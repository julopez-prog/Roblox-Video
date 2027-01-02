"""Rebuild the ten-topic table from the archived counters, offline. Python 3.10+."""
from statistics import median
from research import read, save, root

tt = {r['archive_topic']: r for r in read(root/'tiktok.csv')}
yt = read(root/'youtube.csv')
groups = read(root/'topics.csv')
assert len(groups) == 10
assert len(yt) == len({y['id'] for y in yt})
rows = []
used = set()
for g in groups:
    topic = g['archive_topic']
    t = tt[topic]
    shorts = sorted((r for r in yt if r['source'] in g['query_keys'].split()),
                    key=lambda r: int(r['views']), reverse=True)
    assert shorts and not used.intersection(r['id'] for r in shorts)
    used.update(r['id'] for r in shorts)
    plays = int(t['views'])
    counts = [int(r['views']) for r in shorts]
    assert min([plays] + counts) >= 1_000_000
    rows.append(dict(topic=topic, question=g['question'], tiktok=plays,
                     shares_k=1000*int(t['shares'])/plays, saves_k=1000*int(t['saves'])/plays,
                     n_shorts=len(counts), shorts_median=median(counts), shorts_max=max(counts),
                     tiktok_url=t['url'], youtube_urls=' '.join(r['url'] for r in shorts)))
assert {y['source'] for y in yt if y['id'] not in used} == {'clip3', 'exhaust', 'oil2'}

def percentile(row, key):
    # Ordinal position, midrank for ties. Scale the lowest to zero, highest to one.
    low = sum(r[key] < row[key] for r in rows)
    equal = sum(r[key] == row[key] for r in rows)
    return (low + (equal - 1) / 2) / (len(rows) - 1)

for row in rows:
    t, y, y_max, sh, sv = [percentile(row, k) for k in
                          ('tiktok','shorts_median','shorts_max','shares_k','saves_k')]
    row['score'] = 30*t + 30*y + 25*sh + 15*sv
    row['top_short_test'] = 30*t + 30*y_max + 25*sh + 15*sv
    row['views_only_test'] = 50*t + 50*y
    row['equal_weights_test'] = 25*(t+y+sh+sv)

rows.sort(key=lambda r: -r['score'])
for name in ('score','top_short_test','views_only_test','equal_weights_test'):
    print(name, [(r['topic'],round(r[name],2)) for r in sorted(rows,key=lambda r:-r[name])[:3]])
print('Records:', len(tt),len(yt),len(used))
print('Medians',[(k,median(r[k] for r in rows)) for k in ('shares_k','saves_k')])
print('Shortlist slots, unique IDs:',len(read(root/'screen.csv')),len({r['id'] for r in read(root/'screen.csv')}))
save(root/'ranking.csv', [dict(rank=i, **{k:round(v,6) if isinstance(v,float) else v for k,v in r.items()})
                          for i,r in enumerate(rows,1)])
