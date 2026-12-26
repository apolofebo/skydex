"""Regenerate aligned DECam panels after running archive.py."""

from pixels import *
import os

os.chdir(Path(__file__).resolve().parent)
d = pd.read_csv("photometry.csv")
out = []
for r in d.itertuples():
    v, u = np.mgrid[-36:37, -58:59]
    dra = (d.ra.mean() - r.ra) * 3600 * np.cos(np.deg2rad(r.dec))
    dde = (d.dec.mean() - r.dec) * 3600
    im = np.load("det/" + r.file + ".npz")["stamp"]
    loc = (
        project(r, np.c_[-0.263 * u.ravel() + dra, -0.263 * v.ravel() + dde])
        + len(im) // 2
    )
    out.append([r.file, *map_coordinates(im, (loc[:, 1], loc[:, 0]), order=1)])
pd.DataFrame(
    out, columns=["file"] + ["p%d" % i for i in range(len(out[0]) - 1)]
).to_csv("pair.csv", index=False, float_format="%.5g")
