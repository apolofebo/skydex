"""Delete one Gaia observing block at a time across the fitted channels."""

import models
from check import *


def deletion():
    bright = best(data("solutions").query('label=="joint"')).loc[0.5]
    moving = best(data("moving")).loc[0.13]
    ts = np.sort(np.r_[a.t.values, gs.t.values, data("gaia_g").t.values])
    groups = np.cumsum(np.diff(ts, prepend=0) > 3.0)
    rows = []
    for k in np.unique(groups):
        t = ts[groups == k]
        drop = (t.min() - 0.1, t.max() + 0.1)
        ast = make_ast(mask=~a.t.between(*drop).values)
        models.phot = make_phot(drop=drop)
        keep = ~gs.t.between(*drop)
        M = np.zeros_like(B)
        M[:, keep] = basis(gs[keep], gs.net.values[keep])
        opts = dict(ast=ast, mat=M, ref=M @ gs.net.values)
        p, vals = solver(bright[ALL].to_numpy(), 0.5, **opts)
        r = pd.Series(p.x, index=ALL)
        q, x = runalt(moving[LC].to_numpy(), 0.13, -1, **opts)
        u = pd.Series(q.x, index=EXTRA)
        mass = r.theta / (8.144 * np.hypot(r.pn, r.pe))
        x1 = np.linalg.norm(separation(r, "lens")[2])
        x2 = np.linalg.norm(separation(u, "moving")[2])
        rows.append([*drop, len(t), vals[7], x[0], x[0] - vals[7], r.theta, r.ps, mass, x1, x2])
    models.phot = make_phot()
    return pd.DataFrame(
        rows, columns="start end times lens moving difference theta ps mass lens_mas moving_mas".split()
    )


if __name__ == "__main__":
    q = deletion()
    q.to_csv(ROOT / "deletions.csv", index=False)
    print(q.describe().round(3).T)
