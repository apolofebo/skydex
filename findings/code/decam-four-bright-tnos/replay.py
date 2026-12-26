"""Fit four candidate records. Recompute all date omissions and compare to published tables."""

from pathlib import Path
import os, sys

os.chdir(Path(__file__).resolve().parent)
from dynamics import *


def residual(q, state):
    x, y, z = axes(q.ra.values, q.dec.values)
    d = calc(state, q.tdb.to_numpy(), q[["ox", "oy", "oz"]].to_numpy()) - x
    return np.c_[(d * y).sum(1), (d * z).sum(1)] * sec


def rms(x):
    return np.mean(norm(x) ** 2) ** 0.5


def run():
    p = pd.read_csv("arc.csv", float_precision="round_trip")
    d = pd.read_csv("photometry.csv")
    assert set(p[p.site == "W84"].key) == set(d[d.use].key)
    assert len(p) == p.site.eq("X05").sum() + int(d.use.sum())
    assert p.tdb.min() > 61200 + lo * step + 1 and p.tdb.max() < 61200 + hi * step
    st = seeds()
    cat = []
    bydate = []
    stats = []
    weights = []
    for name, q in p.groupby("name"):
        start = st[name]
        later = q.site.eq("X05")
        old = q[~later]

        def noise(d, k=1):
            return np.where(
                d.site == "W84",
                0.13 * k * np.sqrt(d.groupby("date").date.transform("size")),
                0.13,
            )

        x, r, j = fit(q, start, sig=noise(q))
        assert abs(r - residual(q, x)).max() < 1e-5
        cat.append(
            dict(name=name, **dict(zip("x y z vx vy vz".split(), x)), **elements(x))
        )
        for date, part in old.groupby("date"):
            remain = q[q.date != date]
            st1, _, _ = fit(remain, start, sig=noise(remain))
            delta = residual(part, st1)
            for row, (e, n), fitres in zip(part.itertuples(), delta, residual(part, x)):
                bydate.append(
                    dict(
                        name=name,
                        date=date,
                        key=row.key,
                        omit_e=e,
                        omit_n=n,
                        miss=np.hypot(e, n),
                        fit_e=fitres[0],
                        fit_n=fitres[1],
                    )
                )
        block = q.date.str[:4].astype(int) <= (
            2016 if name == "2026DC93" else int(q.date.min()[:4])
        )
        rem = q[~block]
        backward = fit(rem, start, sig=noise(rem))[0]
        early = fit(old, start, sig=noise(old))[0]
        for k in [0.5, 1, 2]:
            state, _, _ = fit(q, start, sig=noise(q, k))
            weights.append(
                dict(
                    name=name,
                    relative_sigma=k,
                    rms=rms(residual(q, state)),
                    **elements(state)
                )
            )
        stats.append(
            dict(
                name=name,
                n_mpc=int(later.sum()),
                n_decam=len(old),
                n_dates=old.date.nunique(),
                first=q.date.min(),
                last=q.date.max(),
                original_days=np.ptp(q[later].mjd.to_numpy()),
                years=np.ptp(q.mjd.to_numpy()) / 365.25,
                full=rms(r),
                new=rms(r[~later]),
                oldest_block=rms(residual(q[block], backward)),
                predict_rubin=rms(residual(q[later], early)),
            )
        )
    return {
        k: pd.DataFrame(v)
        for k, v in [
            ("catalog", cat),
            ("omissions", bydate),
            ("summary", stats),
            ("weights", weights),
        ]
    }


if __name__ == "__main__":
    data = run()
    for k, t in data.items():
        if "--write" in sys.argv:
            t.to_csv(k + ".csv", index=False, float_format="%.13g")
        else:
            b = pd.read_csv(k + ".csv")
            for c in t:
                if t[c].dtype.kind in "if":
                    np.testing.assert_allclose(b[c], t[c], atol=0.003, rtol=0.0001)
                else:
                    assert t[c].equals(b[c])
    print(data["summary"].round(4).to_string(index=False))
    print(data["omissions"].groupby("name").miss.max().round(3))
    if "--write" not in sys.argv:
        from controls import replay

        replay()
