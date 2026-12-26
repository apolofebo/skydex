"""Replay the held-out eclipse timing measurement offline from measurements.npz."""

import numpy as np
import pandas as pd
from pathlib import Path
from scipy.optimize import minimize_scalar
from astropy.time import Time
from astropy.coordinates import get_body_barycentric, SkyCoord
from astropy import units as units
from astropy.constants import c


def targets():
    return pd.read_csv("prior.csv")


def get(tic, field="KSPSAP_FLUX"):
    assert tic == 401855239 and field == "KSPSAP_FLUX"
    out = []
    with np.load("measurements.npz") as z:
        for s in (8, 9, 35, 36, 62, 63, 89, 90):
            t, x = z["t" + str(s)].astype(float), z["x" + str(s)].astype(float)
            x = x / np.median(x)
            m = np.abs(x - 1) < 0.30
            out.append((s, t[m], x[m]))
    return out


def readtab(path):
    a = [
        l.rstrip("\n").split("\t")
        for l in Path(path).read_text().splitlines()
        if not l.startswith("#") and l.strip()
    ]
    if len(a) < 4:
        return []
    return [
        dict(zip(a[0], [q.strip() for q in row]))
        for row in a[3:]
        if len(row) == len(a[0])
    ]


G = targets().query("source_id==5325202995378844416").iloc[0]
F = float(readtab("gaia_5325202995378844416.tsv")[0]["Freq"])
P = 1 / F


def delay(t, cycle=0):
    e = G.eccentricity
    w = np.deg2rad(G.arg_periastron)
    M = 2 * np.pi * ((t + 56999.5 - 57936.375 - G.t_periastron) / G.period + cycle)
    E = M.copy()
    for _ in range(12):
        E -= (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    return (
        G.semi_amplitude_primary
        * G.period
        * 86400
        * np.sqrt(1 - e**2)
        / (2 * np.pi * 299792.458)
        * ((np.cos(E) - e) * np.sin(w) + np.sqrt(1 - e**2) * np.sin(E) * np.cos(w))
    )


def measure(t, x, hmax=10):
    phase = (t - 2000) * F
    ph0 = np.angle(np.sum((1 - x) * np.exp(4j * np.pi * phase))) / (4 * np.pi)

    def chi(p, full=False):
        mat = np.cos(np.outer(2 * np.pi * (phase - p), np.arange(hmax + 1)))
        a = np.linalg.solve(mat.T @ mat, mat.T @ x)
        return np.sum((x - mat @ a) ** 2) if not full else a

    opt = minimize_scalar(
        chi, bounds=(ph0 - 0.03, ph0 + 0.03), method="bounded", options={"xatol": 1e-10}
    )
    coef = chi(opt.x, True)
    return opt.x * P * 86400, 1 - coef.sum(), 1 - coef @ ((-1) ** np.arange(hmax + 1))


def fit_training(field="KSPSAP_FLUX", harmonics=10):
    data = get(401855239, field)
    rows = []
    for s, t, x in data:
        shift, d1, d2 = measure(t, x, harmonics)
        rows.append(
            dict(
                sector=s,
                btjd=t.mean(),
                n=len(t),
                offset_sec=shift,
                depth_a=d1,
                depth_b=d2,
                delay_sec=delay(np.array([t.mean()]))[0],
            )
        )
    return pd.DataFrame(rows)


def matrix(t, model):
    cols = [np.ones(len(t)), (np.array(t) - 2600) / 1000]
    if model == "delay":
        cols.append(delay(np.asarray(t)))
    if model == "quadratic":
        cols.append(cols[1] ** 2)
    return np.column_stack(cols)


def predict(q, u, model="delay"):
    return (
        matrix(u, model)
        @ np.linalg.lstsq(matrix(q.btjd, model), q.offset_sec, rcond=None)[0]
    )


if __name__ == "__main__":
    train = fit_training()
    train.to_csv("training.csv", index=False)
    tests = []
    for mod in ["linear", "quadratic", "delay"]:
        m = matrix(train.btjd, mod)
        b = np.linalg.lstsq(m, train.offset_sec, rcond=None)[0]
        err = train.offset_sec - m @ b
        pred = predict(train, [4380.613541495574], mod)[0]
        print(mod, b, np.mean(err**2) ** 0.5, pred)
        tests.append(
            dict(
                model=mod,
                intercept=b[0],
                slope_sec_per_1000_d=b[1],
                extra=b[2] if len(b) == 3 else 0,
                training_rms_s=np.mean(err**2) ** 0.5,
                predicted_s=pred,
            )
        )
    pd.DataFrame(tests).to_csv("forecast.csv", index=False)


def raw():
    with np.load("measurements.npz") as z:
        t, cube, corr = (
            z["time"].astype(float),
            z["cube"].astype(float),
            z["corr"].astype(float),
        )
    grid = np.linspace(t.min(), t.max(), 100)
    earth = get_body_barycentric(
        "earth", Time(grid, format="jd", scale="tdb", val2=2457000.0)
    )
    vec = SkyCoord(G.ra_gaia * units.deg, G.dec_gaia * units.deg).cartesian.xyz
    dt = (vec @ (earth.xyz / c)).to_value(units.day)
    return t, cube, np.interp(t, grid, dt) - corr


def flux(t, cube, radius=1.5, sky=True):
    y, x = np.mgrid[:5, :5]
    rad = np.hypot(x - 3, y - 2)
    bg = np.median(cube[:, rad > 2], axis=1) if sky else np.zeros(len(t))
    f = np.sum(cube[:, rad <= radius], axis=1) - bg * (rad <= radius).sum()
    index = pd.to_timedelta(t, unit="D")
    return (
        f
        / pd.Series(f, index=index)
        .rolling("1D", center=True, min_periods=10)
        .median()
        .to_numpy()
    )


def measured(t, x):
    m = np.isfinite(x) & (abs(x - 1) < 0.3)
    return measure(t[m], x[m])


if __name__ == "__main__":
    t, cube, dt = raw()
    np.savetxt("s111.csv",np.c_[t+dt,flux(t,cube)],fmt=["%.10f","%.9f"],delimiter=",",header="btjd,flux",comments="")
    print(
        "mean BTJD",
        t.mean(),
        "time correction sec",
        np.percentile(dt * 86400, [0, 50, 100]),
    )
    pred = pd.read_csv("forecast.csv").set_index("model").predicted_s
    out = []
    for b in (True, False):
        for r in (1.5, 1.0, 0):
            x = flux(t, cube, r, b)
            y, u, v = measured(t + dt, x)
            z = measured(t, x)[0]
            row = dict(radius=r, sky=b, corrected_s=y, raw_s=z, depth_a=u, depth_b=v)
            row.update({m + "_resid_s": y - pred[m] for m in pred.index})
            out.append(row)
    a = pd.DataFrame(out)
    print(a.round(4).to_string(index=False))
    a.to_csv("holdout.csv", index=False)


def check():
    q = pd.read_csv("training.csv")
    t, cube, dt = raw()
    x = flux(t, cube)
    t = t + dt
    s = pd.read_csv("forecast.csv").set_index("model").predicted_s
    b = pd.read_csv("holdout.csv").iloc[0].corrected_s
    z = []
    for i in range(4):
        subs = q.drop(index=[2 * i, 2 * i + 1])
        d = dict(
            drop="S" + str(q.sector.iloc[i * 2]) + "+S" + str(q.sector.iloc[i * 2 + 1])
        )
        for model in ["delay", "linear", "quadratic"]:
            d[model + "_error_s"] = b - predict(subs, [4380.613541495574], model)[0]
        z.append(d)
    print("leave season out", pd.DataFrame(z))
    pd.DataFrame(z).to_csv("season_test.csv", index=False)
    v = []
    for i, ids in enumerate(np.array_split(np.arange(len(t)), 5)):
        obs, u, vv = measured(t[ids], x[ids])
        row = dict(block=i + 1, time=t[ids].mean(), n=len(ids), observed_s=obs)
        for model in ["delay", "linear", "quadratic"]:
            row[model + "_error_s"] = obs - predict(q, [t[ids].mean()], model)[0]
        v.append(row)
    print("cadence blocks", pd.DataFrame(v))
    pd.DataFrame(v).to_csv("blocks.csv", index=False)
    phase = ((t - 2000 - b / 86400) * F + 0.25) % 1 - 0.25
    # Use a differential aperture measurement, subtracting an individual baseline per pixel.
    y, u = np.mgrid[:5, :5]
    rad = np.hypot(u - 3, y - 2)
    a = cube - np.median(cube[:, rad > 2], axis=1)[:, None, None]
    inside = abs((phase + 0.25) % 0.5 - 0.25) < 0.035
    outside = abs((phase + 0.25) % 0.5 - 0.25) > 0.16
    image = np.median(a[outside], axis=0) - np.median(a[inside], axis=0)
    print("differenced TESS pixels", image.round(2))
    np.savetxt("difference.csv", image, delimiter=",", fmt="%.7f")
    pip = np.array(
        [
            np.sum(coord * image.clip(min=0)) / image.clip(min=0).sum()
            for coord in [u, y]
        ]
    )
    print("centroid", pip, "nmeas", len(x), "retained", np.sum(abs(x - 1) < 0.30))
    # Test primary and secondary separately, using even cosines within each half orbit.
    for ph in [0, 0.5]:
        ix = abs(phase - ph) < 0.25
        data = measure(t[ix], x[ix], 6)[0]
        print("separate", ph, data, data - s.delay)
    neigh = readtab("neighbor_5325202995378844416.tsv")
    light = sum(
        10 ** (-0.4 * (float(y["Gmag"]) - 11.653094))
        for y in neigh
        if y["Gmag"] and float(y["_r"]) < 25 and float(y["_r"]) > 0.2
    )
    print("G neighbor fraction <25 arcsec", light)
    print("time coverage", len(q), q.n.sum())
    # 10-harmonic time is the reference lock, check alternate smoothing orders.
    z = []
    for n in [6, 8, 10, 12]:
        qq = fit_training(harmonics=n) if n != 10 else q
        hold = measure(t, x, hmax=n)[0]
        d = {"harmonics": n}
        for m in ["linear", "quadratic", "delay"]:
            d[m + "_error_s"] = hold - predict(qq, [4380.613541495574], m)[0]
        z.append(d)
    print("harmonics", pd.DataFrame(z))
    pd.DataFrame(z).to_csv("harmonics.csv", index=False)


if __name__ == "__main__":
    check()
