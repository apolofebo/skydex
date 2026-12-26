"""Offline check of the astrometry, third-camera predictions, and local controls."""

from pathlib import Path
from datetime import date
import os, sys, json, subprocess
import numpy as np, pandas as pd

base = Path(__file__).resolve().parent
os.chdir(base)
if (base / "2016GA369").is_dir():
    if len(sys.argv) == 1:
        for k in ["2016GA369", "2016FR203", "2026EV129"]:
            subprocess.run([sys.executable, "-B", __file__, k], check=True)
        sys.exit()
    os.chdir(sys.argv[1])
import orbit as o

q = o.q
pixel = q.group.eq("pixels").values
train = ~pixel


def rms(x):
    return np.mean(x * x) ** 0.5


def length(r):
    return np.linalg.norm(r, axis=-1)


for name in q.group[train].unique():
    rows = []
    for line in Path(name + ".mpc.txt").read_text().splitlines():
        y, m, d = line[15:32].split()
        t = (date(int(y), int(m), 1) - date(1858, 11, 17)).days + float(d) - 1
        ra = 15 * (
            float(line[32:34]) + float(line[35:37]) / 60 + float(line[38:44]) / 3600
        )
        dec = float(line[45:47]) + float(line[48:50]) / 60 + float(line[51:56]) / 3600
        rows.append([t, ra, dec * (-1 if line[44] == "-" else 1)])
    obs = q.loc[q.group == name]
    assert np.allclose(obs[["mjd", "ra", "dec"]].values, rows, rtol=0, atol=1.0e-8)
    print(
        name,
        len(obs),
        "dates",
        obs.night.nunique(),
        "days",
        round(np.ptp(obs.mjd.values), 4),
    )
    j = Path(name + ".jpl.txt")
    if j.exists():
        data = json.loads(j.read_text())
        print(
            "SBDB",
            data["object"]["spkid"],
            data["object"].get("des_alt"),
            data["orbit"]["elements"][0]["value"],
        )
ep = "D12065" in q.group.values
sig = np.where(q.site == "X05", 0.08, np.where(pixel, 0.2, 0.18))
weights = sig if ep else np.ones(len(q))
s = o.solve(train, weights)
r = o.res(s)
print("elements", o.elements(s))
print(
    "catalog",
    sum(train),
    q.night[train].nunique(),
    "days",
    np.ptp(q.mjd[train].values),
    "years",
    np.ptp(q.mjd[train].values) / 365.25,
    "rms/coordinate",
    rms(r[train]),
    "peak radial",
    length(r[train]).max(),
)
assert np.max(abs(o.res(s) - o.res(o.z["frozen"]))) < 0.001
if not ep:
    missed = []
    for night in q.night[train].unique():
        left = (q.night == night).values & train
        missed.extend(length(o.res(o.solve(train & ~left))[left]))
    print("omit each UTC date, worst radius", max(missed))
else:
    for omit in ["S011750", "D12065", "both"]:
        miss = q.group.isin(["S011750", "D12065"] if omit == "both" else [omit]).values
        part = o.solve(train & ~miss, weights)
        rr = o.res(part)[miss]
        print(
            "conditional prediction omitting",
            omit,
            "range",
            length(rr).min(),
            length(rr).max(),
        )
    for k in ["S011750", "D12065", "2026EP148"]:
        print(k, "coordinate RMS", rms(r[q.group == k]))
if pixel.any():
    assert not set(q.night[pixel]) & set(q.night[train])
    f = pd.read_csv("images.csv")
    g = pd.read_csv("outcomes.csv")
    b = pd.read_csv("offsets.csv")
    assert list(f.key) == list(g.key) == list(q.label[pixel]) == list(b)
    assert np.allclose(
        q.loc[pixel, ["ra", "dec"]], g[["ra_fit", "dec_fit"]], rtol=0, atol=1e-8
    )
    assert np.array_equal(
        q.use[pixel], (g.z >= 3) & g.width.between(0.65, 1.45) & (g.offset < 0.65)
    )
    vec = o.sky(s)[pixel]
    ang = np.c_[np.arctan2(vec[:, 1], vec[:, 0]), np.arcsin(vec[:, 2])] * 180 / np.pi
    ang[:, 0] %= 360
    assert np.max(abs(ang - f[["ra", "dec"]].values)) * 3600 < 0.002
    assert np.max(abs(length(r[pixel]) - g.offset)) < 0.002
    assert np.max(abs(b.iloc[0] - g.z.values)) < 0.01
    print("reference stars", g.ref.min(), g.ref.max(), "included", sum(q.use & pixel))
    groups = {
        "all": np.ones(len(f), bool),
        "2013": f.key.str.startswith("c4d_13").values,
    }
    if not ep:
        groups = {"VR": f.band.eq("VR").values}
        if not groups["VR"].all():
            groups["2013"] = ~groups["VR"]
    for night in g.night.unique():
        groups[str(night)] = g.night.eq(night).values
    for key, mask in groups.items():
        x = g[mask]
        sub = f[mask]
        vv = b[x.key].values
        # Fixed angular displacements on every image. Clip large fluxes from stationary stars.
        vv = vv[np.isfinite(vv).all(axis=1)]
        score = np.clip(vv, -6, 6).mean(axis=1)
        median = np.median(vv, axis=1)
        print(
            key,
            "n",
            len(x),
            "z min median max",
            np.round(np.percentile(x.z, [0, 50, 100]), 3),
            "radial RMS",
            round(rms(x.offset), 4),
            "control >= clipped-mean / median",
            sum(score[1:] >= score[0]),
            sum(median[1:] >= median[0]),
            "of",
            len(vv) - 1,
        )
        if len(x) > 1:
            delta = (
                lambda r, d: np.array(
                    [
                        (r.iloc[-1] - r.iloc[0]) * np.cos(np.deg2rad(d.mean())),
                        d.iloc[-1] - d.iloc[0],
                    ]
                )
                * 3600
            )
            j = sub.sort_values("mjd")
            l = x.loc[j.index]
            print(
                "elapsed hours",
                round(np.ptp(j.mjd.values) * 24, 4),
                "predicted/measured",
                length(delta(j.ra, j.dec)),
                length(delta(l.ra_fit, l.dec_fit)),
            )
    take = pixel & q.use.values
    if take.sum():
        joint = o.solve(train | take, sig)
        print(
            "including selected centroids",
            o.elements(joint),
            "weighted fit RMS per coordinate",
            rms(o.res(joint)[train | take]),
        )
        for omit in (["S011750", "D12065"] if ep else q.group[train].unique()):
            miss = q.group.eq(omit).values
            v = o.solve((train & ~miss) | take, sig)
            print(
                "omit",
                omit,
                "incl pixels, max miss",
                length(o.res(v)[miss]).max(),
                "training rms",
                rms(o.res(v)[(train & ~miss) | take]),
            )
from extra import extra

extra(o)
other = Path("other.txt").read_text().splitlines()
a = np.array(
    [
        [
            15 * (int(l[32:34]) + int(l[35:37]) / 60 + float(l[38:44]) / 3600),
            -(int(l[45:47]) + int(l[48:50]) / 60 + float(l[51:56]) / 3600),
        ]
        for l in other
    ]
)
b = q.loc[q.group.eq("S011750"), ["ra", "dec"]].values
assert [l[15:32] for l in other] == [
    l[15:32] for l in Path("S011750.mpc.txt").read_text().splitlines()
]
print(
    "Competing 2014 tracklet, sky separation",
    length((a - b) * [3600 * np.cos(np.deg2rad(b[0, 1])), 3600]),
)
for key in ["published", "bwd"]:
    d = pd.read_csv(key + ".csv")
    d = d.loc[d.frame.eq("bary") & ~d.label.str.startswith("off")]
    print("3:2 angle span (degrees)", key, d.span.min(), d.span.max())
    assert d.span.min() > 360
