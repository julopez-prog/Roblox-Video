# Watch the Clock · What improved and what still gets lost

**The roof joke works now. The first two seconds and the sound under the spider still cost the film clarity.** The most useful change for another version would be to let the audience see the cause of the disaster sooner, then protect a few reaction beats. The camera is already moving faster than the entire higher-like group by the median tracked-motion measure.

[Final movie](assets/Watch-the-Clock-Impact.mp4) · [Earlier movie](../2027/assets/Watch-the-Clock-2027.mp4) · [Full comparison](comparison.csv) · [Scene checks](coverage.json) · [Reference study](../../../analysis/town70/README.md) · [All 70 rows](../../../analysis/town70/posts.csv)

## How the comparison was made

I reviewed the finished 75-second cut with sound and examined action frames around the three contacts. The 720 × 1280 delivery went through the [same detector](../../../analysis/town70/visual.py) at 12 samples per second, giving 900 frames against 98,949 archived samples from 70 posts. The comparison uses 35 posts with 10,437–2,230,545 likes and 35 with 3–778 likes, age-matched across different accounts. These were existing measurements. No new popularity counts were substituted.

Values below are cohort medians except for the last two rows, which use means. Motion is tracked screen displacement per second as a percentage of frame width, excluding detected cuts. Zooms, moving characters, captions and visual effects can all change that measure. Estimated cuts can include flashes and whip movements. Brightness is normalized grayscale intensity, not physical light output.

| Measure | Previous | Impact | Higher-like 35 | Lower-like 35 |
|---|---:|---:|---:|---:|
| Runtime in seconds | 75 | 75 | 124 | 121.33 |
| Detected changes in first 2.2 seconds | 2 | 2 | 0 | 1 |
| Detected cuts per minute | 36.80 | 33.60 | 34.71 | 38.03 |
| Median shot in seconds | 1.00 | 1.33 | 1.58 | 1.42 |
| Samples above motion threshold | 79.02% | 84.95% | 74.63% | 66.92% |
| Median screen speed | 9.17% | 13.46% | 5.26% | 3.97% |
| 90th percentile screen speed | 69.39% | 86.23% | 22.05% | 19.69% |
| Median saturation | 58.91% | 58.72% | 45.60% | 43.12% |
| Median brightness | 36.08% | 38.32% | 47.07% | 51.23% |
| Opening brightness | 42.28% | 41.71% | 47.07% | 55.28% |
| At least two people, approximate | 43.56% | 42.11% | 43.27% | 41.63% |
| Close view, approximate | 13.20% | 12.42% | 10.20% | 8.57% |

The two framing rows have different sampling. Studio counts projected visible avatar heads every frame, and includes the mask for close-ups. The references use human estimates on seven stills per post. A person peeking out from behind Eric can change the result. The new film falls 1.89 percentage points under the director's 44% group target and 0.58 points under the 13% close-up target. Adding more extras everywhere would distract from the foreground action.

![Whole-second phone checkpoints at 7, 18, 29, 40, 51, 62 and 70 seconds](assets/reference-checkpoints.jpg)

## The edit, beat by beat

**0.00–3.95 · Hook.** The enormous glasses, soot and missing eyebrow read immediately. The opening head measures 36.1% of frame height. The rule is clear by 1.96 seconds. The memorable word “tongue” arrives at 3.57. Until then, a muted viewer can easily read the pink surface as flooring. The two early visual changes land at 0.83 and 1.83 seconds. Only 6 of 35 higher-like clips and 7 of 35 lower-like clips had two or more detections that early. Both cohorts had an especially large opening face in 7 of 35. A big face alone explains very little. My first test would keep the confession, reveal the shoe between the teeth sooner and let the tongue visibly flex underneath it.

**10.07–18.90 · Setup and reactions.** This is the biggest improvement. The class rocket crosses the math sign, the ceiling fails on contact and the principal's ten lands as a joke. James's complaint now has visible evidence. The original and new classroom segments measured about 29.6% and 56.0% brightness respectively on the local scene check. Restroom brightness rose from 44.9% to 67.2%, while saturation fell from 53.4% to 33.7%. The broad white ceiling and pastel tile dominate the image. The room is now excessively bright during the burst. A narrower light on James and darker grout would preserve his face and give the smoke more separation. Scene measurements include scenery and captions. They cannot establish a match between two characters' skin tones.

**19–23 · Camera and pacing.** The clock push has a clear subject again. The return to the striped rocket pays it off. The film went from 46 to 42 detected cuts, yet median tracked motion increased by about 47%. At 13.46% width per second it exceeds the highest higher-like measurement of 11.99%. The fastest tenth runs at about 3.91 times that group's median 90th-percentile speed. At the dial the reverse happens. Sixteen very similar adjacent pairs concentrate around 20.4–20.8. That brief hold helps orientation. The return to the MC could ease out earlier so his reaction gets the same chance to land. All 4,500 encoded frames passed the immediate-neighbor duplicate test.

**33–44 · Faces and danger.** The warning on Big Ben, the landing and the stunned stare sell the threat. The pupils and cheek shapes tell the joke faster than a caption. The nameplate and Aria's last words compete with the landing. I would delay the badge until the eyes settle. There are 29 named performance states on the dialogue sheet and 36 of 52 spoken beats change the scripted face. That count excludes incidental crowd acting and procedural eyes. The study recorded readable opening faces in 25/35 higher-like posts and 22/35 lower-like posts. It did not measure expression changes. More faces per second has no demonstrated advantage here.

**37.73–39.76 · Narrator.** “Everybody grabbed somebody” uses the earlier MC performance. The extension comes from the previous pickup. The small shift toward a thinner sound on “to hug and cry to” remains audible, even though the two parts have been level-matched. Effects were below the voice in all 20 speech windows in this interval. Turning down the soundtrack will not solve this one. A single continuous performance by the original narrator would be the clean fix.

**43.39–60.43 · Sound and story logic.** The flinch is easy to see. The alert still makes “It” harder to hear. The missile contact reads because it hits the palate before the spice question. The red alarm is memorable, but nearly washes out the President's hand. The jump from a street-size threat to a planet-size one depends heavily on narration. I would carry the incoming rocket through the change of scale and let the Earth appear beneath it. That would establish the geography before the swallow.

**70–75 · Ending.** The mop catch is the cleanest visual callback. The greeting rises out of Aria's way and returns as the street burns. The final five seconds contain a catch, a question, two suspects, a misfire, a scattering crowd, collapsing façades and a lens hit. The viewer can miss who caused the last projectile. I would give the purple rocket a clearer silhouette against the sky for a quarter second before its turn and keep the densest fireworks behind the greeting until it clears the faces.

## Sound and technical audit

- Both delivered files decode to 75.000 seconds at 60 fps. Each has **zero silent 20 ms windows out of 3,750** at the −75 dBFS threshold. The quietest measured window was −46.15 dBFS. The master measured −14.21 LUFS integrated and −1.76 dBTP. The continuous music and effects stems each passed 4,500 frame-length checks.
- The voice averaged 8.27 dB above music and 5.90 dB above effects in speech-active 100 ms windows. Effects exceeded speech in **89 of 524 windows**, up from 79 of 523. The higher-risk moments are the entrance (5 of 12), flinch (3 of 6) and office press (3 of 12 using the tight 54.54–55.94 window). This identifies overlap, not a listener intelligibility score. A brief 3–5 dB dip on the relevant effect during the first consonant is worth testing. Keep the transient on the collision.
- The master frame size is 1080 × 1920. The source is a 456 × 812 portrait crop with final-resolution graphics. Fine edges are softer than a native 1080 capture. The live preview delivered about 33.4 pose updates per second on this pass. The indexed movie avoids those timing skips. The separate game module passed Edit-mode checks. Device performance and network behavior remain untested.

## What the numbers can justify

Most camera, color and cut differences between the two cohorts have uncertainty intervals spanning zero. The higher-like accounts also had more followers. The clearest outcome gap in the archived study was sharing, with medians of 3.94 versus 0.77 shares per thousand views. Saves were 7.31 versus 3.46. There is no watch-through, share or retention measurement for this unpublished movie. The archive contains visual measurements and public metadata, with no comparable soundtrack or dialogue analysis.

My priority for another pass would be the shoe reveal, the first syllable of the flinch line and the narrator pickup. Preserve the dual “Watch the clock” setup, both physical ceiling impacts, the mop and the lens gag. No further creative changes have been applied following this review.

[Methods](../../../analysis/town70/METHODS.md) · [Uncertainty intervals](../../../analysis/town70/comparison.csv) · [Detector results](measurement.json) · [Audio and framing](audit.json) · [Motion](motion-check.json) · [Release hashes](manifest.csv)
