"""Review the frozen higher-like cohort against the published Bite export.

Run with python compare.py. Pass --recheck to remeasure the local phone copy.
All reference media stay private. The reference measurements live in town70.
"""
from pathlib import Path
import csv, hashlib, json, subprocess, sys
import numpy as np

root = Path(__file__).resolve().parent
data = root.parent / "town70"
bite = root.parents[1] / "episodes/midnight/bite"
assets = bite / "assets"


def read(p):
    with p.open(encoding="utf-8-sig") as stream:
        return list(csv.DictReader(stream))


def write(name, rows):
    with (root / name).open("w", encoding="utf-8", newline="") as f:
        out = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
        out.writeheader()
        out.writerows(rows)


def decode(path, channels, rate):
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(path),
        "-vn", "-ac", str(channels), "-ar", str(rate), "-f", "f32le", "-"])
    return np.frombuffer(raw, "<f4").reshape(-1, channels)


def shot_lengths(times, seconds):
    bounds = np.rint(np.array([0, *map(float, times.split()), float(seconds)]) * 12)
    lengths = np.diff(bounds) / 12
    return dict(first=lengths[0], subsecond_pct=100*np.mean(lengths<1),
                longest=lengths.max(), first_four_changes=sum(bounds[1:-1]<48))


def compare(key, cohort, group, current):
    a = np.array([float(r[key]) for r in group])
    q1, mid, q3 = np.percentile(a, [25,50,75])
    x = current[key]
    return dict(metric=key, cohort=cohort, n=len(a), bite=round(x,6), p25=round(q1,6),
                median=round(mid,6), p75=round(q3,6), below_bite=sum(a<x-1e-6),
                above_bite=sum(a>x+1e-6))


def stem_energy(path):
    return np.mean(decode(path, 2, 48000).reshape(750,4800,2)**2, axis=(1,2), dtype=np.float64)


def stamp(s):
    h,m,t = s.replace(",",".").split(":")
    return int(h)*3600+int(m)*60+float(t)


def main():
    delivery = json.loads((bite / "delivery.json").read_text())
    for name, info in delivery.items():
        assert hashlib.sha256((assets/name).read_bytes()).hexdigest() == info["sha256"]
    name = "Watch-the-Clock-Bite-Phone.mp4"
    movie = assets / name
    current = json.loads((bite / "measurement.json").read_text())
    if "--recheck" in sys.argv:
        sys.path.insert(0, str(data))
        import visual
        assert visual.measure(str(movie), "verify", 75, root / "work") == current
    current.update(shot_lengths(current["cut_times"],75))
    hits = [r for r in read(data / "posts.csv") if r["group"]=="H"]
    assert len(hits)==len(set(r["handle"] for r in hits))==35
    cuts = {r["post_id"]:r["cut_times_s"] for r in read(data/"cuts.csv")}
    for r in hits:
        r.update(shot_lengths(cuts[r["post_id"]],r["seconds"]))
    near = [r for r in hits if 60<=float(r["seconds"])<=90]
    assert len(near)==9
    rows=[]
    for k in ("seconds","first","first_four_changes","cpm","subsecond_pct","median_hold",
              "longest","hold3_pct","moved_pct","motion50","motion90","residual50",
              "hook_sat","hook_luma","saturation","luma","dominant_hue_pct"):
        for cohort,subset in [("H35",hits),("H60-90",near)]:
            rows.append(compare(k,cohort,subset,current))
    meter=delivery[name]["measured"]
    x=decode(movie,1,16000)[:75*16000].reshape(-1,320)
    level=10*np.log10(1e-12+(x*x).mean(axis=1))
    quiet=max(np.diff(np.flatnonzero(np.r_[True,level>-40,True]))-1)*.02
    sound=dict(lufs=float(meter["input_i"]),true_peak=float(meter["input_tp"]),
               lra=float(meter["input_lra"]),longest_quiet_s=quiet)
    for k in sound:
        rows.append(compare(k,"R09-audio",read(root.parent/"references.csv"),sound))
    write("comparison.csv",rows)

    # Independent manual reading of the narration caption at exactly 1 s in
    # the 108 x 192 archived strips. Exclude labels, names and in-world signs.
    counts={10:2,12:"unclear",14:5,15:2,18:"unclear",22:3,28:2,33:"unclear"}
    opening=read(root.parent/"arg-review/openings.csv")
    assert [x["pair"] for x in opening]==[r["pair"] for r in hits]
    notes=[]
    for r,o in zip(hits,opening):
        notes.append(dict(id="H%02d"%int(r["pair"]),source=r["tiktok"],likes=r["likes"],
                          seconds=r["seconds"],caption_words_at_one_second=counts.get(int(r["pair"]),1),
                          prior_face_code=r["hook_face"],prior_scale_by_2s=o["scale_by_2s"],
                          first_change_s=round(r["first"],3),prior_visual_note=o["observed_in_opening"]))
    write("openings.csv",notes)

    framing=np.loadtxt(bite/"framing.csv",delimiter=",",skiprows=1)
    assert np.allclose(framing[:,0], np.arange(2250)/30,atol=1e-6)
    lines=[x.split("|") for x in (bite/"lines.txt").read_text().splitlines() if x.split("|")[2]!="pause"]
    effects=read(bite/"sound-cues.csv")
    acting=read(bite/"acting.csv")
    phrases=[]
    for q in (assets/"Watch-the-Clock-Bite.srt").read_text().strip().split("\n\n"):
        _, span, words=q.split("\n",2)
        a,b=map(stamp,span.split(" --> "))
        phrases.append((a,b,words))
    v,m,s=[stem_energy(assets/(k+".wav")) for k in ("dialogue","music","effects")]
    accents=stem_energy(assets/"meme-cues.wav")
    cuts=np.rint(np.array(current["cut_times"].split(),float)*12)/12
    zones=[]
    for a,b in [(0,4),(4,14),(14,23),(23,33),(33,43),(43,54.8),(54.8,63.8),
                (63.8,70.2),(70.2,75),(0,70),(70,75),(0,75),(39.5,41.4),(57,58.5),
                (70.2,74.6),(72.6,75)]:
        span=(framing[:,0]>=a)&(framing[:,0]<b)
        bins=(np.arange(750)>=a*10)&(np.arange(750)<b*10)
        active=bins&(v>10**-3.5)
        def margin(other):
            return round(10*np.log10(v[active].mean()/other[active].mean()),2) if active.any() else ""
        zones.append(dict(start=a,end=b,cut_candidates=int(sum((cuts>=a)&(cuts<b))),
                          group_frames=int(sum(framing[span,3]>=2)),frames=int(span.sum()),
                          close_frames=int(sum(framing[span,4:].max(axis=1)>=.30)),
                          subtitle_starts=sum(a<=t<b for t,_,_ in phrases),
                          meme_starts=sum(a<=float(c["time"])<b for c in effects),
                          active_speech_bins=int(active.sum()),
                          music_margin_db=margin(m),effects_margin_db=margin(s),
                          bins_fx_louder=int(sum(active&(s>v))),
                          bins_meme_louder=int(sum(active&(accents>v)))))
    write("beats.csv",zones)
    switches=sum(x["first"]!=x["landing"] for x in acting)
    button=next(r for r in effects if r["id"]=="0010")
    mono=decode(assets/"meme-cues.wav",2,48000)
    j=round(float(button["time"])*48000)
    loudness=np.mean(mono[j:j+40*480].reshape(40,480,2)**2,axis=(1,2))
    numbers=dict(
        reference_samples=sum(int(r["frames"]) for r in hits),
        near_ids=[int(r["pair"]) for r in near],
        reference_counts={k:sum(int(r[k]) for r in hits) for k in
         ["readable_face","close_hook","early_cut","giant","recurring_hook","signature","role_visible"]},
        reference_group_frames=sum(int(r["people_topcoded"])>=2 for r in read(data/"checkpoints.csv") if r["group"]=="H"),
        reference_close_frames=sum(int(r["close_est"]) for r in read(data/"checkpoints.csv") if r["group"]=="H"),
        single_word_at_one_second=sum(y["caption_words_at_one_second"]==1 for y in notes),
        unclear_at_one_second=sum(y["caption_words_at_one_second"]=="unclear" for y in notes),
        words_at_one_second=next(len(w.split()) for t,u,w in phrases if t<=1<u),
        dialogue_words=sum(len(w.split()) for _,_,_,w in lines),speech_rows=len(lines),
        directed_changes=switches,subtitles=len(phrases),
        subtitles_under_one_s=sum(round(b-a,3)<1 for a,b,w in phrases),
        subtitles_below_600ms=sum(round(b-a,3)<.6 for a,b,w in phrases),
        subtitle_median_duration=round(float(np.median([b-a for a,b,w in phrases])),3),
        meme_count=len(effects),button_accent_start_s=float(button["time"]),
        button_accent_threshold_s=round(float(button["time"])+.01*int(np.flatnonzero(loudness>loudness.max()*10**-2.5)[0]),3),
        button_accent_peak_s=round(float(button["time"])+.01*int(np.argmax(loudness)),3),
        quietest_encoded_20ms_dbfs=round(float(level.min()),2))
    (root / "counts.json").write_text(json.dumps(numbers,indent=2)+"\n")
    print(numbers)


if __name__=="__main__":
    main()
