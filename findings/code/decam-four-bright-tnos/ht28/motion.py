"""Compare the observed i-to-z shift to stationary stars in precisely the same frames."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from pixels import *
from scipy.ndimage import maximum_filter
import json

cache = Path("ht28_cache")
f = pd.read_csv("ht28_positions.csv")
h = f[f.accepted & f.band.isin(["i", "z"])].reset_index(drop=True)
# Locate stars using only the later reference. Detection is independent of the early displacements.
with np.load(cache / "ht28_reference.npz") as npz:
    reference = npz["image"]
r = len(reference) // 2
N, E = np.mgrid[-r : r + 1, -r : r + 1] * 0.263
mask = (
    (reference > 8)
    & (reference < 250)
    & (reference == maximum_filter(reference, 11))
    & (np.hypot(N, E) > 5)
    & (np.hypot(N, E) < 40)
)
print("Stars", mask.sum(), flush=True)
found = []
for m in h.itertuples(index=False):
    z = np.load(cache / (m.file + ".npz"))
    row = SimpleNamespace(**dict(zip(names, json.loads(str(z["row"])))))
    origin = (
        np.array(
            [
                (h.iloc[1].ra_new - row.ra) * np.cos(np.radians(row.dec)),
                h.iloc[1].de_new - row.dec,
            ]
        )
        * 3600
    )
    for id, (e, n) in enumerate(zip(E[mask], N[mask])):
        v = evalstamp(row, origin + [e, n], directory=cache)
        found.append(
            [id, m.key, m.band, e, n, v[0] - origin[0], v[1] - origin[1], *v[2:5]]
        )
    print(m.file, flush=True)
f = pd.DataFrame(found, columns="id key band east north e n sn forced width".split())
f.to_csv("ht28_starfit.csv", index=False)
# Use the same cut on PSF signal as the candidate. No cut on displacement.
f = f[(f.sn >= 5) & f.width.between(0.7, 1.3)].copy()
f = f[f.groupby("id").sn.transform("size") == 6]
a, b = [f[f.band == k].groupby("id")[["e", "n"]].mean() for k in ["z", "i"]]
print("n,mean, std, maximum dN", len(a), (a - b).mean(), (a - b).std(), (a - b).n.max())
print((a - b).round(3).to_string())
