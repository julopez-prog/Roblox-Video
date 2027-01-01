# Giant Drain V3 review · The experiment disappears when the water moves

[Watch V3](https://raw.githubusercontent.com/julopez-prog/Roblox-Video/main/episodes/berryessa/v3/assets/Giant-Drain-V3.mp4) · [V2](https://raw.githubusercontent.com/julopez-prog/Roblox-Video/main/episodes/berryessa/v2/assets/Giant-Drain-V2.mp4) · [V1](https://raw.githubusercontent.com/julopez-prog/Roblox-Video/main/episodes/berryessa/assets/Giant-Drain.mp4) · [Film statistics](versions.csv) · [Benchmark tables](benchmarks.csv) · [Audio](audio.csv) · [Shot timings](shots.csv)

**Editorial judgment, out of ten** — V1 6, V2 7, V3 7.5. I would show V3 to a new viewer. If I had to teach the mechanism with sound alone, I would play V2. V3 has the best evidence on screen and leaves the viewer to connect more of it. The single most useful revision is to let us witness Maya losing the bet.

## The missing shot

![Five frames showing the marked model, substitution of the reservoir during the fall, and return to the already stopped tank](experiment.jpg)

Maya wants to empty the tank. She waves goodbye to the duck. The graphic then asks whether Pip will sink. A floating toy can stay afloat while the water level falls. Its buoyancy and the height of the inlet are different questions. A child who predicts that a rubber duck floats can get the ending right without understanding the spillway.

The [tank animation](../bench.luau) lowers its surface from 4.04 to 3.217 against a mark at 3.23 during 27.20–29.66 s. The [camera](../camera.luau) leaves the lab at frame 800 and returns at frame 938. **Zero of the 74 frames during that drop show the tank.** The full-size cross-section does show the level passing the rim. Maya's reaction has a similar problem. Her [shrug](../cast.luau) rises from 30.39 to 31.27, and the camera returns at 31.27. We see the pose without seeing her realize what went wrong. [Timing evidence](experiment.json)

I would keep one question through the film. **Will Pip touch the bottom?** Give Maya a visible bet by letting her put a finish flag on the floor of the clear model. Give the viewer a side-on view of her mark, the high pipe and the bottom in one frame. Watch Pip fall with the surface and stop at the mark. Let Maya lean down, check the bottom, then throw her arms up. The full-size section can follow on the same yellow line. Keep the bath comparison as the final transfer of the idea.

## What changed in the three masters

All three are 45.00 s at 30 fps, with 1,350 frames each. The numbers below come from the actual exports and matching production files. V1's first crossing is its earlier reset. Its narrated explanation is separate.

| Measurement | V1 | V2 | V3 |
|---|---:|---:|---:|
| First model level below rim | 18.23 s | 1.07 s | 1.10 s |
| First cut | 9.60 s | 1.93 s | 2.83 s |
| Same view remaining after initial crossing | Cut already passed | 0.87 s | 1.73 s |
| First spoken “rim” cue | 13.29 s | 9.46 s | 25.07 s |
| Narrated level crossing | 35.83 s | 30.70 s | 29.67 s |
| “Below” caption onset relative to crossing | +967 ms | 0 ms | −7 ms |
| Hard picture changes | 4 | 9 | 17 |
| Median uninterrupted run | 7.17 s | 2.32 s | 2.13 s |
| Longest uninterrupted run | 23.37 s | 14.50 s | 6.30 s |
| Full-frame reservoir section | 30.53 s | 24.80 s | 11.07 s |
| Longest consecutive section coverage | 30.53 s | 24.80 s | 4.60 s |
| Rim travel on 640 px screen, matched 3 s | 120.4 px | 0 px | 0 px |
| Water travel relative to rim, same window | ~37.8 px | 72.8 px | 80.7 px |
| Caption units per minute | 130.7 | 146.7 | 149.3 |
| Caption coverage | 92.8% | 92.8% | 94.0% |
| Integrated program loudness | −14.9 LUFS | −15.1 LUFS | −15.1 LUFS |
| Effects change across narrated crossing | +0.83 dB | −7.37 dB | −7.95 dB |
| Encoded stereo change across that crossing | −0.37 dB | −2.36 dB | −1.51 dB |

![Three rows of actual master frames at half a second, 1.7 seconds, a second before and after the narrated crossing, and the bathtub](comparison.jpg)

## Six editorial calls

### 1. Hook · Keep the opening picture

At 0.50 seconds V1 still asks the best title question. Its picture takes too long to answer. V2 makes the change visible almost immediately, but “Watch!” and “It just stopped” depend on a viewer knowing what “it” refers to. V3 names the drain, shows the lake remaining and gives the eye twice as long after the initial crossing. The remaining weakness is the abrupt change of subject. We go from the lake to a bet, then a location and measurements. The opening does not tell us why we should follow this particular duck.

Test a short line over the existing waterfall and let Maya make a prediction over the existing model. “This drain stopped with the lake still full.” Then Maya asks, “Bet I can get Pip to the bottom?” Test this separately from changing the middle. Avoid adding a cold open before the waterfall.

### 2. Water · Strong intake, weak contact

The exposed funnel and last sheet communicate flow well. The [Bureau of Reclamation](https://www.usbr.gov/projects/index.php?id=186) describes a 72-foot entrance, a roughly 200-foot descent and a right-angle turn into Putah Creek. The physical concept is sound. The real structure has other ways to release water. Keep the claim specific to this high opening.

V1's tracked fall eased off before the bend. V2 and V3 use the same straight-fall acceleration curve, averaging 28.65, 61.94 and 95.24 scene feet per second across equal time thirds. The V1 marker covers a different vertical interval. V3 adds a shaft interior, foam and rock spray. At 19.07–21.13 the colorful jet still looks like a moving ramp with white rectangles. At the boulder the tracer disappears into an existing cloud. The spray uses a delayed pressure input, but that input is already at the maximum throughout the 63 outlet frames. [Jet and particle code](../journey.luau) · [Level curve](../surface.luau)

A steady jet is reasonable here. The problem is that the shape never visibly deforms around the object. Split the stream at the upstream face of the boulder, hold a wedge of white water against it, leave a darker wake behind it, and move escaping foam along that wake. If showing a pulse, send it through the whole route with a delay. A tiny tracer should never trigger a giant surge. Pip is also moved by a prescribed trajectory and periodic bob. Let his drift slow as the intake weakens.

### 3. Camera · Two cuts make the viewer hunt

![Position of the same blue tracer immediately before and after two cuts](handoffs.jpg)

The wider geography and fixed elbow are worth keeping. The 17.37 s change relocates the tracked point by about 139 px on a 360 × 640 canvas. The “200 feet” caption jumps from 77.4% to 16.5% of picture height during the same phrase. At 19.07 s the tracer moves from 92.1% to 23.8% of frame width between consecutive frames. Including the vertical shift, the eye has to reacquire the point about 286 px away. It initially blends into a bright outlet edge. [Frame coordinates](tracker.csv)

Keep the caption in its current lane until the phrase ends. Cut out of the elbow earlier or shift the incoming camera so the marker enters closer to where the eye already is. A sound lead or a short occlusion can bridge the geographically compressed pipe. The old 28-foot width overlay is gone. Keep the vertical height ruler.

### 4. Pacing · Cut the interruption

The V2-to-V3 cut count rises 89% while median shot duration falls only 8%. Most of the gain comes from eliminating long stretches in the same section. The route shrank from 10.11 seconds to 6.40 seconds by the editorial cue boundaries. The new bottleneck is the 17.37 seconds between Maya's first workshop appearance ending and the next one beginning. The first spoken rim cue is 15.61 seconds later than V2's. Viewers can see the shape earlier, but are given its name late.

Keep 45 seconds for the next test. Move the existing line-drawing beat into the first lab scene. Use some of the second geography view at 21.17–23.97 s to show the tank starting to empty. Finish the prediction before the visible drop. The current “How low will Pip go?” ends at 28.17 s, 0.57 seconds after the reservoir starts falling.

### 5. Sound · The stem improves while the result loses contrast

The water hiss, shaft knock, two squeaks and last drip are clear enough to distinguish. The V2 performance sounds more emphatic at the decisive moment. V3's effects track loses 7.95 dB across the narrated crossing, yet the encoded stereo mix loses only 1.51 dB. V2 loses 2.36 dB in the comparable final mix. At the opening, the final mix also changes less in V3, down 1.95 dB versus 2.26 dB in V2. Integrated loudness is virtually identical. Speech changes contribute, so these windows do not isolate what any individual listener perceives.

The V3 voice continues over the proof, and the clearest isolated drip comes at 31.035 s, about 1.37 seconds after the level crosses. Leave a quarter-second opening in the narration near the last visible sheet breaking. Let the rushing sound narrow to a trickle and give the drip that opening. Keep the music bed. Check the encoded mix on a phone before raising the overall volume.

### 6. Story · Finish the sentence

V2 says “the flow cuts off” at 31.57, 0.87 seconds after the level falls below the lip. V3 says “Once the water dips below that line…” and Maya interrupts. The explicit explanation “Nothing below it gets in” starts at 39.00, 9.33 seconds after the crossing, in the bathtub. The badge and dry shot provide visual evidence earlier. The listener still has to finish the narrator's sentence.

Put the cause on the picture that demonstrates it. **“The water’s below the rim. It can’t get into the pipe.”** Then let Maya check her failed prediction. Preserve the excellent 2.17-second bath and lake comparison. “Okay, Pip. You win!” will feel earned once we have seen the bet resolved.

## Compare the public examples

These are January 1, 2027 snapshot counts from the [project research](../../../../analysis/engineering-mysteries/METHODS.md). The specific public openings below use the project's [earlier player observations](../../review/) and [V2 follow-up](../../v2/review/). The new frame-by-frame and audio measurements cover our own masters. Direct access to the reference players was limited on this pass. No private competitor retention, exact editing rates or audio levels are claimed.

| Selected example | Snapshot | Where V3 still trails |
|---|---:|---|
| [DSquare Lab · patching a leak](https://www.youtube.com/shorts/bo3bWuxLC2U) | 42 s, 18.56M views | A hand meets a pressurized jet. A viewer can predict whether a patch works. Maya's intervention and result should stay in one shot. |
| [Nosy Human · hydropower](https://www.youtube.com/shorts/In7LkxVWeYQ) | 95 s, 36.30M | A barrier changes the river on both sides. Keep an identifiable upstream and downstream landmark during the level change. |
| [The World Decoded · dam drainage](https://www.tiktok.com/@theworlddcd/video/7718030889405484302) | 177 s, 1.50M, 3.09 shares and 7.49 saves per 1K | A worker and rocks alter the visible path. Give the boulder a visible effect on water direction. This covers a different drainage system. |
| [How Machines Work · water heater](https://www.tiktok.com/@howmachineswork3d/video/7724714836646530343) | 83 s, 1.10M, 6.82 shares per 1K | The opening ties a bather to the hidden cause. Let the high pipe and Maya's finish flag make a similarly readable conflict. |

In the earlier sampling all four selected successful openings had a person and an interaction or change by about two seconds. V3 shows the change at 1.1 seconds, then introduces Maya at 2.83. Keep the large duck as the early subject. The [16.4K-view comparison](https://www.tiktok.com/@jwymbvvdga/video/7724688213947780383) also showed early motion. A tiny selected group cannot determine the best first frame.

### Recomputed public medians

| Group | Posts | Creators | Seconds | Views | Likes / views | Shares / 1K | Saves / 1K |
|---|---:|---:|---:|---:|---:|---:|---:|
| TikTok, 1M+ | 20 | 8 | 67.5 | 2.85M | 5.76% | 2.76 | 5.58 |
| TikTok, below 1M | 51 | 9 | 80 | 33,100 | 3.44% | 1.06 | 3.29 |
| TikTok, 35–55 seconds | 5 | 2 | 46 | 508,400 | 2.85% | 0.82 | 1.74 |
| YouTube weekly picks | 8 | 8 | 94 | 21.48M | 1.10% | — | — |
| Other Shorts by those creators | 78 | 8 | 84.5 | 240,894 | 1.49% | — | — |

- **TikTok.** Higher-view posts had 2.60 times the median shares and 1.70 times the saves per thousand. Removing any one creator left the sharing ratio between 1.79 and 3.28. Among eight creators with posts in both groups, six had higher median sharing on their high-view posts. Restricting to posts aged 24 hours to under seven days gave 3.46 vs 1.00 shares per thousand, with 11 and 33 posts respectively. The groups still differ in age, creator, topic and duration. Neither the winner split nor these checks prove causation.
- **YouTube.** The eight selected hits have a lower median like rate than their comparison group, despite vastly higher views. Two of eight are within 35–55 seconds. DSquare's dam example had about 238 times the views of its 11 comparison uploads at their snapshot ages. Our 45 seconds is plausible. The data cannot choose the optimal runtime.
- **Reach remains unknown.** No upload analytics for Giant Drain are present here. These are engineering-specific comparisons, separate from the Roblox storytelling sample and Watch the Clock's analytics. The archive spans 234 unique YouTube rows and 72 TikTok rows. The 71 screened TikToks exclude the separately picked dam post. The weekly eight are a subset of the YouTube rows. Duration bands overlap the main groups. [Cohorts](benchmarks.csv) · [Within-creator comparison](paired.csv) · [Leave-one-creator-out ratios](sensitivity.csv)

## First test

Keep V3 unmodified as the control. For a clean test, replace just the 26.67–31.27 picture with the model falling in a fixed frame and keep the existing audio and timing. Adjust the small yellow callouts to the model. Show one version per fresh viewer, randomized, on mute. Ask what stopped, why the water stayed and what Maya got wrong. Record correct explanations separately from “the duck floats.” If the tank wins, test the single-question script and audible cutoff in a second round. Compare retention at 2, 10, 26 and 32 seconds, completion, shares and saves per thousand at matching post ages. No audience forecast is implied.

## Methods

Run **python measure.py**, **python benchmark.py** and **python boards.py** in this directory with the episode dependencies, FFmpeg and a local bold font. Set REVIEW_FONT to override Arial Bold. Each board contains only frames from the project masters. No film or Studio project was changed.

The cut statistic uses mean absolute RGB change greater than 28 on a 54 × 96 decode, checked against each release log. A composite transition can count. A camera move inside a shot does not by itself count. Position changes use the frame logs scaled to 360 × 640. The centered proof interval extends 45 frames either side of the narrated crossing. V1's older 137 px figure used 34–37 s, which starts about a third of a second earlier than the new centered window. V1 relative height uses its projected 72-foot span as an approximate scale. V2 and V3 have direct reference and water projections. Section time counts primary full-screen lake cross-sections, excluding V3's final split screen. Captions count displayed tokens, so a spoken number can count as one unit. First spoken terms use word cues. Shot times use the first rendered frame. The exact crest crossing is a model threshold. Residual water can remain visible after that frame. Audio differences compare stereo RMS in adjacent one-second windows. Integrated loudness comes from a new FFmpeg measurement. All comparisons use the released 45-second files.
