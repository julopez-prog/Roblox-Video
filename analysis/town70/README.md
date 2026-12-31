# What changes when an “In This Town” TikTok takes off?

**35 higher-like posts · 35 lower-like posts · 70 different accounts · 31 December 2026**

[Read the proposed 75-second script](../../episodes/midnight/75s/SCRIPT.md) · [All 70 original post links and measurements](posts.csv) · [Comparison with uncertainty](comparison.csv) · [Methods and definitions](METHODS.md)

The most consistent gap was how often people shared and saved a video. The higher-like posts had **5.15 times the median shares per view** and **2.11 times the median saves per view**. The shot measurements tell a quieter story. Both groups used large opening faces equally often. The higher-like group changed shots a little less often, even though more of the picture appeared to move. The camera difference shrank when we compared accounts with more similar follower counts.

For *Watch the Clock*, the practical test is whether a viewer understands the rule, sees the cost and has a joke to tell a friend. Give Eric the same line twice. The first time his friend loses an eyebrow. The second time Big Ben loses its head.

## How the comparison works

The study started with 152 public TikTok post IDs found through 32 public discovery pages, including [Roblox animation](https://ttanon.com/discover/in-this-town-roblox-animation) and [In This Town Everyone Plays](https://ttanon.com/discover/in-this-town-everyone-plays). Three lookups were unavailable. Two current counts fell between the bands. I measured 147 visual streams, reviewed their frame samples, and retained 94 eligible posts. A matching program chose 35 pairs using post age and unique accounts. [Screening log](screen.csv) · [Matching code](match.py)

- **Higher-like (H)** means at least 10,000 likes. The selected range was 10,437 to 2,230,545. One post crossed a million likes, [the one-eyed giant story](https://www.tiktok.com/@talesbyyoshi/video/7713798852301557023).
- **Lower-like (L)** means 1–999 likes. The observed range was 3 to 778. Every post had been public for at least 24 hours. A young post can still break out.
- Each group has 35 accounts. The older post in a pair was typically 4.4% older than the younger post. The worst gap was 39.2%. A handle can post someone else’s work. Account diversity cannot guarantee 70 independent animators.
- Counts came from TikWM’s public TikTok metadata snapshots between 14:17 and 14:29 UTC. Indexed follower counts are approximate. The source log gives the TikTok URL, discovery page, index entry, count lookup and time for each row. Some links or counters will change.
- I measured **98,949 video frames at 12 samples per second**, about 2 hours 17 minutes of material. I also coded 490 spaced checkpoints for cast, setting, and close framing. The new study uses pictures and post metadata. It cannot establish spoken dialogue, soundtrack choice, viewer retention, or completion. The separate [nine-film reference study](../) covers sound and opening timing.

## Reach and audience actions

All figures here are medians across posts. Each post has equal weight. Rates use that post’s own views as the denominator. Ratios compare the unrounded medians.

| Measure | Higher likes | Lower likes | What stands out |
|---|---:|---:|---|
| Hours since posting | 66.55 | 67.00 | Similar timing by design |
| Approximate account followers | 15,700 | 5,500 | H had the larger account in 30 of 35 pairs |
| Views | 1,012,348 | 4,013 | Exposure differed by roughly 252× |
| Likes | 92,609 | 174 | The selection rule guarantees a gap here |
| Likes per 1,000 views | 91.26 | 26.03 | The selection rule also favors this rate |
| Shares per 1,000 views | 3.94 | 0.77 | H was higher in 28 of 35 pairs |
| Saves per 1,000 views | 7.31 | 3.46 | H was higher in 29 of 35 pairs |
| Comments per 1,000 views | 0.45 | 0.61 | H was higher in only 17 of 35 pairs |

The estimated 95% paired bootstrap ranges for the differences were +0.79 to +5.16 shares and +2.09 to +9.52 saves per 1,000 views. The comment difference ranged from −0.51 to +0.22. People can respond by sharing a joke privately. A public comment prompt is only one possible payoff.

### A useful warning from near-duplicates

Two 66.42-second posts show almost the same pictures at all 33 sampled times. [One post](https://www.tiktok.com/@synelite1/video/7710291075755216160) had **2,160,388 likes on 18,429,679 views**. [The other](https://www.tiktok.com/@ferrero_lorenzo/video/7713851283244846356) had **12 likes on 794 views**. Their approximate account audiences differed by about 169×. A second 100.42-second pair had [302,080 likes](https://www.tiktok.com/@sillystown/video/7723044088416619790) and [375 likes](https://www.tiktok.com/@bestfullstories/video/7724348081499557133).

These four posts sit outside the 70. Their average pixel differences at low resolution were 0.20% and 0.31% of full channel range. They illustrate why a weak result alone cannot diagnose a bad animation. The comparison cannot identify original authorship, audio differences or the reason one account got more reach. [Audit rows](duplicate-audit.csv)

## Story, roles and recognition

The following percentages count posts. A premise is an unusual rule or situation in the **post description before hashtags**. The other story measures come from visual samples. These measures leave room for human judgment. None is a transcript score.

| Signal | H | L | Difference in percentage points |
|---|---:|---:|---:|
| Specific premise in post description | 26/35 · 74.3% | 18/35 · 51.4% | +22.9 |
| Numeral in description | 25.7% | 17.1% | +8.6 |
| Direct address in description | 28.6% | 28.6% | 0.0 |
| Opening motif visible again near the end | 48.6% | 54.3% | −5.7 |
| Recognizable costume or silhouette across three story sections | 62.9% | 60.0% | +2.9 |
| Oversized character or creature in the scene | 37.1% | 28.6% | +8.6 |
| Specific job, school, sport or social role visible | 31.4% | 51.4% | −20.0 |
| Name, number or status visibly attached to a character | 5.7% | 22.9% | −17.1 |
| Readable face in the opening samples | 25/35 · 71.4% | 22/35 · 62.9% | +8.6 |
| Especially large face in those opening samples | 7/35 · 20.0% | 7/35 · 20.0% | 0.0 |

The premise gap is worth testing, with two cautions. Three higher-like posts used essentially the same phone-aging description with different pictures. Excluding their three pairs narrowed the gap to **71.9% vs 53.1%**. Comparing only pairs within a factor of three in follower count reversed it to **40.0% vs 46.7%**. Do not infer a universal writing formula from the headline number.

For this story, James earns his introduction by catching the classroom ceiling tile. Aria can recognize extra hands on the clock because keeping time is her job. Tell the viewer their names once, then let the mop and bell carry recognition. A one-time introduction and a permanent game label are different creative choices. This sample cannot isolate the effect of either.

## Camera, cutting and color

| Signal | H | L | Read it as |
|---|---:|---:|---|
| Runtime | 124.0 s | 121.3 s | Median. Only 9 H and 7 L posts were 60–90 s |
| Candidate hard edits per minute | 34.7 | 38.0 | 24 of 35 H posts had a lower rate than their partner |
| Typical shot length | 1.58 s | 1.42 s | Median of within-post medians |
| Time inside shots lasting at least 3 s | 17.9% | 14.0% | Held shots can include action |
| At least one detected cut by 2.2 s | 42.9% | 60.0% | Percentage of posts |
| Non-cut samples with coherent movement | 74.6% | 66.9% | Apparent motion, including foreground movement |
| Typical coherent speed | 5.26% | 3.97% | Picture widths per second |
| Fast movement, 90th percentile | 22.0% | 19.7% | Picture widths per second |
| Dominant hue share | 68.7% | 60.5% | Strongest 30° band among colorful pixels |
| Saturation | 45.6% | 43.1% | Median HSV saturation on a 0–100 scale |
| Brightness | 47.1% | 51.2% | Grayscale intensity on a 0–100 scale |
| Opening brightness | 47.1% | 55.3% | First 2.2 seconds |
| Opening saturation | 42.5% | 40.7% | First 2.2 seconds |

A moving crowd can fool a camera tracker. A burst can fool a cut detector. The bootstrap range for the cut-rate gap spanned −12.25 to +5.02 cuts per minute. The movement gap spanned −6.95 to +15.54 percentage points. Treat these as rough benchmarks. Keep the face still enough to read while the camera backs up to reveal the town. The data give no reason to force a cut every time a character moves.

## How many people should be visible?

Each post contributes the same seven checkpoints. Five means five or more. The count covers visible figures and can include a principal character. It cannot reveal the number of unique extras hired or built.

| Composition | H · 245 observations | L · 245 observations |
|---|---:|---:|
| No clear actor | 31 · 12.7% | 28 · 11.4% |
| One | 108 · 44.1% | 115 · 46.9% |
| Two to four | 74 · 30.2% | 67 · 27.3% |
| Five or more | 32 · 13.1% | 35 · 14.3% |
| **At least two** | **106 · 43.3%** | **102 · 41.6%** |
| Estimated close-up, any cast count | 25 · 10.2% | 21 · 8.6% |

| Location | H observations | L observations | H with 2+ | L with 2+ | Combined with 5+ |
|---|---:|---:|---:|---:|---:|
| Street or square | 71 | 82 | 56.3% | 56.1% | 20.9% |
| School-like setting | 11 | 26 | 45.5% | 50.0% | 21.6% |
| All other settings | 163 | 137 | 37.4% | 31.4% | 9.0% |

Street views show multiple people about **56%** of the time across both groups. In school settings the estimate is **49%** from just 37 observations, including corridors. There is no stable bathroom-only estimate. For the new cut, keep a full class and a town crowd available, then frame two to four recognizable people for most group reactions. Save the widest crowd reveals for the street, classroom and countdown. The director’s 44% multi-person and 13% close-up targets are choices for this film. [Location counts](locations.csv)

## Which gaps survive a different sample?

| Subset | Pairs | H / L shares per 1,000 | H / L saves per 1,000 | H / L edits per minute | H / L moving samples | H / L dominant hue |
|---|---:|---:|---:|---:|---:|---:|
| All pairs | 35 | 3.94 / 0.77 | 7.31 / 3.46 | 34.7 / 38.0 | 74.6 / 66.9% | 68.7 / 60.5% |
| Both at least 72 hours old | 16 | 4.70 / 2.69 | 7.95 / 4.34 | 35.8 / 40.1 | 60.3 / 63.4% | 70.3 / 64.8% |
| Both at least one week old | 9 | 6.80 / 3.35 | 12.92 / 4.49 | 35.9 / 38.0 | 59.6 / 60.8% | 66.5 / 60.5% |
| Accounts within 3× followers | 15 | 1.69 / 0.62 | 6.79 / 3.46 | 35.9 / 36.1 | 74.6 / 75.3% | 56.9 / 56.7% |

Shares and saves remained higher in each subset. The color and cutting differences nearly vanished in the closer follower comparison. The direction of the motion difference changed in all three subsets. These groups overlap and the small subsets are noisy. The results describe a selected set of public videos at a point in time. They cannot establish what TikTok’s ranking system rewards.

## Where the two existing Watch the Clock edits sit

I ran the same detector on both phone exports so their measurements are directly comparable to the reference sample. [Local cut measurements](prior-cuts.csv)

| Cut | Edits/min | Typical shot | Moving samples | Typical movement in widths/s | Opening edits |
|---|---:|---:|---:|---:|---:|
| [Original, 69 s](../../episodes/midnight/film/) | 12.2 | 4.33 s | 74.4% | 0.048 | 0 |
| [Red Mask, 27 s](../../episodes/midnight/red/) | 33.3 | 1.50 s | 89.6% | 0.131 | 2 |
| Higher-like median | 34.7 | 1.58 s | 74.6% | 0.053 | 0 |
| Lower-like median | 38.0 | 1.42 s | 66.9% | 0.040 | 1 |

The Red Mask edit was already close to the higher-like group in cuts per minute, but its typical apparent motion was about **2.5× faster**. That gives a concrete reason to use the 69-second cut as the baseline for the requested 1.5× action speed. Preserve Red Mask’s quick decisions while letting the audience follow the camera from Eric to the clock. A local turn speed doesn't translate directly to whole-frame optical flow. Measure that separately after the new cut.

## What to test in the 75-second film

1. **Recognition.** Cover the names on a phone-sized frame. The crooked glasses, striped rocket, bell and mop should still identify the four neighbors. Restore one short label at each introduction.
2. **Participation.** Your shoe, your wave and your grip on a mop give the viewer three actions. The final vote changes the town rule that caused the disaster.
3. **Pacing.** Test the “two hands” question at speaking speed. If the answer and the first limb overlap, move the start of the question earlier. Keep the limb at 33.00 seconds.
4. **Shareable payoff.** Ask a fresh viewer what Eric said and who took the second hit. A viewer who answers both can retell the joke. If they only remember the explosion, hold the first warning longer.
5. **Fair comparison.** For a future release, record impressions, initial retention, completion, rewatches, shares and saves at the same age on the same account. This study has no access to those private retention measures.
