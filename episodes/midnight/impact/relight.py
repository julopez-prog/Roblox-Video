"""Flag dips against a 13-frame median for inspection and settled recapture."""
from pathlib import Path
import numpy as np
from scipy.ndimage import median_filter
x = np.loadtxt("work/luma.txt")
def dips(x):
    return np.flatnonzero(median_filter(x, 13) - x > np.minimum(9, 2 + .105*x))
# The last red frame is the approved camera impact, not a drop in exposure.
ids = [int(i) for i in dips(x) if i != 4477]
print(len(ids), ids)
Path("work/picks.txt").write_text(" ".join(map(str,ids)))
