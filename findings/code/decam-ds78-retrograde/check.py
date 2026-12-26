"""Offline fit and image-score replay, from the saved measurements and trial positions."""

import os, sys
from pathlib import Path

os.chdir(Path(__file__).resolve().parent)
from dynamics import *


def read(name):
    return pd.read_csv(name + ".csv", float_precision="round_trip")


def test(s, d):
    u = calc(s, d.tdb.values, d[["ox", "oy", "oz"]].values)
    b, e, n = axes(d.ra.values, d.dec.values)
    return sec * np.c_[((u - b) * e).sum(1), ((u - b) * n).sum(1)]


def rms(r):
    return np.sqrt(np.mean(norm(r) ** 2))


def save(d, n):
    out = Path(n + ".csv")
    if "--write" in sys.argv:
        d.to_csv(out, index=False, float_format="%.14g")
    else:
        old = read(n)
        for k in d:
            if d[k].dtype.kind in "iuf":
                np.testing.assert_allclose(
                    old[k], d[k], rtol=0.001, atol=0.0002, equal_nan=True
                )
            else:
                assert old[k].tolist() == d[k].tolist()


w = read("arc")
d = read("photometry")
q = w[w.site == "X05"]
b = w[w.site == "W84"]
use = (
    (d.sn > 4.5)
    & (d.s > 3)
    & (d.width.between(0.65, 1.35))
    & (d.med < 1.15)
    & (np.hypot(d.east, d.north) < 0.45)
)
assert (use == d.use).all() and list(d.file[use]) == list(b.file)
assert len(q) == 742 and len(b) == 18
np.testing.assert_allclose(
    d.loc[use, ["meas_ra", "meas_dec"]].values,
    b[["ra", "dec"]].values,
    atol=1e-8,
    rtol=0,
)
start = seeds()["2026DS78"]
x, r, j = fit(pd.concat([q, read("original")]), start)
print("Maximum forecast discrepancy in arcsec", norm(test(x, d)).max())
assert norm(test(x, d)).max() < 0.002
z = read("translated").set_index("file").loc[d.file]
np.testing.assert_allclose(z.on, d.s, rtol=0.00001)


def rank(g, label):
    a = z.loc[g.file].groupby(g.date.values).median()
    val = a.median().where(a.notna().all()).dropna()
    assert "on" in val
    print(
        label,
        len(g),
        len(a),
        round(val.on, 3),
        int((val.iloc[1:] >= val.on).sum()),
        "of",
        len(val) - 1,
        "control median",
        round(val.iloc[1:].median(), 3),
    )


for mask, label in [
    (~d.before & (d.date < "2026"), "earlier"),
    (~d.before & (d.date < "2025"), "before 2025"),
    (d.date > "2026", "later"),
    (d.use, "selected"),
]:
    rank(d[mask], label)
X = w.site == "X05"
t = w.mjd
summary = []


def run(label, training, bydate=True, scale=1):
    a = w[training]
    m = w[~training]
    counts = a.groupby([a.mjd.astype(int), a.site]).mjd.transform("size").values
    sig = (
        0.13
        * np.where(a.site == "W84", scale, 1.0)
        * (np.sqrt(counts) if bydate else 1.0)
    )
    x, r, j = fit(a, start, sig=sig)
    _, s, v = np.linalg.svd(j, full_matrices=False)
    E = elements(x)
    err = np.sqrt(sum((elements(x + c)["a"] - E["a"]) ** 2 for c in v / s[:, None]))
    e = test(x, m) if len(m) else np.empty((0, 2))
    summary.append(
        dict(
            sample=label,
            n=len(a),
            span=np.ptp(a.mjd),
            a=E["a"],
            formal_sa=err,
            q=E["q"],
            i=E["i"],
            training_rms=rms(r),
            omitted=len(m),
            test_rms=rms(e) if len(e) else np.nan,
        )
    )
    return x, e


joint, _ = run("joint", t > 0)
save(
    pd.DataFrame(
        [
            dict(
                name="2026DS78",
                **dict(zip("x y z vx vy vz".split(), joint)),
                **elements(joint)
            )
        ]
    ),
    "catalog",
)
for label, sel in [
    ("published", X),
    ("DECam", ~X),
    ("2025 onward", t > 60676),
    ("2020 onward", t > 58848),
    ("2019 onward", t > 58484),
    ("without 2019", ~t.between(58484, 58848)),
    ("without 2020", ~t.between(58849, 59214)),
    ("omit Apr 8", t < 61138),
]:
    run(label, sel)
for label, sel in [("joint", t > 0), ("published", X), ("2025 onward", t > 60676)]:
    run(label + " equal reports", sel, False)
for f in [0.5, 2]:
    run("DECam errors times " + str(f), t > 0, True, f)
table = pd.DataFrame(summary)
save(table, "summary")
print(table.round(5).to_string(index=False))
om = []
for t0 in b.mjd.astype(int).unique():
    a = w[w.mjd.astype(int) != t0]
    m = w[w.mjd.astype(int) == t0]
    counts = a.groupby([a.mjd.astype(int), a.site]).mjd.transform("size").values
    x, _, _ = fit(a, start, sig=0.13 * np.sqrt(counts))
    r = test(x, m)
    for f, y in zip(m.file, r):
        om.append([f, *y, norm(y)])
o = pd.DataFrame(om, columns=["file", "east", "north", "radial"])
save(o, "omissions")
print("omissions", o.radial.max(), np.sqrt((o.radial**2).mean()))
assert len(o) == 18 and o.radial.max() < 0.6
