"""Read a copy of checkpoints.csv. Print one summary per populated checkpoint."""
import argparse
import csv
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
COUNTS = ('views', 'likes', 'comments', 'self_comments', 'shares', 'saves',
          'new_followers', 'followers_at_post')


def rows(path):
    with path.open(encoding='utf-8-sig', newline='') as src:
        return list(csv.DictReader(src))


def number(row, key):
    text = row[key].strip()
    if not text:
        return None
    value = float(text)
    if not math.isfinite(value) or value < 0:
        raise ValueError(f'Invalid {key} for {row["cut"]}')
    if key in COUNTS and not value.is_integer():
        raise ValueError(f'{key} must be an integer')
    if key.endswith('_pct') and value > 100:
        raise ValueError(f'{key} must be between 0 and 100')
    return value


def summarize(row, goals):
    counts = {k: number(row, k) for k in COUNTS}
    v = counts['views']
    if v is None:
        return None
    replies = counts['self_comments']
    if replies is not None and (counts['comments'] is None or replies > counts['comments']):
        raise ValueError('Self-comments require a matching total comment count')

    def rate(*names, subtract=0):
        if not v or subtract is None or any(counts[k] is None for k in names):
            return None
        return 100 * (sum(counts[k] for k in names) - subtract) / v

    def fmt(value):
        return '' if value is None else f'{value:.2f}'

    total = number(row, 'total_play_seconds')
    avg = number(row, 'average_seconds')
    derived = total / v if v and total is not None else None
    r10 = number(row, 'retention_10s_pct')
    if r10 is not None and not row['retention_10s_source'].strip():
        raise ValueError('Identify the 10-second reading as dashboard or graph_estimate')
    notes = []
    if row['retention_10s_source'] == 'graph_estimate':
        notes.append('10s estimate')
    if derived is not None and avg is not None and abs(derived - avg) > 0.01 + 1 / v:
        notes.append('watch times disagree')
    if replies is None:
        notes.append('self-comments unknown')
    result = dict(cut=row['cut'], checkpoint_h=row['checkpoint_h'], views=int(v),
                  engagement_pct=fmt(rate('likes', 'comments', 'shares')),
                  excluding_self_pct=fmt(rate('likes', 'comments', 'shares', subtract=replies)),
                  share_pct=fmt(rate('shares')), save_pct=fmt(rate('saves')),
                  play_seconds_per_view=fmt(derived))
    for key, goal in goals.items():
        value = rate('likes') if key == 'like_pct' else number(row, key)
        result[key] = fmt(value)
        suffix = '_minus_goal_s' if key == 'average_seconds' else '_minus_goal_pp'
        result[key + suffix] = fmt(None if value is None else value - goal)
    result['flags'] = ' / '.join(notes)
    return result


def main():
    import sys
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path, nargs='?', default=HERE / 'checkpoints.csv')
    args = parser.parse_args()
    goals = {r['metric']: float(r['trial_goal']) for r in rows(HERE / 'targets.csv')}
    summary = [summarize(r, goals) for r in rows(args.source)]
    populated = [r for r in summary if r is not None]
    if populated:
        out = csv.DictWriter(sys.stdout, fieldnames=list(populated[0]), lineterminator='\n')
        out.writeheader()
        out.writerows(populated)


if __name__ == '__main__':
    main()
