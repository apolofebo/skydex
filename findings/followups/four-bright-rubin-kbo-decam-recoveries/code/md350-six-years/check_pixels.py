"""Replay all twenty-six forced positions and centroid fits on the stored local arrays."""

from pixels import *
from pathlib import Path
import os

os.chdir(Path(__file__).resolve().parent)
a = pd.read_csv("complete.csv")
ref = pd.read_csv("translated.csv").set_index("file")
b = np.arange(-10, 11) * 1.8
G = np.array([[0, 0]] + [(i, j) for i in b for j in b if np.hypot(i, j) > 3.5])
for r in a.itertuples(index=False):
    z = np.load("det/" + r.file + ".npz")
    t = z["tpl"]
    im = z["stamp"]
    uv = project(r, G) + len(im) // 2
    p, _ = scores(im, uv, t, np.zeros_like(im))
    s = (p - np.nanmedian(p[1:])) / mad(p[1:])
    np.testing.assert_allclose(s, ref.loc[r.file].values, atol=0.0005, rtol=0.0001)
    v = evalstamp(r, directory="det")
    ok = bool(
        v[2] > 4.5
        and 0.65 <= v[4] <= 1.4
        and v[6] < 1.15
        and s[0] > 3
        and np.hypot(*v[:2]) < 0.6
    )
    assert ok == r.used
    np.testing.assert_allclose(v[3], r.forced, atol=0.0005)
    if ok:
        np.testing.assert_allclose(
            v[:5], [r.east, r.north, r.sn, r.forced, r.width], atol=0.005, rtol=0.0005
        )
print(len(a), "calibrated stamps reproduced")
