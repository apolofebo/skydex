"""Perturb the reported astrometry with identical noise for shared observations."""

import sim
import dynamics as D
import numpy as np, pandas as pd


def realizations(n):
    a = pd.read_csv("arc.csv").query("name=='2026DC93'").copy()
    x = (
        pd.read_csv("catalog.csv")
        .query("name=='2026DC93'")
        .iloc[0, 1:7]
        .to_numpy(float)
    )
    assert len(a) == 22 and a.date[a.site == "W84"].nunique() == 6
    result = []
    rng = np.random.default_rng(2684799)
    for j in range(n):
        b = a.copy()
        de, dn = rng.normal(0, 0.13, (2, len(b))) / 3600
        b.ra += de / np.cos(np.radians(b.dec))
        b.dec += dn
        for source, c in [("X05", b[b.site == "X05"]), ("both", b)]:
            s, r, _ = D.fit(c, x, sig=0.13)
            result.append([source, "draw%02d" % j, 4, 1, *sim.ecliptic(s)])
    return pd.DataFrame(result, columns="name mode p q x y z vx vy vz".split())


sim.initial = realizations
sim.run(0.5, 64, 500000, 50)
