"""Recompute the original seven-anchor search orbit. The article uses a separate fit."""

from pathlib import Path
import sys, os

here = Path(__file__).resolve().parent
os.chdir(here.parent)
sys.path.insert(0, str(here.parent))
from dynamics import *

a = pd.read_csv("arc.csv", float_precision="round_trip")
a = a[a.name == "2026HT28"].copy()
t = pd.read_csv(here / "ht28_anchors.csv")
seven = t.merge(
    a[a.site == "W84"][["key", "tdb", "ox", "oy", "oz"]],
    on="key",
    validate="one_to_one",
)
assert len(seven) == 7
q = pd.concat([a[a.site == "X05"], seven], ignore_index=True)
s, r, j = fit(q, seeds()["2026HT28"], sig=0.13, prior=True)
target = (
    pd.read_csv(here / "ht28_positions.csv")
    .query("accepted")
    .merge(a[["key", "tdb", "ox", "oy", "oz"]], on="key")
)


def predict(state):
    return calc(state, target.tdb.to_numpy(), target[["ox", "oy", "oz"]].to_numpy())


p = predict(s)
ra, de = ang(p)
diff = (
    np.hypot((target.ra_new - ra) * np.cos(np.radians(de)), target.de_new - de) * 3600
)
print("Search-center replication, max difference in arcsec:", max(diff))
assert max(diff) < 0.002
u, w, v = np.linalg.svd(j, full_matrices=False)
print(
    "First-epoch formal sky uncertainty, arcsec:",
    np.sqrt(sum((norm(predict(s + b) - p) * sec) ** 2 for b in v / w[:, None]))[0],
)
