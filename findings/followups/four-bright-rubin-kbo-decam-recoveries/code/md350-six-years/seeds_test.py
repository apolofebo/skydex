"""Numerical stability of the DECam-only solution when the distance at first observation is varied."""

import os
from pathlib import Path

os.chdir(Path(__file__).resolve().parent)
from dynamics import *

q = pd.read_csv("rubin.csv")
d = pd.read_csv("complete.csv")
d = d[d.used].copy()
u, e, n = axes(q.ra.values, q.dec.values)
r0 = axes(d.ra.to_numpy(), d.dec.to_numpy())[0]
ob = d[["ox", "oy", "oz"]].values
t = d.tdb.values
obs = q[["ox", "oy", "oz"]].values
table = []
for D in [32.0, 37.0, 42.0, 48.0, 55.0, 65.0]:
    positions = r0 * D + ob

    # A linear tangent supplies geometry only from DECam
    def point(dt):
        return np.polyval(np.polyfit(t - 61200, positions, 1), dt)

    k = np.polyfit(t - 61200, positions, 1)
    s = np.r_[k[1], k[0]]
    st, r, j = fit(d, s, sig=0.11)
    p = calc(st, q.tdb.values, obs)
    e1 = norm(p - u) * sec
    a = elements(st)
    table.append(
        [
            D,
            a["a"],
            a["q"],
            a["i"],
            np.sqrt(np.mean(norm(r) ** 2)),
            np.sqrt(np.mean(e1**2)),
            np.max(e1),
        ]
    )
df = pd.DataFrame(
    table,
    columns=["initial_distance", "a", "q", "i", "decam_rms", "rubin_rms", "rubin_max"],
)
print(df.round(5).to_string(index=False))
df.to_csv("starts.csv", index=False)
