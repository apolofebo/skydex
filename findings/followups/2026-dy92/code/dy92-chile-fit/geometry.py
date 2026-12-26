from pathlib import Path
import numpy as np, pandas as pd
import json, erfa
from astropy.time import Time
from astropy.utils import iers
from jplephem.spk import SPK
import seed as dyn

iers.conf.auto_download = False
au = 149597870.7
ep = 61200.0
jd = 2400000.5
eph = SPK.open("de440s.bsp")


def prepare(q):
    codes = {}
    for line in Path("obscodes.txt").read_text().splitlines():
        if line[:3] in set(q.site):
            codes[line[:3]] = [float(line[a:b]) for a, b in [(4, 13), (13, 21), (21, 30)]]
    t = Time(q.mjd.to_numpy(), format="mjd", scale="utc")
    date = t.tdb.jd
    earth = (eph[0, 3].compute(date) + eph[3, 399].compute(date)).T / au
    lon, c, s = np.array([codes[k] for k in q.site]).T
    p = np.c_[c * np.cos(np.deg2rad(lon)), c * np.sin(np.deg2rad(lon)), s] * 6378.137 / au
    mat = erfa.c2t06a(t.tt.jd1, t.tt.jd2, t.ut1.jd1, t.ut1.jd2, 0.0, 0.0)
    earth += np.einsum("nji,nj->ni", mat, p)
    q[["observer_x", "observer_y", "observer_z"]] = earth
    q["time"] = date - jd - ep
    q.to_csv("observations.csv", index=False)
    step = 10.0
    lo = int(np.floor((min(q.time) - 5) / step))
    hi = max(0, int(np.ceil((max(q.time) + 5) / step)))
    grid = jd + ep + np.arange(lo * 2, hi * 2 + 1) * step / 2
    pp = np.stack(
        [eph[0, k].compute(grid).T / au for k in [10, 1, 2, 3, 4, 5, 6, 7, 8]], axis=1
    ).reshape(len(grid), 27)
    for j, a in enumerate(np.array_split(pp, 2)):
        np.savetxt(f"planets{j}.csv", a, delimiter=",", fmt="%.11g")
    z = (
        dyn.start(pd.read_csv("elements.csv").query("name=='2026 DY92' and solution=='JPL'"))[
            0
        ].reshape(2, 3)
        @ dyn.ROT
    )
    meta = dict(
        step=step,
        lo=lo,
        hi=hi,
        gm=dyn.GM.tolist(),
        seed=z.flatten().tolist(),
        frozen=z.flatten().tolist(),
    )
    Path("states.json").write_text(json.dumps(meta, indent=2))


if __name__ == "__main__":
    q = pd.read_csv("input.csv")
    x = pd.read_csv("images.csv", float_precision="round_trip")
    x["site"] = "W84"
    x["label"] = x.key
    y = pd.read_csv("images_vr.csv", float_precision="round_trip")
    y["site"] = "W84"
    y["label"] = "vr_" + y.key
    prepare(pd.concat([q, x[q.columns], y[q.columns]], ignore_index=True))
