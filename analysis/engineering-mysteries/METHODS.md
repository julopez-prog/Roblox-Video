# Engineering mysteries · Research notes

[Report](README.md) · [Weekly comparisons](weekly-comparison.csv) · [Metric definitions and results](summary.csv)

## How the samples fit together

- **YouTube, 234 distinct IDs.** The [saved records](youtube.csv) combine 151 uploads from nine selected science, animation and engineering channels, 82 from seven additional weekly-chart creators, and one supplied vending-machine example. They include uploads on unrelated subjects by those creators. The eight weekly picks are a subset. None of the headline figures require counting a post twice.
- **TikTok, 72 distinct IDs in the analysis file.** Of 92 public profile posts screened by caption, 71 were retained. One more dam post was handpicked separately and kept out of every summary. [All screening decisions](topic-screen.csv) · [Public post records](tiktok.csv)
- These are platform-specific public view and interaction counters, which may be cached or rounded. Do not add the two audiences or infer unique viewers, click-through, shares on YouTube, retention, demographic preferences, traffic source or causation. The data describe titles, captions and counters. No shot-by-shot content analysis was performed.

## YouTube collection

I selected weekly positions 1, 3, 4, 5, 10, 12, 14 and 16 from the [independent usecos chart](https://usecos.app/tools/most-viewed-youtube-shorts) fetched December 31, 2026 at 17:38 UTC. These titles identify a structure, machine or physical system and its function, fabrication, operation, history or possible failure. This is my broad editorial classification. It excludes gaming hardware, unclassified crafts, fictional stories and biology. The list is worldwide and multilingual within that site's coverage. The live chart will move. The original chart's rounded counts for the two dam posts were 34.0M and 17.8M. Public page counters were then read on January 1, 2027 UTC. Ranks stay fixed to the earlier snapshot.

For channel context I took up to 20 distinct cards in page order on the Shorts tabs of Nosy Human, The B1M, Real Engineering, Primal Space, Jared Owen, Engineering Explained, Branch Education, Animagraffs and Practical Engineering. For the other seven chart channels I used the first 12 or as many as were listed. Exclude the selected upload from its own comparison. One channel supplied only four cards including the hit. Other posts were not chosen by reach. For each hit, a second baseline uses its three closest publication dates in the same list. The date ordering and age of these pages can differ, so neither baseline is a controlled comparison.

YouTube's [March 31, 2025 change](https://support.google.com/youtube/thread/333869549?hl=en&msgid=333932491) counts starts and replays for Shorts. I show the newer-publication subset separately to reduce mixing of counting regimes. The 105 posts in that subset include 102 with public likes. A missing like counter stays blank. Duration uses the YouTube player’s length in seconds. Chart displays can vary by about a second. Lifetime views per hour means total views divided by elapsed hours at lookup. It cannot tell us the current hourly pace.

## TikTok collection

The first five creators in [tiktok.py](tiktok.py) came from the [engineering search](https://ttanon.com/discover/engineering) and the next five from [how things work](https://ttanon.com/discover/how-things-work). Picked accounts with apparently relevant explainers. Used up to ten unique publicly listed cards per profile, then verified ID and author on individual TikTok post pages. Discovery can favor popular, pinned and older posts. I classified the stated subject manually. I excluded 21 captions about skits, games, unrelated news, personal stories, biology or topics too vague to classify. Nine accounts remained.

Buildings includes buildings, architectural structures and their internal systems. Infrastructure includes public networks, water control, energy and extraction. Machines covers vehicles, engines and industrial devices. Everyday covers household objects, consumer electronics and small mechanisms. Classification is subjective. Two different IDs for the airport waterfall have similar captions. Distinct post IDs do not imply distinct creative footage.

Compute each rate before taking the median. Likes are divided by views and multiplied by 100. Shares and saves are divided by views and multiplied by 1,000. Each post gets one vote. Age comes from the per-post lookup time minus public upload time. [Sensitivity](creator-sensitivity.csv) recomputes each topic after dropping one creator at a time. This checks dependence on prolific accounts. It does not remove age, language, account or recommendation bias.

## Reproduce

Run from this directory with Python 3.12. These commands read local snapshots and recreate the derived tables and chart using only the standard library.

```sh
python analyze.py
python plot.py
```

The [YouTube reader](collect.py) and [TikTok reader](tiktok.py) document live metadata retrieval. A live run requires a separate output directory and will change counts. The chart and topic classifications are manual. Original raw HTML, captions, private analytics, authentication data and media are excluded.
