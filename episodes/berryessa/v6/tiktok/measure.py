"""Recompute launch choices using only archived public counters. Unit is one post."""
from pathlib import Path
import datetime as dt
import csv
from statistics import median
here=Path(__file__).resolve().parent
archive=here.parents[3]/'analysis'
def rows(p):
 with (archive/p).open(encoding='utf-8-sig') as f:return list(csv.DictReader(f))
def write(name,table):
 with (here/name).open('w',encoding='utf8',newline='') as f:
  w=csv.writer(f,lineterminator='\n')
  w.writerows(table)
tt=rows('town70/posting.csv')
lookup={r['post_id']:r for r in rows('town70/posts.csv')}
eng=[r for r in rows('engineering-mysteries/tiktok.csv') if r['sample']=='profile']
assert len(tt)==len({r['id'] for r in tt})==70
assert len(eng)==len({r['id'] for r in eng})==71
def stamp(t):return dt.datetime.fromisoformat(t)
for r in eng:
 r['age']=(stamp(r['checked_utc'])-stamp(r['posted_utc'])).total_seconds()/3600
 r['high']=int(r['views'])>=1000000
def has(r,h):return h in r['hashtags'].split()
def premise(r):return int(r['premise'])==1
def combo(r):return premise(r) and has(r,'roblox')
high,low=[[r for r in tt if r['group']==g] for g in ('H','L')]
assert len(high)==len(low)==35
def matched(g):return {lookup[r['id']]['pair'] for r in g if combo(r)}
a,b=matched(high),matched(low)
assert (len(a-b),len(b-a))==(16,4)
data=[['metric','higher likes (35)','lower likes (35)']]
for name,test in [('Premise',premise),('Premise plus exact #Roblox',combo),('Text plus tags',lambda r:int(r['text'])>0 and int(r['tags'])>0),
 ('#Roblox',lambda r:has(r,'roblox')),('#FYP',lambda r:has(r,'fyp')),('Question in text',lambda r:r['question']=='1'),
 ('Readable opening face',lambda r:lookup[r['id']]['readable_face']=='1'),('Caption numeral',lambda r:lookup[r['id']]['caption_numeral']=='1')]:
 data.append([name,*[sum(test(r) for r in group) for group in (high,low)]])
for k in ('words','tags'):data.append(['Median '+k,*[median(int(r[k]) for r in group) for group in (high,low)]])
write('roblox.csv',data)
rates=[['group','n','creators','median_views','median_duration','median_shares_per_1000','median_saves_per_1000']]
for name,group in [('1M+',[r for r in eng if r['high']]),('under 1M',[r for r in eng if not r['high']]),('35-55 s (overlap)',[r for r in eng if 35<=int(r['duration_s'])<=55])]:
 rates.append([name,len(group),len({r['channel'] for r in group}),median(int(r['views']) for r in group),median(int(r['duration_s']) for r in group),
 *[round(median(1000*int(r[k])/int(r['views']) for r in group),4) for k in ['shares','saves']]])
write('engineering.csv',rates)
hours=[['utc_start','utc_end_exclusive','roblox_higher','roblox_lower','engineering_1M_plus','engineering_total','engineering_creators','engineering_1M_plus_age_24_168h','engineering_total_age_24_168h']]
for h in range(0,24,4):
 def during(r):return h<=stamp(r['posted_utc']).hour<h+4
 group=list(filter(during,eng))
 recent=[r for r in group if 24<=r['age']<168]
 hours.append([h,h+4,sum(map(during,high)),sum(map(during,low)),sum(r['high'] for r in group),len(group),len({r['channel'] for r in group}),sum(r['high'] for r in recent),len(recent)])
write('hours.csv',hours)
for name in ('roblox','engineering','hours'):print((here/(name+'.csv')).read_text(encoding='utf8'))
