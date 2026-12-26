"""Check the proposed identification and every retrieved night."""

from pathlib import Path
import os, sys

os.chdir(Path(__file__).resolve().parent)
import orbit as o
import pandas as pd
import numpy as np

q = o.q
a = q.group == "2014HV209"
b = q.group == "2019GP207"
d = q.group == "pixels"
k = q.group == "NSC"
m = a | b
u = d & q.use
assert len(set(q.night[d | k]) & set(q.night[m])) == 0
assert a.sum() == 21 and b.sum() == 10 and k.sum() == 10
assert q.night[m].nunique() == 18
f = pd.read_csv("images.csv")
g = pd.read_csv("outcomes.csv")
assert g.key.to_list() == f.key.to_list() == q.label[d].to_list()
assert np.allclose(g.ra_fit, q.ra[d], rtol=0, atol=1e-8)
assert np.allclose(g.dec_fit, q.dec[d], rtol=0, atol=1e-8)
assert np.array_equal(
    q.use[d], (g.z >= 3) & g.width.between(0.65, 1.45) & (g.offset < 0.65)
)


def rms(y):
    return np.mean(y * y) ** 0.5


def test(mask, weighted=True):
    sig = np.where(q.site == "X05", 0.08, np.where(d | k, 0.20, 0.16))
    if weighted:
        counts = q[mask].groupby("night").size()
        sig *= np.where(d | k, np.sqrt(q.night.map(counts).fillna(1)), 1.0)
    else:
        sig = None
    s = o.solve(mask.to_numpy(), sig)
    v = o.res(s)
    return s, v, np.linalg.norm(v, axis=1)


def run():
    s, err, r = test(m, False)
    assert abs(rms(err[m]) - 0.106504) < 0.00001
    print("Equal weight elements", o.elements(s))
    print(
        "Span years",
        np.ptp(q.mjd[m].values) / 365.25,
        "earliest tested to latest",
        np.ptp(q.mjd[d | m].values) / 365.25,
    )
    alpha, delta = np.deg2rad(f.ra), np.deg2rad(f.dec)
    u0 = np.c_[
        np.cos(alpha) * np.cos(delta), np.sin(alpha) * np.cos(delta), np.sin(delta)
    ]
    assert (np.linalg.norm(o.sky(s)[d] - u0, axis=1) * o.sec).max() < 0.0002
    assert np.allclose(r[d], g.offset, atol=0.0002)
    print(
        "NSC hits",
        sum(r[k] < 0.6),
        "on",
        q.night[k & (r < 0.6)].nunique(),
        "dates. Tight",
        sum(r[k] < 0.35),
        q.night[k & (r < 0.35)].nunique(),
    )
    out = []
    for label, mask in [
        ("catalogs", m),
        ("HV", a),
        ("HV_images", a | u),
        ("GP_images", b | u),
        ("images_only", u),
        ("images_2015_on", u & (q.night > 57000)),
        ("GP_later_images", b | (u & (q.night > 57000))),
        ("joint", m | u),
        ("HV_NSC", a | k),
        ("GP_NSC", b | k),
    ]:
        st, xy, norm = test(mask, label != "catalogs")
        out.append(
            dict(
                model=label,
                n=int(mask.sum()),
                fit_rms=rms(xy[mask]),
                a=o.elements(st)["a"],
                hv_max=max(norm[a]),
                gp_max=max(norm[b]),
                hv_med=np.median(norm[a]),
                gp_med=np.median(norm[b]),
                new_max=max(norm[u]),
            )
        )
    print(pd.DataFrame(out).round(5).to_string(index=False))
    loo = []
    for night in sorted(set(q.night[m])):
        sel = m & (q.night != night)
        v = test(sel, False)[2]
        loo.append(max(v[~sel & m]))
    print("Catalog omit-date maximum", max(loo))
    data = pd.read_csv("offsets.csv")
    assert data.columns.tolist() == g.key.to_list()
    assert np.allclose(data.iloc[0], g.z, atol=0.0007)
    per_night = []
    for night, h in g.groupby("night"):
        v = data[h.key].values
        # Clip each exposure separately. Require all exposures for a shift.
        score = np.clip(v, -4, 4).mean(axis=1)
        print(
            "UT",
            night,
            len(h),
            round(score[0], 3),
            (score[1:] >= score[0]).sum(),
            np.isfinite(score[1:]).sum(),
            "used",
            q.use[q.label.isin(h.key)].sum(),
        )
        per_night.append(score)
    z = np.array(per_night)
    for label, subset in [("all", z), ("omit earliest", z[1:])]:
        avg = subset.mean(axis=0)
        print(
            label,
            "night mean",
            avg[0],
            "controls",
            np.sum(avg[1:] >= avg[0]),
            "of",
            np.isfinite(avg[1:]).sum(),
            "maximum",
            np.nanmax(avg[1:]),
        )
    print(
        "Omit each night",
        [
            (np.sum(v[1:] >= v[0]), np.isfinite(v[1:]).sum())
            for v in [np.delete(z, i, axis=0).mean(axis=0) for i in range(len(z))]
        ],
    )
    print("Numbers shown for fitted points are in-sample residuals.")


if __name__ == "__main__":
    run()
if __name__ == "__main__":
    import motion

    motion.run()
    control = pd.read_csv("stationary.csv")
    print("Same April 16 location, medians by date")
    w = control[control.target == "April16"]
    print(w.groupby(w.key.str[:10]).filtered.median())
    print(
        "Brightest April 17 pixels near prediction",
        control[
            (control.target == "predicted") & control.key.str.startswith("c4d_130417")
        ].peak_arcsec.values,
    )
    import catalogs

    catalogs.check(q)
    catalogs.track(q, test(m, False)[2])
