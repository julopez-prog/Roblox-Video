"""Check the offline sample, evidence links, script handoffs and 45-second timeline."""
from collections import Counter
from pathlib import Path
import re
from research import read, root

def load(name):
    return read(root/(name+'.csv'))

ranked = load('ranking')
cards = load('screen')
tt = load('tiktok')
yt = load('youtube')
assert len(load('queries')) == 48
assert len(cards) == 780 and len(set(r['id'] for r in cards)) == 671
eligible = {r['id'] for r in cards if int(r['approx_views']) >= 1_000_000}
assert eligible == {r['id'] for r in load('selected')} == {r['id'] for r in yt}
assert len(eligible) == 27
assert len(tt) == len({r['id'] for r in tt}) == 21
assert len(ranked) == 10 and ranked[0]['topic'] == 'Pool construction'
shorts = [u for row in ranked for u in row['youtube_urls'].split()]
assert len(shorts) == len(set(shorts)) == 24
assert len({y['channel'] for y in yt if y['url'] in shorts}) == 23
assert len({t['creator'] for t in tt if t['url'] in {a['tiktok_url'] for a in ranked}}) == 5
assert len(load('angle_screen')) == 48
assert {a['id'] for a in load('angle_check')} == {
    a['id'] for a in sorted(load('angle_screen'), key=lambda a:-int(a['approx_views']))[:5]
}
report = (root/'README.md').read_text(encoding='utf8')
script = (root/'SCRIPT.md').read_text(encoding='utf8')
for href in re.findall(r'\]\(([^)]+)\)',report + script):
    if not href.startswith('https://'):
        assert (root/href).exists(), href
for row in ranked:
    line = next(line for line in report.splitlines() if row['question'] in line)
    for k in ('tiktok','shorts_median','shares_k','saves_k','score'):
        v = float(row[k])
        rendered = f'{v/1e6:.2f}M' if k in ('tiktok','shorts_median') else (
            f'{v:.1f}' if k=='score' else f'{v:.2f}')
        assert rendered in line, (k,row['topic'])
    for uri in [row['tiktok_url']] + row['youtube_urls'].split():
        assert uri in line, uri

cues = load('cues')
copy = (root/'recording.txt').read_text(encoding='utf8').strip().split('\n\n')
edge = 0
words = Counter()
for r, block in zip(cues,copy,strict=True):
    a, b = int(r['first_frame']), int(r['exclusive_end_frame'])
    assert a == edge and b > a
    assert round(float(r['in_s'])*60) == a and round(float(r['out_s'])*60) == b
    edge = b
    name, text = r['speaker'], r['dialogue']
    assert block.startswith(f"{r['in_s']}–{r['out_s']}   {name}\n")
    assert r['action'] in script and r['sound'] in script
    if name=='FX':
        assert not text and a == 2432
    else:
        assert text in script and block.endswith(text)
        words[name] += len(text.split())
assert edge == 2700
assert f'{sum(words.values())} spoken words' in script
print('Verified 10 ranked topics, 34 included posts, 48 follow-up cards and local links.')
print(len(cues), 'cues,',edge,'frames at 60 fps.',dict(words),sum(words.values()),'words.')
