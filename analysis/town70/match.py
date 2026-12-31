"""Audit the minimum-cost matching without changing the archived cohort."""

from itertools import product
from math import log
import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from pathlib import Path
import csv

with Path(__file__).with_name("screen.csv").open(encoding="utf-8-sig", newline="") as f:
    eligible = [r for r in csv.DictReader(f) if r["screen"] == "eligible"]
groups = [[p for p in eligible if p["group"] == g] for g in "HL"]
edges = [(a, b) for a, b in product(*groups) if a["handle"] != b["handle"]]
handles = sorted(set(p["handle"] for p in eligible))
used = np.array(
    [[int(name in (a["handle"], b["handle"])) for a, b in edges] for name in handles]
)
cost = np.array(
    [abs(log(float(a["age_hours"]) / float(b["age_hours"]))) for a, b in edges]
)
million = np.array([int(a["likes"]) >= 1_000_000 for a, b in edges], dtype=int)
conditions = [
    LinearConstraint(used, 0, 1),
    LinearConstraint(np.ones(len(edges)), 35, 35),
    LinearConstraint(million, 1, 35),
]
solution = milp(cost, integrality=1, bounds=Bounds(0, 1), constraints=conditions)
assert solution.success
archived = np.array([bool(a["pair"]) and a["pair"] == b["pair"] for a, b in edges])
assert (
    archived.sum() == 35 and (used @ archived).max() == 1 and (million @ archived) >= 1
)
assert np.isclose(cost[archived].sum(), solution.fun, rtol=0.00011)
print("Verified matching cost", cost[archived].sum(), "vs solver", solution.fun)
print("Same pairings as archived", np.array_equal(archived, solution.x > 0.5))
print(
    "Equal-cost solutions may differ. Use the published pair numbers to reproduce the report."
)
