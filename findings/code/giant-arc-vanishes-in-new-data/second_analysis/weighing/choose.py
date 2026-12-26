# random places only: scatter, mean, coverage of every estimator; choice rule written down before any true place is opened
import os
import numpy as np, glob
from place import VOL, FIL, Tm

O = os.environ["ARC_WORK"] + "/second_weighing/"
K = ["pr4mv", "pr3mv", "pr4tt", "pr4pp", "pr4mvdm", "pr3mvdm"]


def load():
    f = [np.load(O + f"rand_{s}.npz") for s in (1, 2, 3, 4, 5, 6, 7, 8) if glob.glob(O + f"rand_{s}.npz")]
    return {k: np.concatenate([q[k] for q in f]) for k in f[0].files}


def table(d, cmin=0.8):
    """delta[place,vol,fil,map], ok[place,vol,fil]"""
    N = np.array([[float(Tm[v]["N_" + f]) for f in FIL] for v in VOL]) / (12 * 512**2 / (4 * np.pi)) * (12 * 512**2 / (4 * np.pi))
    share = d["nrm"] / N[None]
    ok = (share > cmin) & (d["cov"] > cmin) & (share < 1.2)
    return d["num"] / d["nrm"][..., None], ok, share


if __name__ == "__main__":
    d = load()
    D, ok, share = table(d)
    print("places", len(D))
    w = {"Giant Arc": 1.30, "Huge-LQG": 1.12, "U1.28": 0.83, "U1.11": 0.55, "Big Ring": 0.75, "Giant Ring": 0.40}
    for i, v in enumerate(VOL):
        for j, f in enumerate(FIL):
            k = ok[:, i, j]
            x = D[k, i, j]
            g = float(Tm[v]["sig_" + f])
            mad = 1.4826 * np.median(abs(x - np.median(x, 0)), 0)
            c = share[k, i, j].mean()
            kur = ((x[:, 0] - x[:, 0].mean()) ** 4).mean() / x[:, 0].var() ** 2 - 3
            print(
                f"{v:11s} {f:8s} n {k.sum():4d}  gauss {g:.3f} | "
                + "  ".join(f"{K[m]} {x[:,m].mean():+.3f} sd {x[:,m].std(ddof=1):.3f}" for m in range(6))
                + f" | robust {mad[0]:.3f} kurt {kur:+.2f} beyond2sd {np.mean(abs(x[:,0]-x[:,0].mean())>2*x[:,0].std()):.3f}"
            )
    # rule: smallest scatter of the claims-weighted mean, PR4 MV, among estimators with scatter < 1.2 x Gaussian and mean within 3 standard errors (places are correlated) of zero
    print("score = sum over volumes of (claim/scatter)^2, the larger the better")
    for j, f in enumerate(FIL):
        print(f, "%.1f" % sum((w[v] / D[ok[:, i, j], i, j, 0].std()) ** 2 for i, v in enumerate(VOL)))
