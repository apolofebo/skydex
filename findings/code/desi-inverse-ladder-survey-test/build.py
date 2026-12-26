from model import ROOT, data, solve, compress, la, np, pd, Path, w, g, dist, z
import sys


def load(root, unite):
    name = "Unite_COSMO_HD.txt" if unite else "DES-Dovekie_HD.csv"
    d = pd.read_csv(root / name, comment="#", sep=r"\s+", dtype={"CID": str})
    m = np.load(root / ("Unite_COSMO_covtot_inv_000.npz" if unite else "STAT+SYS.npz"))
    n = int(m[m.files[0]].item())
    assert n == len(d)
    i, j = np.triu_indices(n)
    W = np.zeros((n, n))
    W[i, j] = W[j, i] = m[m.files[1]]
    S = la.cho_solve(la.cho_factor(W), np.eye(n))
    return d, S


import requests, hashlib, csv


def fetch(root, images=False):
    root.mkdir(parents=True, exist_ok=True)
    for row in csv.DictReader((ROOT / "sources.csv").open()):
        f = root / row["file"]
        if (f.suffix == ".jpg") != images:
            continue
        if not f.exists():
            r = requests.get(row["url"], timeout=180)
            r.raise_for_status()
            content = r.content
        else:
            content = f.read_bytes()
        if hashlib.sha256(content).hexdigest() != row["sha256"]:
            raise ValueError(f.name + " changed. Inspect before continuing.")
        if not f.exists():
            f.write_bytes(content)


def prepare(root, out):
    fetch(root)
    out.mkdir(exist_ok=True, parents=True)
    src, cd = load(root, False)
    good = src.MUERR < 1
    main = good & (src.IDSURVEY == 10)
    end = src.loc[good & ~main, "zHD"].max()
    assert end == 0.08704 and main.sum() == 1541 and good.sum() == 1738
    fits = {}
    rows = []

    def add(name, df, cov, subs, groups=None):
        d = df[subs]
        B = compress(
            d, cov[np.ix_(subs, subs)], d.IDSURVEY if groups is None else groups
        )
        fits[name] = B
        for a, b in zip(*np.triu_indices(len(B))):
            rows.append([name, len(d), a, b, B[a, b]])

    add("D_DES", src, cd, main)
    add("D_all", src, cd, good, np.ones(good.sum()))
    u, S = load(root, True)
    m = pd.read_csv(root / "Unite_COSMO_HD_Metadata.csv", dtype={"CID": str})
    for col in ("CID", "IDSURVEY", "zHD", "zHEL"):
        assert (m[col] == u[col]).all()
    des = u.IDSURVEY == 10
    pool = u.IDSURVEY.isin([1, 15])
    keep = pool & (u.zHD > end) & (m.PKMJD < 56400)
    assert keep.sum() == 431 and not u.CID[keep].isin(src.CID).any()
    assert m.PKMJD[des].min() > 56500
    # Exclude the full DES observing epoch. Confirm the four overlapping
    # events through sky positions and peak dates, independent of naming.
    a, b = np.deg2rad(m[["SN_RA", "SN_DEC"]].to_numpy().T)
    v = np.c_[np.cos(a) * np.cos(b), np.sin(a) * np.cos(b), np.sin(b)]
    from scipy.spatial import cKDTree

    angle, index = cKDTree(v[des]).query(v)
    same = (
        pool
        & (angle * 206265 < 5)
        & (abs(m.PKMJD - m.PKMJD[des].to_numpy()[index]) < 5)
    )
    assert same.sum() == 4 and not (keep & same).any()
    print(
        "original and retained counts",
        pool.sum(),
        keep.sum(),
        "overlaps rejected",
        m.CID[same].tolist(),
    )
    assert u.CID[keep].is_unique
    for n, mask in [
        ("DES", des),
        ("test", keep),
        ("SDSS", keep & (u.IDSURVEY == 1)),
        ("PS1", keep & (u.IDSURVEY == 15)),
        ("combined", keep | des),
        ("z10", keep & (u.zHD > 0.1)),
        ("z15", keep & (u.zHD > 0.15)),
        ("z20", keep & (u.zHD > 0.2)),
        ("earlier", keep & (m.PKMJD < 56000)),
        ("lowdust", keep & (m.MWEBV < 0.05)),
    ]:
        add(n, u, S, mask)
    add("one_offset", u, S, keep, np.ones(keep.sum()))
    # Free linear drift of distance modulus per unit redshift in each survey.
    groups = pd.get_dummies(u.IDSURVEY[keep]).to_numpy(float)
    drift = np.column_stack([groups, groups * u.zHD[keep].to_numpy()[:, None]])
    add("drift", u, S, keep, drift)
    pd.DataFrame(rows, columns=["sample", "n", "i", "j", "value"]).to_csv(
        out / "basis.csv", index=False, float_format="%.15g"
    )

    # Check that the compressed likelihood reproduces the uncompressed one.
    A = data(root)
    pars = [solve(fits[k], A)[3] for k in ("D_all", "D_DES")]
    q = u[keep]
    L = la.cholesky(S[np.ix_(keep, keep)], lower=True)
    yr = q.MU.values - 5 * np.log10((1 + q.zHEL.values) * q.zHD.values)

    def residual(p):
        return yr - 5 * np.log10(dist(q.zHD.values, p))

    def white(v):
        return la.solve_triangular(L, v, lower=True)

    for p in pars:
        r = white(residual(p))
        X = white(groups)
        r -= X @ la.lstsq(X, r)[0]
        small = fits["test"] @ np.r_[1, -5 * np.log10(dist(z, p))]
        assert abs(r @ r - small @ small) < 1e-6
    # Back-project the scalar shape contrast to the original 431 distances.
    delta = white(residual(pars[0]) - residual(pars[1]))
    delta -= X @ la.lstsq(X, delta)[0]
    weight = la.solve_triangular(L.T, delta, lower=False) / (delta @ delta)
    assert max(abs(weight @ groups)) < 1e-10
    record = m.loc[keep, ["CID", "IDSURVEY", "zHD", "PKMJD", "SN_RA", "SN_DEC"]].copy()
    record["weight"] = weight
    record["residual"] = residual(pars[0]) - 25
    # Exact leave-one-out decrements with both intercepts refitted.
    inverse = la.cho_solve((L, True), np.eye(len(L)))
    WG = inverse @ groups
    P = inverse - WG @ la.inv(groups.T @ WG) @ WG.T
    decrement = [(P @ residual(p)) ** 2 / P.diagonal() for p in pars]
    record["delta_loss"] = decrement[1] - decrement[0]
    record["MWEBV"] = m.loc[keep, "MWEBV"]
    for ix in [np.argmax(abs(record.delta_loss.to_numpy())), 0, 200]:
        select = np.ones(len(q), dtype=bool)
        select[ix] = False
        M = compress(
            q[select], S[np.ix_(keep, keep)][np.ix_(select, select)], q.IDSURVEY[select]
        )
        for p, loss in zip(pars, decrement):
            direct_residual = M @ np.r_[1, -5 * np.log10(dist(z, p))]
            assert (
                abs(
                    direct_residual @ direct_residual
                    + loss[ix]
                    - residual(p) @ P @ residual(p)
                )
                < 1e-5
            )
    record.to_csv(out / "sample.csv", index=False, float_format="%.12g")
    # Fit the per-survey linear drifts needed to accommodate each fixed shape.
    Y = white(drift)
    H = la.inv(Y.T @ Y)
    for p in pars:
        print(
            "drift coefficients and errors",
            (H @ Y.T @ white(residual(p)))[2:],
            np.sqrt(H.diagonal()[2:]),
        )

    # Survey-specific redshift bins. Use inverse diagonal weights only to
    # draw the points. Propagate all off-diagonal errors through the averages.
    outrows = []
    for sid in (1, 15):
        sel = (q.IDSURVEY == sid).to_numpy()
        iv = 1 / np.diag(S)[keep]
        bins = np.array_split(np.where(sel)[0][np.argsort(q.zHD.to_numpy()[sel])], 6)
        for ix in bins:
            a = np.zeros(len(q))
            a[ix] = iv[ix]
            a /= a.sum()
            zbar = a @ q.zHD.to_numpy()
            a -= (sel * iv) / (sel @ iv)
            outrows.append(
                [
                    sid,
                    len(ix),
                    zbar,
                    a @ residual(pars[0]),
                    a @ (residual(pars[0]) - residual(pars[1])),
                    la.norm(a @ L),
                ]
            )
    pd.DataFrame(
        outrows, columns=["survey", "n", "z", "measurement", "prediction", "se"]
    ).to_csv(out / "bins.csv", index=False, float_format="%.10g")
    for path in root.glob("desi_gaussian_bao_ALL_GCcomb_*.txt"):
        (out / path.name).write_bytes(path.read_bytes())
    chain(root, out, fits["test"], pars)


def chain(root, out, B, pars):
    # Marginalize prediction uncertainty over the published quartic chains.
    # A scalar data contrast is sufficient for the fixed-shape comparison.
    r0, r1 = [B @ np.r_[1, -5 * np.log10(dist(z, p))] for p in pars]
    q = r0 - r1
    contrast = q @ B[:, 1:] / (q @ q)
    rows = []
    for n in ["full", "des_only"]:
        c = np.load(root / f"A_{n}_cosmo_P4.npz")
        pars = c["C"].astype(float)
        y = np.zeros((len(pars), len(z)))
        t = z[:, None] * g
        powers = np.vstack([(t / (1 + t)).ravel() ** k for k in range(1, 5)])
        for idx in np.array_split(np.arange(len(pars)), 40):
            e = 1 + pars[idx] @ powers
            assert np.min(e) > 0
            y[idx] = 5 * np.log10((1 / e).reshape(len(idx), len(z), -1) @ w)
        predicted = (y @ contrast) - (B[:, 0] @ q - r0 @ q) / (q @ q)
        print(n, "H0", np.mean(c["H0"]), np.std(c["H0"]))
        rows.append(
            pd.DataFrame({"sample": n, "alpha": predicted, "divergent": c["diverging"]})
        )
    pd.concat(rows).to_csv(out / "draws.csv", index=False, float_format="%.8f")


if __name__ == "__main__":
    prepare(Path(sys.argv[1]), Path(sys.argv[2]))
