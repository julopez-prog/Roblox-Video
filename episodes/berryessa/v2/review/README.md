# Giant Drain V2 review · The waterfall stops, but who cares about the drop?

**Editorial judgment — V1 6/10, V2 7/10.** V2 wins on visual explanation. V1 asks the better question. V2 shows the surprise, then sends the audience underground for ten seconds before making the strongest demonstration. A viewer can follow the blue dot perfectly and still miss why the lake stays full.

[Watch V1](https://raw.githubusercontent.com/julopez-prog/Roblox-Video/main/episodes/berryessa/assets/Giant-Drain.mp4) · [Watch V2](https://raw.githubusercontent.com/julopez-prog/Roblox-Video/main/episodes/berryessa/v2/assets/Giant-Drain-V2.mp4) · [Film measurements](versions.csv) · [Sound measurements](sound.csv) · [Platform samples](benchmarks.csv) · [Within creators](within-creator.csv)

![Both versions at phone scale. In the middle column, two different measurements compete.](compare.jpg)

## What changed in the two films

| Observation | V1 | V2 |
|---|---:|---:|
| First modeled crossing below the lip, including the reset | 18.23 s | 1.07 s |
| Later narrated crossing | 35.83 s | 30.70 s |
| First camera cut | 9.60 s | 1.93 s |
| Cuts in 45 seconds | 4 | 9 |
| Median uninterrupted shot | 7.17 s | 2.32 s |
| Longest uninterrupted shot | 23.37 s | 14.50 s |
| Time in side view | 30.53 s (67.9%) | 24.80 s (55.1%) |
| Marker wait before it reaches the lip | 11.92 s | 1.17 s |
| Rim movement during the three-second proof window | 137 px | 0 px |
| Water-level change relative to the rim, estimated | 33 px | 73 px |
| Delay between proof crossing and “below” highlight | 967 ms | 0 ms |
| Frames displaying 28 ft and 200 feet together | 11 | 37 |
| Time in bathtub | 3.37 s | 7.20 s |
| Display units per minute | 131 | 147 |
| Subtitle chunks and time covered | 39 / 92.8% | 39 / 92.8% |
| Integrated program loudness | −14.9 LUFS | −15.1 LUFS |
| Change in effects at narrated crossing | +0.83 dB | −7.37 dB |
| Change in the encoded stereo program | −0.37 dB | −2.36 dB |

**Correction.** The release notes originally called 35.83 s the first V1 shutoff. That measurement deliberately began after 33 s to inspect the narrated explanation. The complete [V1 pose log](../../framing.csv) first goes below zero at frame 547, or 18.23 s, during the “before the rain” reset. The camera can see this transition. At frame 1075 the second crossing occurs. In V2 the equivalent frames are 32 and 921. These are crest crossings. The last water farther down the chute takes additional time to clear.

## Where V2 still loses clarity

**Hook, 0–3.36 s.** The aerial change works muted. The read “Watch! It just stopped” gives the noun to the picture. On a small screen the dry funnel could be mistaken for a hole opening up. The first shot ends only 0.87 seconds after the model crosses the lip, with even less time seeing fully exposed concrete. Keep the locked view and try “Why did this drain stop? The lake’s still full.” Let the dry mouth and the floating duck share the frame for a beat before cutting closer.

**Water, 12–24.6 s.** The strongest V2 shot is the overhead waterfall. The section changes into two unusually tidy blue bands. The marker now hugs the outer stream around the bend. In the [V2 model](../flow.luau) the mean vertical speeds across equal thirds of the full drop are about 29, 62 and 95 scene feet per second. V1's marker slowed before the turn. Its [older measurement](../../review/timing.json) covers only the final 164 feet, so the directions are comparable but the numbers cover different spans. In V2 the bands converge on a prescribed curve while the outlet spray repeats at the same location. Tie the spray density and range to arriving flow. Show a crest shedding a broken sheet, with a lower camera near the surface for a moment. A cutaway is useful, but it needs one shot showing how the water hits a physical object.

**Camera, 8.34–33.15 s.** V2 cuts more often, yet the middle still spends 24.8 consecutive seconds looking at the same section from different distances. Once the camera catches the dot it appears nearly stationary on screen. The background supplies most of the speed. Keep the fixed camera for the proof. During the chase, let the dot travel into a stationary view of the elbow and leave via a low outlet view. A wide section showing lake and exit together would orient the audience before the dive.

**Pacing and graphics, 14.50–24.61 s.** The trip to the creek takes 10.11 seconds, 22.5% of the film. The caption “almost 200 feet” shares the frame with the “28 FT” width graphic from 17.10 through 18.30. On 22 frames the highlighted word is literally “200.” Both dimensions are valid. The [Bureau of Reclamation](https://www.usbr.gov/projects/index.php?id=186) gives the vertical drop as about 200 feet and the diameter at the bottom as 28 feet. Remove the width graphic during the fall. Draw a vertical ruler for height instead. Compress the route to about six seconds and invest the recovered time in an actual prediction and its answer. Keep the current runtime for the first test.

**Sound.** The effect stem falls 6.37 dB at the first stop and 7.37 dB at the later proof. In the MP4 those changes are 2.26 dB and 2.36 dB. Speech levels also change. These are full-window energy differences, not a measure of how much an audience hears. The squeak is distinctive at the first reaction. [Six placements](../mix.py) make it predictable. Reserve two or three for the reveal, proof or return in the bath. Separate the roar outside, the confined hollow sound in the shaft and the open splash in the creek. Leave a short gap in narration for the last drip over the continuous score.

**Story and cast.** Maya looks down, shrugs and waves across 4.9 seconds of closer dock shots. Removing her would leave the logic intact. Give her a prediction that can be wrong. Have her draw a line on a clear scale model and ask whether the duck can sink below that mark as the high spillway drains the basin. End on a split view of the stopped bath and stopped lake with Pip still floating. The present cut refills the lake as the punchline plays. It loops neatly but weakens the final proof. Say “Water below this rim can’t get in here.” Other outlets can lower the lake. A time-lapse label would help separate the exaggerated rise and fall from the real event.

## What the selected hits do differently

These are the original [January 1, 2027 counter snapshots](../../../../analysis/engineering-mysteries/) and [earlier opening observations](../../review/). The public TikTok drainage demonstration was also sampled again during this review. YouTube playback could not be rechecked reliably beyond its player details. No exact competitor editing or audio statistics are implied.

| Example | Snapshot | Why it matters |
|---|---|---|
| [DSquare Lab, leaking dam](https://www.youtube.com/shorts/bo3bWuxLC2U) | 42 s, 18.56M views | The duct-tape premise gives the viewer a yes-or-no bet. A hand and a jet make the force legible. The runtime differs from ours by three seconds. |
| [Nosy Human, hydroelectricity](https://www.youtube.com/shorts/In7LkxVWeYQ) | 95 s, 36.30M | A recognizable river changes on both sides of a new barrier. V2's tight tracking loses the geography between reservoir and creek. |
| [The World Decoded, dam drainage](https://www.tiktok.com/@theworlddcd/video/7718030889405484302) | 177 s, 1.50M, 3.09 shares and 7.49 saves per 1,000 views | A worker builds and braces against the structure. Around 25 seconds, progressively longer arrows show pressure increasing with depth. A single image explains a relationship. This video covers a different drainage system. |
| [How Machines Work, water heater](https://www.tiktok.com/@howmachineswork3d/video/7724714836646530343) | 83 s, 1.10M, 6.82 shares per 1,000 | A bather feels the consequence before the mechanism appears. Maya sees the change, but nothing depends on her reaction. |

All four handpicked hits showed a person and a system change or interaction by roughly two seconds in the prior sampling. The lower-view [airport-waterfall post](https://www.tiktok.com/@jwymbvvdga/video/7724688213947780383) also moved early. Four selected successes cannot establish an algorithmic rule.

## Engagement context

The 71 screened TikToks came from nine creators. The separate handpicked dam post brings the saved TikTok count to 72. The 234 YouTube records include other uploads by the sampled creators. Eight selected weekly chart hits are the headline YouTube comparison.

| Group | Posts | Median views | Seconds | Likes/views | Shares per 1K | Saves per 1K |
|---|---:|---:|---:|---:|---:|---:|
| TikTok at least 1M views | 20 | 2.85M | 67.5 | 5.76% | 2.76 | 5.58 |
| TikTok below 1M | 51 | 33,100 | 80 | 3.44% | 1.06 | 3.29 |
| YouTube weekly picks | 8 | 21.48M | 94 | 1.10% | unavailable | unavailable |

Higher-view TikToks had 2.60 times the median share rate and 1.70 times the median save rate. Of eight creators represented on both sides, six had higher median sharing on their million-view posts, six had higher saving and seven had higher like rates. Some creators have only one high post. Median post ages are 4.27 versus 2.01 days. The earlier [under-seven-day check](../../review/cohorts.csv) still found 2.69 versus 1.00 shares per 1,000. Only five screened TikToks from two creators were 35–55 seconds. These are descriptive comparisons. The evidence does not establish an ideal length or predict reach for either cut.

## Next test

Change only the first 3.36 seconds in an alternative. Hold the rest of V2, cover and description fixed. Ask fresh viewers on mute what stopped and what remained. Then ask what keeps the lake from draining. For a release, track two- and ten-second retention, retention through 14.5–24.6 seconds, completion, shares and saves per thousand views at matching post ages. There are no audience analytics for either Giant Drain cut in this project. Do not substitute the Watch the Clock dashboard.

## Reproduction

Run **python measure.py** here with the episode dependencies and FFmpeg. It decodes both masters, checks every frame against the release cut detector at 54 × 96 and compares 48 kHz stereo RMS over adjacent one-second windows. It reuses the release loudness audits. Hard cuts are the recorded large changes with mean absolute RGB change above 28. The median run includes opening and closing shots. Captions use displayed tokens, so spoken numbers may count as one. Overlap follows the actual title easing gate at 30 fps. Relative level in V1 uses the projected 72-foot span to estimate local scale. V2 projects the water and rim directly. The windows are 34–37 s and 29.2–32.2 s respectively on a 360 × 640 canvas. The full V2 hold spans a larger 89.56 px swing. Only project footage appears in the comparison image. Platform counters are medians of per-post rates, with [sampling details and limitations](../../../../analysis/engineering-mysteries/METHODS.md).
