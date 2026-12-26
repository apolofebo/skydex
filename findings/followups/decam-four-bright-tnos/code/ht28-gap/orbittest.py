"""Fit intermediate dates with no endpoint data and test predictions at each end."""

from dynamics import *


def forecast(state, q):
    return calc(state, q.tdb.to_numpy(), q[["ox", "oy", "oz"]].to_numpy())


def residual(q, state):
    x, y, z = axes(q.ra.values, q.dec.values)
    d = forecast(state, q) - x
    return np.c_[(d * y).sum(1), (d * z).sum(1)] * sec


def rms(r):
    return np.sqrt(np.mean(norm(r) ** 2))


def noise(q):
    return np.where(
        q.site == "W84", 0.13 * np.sqrt(q.groupby("date").date.transform("size")), 0.13
    )


def line_start(q, d):
    ends = q.sort_values("tdb").iloc[[0, -1]]
    u = axes(ends.ra.to_numpy(), ends.dec.to_numpy())[0]
    t = ends.tdb.to_numpy()
    p = ends[["ox", "oy", "oz"]].to_numpy() + d * u
    v = (p[1] - p[0]) / (t[1] - t[0])
    return np.r_[p[1] + (61200 - t[1]) * v, v]


def skyerr(q, x, j):
    u, w, v = np.linalg.svd(j, full_matrices=False)
    f = forecast(x, q)
    return np.sqrt(
        sum((sec * norm(forecast(x + b, q) - f)) ** 2 for b in v / w[:, None])
    )


def tables():
    p = pd.read_csv("parent.csv", float_precision="round_trip")
    s = pd.read_csv("seed.csv").iloc[0, 1:7].to_numpy(float)
    a = (
        pd.read_csv("manifest.csv")
        .merge(pd.read_csv("photometry.csv"), on="id")
        .merge(pd.read_csv("observers.csv"), on="id")
    )
    # Explicit, exploratory cuts were set after looking at the images.
    a["date"] = pd.to_datetime(a.mjd, origin="1858-11-17", unit="D").dt.strftime(
        "%Y-%m-%d"
    )
    a["named"] = (
        a.site.eq("W84")
        & (a.sn >= 7)
        & (a.forced >= 7)
        & a.width.between(0.70, 1.35)
        & (np.hypot(a.east, a.north) < 0.3)
    )
    b = a[a.named].copy()
    assert len(b) == 3
    old = p[p.date == "2014-04-20"]
    rub = p[p.site == "X05"]
    later = p[(p.site == "W84") & (p.date > "2015")].copy()
    mid = pd.concat([later, b]).sort_values("tdb").reset_index(drop=True)
    allset = pd.concat([p, b])
    frames = a[a.site.eq("F51") & (a.mjd > 56000)]
    h, _, _ = fit(mid, line_start(mid, 50.0), sig=noise(mid))

    def estimate(key, q, t, dist=0):
        start = s if not dist else line_start(q, dist)
        state, err, j = fit(q, start, sig=noise(q))
        test = residual(t, state)
        return [
            key,
            len(q),
            len(t),
            rms(err),
            rms(test),
            skyerr(t, state, j).mean(),
            *state,
        ]

    fits = []
    for key, train, test in [
        ("original_to_new", p, b),
        ("only_2022_and_later_to_new", pd.concat([later, rub]), b),
        ("original_without_2014", pd.concat([later, rub]), old),
        ("updated_without_2014", pd.concat([mid, rub]), old),
        ("all_chile_to_rubin", pd.concat([old, mid]), rub),
        ("all", allset, allset),
    ]:
        fits.append(estimate(key, train, test))
    for dist in (38, 45, 50, 55, 65):
        for key, test in [("2014", old), ("2026", rub)]:
            fits.append(estimate(f"middle_to_{key}_from_{dist}", mid, test, dist))
    for dt in mid.date:
        q = mid[mid.date != dt]
        for key, test in [
            ("2014", old),
            ("2026", rub),
            ("dropped", mid[mid.date == dt]),
        ]:
            fits.append(estimate(f"drop_{dt}_to_{key}", q, test, 50.0))
    fitstats = pd.DataFrame(
        fits,
        columns="experiment train test fit_rms predicted_rms mean_formal x y z vx vy vz".split(),
    )
    detail = []
    for key, q in [
        ("2014", old),
        ("2026", rub),
        ("middle", mid),
        ("intermediate_tests", a[a.site.eq("W84")]),
    ]:
        x = s if key == "intermediate_tests" else h
        ra, dec = ang(forecast(x, q))
        dr = residual(q, x)
        for r, u, v, val in zip(q.itertuples(index=False), ra, dec, dr):
            detail.append(
                [
                    key,
                    r.key,
                    r.date,
                    r.mjd,
                    r.site,
                    r.ra,
                    r.dec,
                    u,
                    v,
                    *val,
                    np.hypot(*val),
                ]
            )
    pred = pd.DataFrame(
        detail,
        columns="test key date mjd site ra dec pred_ra pred_dec pred_minus_obs_e pred_minus_obs_n radial".split(),
    )
    # Compare the original predicted centers used on the PS1 images to fitted trajectories.
    exp = []
    for key, q in [
        ("original", p),
        ("updated", allset),
        ("exclude_2014", pd.concat([mid, rub])),
        ("middle", mid),
    ]:
        x, r, j = fit(q, s if key != "middle" else line_start(q, 50.0), sig=noise(q))
        ra, dec = ang(forecast(x, frames))
        de = (ra - frames.ra0) * 3600 * np.cos(np.radians(frames.de0)) - frames.pe
        dn = (dec - frames.de0) * 3600 - frames.pn
        for row, u, v, x1, y1, sig in zip(
            frames.itertuples(), ra, dec, de, dn, skyerr(frames, x, j)
        ):
            exp.append([key, row.id, row.mjd, u, v, x1, y1, sig])
    ps = pd.DataFrame(exp, columns="fit id mjd ra dec east north formal".split())
    return dict(fits=fitstats, predictions=pred, ps1_forecasts=ps)


def jitter(count=256):
    p = pd.read_csv("predictions.csv").rename(columns={"test": "subset"})
    arc = pd.read_csv("parent.csv")
    a = pd.read_csv("manifest.csv").merge(pd.read_csv("observers.csv"), on="id")
    q = p[p.subset == "middle"].merge(
        pd.concat([arc, a])[["key", "tdb", "ox", "oy", "oz"]], on="key"
    )
    rng = np.random.default_rng(551123)
    old = arc[arc.date == "2014-04-20"]
    rub = arc[arc.site == "X05"]
    out = []
    for _ in range(count):
        test = q.copy()
        de, dn = rng.normal(0, 0.13, (2, len(q)))
        test.ra += de / (3600 * np.cos(np.radians(test.dec)))
        test.dec += dn / 3600
        st, r, j = fit(test, line_start(test, 50.0), sig=noise(test))
        out.append([rms(residual(old, st)), rms(residual(rub, st))])
    return pd.DataFrame(out, columns=["test2014", "test2026"])


if __name__ == "__main__":
    for name, d in tables().items():
        print(name, d.iloc[:8, :6].to_string(index=False), flush=True)
        d.to_csv(name + ".csv", index=False, float_format="%.14g")
    out = jitter()
    print(out.describe(), flush=True)
    out.to_csv("jitter.csv", index=False, float_format="%.7g")
