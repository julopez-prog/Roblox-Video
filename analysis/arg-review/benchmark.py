"""Rebuild the matched measurements for the ARG cut. Requires Python, NumPy and FFmpeg."""
import ast
import csv
import hashlib
import json
from pathlib import Path
import subprocess

import numpy as np

ROOT = Path(__file__).resolve().parent
ARG = ROOT / '../../episodes/midnight/arg'
STUDY = ROOT / '../town70'
ASSETS = ARG / 'assets'
PHONE = ASSETS / 'Watch-the-Clock-ARG-Phone.mp4'


def readcsv(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def writecsv(name, rows):
    with (ROOT / name).open('w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=rows[0], lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def boundaries(times, seconds):
    # Restore the detector's 1/12 s sampling grid from rounded timestamps.
    positions = np.rint(np.array([0, *map(float, times.split()), seconds]) * 12)
    durations = np.diff(positions) / 12
    return dict(first_change=positions[1] / 12,
                under_one_pct=100 * np.mean(durations < 1),
                longest_s=max(durations))


def compare(key, value, data, group):
    vals = [float(row[key]) for row in data]
    q1, mid, q3 = np.percentile(vals, [25, 50, 75])
    return dict(metric=key, cohort=group, n=len(vals),
                arg=round(float(value), 6), q1=round(q1, 6),
                median=round(mid, 6), q3=round(q3, 6),
                lower_than_arg=sum(v < value - 1e-6 for v in vals),
                higher_than_arg=sum(v > value + 1e-6 for v in vals))


def decode(file, rate, channels):
    buf = subprocess.check_output([
        'ffmpeg', '-v', 'error', '-i', str(file), '-vn', '-ar', str(rate),
        '-ac', str(channels), '-f', 'f32le', '-'])
    return np.frombuffer(buf, np.float32).reshape(-1, channels)


def mix_notes():
    files = [ARG.parent / 'full75/assets/dialogue.wav', ASSETS / 'music.wav', ASSETS / 'effects.wav']
    # Mean linear energy per 100 ms, stereo channels weighted equally.
    v, m, s = [np.mean(decode(p, 48000, 2).reshape(750, 4800, 2) ** 2,
                       axis=(1, 2), dtype=np.float64) for p in files]
    rows = []
    for a, b in [(0, 75), (0, 33), (33, 75), (11.9, 12.4), (53, 54.5), (58.5, 59.9)]:
        keep = (v > 10 ** -3.5) & (np.arange(750) >= a * 10) & (np.arange(750) < b * 10)
        def margin(stem):
            return round(10 * np.log10(np.mean(v[keep]) / np.mean(stem[keep])), 2)
        rows.append(dict(start=a, end=b, active_bins=int(keep.sum()),
                         voice_over_music_db=margin(m), voice_over_effects_db=margin(s)))
    writecsv('dialogue.csv', rows)
    print('Pre-master stem margins', rows)
    tree = ast.parse((ARG / 'mix.py').read_text(encoding='utf-8'))
    for loop in tree.body:
        if isinstance(loop, ast.For) and isinstance(loop.iter, ast.Call) and ast.unparse(loop.iter.func) == 'enumerate':
            print('FX loop', len(ast.literal_eval(loop.iter.args[0])), ast.unparse(loop.body[0]))


def main():
    master = json.loads((ARG / 'delivery.json').read_text())[PHONE.name]
    assert hashlib.sha256(PHONE.read_bytes()).hexdigest() == master['sha256']
    arg = json.loads((ARG / 'measurement.json').read_text())
    arg.update(boundaries(arg['cut_times'], arg['seconds']))
    hits = [r for r in readcsv(STUDY / 'posts.csv') if r['group'] == 'H']
    assert len(hits) == len(set(r['handle'] for r in hits)) == 35
    times = {r['post_id']: r['cut_times_s'] for r in readcsv(STUDY / 'cuts.csv')}
    for r in hits:
        r.update(boundaries(times[r['post_id']], float(r['seconds'])))
    near = [r for r in hits if 60 <= float(r['seconds']) <= 90]
    print('60 to 90 s', [r['pair'] for r in near])
    notes = {r['pair']: r for r in readcsv(ROOT / 'openings.csv')}
    assert set(notes) == set(r['pair'] for r in hits)
    giants = [notes[r['pair']]['scale_by_2s'] for r in hits if r['giant'] == '1']
    assert all(v in ('yes', 'unclear') for v in giants)
    print('Clear scale by 2s', giants.count('yes'), 'of', len(giants))
    rows = []
    for key in ['seconds', 'cpm', 'first_change', 'median_hold', 'under_one_pct', 'hold3_pct',
                'longest_s', 'moved_pct', 'motion50', 'motion90', 'residual50', 'saturation',
                'luma', 'hook_sat', 'hook_luma', 'dominant_hue_pct']:
        for data, group in [(hits, 'H'), (near, 'H60-90')]:
            rows.append(compare(key, arg[key], data, group))
    voice = master['measured']
    samples = decode(PHONE, 16000, 1).ravel()[:75 * 16000]
    db = 10 * np.log10(1e-10 + (samples.reshape(-1, 320) ** 2).mean(axis=1))
    quiet = np.diff(np.flatnonzero(np.r_[True, db > -40, True])) - 1
    audio = dict(lufs=float(voice['input_i']), true_peak=float(voice['input_tp']),
                 lra=float(voice['input_lra']), longest_quiet_s=float(quiet.max() * .02))
    for k, val in audio.items():
        rows.append(compare(k, val, readcsv(ROOT / '../references.csv'), 'R'))
    writecsv('comparison.csv', rows)
    for key in ['readable_face', 'close_hook', 'early_cut', 'giant', 'role_visible',
                'signature', 'recurring_hook', 'id_marker']:
        print(key, sum(int(x[key]) for x in hits), 'of 35')
    print('IDs and likes', [(x['pair'], x['likes'], x['subject'], x['tiktok'])
                             for x in hits if x['pair'] in ('13', '28', '33')])
    lines = [s.split('|') for s in (ARG / 'lines.txt').read_text(encoding='utf-8-sig').splitlines() if s]
    acting = readcsv(ARG / 'acting.csv')
    print('Words, lines, MC lines, line seconds, switched cards, subtitle cues',
          sum(len(x[3].split()) for x in lines), len(lines), sum(x[2] == 'mc' for x in lines),
          sum(float(x[1]) - float(x[0]) for x in lines),
          sum(x['first'] != x['landing'] for x in acting),
          (ASSETS / 'Watch-the-Clock-ARG.srt').read_text(encoding='utf-8-sig').count('-->'))
    frames = readcsv(ARG / 'framing.csv')
    print('Projected group %, close %', 100 * np.mean([float(x['visible_avatar_heads']) >= 2 for x in frames]),
          100 * np.mean([max(float(x['max_avatar_head_height']), float(x['mask_height'])) >= .3 for x in frames]))
    def seconds(tc):
        h, m, s = tc.replace(',', '.').split(':')
        return int(h) * 3600 + int(m) * 60 + float(s)

    subtitles = (ASSETS / 'Watch-the-Clock-ARG.srt').read_text(encoding='utf-8-sig')
    spans = []
    for cue in subtitles.strip().split('\n\n'):
        _, stamp, words = cue.split('\n', 2)
        start, end = map(seconds, stamp.split(' --> '))
        spans.append(round(end - start, 3))
    print('Median cue seconds, under one second, under 0.6 seconds',
          np.median(spans), sum(v < 1 for v in spans), sum(v < .6 for v in spans))
    mix_notes()


if __name__ == '__main__':
    main()
