import pandas as pd, numpy as np, gzip, hashlib
from pathlib import Path
from jplephem.spk import SPK
from astropy.time import Time

eph = SPK.open("de440s.bsp")
au = 149597870.7
gm = np.array(
    [
        0.00029591220828559115,
        4.9125001948893e-11,
        7.2434523326441e-10,
        8.9970113901999e-10,
        9.5495486955508e-11,
        2.8253458408339e-7,
        8.459706073245e-8,
        1.292024825783e-8,
        1.524357347885e-8,
    ]
)


def catalog():
    rows = []
    for f, idx in [("num.gz", 25), ("unnum.gz", 14)]:
        with gzip.open(f, "rt", errors="ignore") as fh:
            next(fh)
            next(fh)
            for l in fh:
                vals = l[idx:].split()
                if len(vals) < 7 or float(vals[1]) < 12:
                    continue
                rows.append(["JPL", l[:idx].strip(), *map(float, vals[:7])])
    with gzip.open("mpc.gz", "rt", errors="ignore") as fh:
        for l in fh:
            try:
                if float(l[92:103]) < 12:
                    continue
                M, w, O, i, e, n, a = map(float, l[26:103].split())
                k = l[20:25]
                from datetime import datetime

                ep = (
                    datetime(
                        (ord(k[0]) - 55) * 100 + int(k[1:3]),
                        int(k[3], 36),
                        int(k[4], 36),
                    )
                    - datetime(1858, 11, 17)
                ).days
            except:
                continue
            rows.append(["MPC", l[166:194].strip(), ep, a, e, i, w, O, M])
    d = pd.DataFrame(rows, columns="cat name epoch a e inc w Om M".split())
    d = d[(d.e < 1) & (d.epoch > 35000) & (d.epoch < 61700)].reset_index(drop=True)
    d.to_csv("catalogue.csv", index=False)
    return d


def norm(x):
    return np.linalg.norm(x, axis=-1)


def start(d):
    t = d.epoch.values
    M, w, O, i = np.deg2rad(d[["M", "w", "Om", "inc"]].to_numpy().T)
    a, e = d.a.values, d.e.values
    M = (M + np.pi) % (2 * np.pi) - np.pi
    E = np.where(M > 0, np.pi, -np.pi)
    for _ in range(24):
        E -= (E - e * np.sin(E) - M) / (1 - e * np.cos(E))
    c, s = np.cos, np.sin
    ob = np.deg2rad(84381.448 / 3600)
    rot = np.array([[1, 0, 0], [0, c(ob), s(ob)], [0, -s(ob), c(ob)]])
    P = (
        np.column_stack(
            [
                c(w) * c(O) - s(w) * s(O) * c(i),
                c(w) * s(O) + s(w) * c(O) * c(i),
                s(w) * s(i),
            ]
        )
        @ rot
    )
    Q = (
        np.column_stack(
            [
                -s(w) * c(O) - c(w) * s(O) * c(i),
                -s(w) * s(O) + c(w) * c(O) * c(i),
                c(w) * s(i),
            ]
        )
        @ rot
    )
    x0, v0 = eph[0, 10].compute_and_differentiate(t + 2400000.5)
    x = (
        (a * (c(E) - e))[:, None] * P
        + (a * np.sqrt(1 - e * e) * s(E))[:, None] * Q
        + x0.T / au
    )
    v = (
        np.sqrt(gm[0] / a)[:, None]
        * (-s(E)[:, None] * P + (np.sqrt(1 - e * e) * c(E))[:, None] * Q)
        / (1 - e * c(E))[:, None]
        + v0.T / au
    )
    return x, v


def accel(x, p):
    a = 0.0
    for b, k in zip(p, gm):
        y = b - x
        a += y * (k / norm(y) ** 3)[:, None]
    return a


def old(d):
    x, v = start(d)
    rem = d.epoch.values.copy().astype(float)
    for sign in [1, -1]:
        t = (
            61200.0 - sign * np.arange(0, abs(min(rem) - 61200) + 32, 8.0)[::-1]
            if sign == 1
            else np.arange(61704.0, 61199.0, -8.0)
        )
        pos = np.stack(
            [
                eph[0, p].compute(t + 2400000.5).T / au
                for p in [10, 1, 2, 3, 4, 5, 6, 7, 8]
            ],
            axis=1,
        )
        for j in range(len(t) - 1):
            I = (rem - t[j + 1]) * sign < 0
            if not I.any():
                continue
            h = (t[j + 1] - rem[I])[:, None]
            r = x[I]
            u = v[I]
            a = accel(r, pos[j])
            b = accel(r + u * h / 2 + a * h * h / 8, (pos[j] + pos[j + 1]) * 0.5)
            c = accel(r + u * h + b * h * h / 2, pos[j + 1])
            x[I] = r + u * h + h * h * (a + 2 * b) / 6
            v[I] = u + h * (a + 4 * b + c) / 6
            rem[I] = t[j + 1]
    assert np.all(rem == 61200)
    return x, v


def check():
    f = pd.read_csv("catalogue.csv") if Path("catalogue.csv").is_file() else catalog()
    q = (
        pd.read_csv("manifest.csv")
        .merge(pd.read_csv("observers.csv"), on="id")
        .merge(pd.read_csv("photometry.csv"), on="id")
    )
    f = f[~f.name.str.contains("2026 HT28", regex=False)].copy()
    ps1 = (q.site == "F51") & (q.mjd > 56000)
    q.loc[ps1, "ra"] = q.ra0 + q.pe / 3600 / np.cos(np.radians(q.de0))
    q.loc[ps1, "dec"] = q.de0 + q.pn / 3600
    q = q[q.group.isin(["P56088", "P56092", "D190603", "D190609", "D210716"])].copy()
    q["name"] = q.group
    q["time"] = q.tdb - 57744.0
    q[["observer_x", "observer_y", "observer_z"]] = q[["ox", "oy", "oz"]]
    x, v = start(f)
    i = (f.epoch != 61200).values
    x[i], v[i] = old(f[i].copy())
    t = np.arange(61200.0, q.mjd.min() - 25, -4.0)
    pos = np.stack(
        [eph[0, p].compute(t + 2400000.5).T / au for p in [10, 1, 2, 3, 4, 5, 6, 7, 8]],
        axis=1,
    )
    metrics = {k: np.zeros(len(x)) for k in q.name.unique()}
    for j in range(0, len(t) - 2, 2):
        a = accel(x, pos[j])
        for row in q[(q.mjd <= t[j]) & (q.mjd > t[j + 2])].itertuples():
            r = x - np.array([row.observer_x, row.observer_y, row.observer_z])
            delay = row.time + 57744.0 - t[j] - norm(r) / 173.14463267
            y = r + delay[:, None] * (v + 0.5 * delay[:, None] * a)
            ra, de = np.deg2rad([row.ra, row.dec])
            u = [np.cos(de) * np.cos(ra), np.cos(de) * np.sin(ra), np.sin(de)]
            metrics[row.name] += (norm(y / norm(y)[:, None] - u) * 206264.806) ** 2
        b = accel(x - 4 * v + 8 * a, pos[j + 1])
        c = accel(x - 8 * v + 32 * b, pos[j + 2])
        x = x - 8 * v + 64 * (a + 2 * b) / 6
        v = v - 8 * (a + 4 * b + c) / 6
    out = []
    for k, m in metrics.items():
        f["rms_arcsec"] = np.sqrt(m / (q.name == k).sum())
        for cat, g in f.groupby("cat"):
            r = g.nsmallest(5, "rms_arcsec").copy()
            r["target"] = k
            out.append(r)
            print(k, cat, len(g), r.name.iloc[0], r.rms_arcsec.iloc[0], flush=True)
    pd.concat(out).to_csv("nearest.csv", index=False, float_format="%.10g")


if __name__ == "__main__":
    check()
