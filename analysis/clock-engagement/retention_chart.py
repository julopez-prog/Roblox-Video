"""Build a GitHub-friendly chart without drawing a curve across the hidden seconds."""
from pathlib import Path
from html import escape
import csv
import json

root = Path(__file__).resolve().parent
owner = json.loads((root / 'owner.json').read_text(encoding='utf8'))
with (root / 'retention-reading.csv').open(encoding='utf8', newline='') as f:
    readings = {float(r['seconds']): int(r['retention_pct_rounded']) for r in csv.DictReader(f)}

data = [
    ('1s', 'Fireworks confession', owner['retention_one_second_pct'], True),
    ('10s', 'Classroom arrives', readings[10], False),
    ('20s', 'Eric points to the clock', readings[20], False),
    ('33s', 'Spider arrives', readings[33], False),
    ('50s', 'Earth gets eaten', readings[50], False),
    ('60s', 'The spicy punchline', readings[60], False),
    ('75s', 'Full watch', owner['full_watch_pct_displayed'], True),
]
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="980" height="540" viewBox="0 0 980 540" role="img">',
       '<title>Watch the Clock retention by story beat</title>',
       '<desc>One-second retention was 87 percent. Roughly 26 percent remained at the classroom. Completion was 7 percent.</desc>',
       '<rect width="980" height="540" fill="#111b2a" rx="18"/>',
       '<g font-family="Segoe UI,Arial,sans-serif">']


def text(x, y, value, color='#f0f6ff', size=18, bold=False):
    weight = 700 if bold else 400
    svg.append(f'<text x="{x}" y="{y}" fill="{color}" font-weight="{weight}" font-size="{size}">{escape(value)}</text>')


blue, gold, gray = '#68dbed', '#ffcf62', '#c0cfdf'
text(40, 43, 'Watch the Clock   /   Who stayed for the reveal?', size=29, bold=True)
text(40, 76, f'{owner["views"]} views   ·   First snapshot around hour 10   ·   One bar per checkpoint', gray)
text(40, 118, 'Most common exit at 2 seconds', gold, 20, True)
text(384, 118, 'The exact percentage at that moment is unknown.', gray)
for i, (t, label, value, direct) in enumerate(data):
    y = 166 + i * 46
    color = blue if direct else gold
    text(40, y, t, gray, 18, True)
    text(115, y, label)
    for w, c in [(500, '#2c3c52'), (value * 5, color)]:
        svg.append(f'<rect x="354" y="{y - 15}" width="{w}" height="16" rx="8" fill="{c}"/>')
    text(875, y, ('' if direct else '≈') + f'{value}%', color, 19, True)
text(40, 491, 'Dashboard reading', blue, 17, True)
text(247, 491, 'Approximate graph reading', gold, 17, True)
text(40, 519, 'Graph estimates can vary by several percentage points. No peer retention data was available.', gray, 16)
(root / 'retention.svg').write_text('\n'.join(svg + ['</g></svg>']) + '\n', encoding='utf8')
