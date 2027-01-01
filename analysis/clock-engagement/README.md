# Watch the Clock · Strong likes, very few views

**January 1, 2027 · 69 views at roughly ten hours · 281 distinct comparison posts from 101 accounts**

The upload reached very few viewers. The people who saw it liked it at an unusually high rate. Against 64 Roblox stories and animations of a similar age, **every post had more views, yet only four had a higher like rate**. The most useful change to test is bringing the promised clock mystery forward. The current edit waits until 32 seconds to ask whose hands are on the clock.

[Data and methods](METHODS.md) · [Owner numbers](owner.json) · [Peer medians and ranks](benchmarks.csv) · [Every post's rates](rates.csv) · [New TikTok links](recent.csv) · [Historical links](archive.csv)

![Watch the Clock sits to the left of the 64 similar-age TikToks, with a higher like rate than 60 of them.](reach.svg)

[Apply the findings in the new rulebook](../../context/retention/README.md) · [953 screening decisions](audit/) · [Release tracker](../../context/retention/checkpoints.csv)

## The comparison that matters most

The [original 70](../town70/) selected opposite ends of the like distribution. I added the other 53 stories that passed visual review and collected **158 additional first-day posts from 61 creators** without requiring a particular number of likes or views. Of those new posts, 145 mention “In This Town” in the caption. All are Roblox-tagged or mention Roblox. Two further lookups crossed 24 hours and are excluded.

The dashboard's last hourly point is 10. The primary comparison uses posts aged 6 to under 14 hours, with a median age of 10.35 hours. The same-duration subset has a median runtime of 74.5 seconds. All reference values are medians of individual posts. Engagement here counts likes, comments and shares per 100 views. Saves appear separately.

| Sample | Posts | Accounts | Views | Like rate | Comment rate | Share rate | Save rate | Engagement |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **Watch the Clock** | **1** | **1** | **69** | **13.04%** | **1.45%** | **0%** | **0%** | **14.49%** |
| 6–14 h | 64 | 32 | 3,114.5 | 4.79% | 0.083% | 0.045% | 0.584% | 5.05% |
| 6–14 h, 60–90 s | 16 | 12 | 1,019.5 | 4.85% | 0.100% | 0.086% | 0.459% | 5.85% |
| 8–12 h | 28 | 17 | 3,559 | 5.40% | 0.088% | 0.056% | 0.657% | 6.10% |
| 6–14 h, one post per account | 32 | 32 | 6,544.5 | 7.41% | 0.092% | 0.168% | 0.700% | 7.91% |
| First day, all durations | 158 | 61 | 1,947.5 | 4.09% | 0.045% | 0.041% | 0.489% | 4.48% |
| First day, up to 500 views | 46 | 20 | 259 | 4.30% | 0% | 0% | 0.421% | 4.49% |
| Earlier high-like group | 35 | 35 | 1,012,348 | 9.13% | 0.045% | 0.394% | 0.731% | 9.23% |
| Earlier low-like group | 35 | 35 | 4,013 | 2.60% | 0.061% | 0.077% | 0.346% | 2.77% |

- **Reach.** The lowest view count in the 64 was 112. The middle half ranged from 456 to 20,950. Even in the much tighter age and duration group, the lowest was 143. Among all 158 first-day posts, four had fewer views than this one.
- **Likes.** Nine likes put the observed rate above 149 of 158 new posts, 60 of 64 age peers and all 16 age and duration peers. Keeping one post per account, it still beat 31 of 32 in the age window. The age peers' median is sensitive to prolific accounts, moving from 4.79% to 7.41% with this change.
- **Audience size.** The median follower count behind the 64 posts was 14,300. The owner's follower base is unknown. The 13 age peers below 5,000 followers had a 3.74% median like rate and 4,256 median views, but represent only seven accounts. Those channels were already discoverable in the format. The view gap cannot be translated into a predicted view count for a new channel.
- **One comment is fragile.** It contributes 1.45 percentage points. If that was the creator's own question, excluding it leaves 13.04% engagement. Zero new followers says little at this volume.
- **Shares and saves.** At the age peers' median rates, 69 views imply only 0.03 shares and 0.40 saves. A simple independent-event calculation gives about a 97% chance of zero shares and 67% of zero saves, separately. Even using the older high-like group's medians, those probabilities are 76% and 60%. In the 46 small posts, 41 had zero shares, 16 had zero saves and 15 had neither. It is premature to call the concept unshareable.

## How much confidence to place in nine likes

One more like at the same view count moves the rate by 1.45 points. The rough 95% Wilson interval for nine of 69 is **7.02–22.97%**, assuming independent views. At nine likes and 131 additional views with no more likes, the rate would be 4.50%. A small initial audience can behave very differently from the next audience.

For a count-based check, assign each of the 64 reference posts equal weight, assume its observed like rate stays fixed and give it 69 independent views. The average modeled probability of at least nine likes is **9.25%**. This puts the result in perspective without treating it as a stable percentile or a forecast. The [creator bootstrap](uncertainty.json) puts the age-group median like rate between 3.92% and 7.25% and median views between 749 and 8,879. These are estimates of uncertainty in the medians within this sample, not individual prediction ranges.

Two examples show why high like rates alone tell us little about distribution. [This 74-second post](https://www.tiktok.com/@bloxbrooo/video/7725560186986974497) had 12 likes from 143 views at 11.63 hours, or 8.39%. [This other 74-second post](https://www.tiktok.com/@toby.rblxx/video/7725561513162870030) had 1,216 likes from 15,600 views at 11.54 hours, or 7.79%. The second had 109 times the views despite the slightly lower rate.

Within 24 accounts that each had two posts within one hour of each other in age, the higher-view post also had a higher like rate in 15 pairs, a higher share rate in 11 and a higher save rate in 13. Six pairs tied on shares. The [paired results](paired-results.csv) show why the stronger share and save differences in the original selected extremes should not become an editing rule for every new upload.

## Where the story loses viewers

![Retention at the confession, classroom, clock, spider, swallow and ending](retention.svg)

| Time | What the dashboard shows | What happens in the archived Impact cut |
|---|---|---|
| 0:01 | 87% retained. Likes peak here. | The narrator is just getting to the word “fireworks.” |
| 0:02 | Most common exit. The exact percentage is obscured. | “Banned” ends at 1.96 s. The consequence starts at 2.03 s. “Tongue” begins at 3.57 s. |
| 0:10 | Roughly a quarter remain. | After meeting Eric and rewinding the clock, the viewer arrives in class. |
| 0:20 | Roughly one in five remain. | Eric has just said “Watch the clock!” |
| 0:33 | Roughly 15% remain. | Aria has finally noticed the extra hands and the spider appears. |
| 1:10–1:15 | The full-watch card shows 7%. | The vote between Eric and Aria starts at 70.68 seconds. |

Intermediate readings come from a tiny [31-pixel-high graph](retention-reading.csv) with several percentage points of uncertainty. The two-second marker identifies a common exit time. It does not mean most viewers were gone by that exact instant.

The watch-time card reads **18.67 seconds**, or 24.89% of the runtime. The total play time of 35:47 divided by 69 gives **31.12 seconds**. These fields do not reconcile. Keep the displayed metrics separate until a later dashboard snapshot. Public peers do not expose comparable retention or completion. No peer retention percentile can be calculated.

[TikTok explains that watch time and skipping inform recommendations](https://support.tiktok.com/en/using-tiktok/exploring-videos/how-tiktok-recommends-content?traffic_source=Direct). The screenshot withholds traffic sources until 100 views. It cannot show who received this post or why distribution was limited. Four of 158 fresh posts had a creator-associated AI label field. This is too sparse and indirect to attribute the result to disclosure.

## The next test

Keep the face, sound mix and 75-second story constant for the first test. Change only the opening four seconds. The caption promises eight extra clock hands, the cover promises a ban and the first spoken payoff points to a tongue. Give all three surfaces a single question.

| Edit time | Picture | Voice |
|---|---|---|
| 0.00–0.85 | The cracked glasses reflect Big Ben. Two hands multiply into ten before the first second ends. | “See those hands?” |
| 0.85–2.00 | Eight red fingers curl over the dial. The narrator points straight at them. | “Eight are legs.” |
| 2.00–4.15 | A rocket bounces off the ban sign. Pull out to reveal the shoe sinking into the tongue, then rewind. | “And I banned our only weapon.” |

Test a single cut against the current opening in a randomized viewer panel if possible. Ask what the danger is after two seconds without prompting. For future organic uploads, compare the same account at 10, 24 and 72 hours. Log views, one-, two-, five- and ten-second retention, average seconds, completion, traffic sources, shares, saves and comments excluding self-replies. Use ten-second retention as the primary measure. Look for repeatable gains across comparable posts before changing runtime or music. Avoid deleting the existing upload just to reroll its early audience.

If the opening improves but the 20–33 second stretch still loses viewers, test moving Aria's warning ahead of the bathroom sequence next. Keep the existing physical jokes. The [prior visual review](../../episodes/midnight/impact/REVIEW.md) already measured 13.46% frame-width motion per second at the median versus 5.26% for the earlier high-like group. Faster camera movement is a lower-priority test than making the threat legible.
