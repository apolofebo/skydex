"""Offline diagnostics from the shipped astrometry, control fields and injection fits."""

from pathlib import Path
import pandas as pd
import numpy as np


def read(name):
    return pd.read_csv(Path(__file__).with_name("ht28_" + name + ".csv"))


p = read("positions")
h = p[p.date == "2014-04-20"]
m = h[
    (h.sn >= 5)
    & (h.gs >= 5)
    & h.width.between(0.7, 1.3)
    & (np.hypot(h.res_e, h.res_n) < 1.0)
]
assert len(h) == 12 and len(m) == 9 and m.accepted.all()
print("Accepted:", m.band.value_counts().to_dict())
s = np.sqrt(np.mean(m.res_e**2 + m.res_n**2))
print(
    "Observed minus later-only mean E,N and radial RMS in arcsec:",
    m.res_e.mean(),
    m.res_n.mean(),
    s,
)
i, z = [m[m.band == band].mean(numeric_only=True) for band in ["i", "z"]]
de, dn = (z.ra - i.ra) * 3600 * np.cos(np.radians(i.dec)), (z.dec - i.dec) * 3600
print("Mean i to z over minutes:", (z.mjd - i.mjd) * 1440)
print(
    "Motion E,N measured and predicted, arcsec:",
    de,
    dn,
    (z.ra_new - i.ra_new) * 3600 * np.cos(np.radians(i.dec)),
    (z.de_new - i.de_new) * 3600,
)
assert abs(dn - 0.317) < 0.001 and abs(s - 0.5395) < 0.0001
c = read("controls")
t = (c.east == 0) & (c.north == 0)
peak = c[t].iloc[0]
print(
    "Difference at prediction, at local peak, early and late at peak:",
    peak.contrast,
    peak.contrast_peak,
    peak.early_at_peak,
    peak.late_at_peak,
)
bright = c.contrast_peak >= peak.contrast_peak
clean = (abs(c.late_at_peak) < 3) & (c.early_at_peak > 5)
print(
    "Shifted trials, as bright and also clean:",
    sum(~t),
    sum(bright & ~t),
    sum(bright & ~t & clean),
)
assert (
    sum(~t) == 1108
    and sum(bright & ~t) == 29
    and sum(bright & clean) == 1
    and clean[t].all()
)
r = read("cutouts")
assert np.isclose(
    r[np.hypot(r.east, r.north) <= 1].difference.max(), peak.contrast_peak
)


def motion(d):
    z, i = [d[d.band == band].groupby("id").n.mean() for band in ["z", "i"]]
    nd = z - i
    print(
        "Count, maximum, std, at least observed dN:",
        len(nd),
        nd.max(),
        nd.std(),
        sum(nd >= dn),
    )
    return len(nd), sum(nd >= dn)


a = read("starfit")
a = a[(a.sn >= 5) & a.width.between(0.7, 1.3)]
print("Later reference stars with all six fits:")
assert motion(a[a.groupby("id").sn.transform("size") == 6]) == (37, 0)
a = read("injections")
print("All stationary injections, then those passing all six cuts:")
assert motion(a) == (160, 8)
assert motion(a[a.groupby("id").ok.transform("sum") == 6]) == (88, 0)
