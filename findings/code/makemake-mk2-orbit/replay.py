"""Offline reconstruction. Run this script from any directory."""

from pathlib import Path
import os

os.chdir(Path(__file__).resolve().parent)
from orbit import *
import datetime as dt


def pole(w):
    theta, c = w[2:4]
    s = np.sqrt(1 - c * c)
    return base.T @ [np.sin(theta) * s, -np.cos(theta) * s, c]


def vec(name):
    e = pd.read_csv(name + ".csv")
    return e.mjd.values, *proj(e[["x", "y", "z"]].values)


def track():
    dates, mats, r = vec("view")
    years = np.array(
        [(dt.date(1858, 11, 17) + dt.timedelta(days=float(k))).year for k in dates]
    )
    return dates, years, mats[:, 2]


def mass(w):
    return 4 * np.pi**2 * (w[1] * 1000) ** 3 / 6.67430e-11 / (w[0] * 86400) ** 2


def testdata(name="separate"):
    dat = pd.read_csv(name + ".csv")
    if "split" in dat:
        dat = dat.query("split<0.7")
    return dat.set_index("visit").reindex(obs.visit)[["east", "north"]].values


def forecast2015(w):
    mj, m, r = vec("v2015")
    return orbit(w, mj - r * 499.00478 / 86400, m[:, :2] @ base.T, r)


def independent():
    z = testdata()
    row = []
    v = (obs.mjd > 60000).values
    for s in seeds():
        g = fit(s, z, np.where(v, np.nan, u))
        row.append(np.linalg.norm((orbit(g.x) - z)[v], axis=1))
    return np.array(row)


def run():
    # Candidate selection runs before any orbit fitting.
    hits = pd.read_csv("peaks.csv").query("score>=5 and split<0.7")
    assert len(hits) == hits.visit.nunique() == 11
    assert pd.read_csv("controls.csv").negative_matched.sum() == 0
    e = pd.read_csv("exposures.csv")
    keep = (e.flux / e.groupby("visit").flux.transform("median")).between(0.94, 1.06)
    print("F350LP frames read and used", len(e), keep.sum())
    print("Peak-stage post-stack recovery, each out of 180")
    print(
        pd.read_csv("injections.csv").groupby(["core_ppm", "arcsec"]).passed_peaks.sum()
    )
    f, g = [fit(s, offset, u) for s in seeds()]
    h = fit([*f.x, 0.0, 0.0], offset, u)
    print("Circular", describe(f))
    print("Mirror", describe(g))
    print("Free eccentricity", describe(h))
    print("e", np.linalg.norm(h.x[5:]))
    P = pole(f.x)
    print(
        "Pole RA,Dec deg",
        np.degrees(np.arctan2(P[1], P[0])) % 360,
        np.degrees(np.arcsin(P[2])),
    )
    cov = np.linalg.inv(f.jac.T @ f.jac)
    gradient = np.array([-2 / f.x[0], 3 / f.x[1], 0.0, 0.0, 0.0])
    print(
        "Total mass in kg",
        mass(f.x),
        "formal std",
        mass(f.x) * np.sqrt(gradient @ cov @ gradient),
    )
    print("Residuals in mas")
    print(
        pd.DataFrame(orbit(f.x) - offset, index=obs.visit, columns=["east", "north"])
        .dropna()
        .round(2)
    )
    print("Early circular fits, disjoint PSF sets, 2025–26 radial misses, mas")
    miss = independent()
    print(miss.round(3))
    assert miss[0].max() < 10.1 and miss[1].min() > 25
    old = pd.read_csv("old_test.csv").query("part==0")
    print("2015 discovery and non-recovery. Radial misses in mas")
    print(np.linalg.norm(forecast2015(f.x) - old[["east", "north"]].values, axis=1))
    dates, years, sight = track()
    sight = sight[(years >= 2023) & (years <= 2027)]

    def minimum(w):
        return (1 - np.linalg.norm(w[5:])) * w[1] * np.min(abs(sight @ pole(w)))

    print("Earth view 2023–27, 10 d steps. Phase-independent lower envelope in km")
    print("circular, eccentric lower bound", minimum(f.x), minimum(h.x))
    rng = np.random.default_rng(136472)
    draws = rng.multivariate_normal(f.x, cov, size=3000)
    print(
        "formal min-envelope percentiles, 2.5/50/97.5",
        np.percentile([minimum(w) for w in draws], [2.5, 50, 97.5]),
    )
    print("disjoint libraries, wings, halves and common 20 mas sensitivity")
    for label, z, weights in [
        ("separate", testdata(), u),
        ("wings", testdata("wings"), u),
        ("20mas", offset, np.where(np.isfinite(u), 20.0, np.nan)),
    ] + [
        (
            "half" + str(i),
            pd.read_csv("halves.csv")
            .query("half==@i")
            .set_index("visit")
            .reindex(obs.visit)[["east", "north"]]
            .values,
            u,
        )
        for i in (1, 2)
    ]:
        a, b = [fit(s, z, weights) for s in seeds()]
        print(
            label,
            "P, a, chi2, chi2(other), min",
            *(round(t, 6) for t in [*a.x[:2], 2 * a.cost, 2 * b.cost, minimum(a.x)]),
        )
    print("wings max shift", pd.read_csv("wings.csv").delta_mas.max())
    maxerr = []
    for j in np.where(np.isfinite(u))[0]:
        unc = u.copy()
        unc[j] = np.nan
        k = fit(seeds()[0], offset, unc)
        maxerr.append(np.linalg.norm((orbit(k.x) - offset)[j]))
    print("largest leave-one-out prediction miss in mas", max(maxerr))
    assert np.allclose(maxerr, pd.read_csv("leaveout.csv").miss_mas, atol=1e-3)
    assert abs(f.x[0] - 18.043181) < 1e-6 and abs(f.x[1] - 23084) < 1
    L = pd.read_csv("aliases.csv")
    print(
        "60 local starts, smallest three elliptical chi2", sorted(L.chi2_elliptical)[:3]
    )
    col = pd.read_csv("heldout.csv")
    print(
        "Other filters, total exposures and ranks outside 300 mas",
        col.n.sum(),
        col[col.sep_mas > 300]["rank"].tolist(),
    )
    print("JWST broad ranks", pd.read_csv("webb.csv")["rank"].values[::3])
    print("Planted in unregistered frames, each out of 60")
    print(pd.read_csv("planted.csv").groupby(["ppm", "arcsec"]).pass_hit.sum())
    print("Soft overlap constraints, local minima")
    print(
        pd.read_csv("crossing.csv")
        .groupby(["errors", "kind"])[["free_chi2", "required_chi2"]]
        .min()
    )
    print("Checks passed")


if __name__ == "__main__":
    run()
