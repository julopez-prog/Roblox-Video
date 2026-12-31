# How the nine shorts pull you into town

[New comparison of 70 TikTok posts](town70/) · [Data and source links](town70/posts.csv) · [Methods](town70/METHODS.md)

The 70-post comparison covers public engagement and visual measurements. The nine references below include sound analysis and remain a separate collection.

**Watch the Clock • preproduction study**  
I measured 914.47 seconds of video and audio, then reviewed the first three seconds of each at 0.25-second intervals, distributed frames across each story, and listened to each opening and a later passage. All nine files are vertical. Seven run at 30 fps and two at 24 fps. Their median runtime is 96.07 seconds. These are creative references supplied by the owner. The sample has no matched view counts or retention curves, so it cannot tell us which edit caused a hit.

**Best combination for our street**  
Start with the ball scene's rapid widening in R06. Borrow the human staging of R02, where a single action explains the rule, and the timing in R09, where the sound of a threat reaches us before it connects. Save R03's very strong contrast and impacts for the creature later. In the first three seconds, a funny face and the thing it is afraid of need to occupy the same piece of street.

## Measurements across the full files

| Clip | s | Cut candidates | Median hold s | Time in holds ≥3 s | Moving % | Travel p50 / p90 | Sat / luma | LUFS-I | dBTP | LRA LU | Quiet max s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| [01 Haystack](../references/tiktok/R01.mp4) |115.73|52|1.50|50%|64|.036 / .168|.64 / .55|−20.18|−8.88|2.5|.40|
| [02 Double letters](../references/tiktok/R02.mp4) |226.30|43|3.67|90%|61|.032 / .161|.46 / .51|−18.86|−5.62|5.2|.20|
| [03 Traitor](../references/tiktok/R03.mp4) |37.10|27|1.13|12%|93|.217 / .702|.62 / .28|−14.27|−1.36|2.3|.92|
| [04 Never](../references/tiktok/R04.mp4) |40.90|9|3.33|81%|92|.147 / .897|.46 / .40|−21.25|−3.94|3.9|.08|
| [05 Closed shop](../references/tiktok/R05.mp4) |78.63|61|1.17|4%|51|.025 / .184|.42 / .53|−14.17|−2.08|3.5|.10|
| [06 Aura](../references/tiktok/R06.mp4) |96.07|69|1.13|18%|69|.047 / .562|.36 / .41|−14.33|−1.00|6.6|.32|
| [07 Dollar](../references/tiktok/R07.mp4) |66.38|40|1.42|11%|75|.040 / .135|.35 / .62|−11.37|+.73|2.4|.04|
| [08 Door](../references/tiktok/R08.mp4) |147.83|109|1.17|7%|82|.039 / .207|.66 / .37|−14.36|−1.85|3.3|.42|
| [09 Guardian](../references/tiktok/R09.mp4) |105.53|61|1.42|19%|60|.033 / .229|.43 / .47|−14.32|−.03|5.4|.62|

## What to watch and listen for

1. **Haystack.** The purple figure against straw at 0.00 shrinks to a speck by 1.00. Roofs provide the ruler for the mound by 1.50. A bright chime punctuates the gold reveal in the opening. At 45 s even the tiny footstep-like hits leave the narrator clear. Keep our tower visible while the people shrink. The opening's one dominant warm hue makes the blue sky feel bigger.
2. **Double letters.** Two people converge from opposite edges. By 1.50 they occupy comparable height and their hands converge by 2.25. The heart explains the rule while the building stays put. The light, bouncy backing sits well below rapid narration. At 108 s a change of voice carries the argument without a loud sting. Bring Eric into the same shot and make his gesture do the explaining.
3. **Traitor.** Amber windows against navy point down the street at 0.00. Around 1.6 the point of view flips from the accuser to the marked player. The red floor label, dark impact around 4.7 s and spaced bass hits near 17 s give the danger weight. Save that much contrast for the sky threat. The peak speed is far too high to sustain under an important line of text.
4. **Never.** The first soft frame resolves into a lateral library move. The shelf edge and passing chair show travel even while actors hold poses. Around 3.2 s the location changes. A bright impact starts the rule, then the voice supplies the rhythm. At 14 s a short swish leads into the shouted reply. Take the foreground parallax, skip the soft frame and constant rolling horizon.
5. **Closed shop.** Wide at 0 s, approach at 1.17, shoes at 2.00. The yellow shirt survives the scale changes against the cool shop. The lightly spaced high notes and the pause before the reversal near 4 s are more useful than the number of inserts. At 38 s the delivery still leaves space between sentences. Keep the shop legible throughout our one move.
6. **Aura.** At 0.00 a face and ball share the frame. At 0.50 the ball is overhead, by 1.00 three people and a clock are obvious. At 2.58 the energy changes. The upward motion has a bright chirp and the darker voice near 48 s cuts through the bed. Copy that logic with the sign and a visible clock. Give each neighbor one reason to react.
7. **Dollar.** Aerial road to person near 1.08 s. The floating green reward arrives with the sound of the rule. Around 3 s the abrupt vocal repetitions become percussion, with cash-like accents still audible around 32 s. It is the loudest example, with an intersample peak above zero. Use one emphatic wooden hit and leave digital headroom.
8. **Door.** The 0.92 and 1.58 s changes follow the same vertical column of light from town to tower to home, then we enter a room. Midnight and the warm door read against violet. Bell-like notes survive between clipped phrases at 68 s. Repeat a single round shape across the clock, prohibition sign and firework bloom.
9. **Guardian.** The truck closes on the crossing, braking sound grows, and the rescue pays off near 2 s. The next character enters after a swish. The voice gets very close and quiet around 45 s. Hold a half beat of embarrassment around the admission in our film. Keep the threat and reaction in one view.

## How to read the numbers

[measure.py](../tools/measure.py) decodes every file at 12 Hz, 108 × 192. It marks local peaks in frame change using color histogram distance and feature loss, then merges peaks within four samples. A change in lighting, a fast pan or a large graphic can trigger a candidate. Similar backgrounds can hide a real cut. The long estimated holds in R02 and R04 deserve particular caution. The hold columns describe detector segments, not verified edit decisions. Each clip's motion CSV gives the time of each candidate.

Travel is estimated scene displacement in **picture widths per second**, using tracked features above the lower caption area and a robust similarity transform. The moving share counts non-cut samples above .025 widths/s. Subjects, zoom and camera all contribute. Failed estimates count as zero. Saturation is median frame-average HSV saturation. Luma is median average grayscale. Both are normalized to 0–1. FFmpeg measures integrated loudness, true peak and range from the full audio. Quiet is the longest contiguous run of 20 ms mono blocks at or below −40 dBFS. Music and speech overlap, so effect descriptions are listening notes, not isolated stems. See [machine-readable results and checksums](references.csv).

## Opening decisions

- First frame has a readable, soot-marked face and a physical clue. Pull back along a street with a real horizon. The second and third people are the friend and the fireworks seller. No unrelated crowd.
- Keep the acting quick against the steadier travel. A 0.15 s head turn is four times as fast as a 0.60 s turn over the same angle. Let shoulders follow. Hold the new expression through the line.
- A single move can contain three events. Reveal the rule, let both witnesses blame its author, then wind back a year and give the street its fireworks. Keep the clock and store for later payoffs.
- The nine-file median is −14.33 LUFS-I. Aim near −15 LUFS-I with room for the encoded peaks. Use a bell, a wooden hit, a whistle, a crack and real space between them. Keep captions clear of the mouths and eyes.
- The requested 44% with at least two people and 7% close are production targets. For the opening use them as a floor and ceiling respectively. Measure head centers in the final portrait crop and call a head occupying ≥30% of picture height a close-up. Inspect actual frames for occlusion.

