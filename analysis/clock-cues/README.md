# Which moments deserve a meme sound?

[Watch the result](../../episodes/midnight/bite/) · [All 28 placements](../../episodes/midnight/bite/sound-cues.csv) · [Scorecard](compare.csv) · [Audience and trend research](TRENDS.md)

Research snapshot, 31 December 2026 UTC. The viewer hears the same knock when Eric gets slapped, the planet gets swallowed and the rocket hits the lens. Three different scales, one recognizable joke. Use the contact sound to join the events. Let the music and location effects carry the intervening action.

## Three separate samples

1. The [town study](../town70/) contributes **35 higher-like and 35 lower-like TikToks**. It provides post data and visual measurements. The nine supplied reference videos in the [earlier study](../) provide an audio benchmark.
2. The [70 online meme listings](clips.csv) supply examples of reactions and their displayed durations. I reviewed the public first-page indexes for [reactions](https://videohooks.app/memes/reaction), [laughter](https://videohooks.app/memes/lol), [surprise](https://videohooks.app/memes/shocked) and [celebration](https://videohooks.app/memes/celebrate). The [site terms](https://videohooks.app/terms-conditions) restrict automated bulk downloading and repackaging a collection. Keep the observations, page links and original slot numbers here. The descriptions are shorthand. A slot may move as the site updates. These are catalog observations only. Neither soundtrack synchronization nor engagement was measured on these 70 listings.
3. The [70 audio examples](audio70.csv) are an independent selection from the creator-supplied [131 MP3 files](../../episodes/midnight/bite/library.csv), each linked to its source video. I selected spoken reactions, impacts, signals, crowd and action effects by function, including all cues actually used. The files supply the waveform measurements. There is no assumed pairing between a row here and a row from the online catalog.

### What the timings change

| Online category | Entries | Median listed duration | Below six seconds |
|---|---:|---:|---:|
| General reactions | 18 | 4.0 s | 12 |
| Laughter | 18 | 6.5 s | 8 |
| Shock | 18 | 5.5 s | 9 |
| Celebration | 16 | 8.0 s | 5 |
| All | 70 | 6.0 s | 34 |

Use page positions 1–18 for reaction, 1–19 excluding 4 for laughter, 1–22 excluding 3, 8, 13 and 15 for shock and 1–16 for celebration. This skips several repeated listings. Separate versions of a joke may still overlap. These convenience samples cannot tell us how often viewers encounter a reaction or how long an editor should hold it.

An entire median clip would take **8% of this film**. The supplied audio selection had a median length of **4.325 s**, first audible-energy threshold of **245 ms**, and peak-energy window at **1.16 s**. **36/70** crossed the threshold more than 200 ms into the file. Playing from the start at contact could put a reaction at least six frames late. Locate the attack by ear and waveform first. The cut uses **16 distinct files, 28 placements, 21 below a second**, with a median selected duration of **655 ms**. Their selected durations add to 22.2 seconds before overlap and fades.

For each source, [library.py](../../episodes/midnight/bite/library.py) takes the stereo mean square in successive whole 10 ms blocks. The first active block exceeds the loudest block times 10 raised to −2.5. Last active time is the end of the last passing block. The loudest measured moment is the start of the maximum-energy block. This is a relative threshold that can miss a quiet consonant. Audition the isolated extract before printing a cue. Estimated screen attack in seconds equals cue start plus source attack minus extract start, provided the attack lies inside the extract. For multi-effect files, use the attack of the chosen event.

### Where it lands

| Event | Sound decision | Why |
|---|---|---|
| Eric reluctantly waves, 7.39 | A compact bonk | His smile already sells the joke. Save the laugh track for another story. |
| Class answer, 11.95 | Leave the word alone, delay the blast by three frames, then ding and cheer | The ceiling and the principal supply separate endings. |
| Face impact, 22.45 | Short KO sound | The cross eyes and impact belong to one beat. |
| President freezes, 26.22 | One short spoken reaction | His hand almost reveals the button. A second question would repeat the demand. |
| Extra hands, 31.78 | Repeat the first warning | A look tells us something is off before the lyric-free clock accent and theme entrance at 33. |
| Ban tears, 45.51 | Scratch followed by surprise at the full garages | We hear the reversal before we hear the joke about empty garages. |
| James catches the dial, 70.18 | Reuse the principal's grade ding, then cheering | The result is visible before the crowd rewards it. |
| Aria panics, 72.63 | Warning, running feet, whip, familiar knock, KO | A new sound marks each change in direction. The cut ends on the viewer's consequence. |

## Before and after

Same [12 Hz detector](../town70/visual.py) on the phone copies and the comparison videos. Rates per minute are estimates. Moving fireworks and the lens strike can register as shot changes. Apparent motion includes the cast and light effects.

| Metric | Higher-like median | Lower-like median | Previous ARG | This cut |
|---|---:|---:|---:|---:|
| Visual changes/min | 34.71 | 38.03 | 32.80 | **35.20** |
| Median hold | 1.58 s | 1.42 s | 1.13 s | **1.33 s** |
| Time in holds ≥3 s | 17.87% | 14.02% | 38.44% | **26.67%** |
| Non-cut samples above motion threshold | 74.63% | 66.92% | 94.06% | **75.20%** |
| Median motion in widths/s | 5.26% | 3.97% | 16.89% | **8.67%** |
| Saturation | 45.60% | 43.12% | 54.15% | **51.81%** |
| Opening saturation | 42.46% | 40.69% | 68.80% | **38.90%** |

The first detected change moved from 4.00 to **0.83 seconds**. Nine of the higher-like examples lasted 60–90 seconds. Their first change median was 1.08 seconds and their cut rate was 38.98/min. The film still moves harder than either reference group. The long move through the last explosion is deliberate. A person should be able to follow the rocket from Aria's hand to the lens. The old review's main objection was movement without new information. [Review of the previous cut](../arg-review/)

In the matched dataset, 25 versus 22 openings had readable faces, while 7 versus 7 had especially large faces. For this film the opening face establishes guilt. The tooth, clock and shoe turn that guilt into a question. Among the 35 pairs, median shares per 1,000 views were 3.94 vs 0.77 and saves were 7.31 vs 3.46. Higher-like accounts were larger in 30 pairs. Restrict the comparison to 15 pairs within a factor of three in followers and movement prevalence becomes 74.6% vs 75.3%. The description-premise gap changes from 74.3% vs 51.4% to 40.0% vs 46.7%. These are useful checks against overfitting. No retention, virality or age-specific attention outcome was measured for this film. [Underlying paired estimates](../town70/comparison.csv)

## Sound and delivery checks

The [prior review](../arg-review/dialogue.csv) measured 5.37 dB of voice advantage over the effects on the class answer. This version measures **22.52 dB** over the four active bins. The average voice margin over music after 33 seconds increased from 6.81 to **7.74 dB**. The mix has more range, 4.3 LU against 1.9 LU previously and 3.5 LU in the nine references. The densest part is the final street sequence, with 3.82 dB of voice margin over effects during active speech from 70.2 to 74.6. Check that passage on a phone speaker first. Margins describe energy and cannot score intelligibility.

[Speech check](speech.csv) averages linear stereo power in 100 ms windows where dialogue exceeds −35 dBFS. Divide mean voice power by mean competing power over the same bins and multiply the base-ten log by 10. [Audit](audit.json) also decodes the final AAC down to mono at 16 kHz and measures 3,750 consecutive 20 ms windows. The longest run at or below −40 dBFS was 140 ms, with zero digital-silence windows. A separate [frame check](../../episodes/midnight/bite/sound-check.json) inspects music and effects independently at 30 Hz.

Run `python measure.py` and `python mixcheck.py` in this directory. The scripts verify content hashes, build the [summary](summary.json), compare previous and current exports and check the frame timeline. Use Python with NumPy and SoundFile plus FFmpeg. Preserve the sampled indexes when updating measurements.
