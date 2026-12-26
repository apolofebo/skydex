from match import *
from itertools import combinations


def run(g, y, report=True):
    a = annotate(g, y)
    a["gamma"] = a.center_of_mass_velocity
    print(
        "Visits",
        len(a),
        a.source_id.nunique(),
        a.groupby("SBn").source_id.nunique().to_dict(),
    )
    a = a[
        (a.SBn == 2)
        & (a.e_RVel1 > 0)
        & (a.e_RVel2 > 0)
        & (a.e_RVel1 <= 10)
        & (a.e_RVel2 <= 10)
        & ((a.rv - a.rv2).abs() > 20)
    ].copy()
    a = a[(a.rv - a.gamma) * (a.rv2 - a.gamma) < 0]
    print("resolved pairs of lines in", len(a), a.source_id.nunique())
    rows = []
    for sid, t in a.groupby("source_id"):
        for x, z in combinations(t.sort_values("mjd").itertuples(), 2):
            if (z.mjd - x.mjd) < 1:
                continue
            d1 = abs(x.rv - z.rv)
            d2 = abs(x.rv2 - z.rv2)
            vals = []
            for v, w, d in [(x.e_RVel1, z.e_RVel1, d1), (x.e_RVel2, z.e_RVel2, d2)]:
                s = np.sqrt(v * v + w * w + 4 * x.semi_amplitude_primary_error**2)
                vals.append(
                    [
                        (d - 2 * x.K) / s,
                        (d - 2 * x.K) / (v + w + 2 * x.semi_amplitude_primary_error),
                        d / (2 * x.K),
                    ]
                )
            s1 = (x.rv - x.gamma) * (z.rv - z.gamma) < 0
            s2 = (x.pred - x.gamma) * (z.pred - z.gamma) < 0
            sign = (x.pred - x.gamma) * (x.rv - x.gamma) > 0
            h = abs(z.pred - x.pred) / (2 * x.K)
            p = (d1 - d2) / (d1 + d2)
            rows.append(
                dict(
                    source_id=sid,
                    ID=x.ID,
                    m1=x.mjd,
                    m2=z.mjd,
                    xv=x.rv,
                    xw=x.rv2,
                    zv=z.rv,
                    zw=z.rv2,
                    xe=x.e_RVel1,
                    xwe=x.e_RVel2,
                    ze=z.e_RVel1,
                    zwe=z.e_RVel2,
                    K=x.K,
                    Kerr=x.semi_amplitude_primary_error,
                    gamma=x.gamma,
                    period=x.period,
                    mf=x.mf,
                    R=x.R,
                    Rmax=x.Rmax,
                    d1=d1,
                    d2=d2,
                    Z=min(c[0] for c in vals),
                    box=min(c[1] for c in vals),
                    fac=min(c[2] for c in vals),
                    flip=s1,
                    predflip=s2,
                    correct=sign,
                    h=h,
                    q=d1 / d2 if d2 > 0 else np.nan,
                    pa=x.pred,
                    pb=z.pred,
                    qW=x.qW,
                )
            )
    t = pd.DataFrame(rows)
    for label, z in [
        ("all", t),
        ("flip", t[t.flip]),
        ("timed", t[t.flip & t.predflip]),
        ("timed+primary", t[t.flip & t.predflip & t.correct]),
    ]:
        k = z.sort_values("Z", ascending=False).drop_duplicates("source_id")
        print(
            label,
            len(z),
            len(k),
            "fac median",
            k.fac.median(),
            "z > 0,2,3,4,5,6",
            [(k.Z > i).sum().item() for i in [0, 2, 3, 4, 5, 6]],
            "box>3",
            (k.box > 3).sum(),
        )
    if report:
        t.to_csv("pairs.csv", index=False)
        k.to_csv("best.csv", index=False)
        print(
            k[
                [
                    "source_id",
                    "ID",
                    "period",
                    "K",
                    "Kerr",
                    "pa",
                    "pb",
                    "xv",
                    "zv",
                    "xw",
                    "zw",
                    "Z",
                    "box",
                    "fac",
                    "R",
                    "Rmax",
                    "mf",
                    "q",
                    "qW",
                ]
            ]
            .round(3)
            .head(18)
            .to_string(index=False)
        )
    return t, k


if __name__ == "__main__":
    t, k = run(pd.read_csv("parents.csv"), pd.read_csv("apo1_match.csv"))
