"""Regenerate fitted tables. Full runs take several minutes."""

from models import *
from itertools import product
from scipy.optimize import least_squares

GRID = [0.13, 0.20, 0.25, 0.30, 0.35, 0.40, 0.45, 0.50, 0.55, 0.60, 0.65, 0.70, 0.75, 0.80, 0.89, 0.95]
LC = ["t0", "te", "u0", "pn", "pe", "g0", "zg0", "fg", "zi0", "fi", "zr0", "fr"]
ALL = LC + ["theta", "ps"]
EXTRA = LC + ["x", "y", "vx", "vy", "pblend"]


def seeds(fs, s):
    p0 = [3518.2, 78.3, 0.64 * s, 0, 0, 1.0]
    bounds = (
        [3438.2, 20, 0.02 if s > 0 else -2, -1, -1, 0.6],
        [3598.2, 450, 2 if s > 0 else -0.02, 1, 1, 1.4],
    )
    for _, z in pd.read_csv(ROOT / "ztf.csv").groupby("filtercode"):
        m = z.mag.median()
        p0.extend([m, 0.88])
        bounds[0].extend([m - 0.5, 0.01])
        bounds[1].extend([m + 0.5, 1.3])
    r = least_squares(phot, p0, bounds=bounds, args=(fs,)).x
    p0 = np.r_[r, 2.0, 0.1]
    yield p0
    for te, pn, pe in [
        (100, 0.12, 0.01),
        (270, 0.22, 0.10),
        (550, -0.1, -0.1),
        (800, 0.3, 0.05),
        (120, -0.02, -0.05),
    ]:
        p = p0.copy()
        p[[1, 3, 4]] = te, pn, pe
        yield p


def result(sol, nums, label, fs):
    p = sol.x
    return dict(
        label=label,
        fs=fs,
        sign=np.sign(p[2]),
        ph=nums[4],
        al=nums[5],
        img=nums[6],
        score=nums[7],
        B0=nums[8],
        Bs=nums[9],
        Bc=nums[10],
        **dict(zip(ALL, p)),
        nfev=sol.nfev,
    )


def fit_models():
    rows = []
    for fs, s in product(GRID, [-1, 1]):
        starts = list(seeds(fs, s))
        for label, w in [("blind", 0), ("joint", 1)]:
            fits = [solver(p, fs, sw=w) for p in starts]
            sol, nums = min(fits, key=lambda z: z[0].cost)
            rows.append(result(sol, nums, label, fs))
    return pd.DataFrame(rows)


def moving(t):
    out = []
    for fs, u in t.groupby("fs"):
        fits = [runalt(p, fs, s) for p, s in product(u[LC].to_numpy(), [-1, 1])]
        sol, z = min(fits, key=lambda x: x[0].cost)
        out.append(
            dict(
                fs=fs,
                score=z[0],
                ph=z[1],
                al=z[2],
                img=z[3],
                B0=z[4],
                Bs=z[5],
                Bc=z[6],
                **dict(zip(EXTRA, sol.x)),
            )
        )
    return pd.DataFrame(out)


def stress(t):
    rows = []
    tests = dict(
        clean=dict(ast=make_ast("clean")),
        drift=dict(ast=make_ast("drift")),
        five=dict(ast=make_ast("5p")),
        minus=dict(bias=-0.05),
        plus=dict(bias=0.05),
        weak=dict(sw=0.5),
        low_response=dict(k=1.0),
        high_response=dict(k=1.5),
        half_ztf=dict(ground=0.5),
        source_floor=dict(lo_source=0.08),
        no_parallax_floor=dict(lo_source=-5.0),
    )
    for label, settings in tests.items():
        for fs, u in t.groupby("fs"):
            if fs not in [0.13, 0.35, 0.50, 0.65, 0.89]:
                continue
            fits = [solver(p, fs, **settings) for p in u[ALL].to_numpy()]
            sol, nums = min(fits, key=lambda z: z[0].cost)
            rows.append(result(sol, nums, label, fs))
        print("done", label, flush=True)
    return pd.DataFrame(rows)


if __name__ == "__main__":
    import sys

    f = ROOT / "solutions.csv"
    if "--full" in sys.argv:
        fit_models().to_csv(f, index=False)
    t = pd.read_csv(f)
    moving(t).to_csv(ROOT / "moving.csv", index=False)
    stress(t).to_csv(ROOT / "stress.csv", index=False)
