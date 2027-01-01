"""Reproduce descriptive results from the January 1 snapshots, offline."""
import csv
from datetime import datetime
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parent


def read(name):
    with (ROOT/name).open(encoding='utf-8-sig',newline='') as source:
        return list(csv.DictReader(source))


def write(name, rows):
    with (ROOT/name).open('w',encoding='utf8',newline='') as dest:
        w = csv.DictWriter(dest,fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def prepare(name):
    rows = read(name)
    assert len(rows) == len({r['id'] for r in rows})
    for r in rows:
        for key in ('views','likes','comments','shares','saves','duration_s'):
            if key in r:
                r[key] = int(r[key]) if r[key] else None
        assert r['url'].endswith(r['id'].removeprefix('tt-'))
        assert r['views'] > 0 and r['duration_s'] > 0
        r['published'] = datetime.fromisoformat(r['posted_utc'])
        r['age_h'] = (datetime.fromisoformat(r['checked_utc'])-r['published']).total_seconds()/3600
        assert r['age_h'] > 0
    return rows


def rate(r, k, scale):
    return scale*r[k]/r['views']


def med(g, k, scale):
    values = [rate(r,k,scale) for r in g if r.get(k) is not None]
    return round(median(values),4) if values else ''


def summary(platform, label, g):
    return dict(platform=platform,group=label,posts=len(g),creators=len({r['channel'] for r in g}),
                million_views=sum(r['views']>=1_000_000 for r in g),
                median_views=median(r['views'] for r in g),
                median_age_days=round(median(r['age_h'] for r in g)/24,2),
                median_seconds=median(r['duration_s'] for r in g),
                visible_likes=sum(r['likes'] is not None for r in g),median_like_pct=med(g,'likes',100),
                median_shares_per_1000=med(g,'shares',1000),median_saves_per_1000=med(g,'saves',1000))


def main():
    yt = prepare('youtube.csv')
    tt = prepare('tiktok.csv')
    screen = read('topic-screen.csv')
    profile = [r for r in tt if r['sample']=='profile']
    assert {r['id'] for r in profile} == {r['id'] for r in screen if r['category']!='exclude'}
    assert len(screen)==92 and len(yt)==234 and len(profile)==71
    selected = sorted([r for r in yt if r['weekly_rank']],key=lambda r:int(r['weekly_rank']))
    assert [int(r['weekly_rank']) for r in selected]==[1,3,4,5,10,12,14,16]
    comparisons = []
    for r in selected:
        g = [s for s in yt if s['channel']==r['channel'] and s['id']!=r['id']]
        typical = median(s['views'] for s in g)
        nearest = sorted(g,key=lambda s:abs(s['published']-r['published']))[:3]
        comparisons.append(dict(rank=r['weekly_rank'],channel=r['channel'],url=r['url'],
                                seconds=r['duration_s'],views=r['views'],likes=r['likes'],
                                like_pct=round(rate(r,'likes',100),3),
                                age_hours=round(r['age_h'],2),lifetime_views_per_hour=round(r['views']/r['age_h']),
                                other_posts=len(g),other_median=typical,ratio=round(r['views']/typical,2),
                                nearest_three_median=median(s['views'] for s in nearest),
                                nearest_three_ratio=round(r['views']/median(s['views'] for s in nearest),2)))
    write('weekly-comparison.csv',comparisons)
    specialist = [r for r in yt if r['sample']=='specialist']
    modern = [r for r in specialist if r['posted_utc']>='2025-03-31']
    groups = [
        ('YouTube','specialist_all_dates',specialist),
        ('YouTube','specialist_since_2025_03_31',modern),
        ('YouTube','question_mark',[r for r in modern if '?' in r['title']]),
        ('YouTube','no_question_mark',[r for r in modern if '?' not in r['title']]),
        ('YouTube','weekly_picks',selected),
        ('YouTube','weekly_picks_other_uploads',[r for r in yt if not r['weekly_rank'] and
                                                r['channel'] in {s['channel'] for s in selected}]),
        ('TikTok','profile_screen',profile),
        ('TikTok','under_seven_days',[r for r in profile if r['age_h']<168]),
        ('TikTok','one_to_seven_days',[r for r in profile if 24<=r['age_h']<168]),
        ('TikTok','60_to_90_seconds',[r for r in profile if 60<=r['duration_s']<=90])]
    loo = []
    for category in ['everyday','buildings','machines','infrastructure']:
        g = [r for r in profile if r['category']==category]
        groups += [('TikTok',category,g),('TikTok',category+'_under_seven_days',[r for r in g if r['age_h']<168])]
        for ch in sorted({r['channel'] for r in g}):
            loo.append(dict(omitted=ch,**summary('TikTok',category,[r for r in g if r['channel']!=ch])))
    write('creator-sensitivity.csv',loo)
    write('summary.csv',[summary(*t) for t in groups])
    print(len(yt),'YouTube records and',len(tt),'TikToks including one external reference each')
    print('Eight selected Shorts:',sum(r['views'] for r in selected),'views at lookup')
    print('Two dam posts:',sum(r['views'] for r in selected if r['weekly_rank'] in ('1','10')))
    print('Specialist subset median views by channel after the cutoff')
    for ch in sorted({r['channel'] for r in modern}):
        g = [r for r in modern if r['channel']==ch]
        print(ch, len(g), median(r['views'] for r in g))


if __name__ == '__main__':
    main()
