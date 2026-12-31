# Watch the Clock vs 35 high-performing TikToks

**The opening makes the viewer wait for the caption to understand the picture.** I can see a scared kid immediately. By two seconds I can see a pink surface, but I still have no reason to think the entire town has been eaten. Later, the movie races past the reactions that would help me follow the plot.

[Watch the 75-second cut](https://raw.githubusercontent.com/julopez-prog/Roblox-Video/main/episodes/midnight/arg/assets/Watch-the-Clock-ARG-Phone.mp4) · [Local replay review](index.html) · [35 opening observations](openings.csv) · [Statistics and quartiles](comparison.csv) · [Source posts](../town70/posts.csv)

To replay ten annotated sections, open `index.html` in a browser from a local checkout. A copy also works beside `Watch-the-Clock-ARG-Phone.mp4`. GitHub's file preview shows the HTML source.

## The benchmark

I remeasured the [latest ARG phone export](../../episodes/midnight/arg/delivery.json) at 12 samples per second and matched the [saved results](../../episodes/midnight/arg/measurement.json) exactly. The comparison uses all 35 H posts in the [matched study](../town70/), one per account, with 10,437 to 2,230,545 likes at the recorded snapshot. The nine posts lasting 60–90 seconds are a subset of the 35. They are the better guide to cutting a 75-second story. The two right columns are medians across posts, with each post weighted equally.

| Measure | Latest cut | All 35 | 9 lasting 60–90 s |
|---|---:|---:|---:|
| Runtime | 75.0 s | 124.0 s | 70.7 s |
| First detected shot change | 4.00 s | 2.50 s | 1.08 s |
| Detected changes per minute | 32.8 | 34.7 | 39.0 |
| Median shot duration | 1.125 s | 1.583 s | 1.167 s |
| Shots shorter than one second | 35.7% | 14.6% | 33.3% |
| Runtime in shots of at least three seconds | 38.4% | 17.9% | 13.6% |
| Non-cut samples above movement threshold | 94.1% | 74.6% | 72.7% |
| Median apparent motion, % of frame width per second | 16.89% | 5.26% | 5.51% |
| 90th percentile motion, same units | 78.60% | 22.05% | 18.61% |
| Opening saturation | 68.8% | 42.5% | 39.6% |
| Opening brightness | 40.3% | 47.1% | 51.0% |
| Full-film saturation | 54.1% | 45.6% | 43.9% |

The edit detector measures abrupt image changes. It can count flashes and miss angle changes with similar backgrounds. Motion includes tracked movement from actors, zoom, scenery and camera travel. It cannot isolate camera speed. These are visual measurements and editorial judgments. The study has no retention curves, completion rates or controlled test of causes.

## 1 · Hook and color

**The face succeeds. The location fails.** The opening head projects to 36.5% of frame height, then about 12% by two seconds. The cracked glasses, messy hair and nervous eyes read quickly. The sneaker establishes the viewer's point of view. The floor looks like pink icing. The [caption](../../episodes/midnight/arg/assets/Watch-the-Clock-ARG.srt) finally names the tongue at 3.13 seconds. The rewind begins less than a second later.

- **25/35** have a readable face at 0, 1 or 2 seconds. Only **7/35** have a particularly large one. Making the kid bigger would solve little.
- **15/35** have a detected change by 2.2 seconds. **30/35** and **all nine** of similar runtime change before our first at 4.00. An unbroken opening can work if the camera reveals something decisive.
- I inspected nine opening samples per post, every quarter second from 0 through 2. For the 13 previously tagged with giants, **10/13** show a figure towering over buildings, people or landscape, or a town inside a mouth. H05, H20 and H26 are ambiguous because of perspective, tiny repeated shapes or a cloud face. This is a conservative single-reviewer judgment. [Notes on every post](openings.csv)
- Our opening beats **35/35** on saturation and is darker than **30/35**. More color will make the pink surface compete harder with the blue hoodie. Light the ivory teeth and silhouette the hero against a deeper throat.

Three especially useful references show why. [H28, 10,765 likes](https://www.tiktok.com/@oneblox66/video/7722658174393765133) puts buildings where teeth should be. [H33, 2,230,545 likes](https://www.tiktok.com/@talesbyyoshi/video/7713798852301557023) frames a road between a giant's legs before the wide reveal. [H13, 195,820 likes](https://www.tiktok.com/@user6869163241217/video/7724709622715534622) keeps the striped shirt recognizable while a smile splits into a mouthful of teeth and resets. The least-liked of these three is the closest premise match.

**Test a new first four seconds with the same voice track.** Open on the soot and nervous grin. At 0.45 seconds his eyes dart upward. By 1.25 seconds a huge tooth descends beside a tilted Big Ben. He yanks the viewer's sneaker out of its path. At 2.1 seconds show the shoe dragging across wet pink ridges. The words “on a tongue” confirm what the viewer has worked out. Match the wedged dial to the rewind at 4.00. Keep ARG SPIDERMAN's identity and the song entrance for 33.00.

## 2 · Pacing and captions

**The latest cut fixed much of the slow cutting. I overcorrected on motion.** The [previous 75-second cut](../../episodes/midnight/full75/measurement.json) had 25 detected changes and a 2.75-second median shot. The new one has 41 and a 1.125-second median. The latter is within five hundredths of a second of the similar-length median. But long passages still take up 38.4% of the running time, nearly three times that group's 13.6%. The fast sections are carrying the slow ones.

There are **208 words in 49 dialogue lines**, or **166 words per minute** over the full movie. The MC has 31 lines. Scripted dialogue windows cover 62.76 seconds. Of 70 caption cues, **49 last under a second** and seven under 0.6 seconds. “The president had pressed” gets 0.91 seconds while the button is on screen. The viewer can read the words or watch the hand.

Cut the repeated “Ban fireworks?” at 26.12. Let the President freeze above the button. Replace “The president had pressed his little red button” at 56.38 with “He finally pressed it.” Use the recovered time to show the hand commit. Preserve the 75 seconds and keep the physical action quick.

## 3 · Camera and composition

Typical motion is **3.21×** the full median and **3.07×** the similar-length median. It exceeds the fastest of the 35 even at the median, 16.89% versus 11.99% of frame width per second. The earlier movie measured 6.69%. The newest edit made a camera that was already lively travel through nearly every reaction.

| Replay | What to keep or change |
|---|---|
| 11–14 s | Keep teacher, class, equation and launch in one geography. Let the scorecard stay readable before the sparks cross it. |
| 21.35–22.08 s | Keep the rocket tracking shot. The rocket has eyes, the kid looks elsewhere, and the raised caption clears the joke. The movement has a purpose. |
| 31.43–33.00 s | Hold the two-shot through the glance, follow Aria's eyes to the dial, then settle as the red limb enters. |
| 43.25–44.17 s | A dark creature against space gets about 0.92 seconds to prove fireworks work. Follow one bright projectile into contact. Let the recoil finish before the garage order. |
| 72.17–75 s | The rotating dial crosses the glowing ten. Give the number ten clear frames at 30 fps before the mop catch. Keep the scorecard. |

The [Studio projection log](../../episodes/midnight/arg/framing.csv) gives **45.2%** with at least two avatar heads and **13.6%** with a head or mask at least 30% of picture height. That meets the brief closely. Adding people everywhere would bury the important reactions. The reference study used seven manually coded checkpoints per post, so its framing estimates have different denominators.

For a test cut, keep fast impacts and aim for 0.3–0.5 seconds of calmer framing on each decision. Let eyes, hands, sparks and distant crowd motion continue. Try a typical picture speed of 6–8% of frame width per second and check the result on a phone. This is an editing experiment.

## 4 · Facial expressions

**The face changes are frequent and sometimes invisible.** In the [acting sheet](../../episodes/midnight/arg/acting.csv), 35 of 49 lines specify a different landing expression. The [timing rule](../../episodes/midnight/arg/perform.py) changes faces 52%, 58% or 63% through a line depending on punctuation. [Individual overrides](../../episodes/midnight/arg/actions.luau), framing and offscreen narration change the result. Those 35 cues are not 35 verified visible reactions. Reference strips cannot supply a reliable full-film face-swap rate.

- **MC, 0.19–1.98.** He goes straight to the open mouth and holds it through “banned.” Let him attempt a guilty smile, hear a tooth click, then look toward the danger. A change of thought is funnier than another bigger mouth.
- **Aria, 31.43–33.15.** Her earlier startled look is visible. Her second panic cue falls at 33.145, after the shot has left her for the clock. Put the eye dart before 32.09, when the viewer can follow it.
- **Eric, 68.87–70.15.** He looks worried in the second warning close-up. Give him the same confident look as his first warning. He should discover that he missed at the same time we do.
- **James.** Keep the mop and dry delivery. Let him take in the scale of Earth for a beat before he refuses to mop space. Giving everyone the same frantic reaction erases his personality.

## 5 · Voices, sound effects and music

The 35-post study retained visual measurements and review frames. It has no audio or speech transcripts. I listened to the full finished film and used the [nine separate supplied clips](../references.csv) for sound only. They are independent of the nine picked by length above.

| Measure | ARG | Separate audio median |
|---|---:|---:|
| Integrated loudness | −14.17 LUFS | −14.33 LUFS |
| True peak | −1.68 dBTP | −1.85 dBTP |
| Loudness range | 1.9 LU | 3.5 LU |
| Longest stretch at or below −40 dBFS | 0.04 s | 0.32 s |

Average level is close. **All nine have more loudness range.** Two loops in the [mix script](../../episodes/midnight/arg/mix.py) place variants of two short prop sounds 38 and 44 times. Those 82 placements include quiet and pitch-shifted versions on top of an existing effects track. Their repetition makes different actions feel alike.

- **11.95–12.38.** The class answer sounds like a cheer because the explosion eats the consonant. Dialogue is only 5.4 dB above effects in the overlapping active bins. Delay the impact about three frames and emphasize the classroom rattle after it.
- **33.00.** Keep the song entrance on the limb. The average voice advantage over music goes from 8.0 dB before the entrance to 6.8 dB after. Ease the music down briefly under the President's accusation and save the swell for the recoil.
- **51.08–54.50.** Keep a low continuous bed but reduce the broad effects for half a second after the swallow. The voice on “Why is it spicy?” already clears music by 10.3 dB. Keep that intimacy.
- **58.52–59.90.** Let “missiles” finish before the highest whistle. Reuse the classroom blast at the tower so the sound also pays off the ten.

[Stem differences](dialogue.csv) compare mean stereo energy on the premaster tracks in 100 ms windows with dialogue above −35 dBFS. They measure level differences. They cannot measure how well a viewer understands the words.

## 6 · Storytelling

**The kid causes the disaster and then becomes its commentator.** Aria identifies the threat and tells everyone where to look. An accidental fire reveals the defense. The President saves Earth. The MC's big decision after the ban is to duck. The duck is a great joke, but he still owes the town a choice.

Keep the strongest three connections. The clock's two hands become eight. The viewer's shoe returns after the swallow. Eric says the same warning twice and gets a different result. Of the references, **17/35** repeat an opening motif around 85–95% and **22/35** retain a recognizable character design across the sampled sections. Those are visual checks only. The tongue returns here at roughly 69%, so it falls outside the study's strict late window.

**Two changes can repair the cause and effect without another scene.**

1. Put a tiny, scorched web on a classroom safety poster beside the equation. Echo the shape at the shop when the first spark hits the creature. Now the President's “You made me ban it” has an earlier clue.
2. At 45 seconds let the MC tear down his own ban notice and lift the first garage door. Keep the straight-faced line about the empty garages. The kid takes responsibility, the town joins him and the President can still have his secret.

## What to test first

Make two otherwise identical openings, one with a tooth and the wedged clock, one with the present pink floor. Show each muted to different first-time viewers for two seconds. Ask where they are and what might happen next. Record the answers before explaining the story. Then test whether viewers can say why the garages opened and who reversed the ban. These are proposed checks. No viewer outcomes have been measured.

## Reproduction

Run `python benchmark.py` here with NumPy and FFmpeg available. The script verifies the phone file hash and rebuilds [comparison.csv](comparison.csv) and [dialogue.csv](dialogue.csv). To verify the visual extraction, run `python ../town70/visual.py ../../episodes/midnight/arg/assets/Watch-the-Clock-ARG-Phone.mp4 verify 75 work` with OpenCV installed. Compare the resulting JSON against the [measurement file](../../episodes/midnight/arg/measurement.json).

The [original method](../town70/METHODS.md) defines movement above 0.025 frame widths per second, 27 opening samples for color, and the visual coding rules. Reconstructed shot lengths use the nearest twelfth of a second. The CSV preserves original fractions for saturation, brightness and motion. Columns ending in `_pct` use percentages. The audio quiet test uses non-overlapping 20 ms mono windows at 16 kHz. The editorial observations and changes proposed here apply to this cut only.
