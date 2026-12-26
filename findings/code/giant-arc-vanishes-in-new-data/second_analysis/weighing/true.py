# the true places, opened only after the choice of the estimator
import numpy as np
from place import *
from choose import load, table, K
from vol import CLAIM

if __name__ == "__main__":
    d = load()
    D, ok, share = table(d)
    res = {}
    for i, v in enumerate(VOL):
        R = G @ Tm[v]["R"]
        num, nrm, cov, g, gn = look(R, [v])
        x = num[0] / nrm[0][:, None]
        res[v] = x
        N = np.array([float(Tm[v]["N_" + f]) for f in FIL])
        c = G @ Tm[v]["c"]
        print(
            f"\n{v}  claimed {CLAIM[v]:.2f}  centre l {np.degrees(np.arctan2(c[1],c[0]))%360:.1f} b {np.degrees(np.arcsin(c[2])):.1f}  unmasked share of the signal {nrm[0][0]/N[0]:.3f}, of the filter power {cov[0][0]:.3f}, galaxies' {gn[0][0]/N[0]:.3f}"
        )
        for j, f in enumerate(FIL):
            k = ok[:, i, j]
            sd = D[k, i, j].std(0, ddof=1)
            mu = D[k, i, j].mean(0)
            print(f"  {f:8s}" + "  ".join(f"{K[m]} {x[j,m]:+.3f}+-{sd[m]:.3f}" for m in range(6)))
            if f in ("MF8", "MF15"):
                y = D[k, i, j]
                r = lambda a, b: (x[j, a] - x[j, b], (y[:, a] - y[:, b]).std(ddof=1))
                print(
                    "      PR4-PR3 %+.3f (scatter %.3f)   TT-PP %+.3f (scatter %.3f)  rank among random places: share above %.4f"
                    % (*r(0, 1), *r(2, 3), np.mean(y[:, 0] - mu[0] >= x[j, 0]))
                )
    np.savez(O + "true.npz", **{k.replace(" ", "_"): v for k, v in res.items()})
