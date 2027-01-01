# Watch the Clock engagement study · Methods

[Report](README.md) · [Owner snapshot](owner.json) · [First-day public posts](recent.csv) · [Archived posts](archive.csv) · [Cohort membership](groups.csv)

[Screening decisions and partial recheck](audit/) · [Retention chart source](retention_chart.py)

## Which posts count

The starting point was the [screening log](../town70/screen.csv) of the [original study](../town70/METHODS.md). Retain every visually accepted post, including young posts and missing follower estimates. That leaves 123 unique TikTok IDs from 101 handles, including all 70 originally paired posts and 53 more. Keep the Dec 31, 2026 UTC TikWM snapshots aligned with those screens, including the old estimated follower counts. All five engagement counters for each of the original 70 match [posts.csv](../town70/posts.csv). The historical sampling frame excluded the middle range of likes. It cannot supply an ordinary first-day target.

For the new sample, start with those 101 creators' [public TikTok profile embeds](https://developers.tiktok.com/docs/en/embed-creator-profiles). Across 953 distinct listed posts, exclude all 147 IDs in the screening log. The loose topic screen retained 771 that mentioned “in this town” or mentioned Roblox with story, stories or animation language. Require “roblox” and an approximate age under 24 hours. This left 160 candidates. [Discovery data](discovery.csv) contains only those candidates. An embed can have a limited or curated selection. No selection on views or likes was applied to the new posts. The original creator selection still matters.

Use the high 32 bits of the numeric ID as a rough timestamp to limit discovery requests. That estimate can be hours off. For analysis use **only** the UTC createTime in each matching TikTok post record, subtracted from the time of retrieval. A delayed release can miss discovery. Validate the ID, positive views, actual age in [0,24) hours and Roblox in the post text. Counts come from individual TikTok post pages, **never** the embed play count. Public figures can be rounded and refresh at different times. Post links are in each row. New posts are text-screened, not individually watched or verified as Studio renders. Distinct IDs can include reposts of the same story. No media or comment bodies are redistributed.

This is one New Year's snapshot from creators already found through a specific story format. It is not a random sample of TikTok, all Roblox, first uploads, small channels or paid traffic. It cannot identify a platform reach cap, moderation decision, AI-label effect or causal effect of a creative choice. A separate partial refresh of the older posts was excluded to keep those comparisons on their original collection date.

## Measures and uncertainty

- The owner's five screenshots are one observation. The last visible hour is 10. Exact upload age and account size are unknown. Use 6 ≤ age < 14 hours as the primary age comparison and 8 ≤ age < 12 as a sensitivity check. Compare duration at 60 through 90 seconds inclusive. Show follower bands separately because a follower match would require the owner's actual follower count. Zero new followers does not tell us existing followers.
- Each post gets one vote. Calculate each interaction count divided by views times 100. LCS is likes + comments + shares per 100 views. LCSS adds saves. These are actions, not unique people. Medians of sums need not equal sums of medians. Compare strict ranks before rounding. Ties stay separate. One post per creator means the eligible post closest in age to ten hours, ties by post ID. This reduces the weight of accounts posting repeatedly.
- In [benchmarks.csv](benchmarks.csv) the columns below, tied and above count reference posts relative to the owner's observation. [Context](context.csv) includes creator counts and zero-event frequency. [Rates](rates.csv) contains one row per unique post. Groups overlap. The combined group is a bookkeeping check, not an estimate of normal performance. Label fields are public metadata hints only. Missing fields do not establish a viewer-visible badge or whether a creator used AI.
- [Uncertainty](uncertainty.json) uses 5,000 resamples of creators with replacement, retaining all their posts in a given cohort, then the 2.5th and 97.5th percentiles of post medians. These intervals reflect instability within this convenience sample. They do not correct selection bias. The owner's 95% Wilson interval treats likes as independent events across views for illustration. Replays and repeated viewers violate this simplification.
- For a single action at a fixed peer median rate p as a fraction, expected events at 69 views are 69p and the illustrative probability of zero is (1 − p)^69. Do not multiply share and save probabilities together. Neither event is reliably measured here. Observed zero counts for small posts are reported separately. A zero median share rate in some groups is a consequence of discrete counts.

## Supplemental checks

[Small-sample calculations](small-sample.csv) average the exact binomial probability of nine or more likes in 69 views over the observed post rates. This treats each observed rate as fixed, ignoring uncertainty in the reference counts and viewer selection. It is an illustration, not a p-value. The [paired analysis](pairs.csv) uses one pair per creator with ages no farther apart than the stated limit, minimizing the sum of absolute distances to ten hours before looking at view counts. The differences in [paired results](paired-results.csv) are the higher-view post minus the lower-view post in percentage points. Report all four exploratory gap limits. This controls account identity and approximately aligns age but cannot control audience, topic, reposts or production quality.

## Private retention and editorial timing

The dashboard directly reports 87% at one second, the modal exit at two seconds and 7% completion. The 50% at 0:01 on the Likes tab describes when likes happened. It is not 50% audience retention. The hour-eight 33% completion tooltip applies only to that hour. Traffic breakdown was locked until 100 views. There is no comparison retention trace for the other creators.

[Curve readings](retention-reading.csv) are approximate values from the 1684 × 902 overview screenshot. Map elapsed seconds to x ≈ 247 + 559t/75, and the center of the blue trace to 100 × (811 − y)/31. The 100%, 50% and baseline guides sit near y = 780, 795.5 and 811. A pixel is about 3.2 percentage points. Treat readings as rough bands with several points of uncertainty. The tooltip blocks part of the first nine seconds. Do not interpolate a precise two-second retention rate or integrate the line to replace the watch-time card. Editorial times use the [Impact words](../../episodes/midnight/impact/words.csv) and [dialogue](../../episodes/midnight/impact/lines.txt), assuming the posted cut follows the archived 75-second edit.

## Reproduce offline

Run from this folder with Python 3.12 and NumPy 2.5.5. The saved CSVs are sufficient.

```sh
python analyze.py
python sensitivity.py
python chart.py
python retention_chart.py
python audit/verify.py
```

[Archive preparation](archive.py) documents the original import from the project's local metadata directory. [Discovery](discover.py), [post reader](collect.py) and [recent collection](recent.py) document the live path. Running discovery and collection again would change the sample and overwrite snapshots. Use a separate copy for a new study. Public counters, availability and markup can change.
