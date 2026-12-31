# How to check the 70-post study

[Read the results](README.md) · [Original post links](posts.csv) · [Raw visual checkpoints](checkpoints.csv) · [Edit times](cuts.csv)

## Discovery and screening

This is a purposive sample of Roblox-style, English-language “In This Town” stories. Discovery used related public TTAnon search pages for the format. The discovery column links the exact page for each selected post. TikTok IDs were deduplicated. TikWM supplied the snapshot of post-level counters. The public index supplied approximate followers and video labels. Both services can cache information. The snapshot field records the time of lookup. It cannot guarantee an identical refresh time across the services. The study does not assume each story was created in Roblox Studio.

1. Of 152 unique IDs, three did not yield usable metadata and two had moved into the gap between the requested bands. The [screening table](screen.csv) covers the 147 posts with a visual review.
2. I reviewed opening and distributed frame strips and screened out 24 posts. These included other story formats, promotions, montages, a language mismatch and six likely repeats. A code such as “repeat16” refers to the 16th data row of the screening table. This is a visual screen. It cannot catch every derivative edit.
3. An additional 27 were younger than 24 hours and two lacked a follower estimate. The remaining 51 H and 43 L videos were eligible. H means 10,000 likes or more. L means 1 to 999. Neither band has an upper or lower view requirement.
4. Each possible H and L pair from distinct accounts has cost `abs(log(H_age_hours / L_age_hours))`. The program minimizes total cost over 35 pairs. Any one handle can appear only once and at least one H post has at least one million likes. No content, shares, motion, duration or color variable enters the cost. The pair numbers are sorted by age of the H post. [Run the optimizer](match.py)
5. The selected posts were published between November 21 and December 30, 2026 UTC. The metadata checks were on December 31 UTC. The window reflected available indexed posts, including young ones. The sample is neither random nor a complete list of TikTok animations.

No private creator analytics were available. The study does not distribute videos, music, thumbnails, signed media URLs or account credentials. Go to the public TikTok link for the source. The two pairs in the [duplicate audit](duplicate-audit.csv) are separate examples outside the final 70. For each example, 33 matching-time frames from the two review strips were resized to 16 × 24 with area interpolation. The mean absolute difference across samples, pixels and channels was divided by 255.

## Visual measurements

The measurement code uses the visual stream only. Every selected post was sampled end to end, with 98,949 total frames. FFmpeg sampled 12 frames per second and resized to 108 × 192 BGR pixels. A stream with fewer than 240 frames or a duration mismatch larger than the greater of 2.5 seconds or 3.5% failed the check.

| Field or file | Definition |
|---|---|
| `seconds`, `frames` | Number of decoded frames divided by 12, and decoded frame count. The source fps and resolution labels are separate metadata fields. |
| `cuts`, `cpm`, [edit list](cuts.csv) | Abrupt frame differences above 0.113 of full scale, above 1.6× the local nine-sample median and supported by histogram change or lost tracking. Use the strongest nearby candidate inside four sample intervals. CPM equals 60 × cuts / seconds. |
| `median_hold`, `hold3_pct` | Compute lengths between detected boundaries including 0 and end. Report median duration and percentage of runtime inside shots lasting at least three seconds. |
| `hook_cuts`, `early_cut` | Count and any detection by 2.2 seconds. Flash frames, fast camera swings and bright fireworks can trigger false detections. Dissolves can be missed. |
| `motion50`, `motion90` | Exclude frame zero and detected cuts. Track up to 75 high-contrast corners on the upper center crop with Lucas–Kanade flow. Estimate a robust partial affine transform. Use the median displacement of five points divided by picture width and multiplied by 12. Take the median and 90th percentile across time. |
| `moved_pct`, `residual50` | Share of non-cut samples exceeding 0.025 picture widths per second and median residual tracking speed. A poor fit or textureless frame contributes zero. Foreground motion, captions, crops and zooms can change these measures. |
| `saturation`, `luma`, `hook_sat`, `hook_luma` | Median of per-frame mean HSV saturation and OpenCV grayscale intensity, each divided by 255. Opening values use the first 27 samples at 12 Hz. The report and comparison export multiply these fractions by 100. |
| `dominant_hue_pct` | At each of seven checkpoints, take the share of colorful pixels in the most populated rolling 30° hue window. HSV S must be at least 80 and V at least 50 on 0–255 scales. Use the median across samples. This includes scenery, costumes and text. A blue sky alone can dominate. |
| `height_label`, `fps_label`, `label_720plus` | Index resolution and rate labels and whether the numerical resolution tag was at least 720. They do not measure sharpness. |

## Coding guide

One reviewer coded the strips. A follow-up pass shuffled the chosen 70 and left likes off the review grids. Prior exposure to the examples makes full blinding impossible. No second-rater agreement was measured. Ambiguous visual roles, small faces and animated icons are sources of error.

- **Frame selection.** For each video the review strip contains 12 opening samples at 0.25-second intervals from 0 to 2.75 seconds, then 21 pictures evenly distributed over available whole seconds. Use the integer floor of the requested proportion times the last available whole-second index. The seven checkpoint fractions were 10%, 25%, 40%, 55%, 70%, 85% and 95%. The exact second is in [checkpoints.csv](checkpoints.csv). The end sample can precede the last frame.
- **Opening faces.** Inspect 0, 1 and 2 seconds. Code 0 for no clearly readable face, 1 for readable, 2 for especially large and readable. An expressive face icon can qualify. `readable_face` combines 1 and 2. `close_hook` uses 2 only. This samples the opening and cannot guarantee the exact first appearance.
- **Framing.** At each of the seven checkpoints, count recognizable figures including the cast and visible crowd. Skip non-actor decorations. Counts are capped at 5. `group_pct` uses at least two, `crowd_pct` at least five, and `extra_visible` averages max(count − 1, 0). The latter is a lower bound for additional people in the sampled views, not a count of unique side roles. A close-up is an estimated head, face or mask at roughly 30% or more of picture height. This is a visual estimate, unlike the projected model measurements used for Studio exports.
- **Places.** Each checkpoint gets one setting. S means street, square or public outdoor circulation. K means classroom, school corridor or comparable school setting. O includes homes, interiors, sky, space, sports and ambiguous locations. Location summaries pool frames, so a long school sequence can contribute several observations.
- **Story signals.** The subject is a short working label. `recurring_hook` means a distinctive opening object, setting or visual motif appears again around 85–95%. It does not establish a plot reversal. `signature` requires a recognizable character design across three sets of samples (start / 10 / 25, then 40 / 55 / 70, then 85 / 95 / end). `giant` indicates a visibly oversized character or creature relative to surroundings in the nine pictures.
- **Roles.** `role` is one salient occupation, team, school, patient or similar role suggested by costume, prop or setting. None means uncertain or no clear role in the reviewed views. `id_marker` records a visible name, player number or status applied to a character, including shirt prints and floating counters. Brief introductions between sampled pictures can be missed.
- **Description.** Only text before the first hashtag is used. `caption_premise` marks a specific rule or unusual situation. `caption_numeral` checks for a digit. `caption_you` checks the standalone words you, your, yours or yourself. Words count English letter strings with optional apostrophes or digit runs. Repeated, copied and run-together descriptions weaken these proxies. A description can be unrelated to the plot. There was no transcription of spoken dialogue.

## Reproduce the results

Run from this folder with Python 3.12. The study used NumPy 2.5.5, SciPy 1.18.1, OpenCV 5.1.0 and FFmpeg 8.1.2. Only NumPy is needed for the tables. The matching audit also uses SciPy. The visual pass needs OpenCV and FFmpeg. The first two commands below work offline using the included data.

```sh
python compare.py
python match.py
python visual.py authorized-local-file.mp4 sample 75 review
```

The optional last command takes a local input, an output stem, expected duration in seconds and a private output folder. It regenerates detector data and a review strip for that input. Manual observations in the CSV are the record of the visual review. Automatic metrics cannot reproduce those judgments.

- [Comparison code](compare.py) verifies the two groups, account uniqueness, 490 checkpoints, durations, cut lists and action rates. [Comparison results](comparison.csv) include measurements for all pairs and four overlapping subsets. [Location summary](locations.csv) uses 5 as the top count category.
- Per-view rates equal 1,000 × the action count / that post’s views. Each rate is calculated before taking the group median. Binary measures use percentages of posts. Composition rates give every post seven observations and equal weight. H minus L gives the difference in the displayed units. Percentage differences use percentage points.
- The paired bootstrap draws whole pairs with replacement 5,000 times per subset using NumPy seed 20261231. It recomputes both group summaries on each draw and reports the 2.5th and 97.5th percentiles of their difference. H_greater and ties count pairwise outcomes. These intervals describe resampling uncertainty inside this sample. They exclude indexing error, bias from selecting on likes, coding uncertainty and creator effects. No multiple-test correction was applied.
- Subsets require both posts to be 72 hours old, both to be a week old, or the larger account to have at most 3× the indexed followers of the smaller. The separate text check removes pairs 4, 20 and 21 because of repeated phone-aging copy. The sensitivity checks are exploratory.
