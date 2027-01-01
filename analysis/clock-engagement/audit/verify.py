"""Check the January 1 screening trail without network requests or NumPy."""
from collections import Counter
from datetime import datetime
from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parent


def by_id(relative):
    with (ROOT / relative).open(encoding='utf-8-sig', newline='') as source:
        rows = list(csv.DictReader(source))
    lookup = {r['post_id']: r for r in rows}
    assert len(rows) == len(lookup), relative
    return lookup


def check():
    screened = by_id('screening.csv')
    earlier = by_id('../../town70/screen.csv')
    candidates = by_id('../discovery.csv')
    checked = by_id('../recent.csv')
    historical = by_id('../archive.csv')
    repeat = by_id('archive-recheck.csv')
    published = by_id('../rates.csv')
    assert len(screened) == 953
    assert set(checked) == set(candidates)
    selected = set()
    for pid, item in screened.items():
        retrieved = datetime.fromisoformat(item['discovered_utc'])
        rough_age = (retrieved.timestamp() - (int(pid[3:]) >> 32)) / 3600
        roblox, town, story = [int(item[k]) for k in ('roblox', 'town', 'story')]
        if pid in earlier:
            result = 'previous_screen'
        elif not (town or (roblox and story)):
            result = 'outside_topic'
        elif not roblox:
            result = 'no_roblox_text'
        elif not 0 <= rough_age < 24:
            result = 'outside_discovery_window'
        else:
            selected.add(pid)
            for field in ('roblox', 'town', 'story', 'embed_views', 'discovered_utc'):
                assert item[field] == candidates[pid][field], (pid, field)
            detail = checked[pid]
            assert int(detail['views']) > 0 and detail['roblox_text'] == '1'
            times = [datetime.fromisoformat(detail[k]) for k in ('checked_utc', 'posted_utc')]
            age = (times[0] - times[1]).total_seconds() / 3600
            assert age >= 0 and abs(float(detail['age_hours']) - age) <= 0.001
            result = 'included' if age < 24 else 'over_24h_on_check'
        assert item['result'] == result, pid

    assert selected == set(candidates)
    new = {k for k, v in screened.items() if v['result'] == 'included'}
    assert len(new) == 158 and new.isdisjoint(historical)
    assert set(published) == new.union(historical) and len(published) == 281
    assert set(repeat) == set(historical) and len(repeat) == 123
    for pid, row in repeat.items():
        if row['status'] == 'unavailable':
            assert all(not v for k, v in row.items() if k not in ('status', 'post_id'))
        else:
            assert row['status'] == 'matched'
            assert row['checked_utc'] > historical[pid]['checked_utc']
            assert int(row['views']) > 0
    assert sum(v['status'] == 'matched' for v in repeat.values()) == 51
    print(Counter(v['result'] for v in screened.values()))
    print('Confirmed 123 original archive rows and 158 new rows across 281 distinct IDs.')


if __name__ == '__main__':
    check()
