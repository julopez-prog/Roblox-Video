"""Recompute the age-paired comparisons. Requires Python 3 and NumPy."""

from pathlib import Path
import csv
from collections import Counter
import numpy as np

root = Path(__file__).resolve().parent


def read(file):
    with (root / file).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def write(file, rows):
    with (root / file).open("w", encoding="utf-8", newline="") as stream:
        table = csv.DictWriter(stream, fieldnames=list(rows[0]))
        table.writeheader()
        table.writerows(rows)


posts = sorted(read("posts.csv"), key=lambda p: (int(p["pair"]), p["group"]))
checkpoints = read("checkpoints.csv")
cuts = {r["post_id"]: r["cut_times_s"].split() for r in read("cuts.csv")}
assert len(posts) == len({p["handle"].lower() for p in posts}) == len(cuts) == 70
assert len(checkpoints) == 490
counts = Counter(x["post_id"] for x in checkpoints)
for i, p in enumerate(posts):
    pid = p["post_id"]
    assert int(p["pair"]) == i // 2 + 1 and p["group"] == "HL"[i % 2]
    assert int(p["likes"]) >= 10000 if p["group"] == "H" else 0 < int(p["likes"]) < 1000
    assert float(p["age_hours"]) >= 24 and counts[pid] == 7
    assert len(cuts[pid]) == int(p["cuts"]) and all(
        0 <= float(x) < float(p["seconds"]) for x in cuts[pid]
    )
    assert abs(float(p["seconds"]) - int(p["frames"]) / 12) < 0.0001
    pts = [x for x in checkpoints if x["post_id"] == pid]
    assert [int(x["percent"]) for x in pts] == [10, 25, 40, 55, 70, 85, 95]
    for pt in pts:
        assert (
            int(pt["sec"]) < float(p["seconds"])
            and pt["people_topcoded"] == p["cast_" + pt["percent"]]
        )
    c = np.array([int(x["people_topcoded"]) for x in pts])
    assert abs(float(p["group_pct"]) - (c >= 2).mean() * 100) < 0.001
    assert abs(float(p["crowd_pct"]) - (c == 5).mean() * 100) < 0.001
    p["solo_pct"] = (c == 1).mean() * 100
    p["empty_pct"] = (c == 0).mean() * 100
    p["two_four_pct"] = ((c >= 2) & (c <= 4)).mean() * 100
    p["extra_visible"] = np.maximum(c - 1, 0).mean()
    assert (
        abs(float(p["close_est_pct"]) - 100 * sum(int(x["close_est"]) for x in pts) / 7)
        < 0.001
    )
    for kind in ("likes", "shares", "comments", "saves"):
        assert (
            abs(float(p[kind + "_per_1000"]) - 1000 * int(p[kind]) / int(p["views"]))
            < 0.00001
        )
    p["near_75"] = 60 <= float(p["seconds"]) <= 90


def data(field):
    return np.array([float(p[field]) for p in posts]).reshape(-1, 2)


# All quantities use equal post weights. Percentage gaps use percentage points.
flags = "signature giant id_marker caption_premise caption_numeral caption_you recurring_hook readable_face close_hook role_visible early_cut label_720plus near_75".split()
means = "close_est_pct empty_pct solo_pct two_four_pct group_pct crowd_pct extra_visible".split()
color = "saturation luma hook_sat hook_luma".split()
other = """likes views followers_approx age_hours likes_per_1000 comments_per_1000 shares_per_1000 saves_per_1000
           seconds cpm median_hold hold3_pct moved_pct motion50 motion90 residual50 dominant_hue_pct caption_words""".split()
age = data("age_hours")
followers = data("followers_approx")
ratio = age.max(axis=1) / age.min(axis=1)
print("Age ratio median / max", np.median(ratio), max(ratio))
print(
    "Accounts with higher indexed follower count in H",
    sum(np.diff(data("followers_approx"), axis=1)[:, 0] < 0),
)
rng = np.random.default_rng(20261231)
summary = []
for subset, use in [
    ("all", np.ones(35, dtype=bool)),
    ("both_72h", age.min(axis=1) >= 72),
    ("omit_shared_caption", ~np.isin(np.arange(1, 36), [4, 20, 21])),
    ("both_7d", age.min(axis=1) >= 168),
    ("followers_within_3x", followers.max(axis=1) <= 3 * followers.min(axis=1)),
]:
    n = int(use.sum())
    if n < 3:
        continue
    print(subset, n)
    resample = rng.integers(0, n, size=(5000, n))
    for name in other + color + flags + means:
        function = np.mean if name in flags + means else np.median
        values = data(name)[use] * (100 if name in flags + color else 1)
        h, l = function(values, axis=0)
        draws = function(values[resample], axis=1)
        lower, upper = np.percentile(draws[:, 0] - draws[:, 1], [2.5, 97.5])
        summary.append(
            dict(
                subset=subset,
                pairs=n,
                measure=name,
                statistic="percent" if name in flags else function.__name__,
                H=round(float(h), 5),
                L=round(float(l), 5),
                H_minus_L=round(float(h - l), 5),
                lo95=round(float(lower), 5),
                hi95=round(float(upper), 5),
                H_greater=int((values[:, 0] > values[:, 1]).sum()),
                ties=int((values[:, 0] == values[:, 1]).sum()),
            )
        )
write("comparison.csv", summary)

locations = []
for place in ("street", "school", "other", "all"):
    for group in ("H", "L", "both"):
        rows = [
            x
            for x in checkpoints
            if (place == "all" or x["place"] == place)
            and (group == "both" or x["group"] == group)
        ]
        v = np.array([int(x["people_topcoded"]) for x in rows])
        locations.append(
            dict(
                place=place,
                group=group,
                posts=len(set(x["post_id"] for x in rows)),
                samples=len(rows),
                median=float(np.median(v)),
                group_pct=round(100 * (v >= 2).mean(), 2),
                crowd_pct=round(100 * (v == 5).mean(), 2),
                mean_beyond_one=round(np.maximum(v - 1, 0).mean(), 3),
                **{f"n{i}": int((v == i).sum()) for i in range(6)},
            )
        )
write("locations.csv", locations)
print(
    "Validated 70 posts, 490 checkpoints and",
    sum(map(len, cuts.values())),
    "candidate edits.",
)
