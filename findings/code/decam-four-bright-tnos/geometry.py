"""Reconstruct the dynamical inputs and the four fixed pointing lists using DE440s."""

import sys
from dynamics import *
from geom import sky, eph
from datetime import date
import requests


def vectors(t):
    return (
        np.stack(
            [
                eph[0, k].compute(t + 2400000.5).T / au
                for k in [10, 1, 2, 3, 4, 5, 6, 7, 8]
            ],
            axis=1,
        )
        .reshape(len(t), 27)
        .copy()
    )


def extract(txt):
    data = []
    for l in txt.splitlines():
        if len(l) < 80 or l[14] == "s":
            continue
        t = (
            (date(int(l[15:19]), int(l[20:22]), 1) - date(1858, 11, 17)).days
            + float(l[23:32])
            - 1
        )
        ra = (int(l[32:34]) + int(l[35:37]) / 60 + float(l[38:44]) / 3600) * 15
        dec = (-1 if l[44] == "-" else 1) * (
            int(l[45:47]) + int(l[48:50]) / 60 + float(l[51:56]) / 3600
        )
        data.append([t, l[77:80], ra, dec, l[65:70].strip(), l[70:71]])
    return pd.DataFrame(data, columns="mjd site ra dec mag band".split())


p = pd.read_csv("arc.csv", float_precision="round_trip")
grid = 61200 + np.arange(lo * 2, hi * 2 + 1) * step / 2
np.testing.assert_allclose(vectors(grid), pp, atol=1.0e-11)
t, ob, v, ok = sky(p.mjd.values, p.site)
print(
    "TDB difference (days) and maximum observer change (au)",
    abs(t - p.tdb).max(),
    abs(ob - p[["ox", "oy", "oz"]].values).max(),
)
s = pd.read_csv("seeds.csv")
a = pd.read_csv("manifest.csv", float_precision="round_trip")
for name, q in p[p.site == "X05"].groupby("name"):
    if "--mpc" in sys.argv:
        z = requests.get(
            "https://data.minorplanetcenter.net/api/get-obs",
            json=dict(desigs=[name[:4] + " " + name[4:]], output_format=["OBS80"]),
            timeout=90,
        )
        z.raise_for_status()
        live = extract(z.json()[0]["OBS80"])
        print(
            name,
            len(live),
            "records now, matched",
            len(q.merge(live, on=["mjd", "ra", "dec", "site"])),
        )
    d = s[s.name == name].assign(site="W84")
    d["tdb"], u, v, ok = sky(d.mjd.values, d.site)
    d[["ox", "oy", "oz"]] = u
    state = fit(
        pd.concat([q, d], ignore_index=True), seeds()[name], sig=0.13, prior=True
    )[0]
    f = a[a.name == name]
    t, ob, v, ok = sky(f.mjd.values, ["W84"] * len(f))
    offset = norm(calc(state, t, ob) - axes(f.pta.values, f.ptd.values)[0]) * sec
    print(
        name,
        "maximum displacement from frozen search center in arcseconds",
        max(offset),
    )
