# How the comparison set was assembled

[Engagement report](../README.md) · [Study design](../METHODS.md) · [Screening decisions](screening.csv) · [Archive recheck](archive-recheck.csv)

The comparison contains **281 distinct TikTok posts**. The [123 archived stories](../archive.csv) include the original 70. This directory records which additional posts entered the study and which observations were held out.

## Discovery on January 1, 2027

Each [screening row](screening.csv) has one outcome. Apply the filters in order. Only IDs in the last two rows advanced to a detailed check.

| Outcome | IDs | Decision |
|---|---:|---|
| previous_screen | 79 | Already present in the original [147-row screen](../../town70/screen.csv). The other 68 old IDs did not appear in this discovery pass. |
| outside_topic | 103 | Neither town wording nor Roblox with story or animation wording. |
| no_roblox_text | 30 | Town wording without Roblox text. |
| outside_discovery_window | 581 | Estimated age outside the first day when the profile was read. |
| over_24h_on_check | 2 | Actual age reached 24 hours by the time individual counters were captured. |
| included | 158 | Eligible public post, under 24 hours at the detailed check. |
| **Total** | **953** | **160 candidates checked, 158 included.** |

The three topic flags come from the [discovery code](../discover.py). The embed view count records what the index showed. Use the [post-level counters](../recent.csv) for comparisons. The analysis uses the actual timestamp for post age. Account names and caption text are unnecessary for this audit, so these tables retain post IDs as join keys.

## Why the 51 newer observations stay separate

Of 123 older posts checked again on January 1, 51 returned matching counters and 72 were unavailable. Only the original December 31 observations feed the historical comparison. The partial refresh records the same posts at a later age. Treat empty fields as unknown. Never count these as new videos or replace missing figures with zero.

Run the offline check from the repository root with Python 3.12.

```sh
python analysis/clock-engagement/audit/verify.py
```

This verifies selection, timestamps, exclusions, overlap and final membership against the saved tables. No page captures, cookies, signed media links, comments or private dashboard images are included.
