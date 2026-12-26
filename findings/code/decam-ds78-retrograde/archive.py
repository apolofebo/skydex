"""Download the selected detectors and reconstruct Gaia-based centroids and translated scores."""

import os
from pathlib import Path

os.chdir(Path(__file__).resolve().parent)
import requests, sys
from fixed import *


def fetch(url, path):
    if not path.exists():
        r = requests.get(url, timeout=160)
        r.raise_for_status()
        path.write_bytes(r.content)


for dirname in ["chips", "refcat", "det", "static"]:
    Path(dirname).mkdir(exist_ok=True)
d = pd.read_csv("photometry.csv", float_precision="round_trip")
for a in d.to_dict("records"):
    r = SimpleNamespace(**a)
    if len(sys.argv) > 1 and r.file not in sys.argv:
        continue
    r.pta = r.ra
    r.ptd = r.dec
    r.exposure = r.exp
    r.md5sum = r.md5
    p = Path("chips", r.file + ".fits")
    hdu = r.file.split("-")[-1]
    fetch(
        "https://astroarchive.noirlab.edu/api/retrieve/" + r.md5 + "/?hdus=0," + hdu, p
    )
    fetch(r.gaia, Path("refcat", r.name + "_" + r.key[:10] + ".tsv"))
    m, im, t = get(p, r)
    q = SimpleNamespace(**dict(zip(names, m)))
    if q.digest != r.digest:
        print("changed pixels", r.file)
    np.savez("det/" + r.file + ".npz", stamp=im, tpl=t)
    v = evalstamp(q, directory="det")
    s = calc(q, im, t)
    print(
        r.file,
        "E N fitted forced width and control-normalized score",
        np.round([*v[:5], s[0]], 4),
        "reference",
        np.round([r.east, r.north, r.sn, r.forced, r.width, r.s], 4),
        flush=True,
    )
    if (
        Path("background.csv").exists()
        and r.file in pd.read_csv("background.csv").file.tolist()
    ):
        p = Path("static", r.key + ".fits")
        fetch(
            f"https://www.legacysurvey.org/viewer/fits-cutout?ra={r.meas_ra:.7f}&dec={r.meas_dec:.7f}&layer=ls-dr10&pixscale=0.262&size=180&bands=griz",
            p,
        )
        with fits.open(p) as h:
            m = h[0].data.copy()
        v = []
        for a in m:
            ij = np.array(
                [
                    (i, j)
                    for i in range(-10, 11)
                    for j in range(-10, 11)
                    if np.hypot(i, j) > 2
                ]
            )
            l = np.array(
                [
                    a[88 + i * 8 : 92 + i * 8, 88 + j * 8 : 92 + j * 8].sum()
                    for i, j in ij
                ]
            )
            v.append((a[88:92, 88:92].sum() - np.nanmedian(l)) / mad(l))
        print("DR10", np.round(v, 3))
