"""Replay from compact SN likelihoods, the 13 BAO distances and projected chain samples."""

from model import ROOT, data, solve, dist, z, np, pd, la
import sys
from pathlib import Path
from scipy.special import ndtr
from scipy.optimize import brentq


def matrices(root):
    table = pd.read_csv(root / "basis.csv")
    for name, d in table.groupby("sample", sort=False):
        M = np.zeros((len(z) + 1, len(z) + 1))
        M[d.i, d.j] = d.value
        yield name, M, int(d.n.iloc[0])


def diagnostic(M, p0, p1):
    a, b = [M @ np.r_[1, -5 * np.log10(dist(z, p))] for p in [p0, p1]]
    q = a - b
    return [a @ a, b @ b, b @ b - a @ a, (q @ a) / (q @ q), 1 / la.norm(q)]


def run(root, output=None):
    A = data(root)
    mats = list(matrices(root))
    p0, p1 = [solve(mats[i][1], A)[3] for i in [1, 0]]
    rows = []
    models = []
    for name, M, n in mats:
        vals = diagnostic(M, p0, p1)
        rows.append([name, n, *vals])
        if name in ["one_offset", "drift"]:
            continue
        for k in (
            [3, 4, 5] if name in ["D_DES", "D_all", "test", "combined", "DES"] else [4]
        ):
            h, e, c, p, *_ = solve(M, A, k)
            models.append([name, k, h, e, c])
    frame = pd.DataFrame(
        rows,
        columns=["sample", "n", "chi2_full", "chi2_des", "delta", "alpha", "sigma"],
    ).set_index("sample")
    annual = pd.DataFrame(models, columns=["sample", "degree", "H0", "se", "chi2"])
    print(frame.round(4).to_string())
    print(annual.round(4).to_string(index=False))
    r = frame.loc["test"]
    assert r.n == 431 and np.isclose(r.delta, 16.25, atol=0.015)
    assert np.isclose(
        annual.query("sample=='test' and degree==4").H0.iloc[0], 69.69, atol=0.01
    )
    # Probability of a contrast at least this low for an independent draw
    # with Gaussian errors and each externally sampled distance curve.
    chains = pd.read_csv(root / "draws.csv")
    for key, c in chains.groupby("sample"):
        assert len(c) == 8000
        for a in [c.alpha] + ([c.alpha[c.divergent == 0]] if c.divergent.any() else []):
            u = ndtr((r.alpha - a.to_numpy()) / r.sigma)
            print(
                key,
                len(a),
                "projected mean, SD, lower tail, tail by quarter",
                a.mean(),
                a.std(),
                u.mean(),
                [b.mean() for b in np.array_split(u, 4)],
            )
    s = pd.read_csv(root / "sample.csv")
    assert len(s) == 431 and np.min(s.zHD) > 0.08704 and np.max(s.PKMJD) < 56400
    assert np.max(np.abs(s.groupby("IDSURVEY").weight.sum())) < 1.0e-7
    assert abs((s.weight @ s.residual) - r.alpha) < 1e-6
    # Selection-dependent stress test. Allow a grey shift in all test rows
    # below the redshift at which the shape discrimination largely disappears.
    leaveout = r.delta - s.delta_loss
    print("leave-one-out delta chi2 range", leaveout.min(), leaveout.max())
    print(
        "linear alpha change per mag per unit foreground reddening", s.weight @ s.MWEBV
    )
    assert leaveout.min() > 0
    low = s[s.zHD < 0.15]
    w = low.weight.sum()
    print(
        "below z=0.15, number and response per mag",
        len(low),
        w,
        low.groupby("IDSURVEY").weight.sum().to_dict(),
    )
    print("mag shift making the fixed profiles equal", (0.50 - r.alpha) / w)
    print("mag shift to DES-only central shape", (1.0 - r.alpha) / w)
    alpha = chains[chains["sample"] == "des_only"].alpha.values
    prob = lambda tau: ndtr((r.alpha - alpha) / np.hypot(r.sigma, w * tau)).mean()
    for tau in [0.0, 0.01, 0.02, 0.03, 0.05]:
        print("added step sigma and predictive tail", tau, prob(tau))
    print("step sigma making lower tail 5%", brentq(lambda t: prob(t) - 0.05, 0, 0.3))
    if output is not None:
        output.mkdir(exist_ok=True, parents=True)
        frame.to_csv(output / "comparison.csv", float_format="%.9g")
        annual.to_csv(output / "fits.csv", index=False, float_format="%.9g")
    return frame, annual


if __name__ == "__main__":
    run(
        Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT,
        Path(sys.argv[2]) if len(sys.argv) > 2 else None,
    )
