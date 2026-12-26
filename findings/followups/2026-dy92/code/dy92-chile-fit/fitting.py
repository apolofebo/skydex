"""Fit one averaged tangent-plane constraint per stack, not one position per exposure."""

from orbit import np, pd, q, z, res, elements
from stacks import writeorcheck


def rms(a):
    return np.sqrt(np.mean(np.sum(a**2, axis=1)))


def observations(table, peaks, method):
    rows = []
    obs = []
    labels = []
    eye = np.eye(len(q))
    for i, y in enumerate(q.iloc[: 25 if method.startswith("redo") else 28].itertuples()):
        rows.append(eye[i])
        obs.append([0, 0])
        labels.append(
            {
                "H359706": "2016",
                "H360027": "2019",
                "DY92": "2026",
                "raw170323": "2017",
                "raw170324": "2017",
                "raw240319": "2024",
            }[y.label]
        )
    if method.startswith("redo"):
        vr = pd.read_csv("reduction_vr.csv")
        for i, y in q[q.label.str.startswith("vr_")].iterrows():
            if method != "redo5" and y.label in ["vr_c4d_170323_052704", "vr_c4d_240318_071259"]:
                continue
            data = vr[
                (vr.key == y.label[3:])
                & (vr["mode"] == ("direct" if method == "redoraw" else "projected"))
            ].iloc[0]
            rows.append(eye[i])
            obs.append([data.east, data.north])
            labels.append("20" + y.label[7:9])
    pos = np.flatnonzero(q.label.str.startswith("c4d_"))
    for name, target in [
        ("full", "2014"),
        ("joint25", "2022"),
        ("joint22", "N540"),
        ("joint17", "April"),
    ]:
        mode = "direct" if method == "direct" or target == "April" else "sub"
        p = peaks[(peaks["mode"] == mode) & (peaks.subset == name)].iloc[0]
        if method.startswith("omit") and target == "2014":
            p = pd.read_csv("remove14.csv").query("omit==" + method[4:]).iloc[0]
        h = table[(table["mode"] == mode) & (table.idx < 17)]
        idx = h.idx.values.copy()
        wt = h.weight.values**2
        if method.startswith("omit") and target == "2014":
            d = pd.read_csv("remove14_weights.csv").query("omit==" + method[4:])
            idx = d.idx.values
            wt = d.weight.values**2
        if target != "2014":
            idx = {
                "2022": np.arange(25, 29),
                "N540": np.arange(22, 25),
                "April": np.arange(17, 22),
            }[target]
            wt = np.ones(len(idx))
        if method == "uniform":
            wt = np.ones(len(idx))
        if method.startswith("exclude") and target == "2022":
            jj = int(method[7:])
            wt[jj] = 0.0
            # Offsets must refer to the center of the original four exposures.
            # Use the tabulated coefficients for this exact three-image template.
            p = pd.read_csv("remove22.csv").iloc[jj]
        rows.append(np.average(eye[pos[idx]], axis=0, weights=wt))
        obs.append([p.robust_e, p.robust_n] if method == "clipped" else [p.east, p.north])
        labels.append(target)
    return np.array(rows), np.array(obs), np.array(labels)


def solve(H, Y, names, used, err=0.20, shared=0.0, seed=None):
    take = np.isin(names, used.split())
    times = H @ q.mjd.values

    def residual(s):
        return H @ res(s) - Y

    sigma = np.where(names == "2026", 0.10, np.where(np.isin(names, ["2014", "2022"]), err, 0.20))
    same = np.equal.outer(np.floor(times[take]), np.floor(times[take]))
    L = np.linalg.cholesky(np.diag(sigma[take] ** 2) + shared**2 * same)

    def f(s):
        return np.linalg.solve(L, residual(s)[take]).ravel()

    S = z["seed"].copy() if seed is None else seed.copy()
    E = np.diag([1e-6] * 3 + [2e-10] * 3)
    for k in range(16):
        J = np.stack([(f(S + b) - f(S - b)) / 2 for b in E], axis=1)
        delta = E @ np.linalg.lstsq(J, -f(S), rcond=1e-12)[0]
        S += delta
        if np.linalg.norm(delta[:3]) < 1e-8:
            break
    U = elements(S)
    grad = np.array([(elements(S + b)["a"] - elements(S - b)["a"]) / 2 for b in E])
    error = np.linalg.norm(grad @ np.linalg.pinv(J))
    raw = res(S)
    r = residual(S)
    trail = []
    for j in [-4, -3]:
        m = raw[H[j] > 0]
        trail.append(np.linalg.norm(m - m.mean(0), axis=1).max())
    return S, U, error, r, take, trail


def run(table, peaks, write=False):
    rows = []
    vec = []
    fields = ["2014", "2016", "2017", "2019", "2022", "2024", "2026", "N540", "April"]
    models = [
        "2026",
        "2016 2019 2026",
        "2017 2024 2026",
        "2014 2026",
        "2022 2026",
        "2014 2022 2026",
        "2014 2017 2022 2024",
        "2016 2017 2019 2024 2026",
        "2014 2016 2017 2019 2022 2024 2026",
    ]
    for meth in [
        "primary",
        "clipped",
        "uniform",
        "direct",
        "omit1",
        "omit3",
        "omit4",
        "omit5",
        "redo3",
        "redo5",
        "redoraw",
        "exclude0",
        "exclude1",
        "exclude2",
        "exclude3",
    ]:
        H, Y, labels = observations(table, peaks, meth)
        for model in (
            models + ["2014 2017 2022", "2017 2022 2024", "2014 2017 2024", "2014 2022 2024"]
            if meth == "primary"
            else [models[5], models[6], models[-1]]
        ):
            for err, shared in (
                [(0.20, 0.0), (0.10, 0.0), (0.35, 0.0), (0.20, 0.10), (0.35, 0.20)]
                if meth == "primary"
                else [(0.20, 0.0)]
            ):
                S, U, error, r, take, trail = solve(H, Y, labels, model, err, shared)
                rows.append(
                    [
                        meth,
                        model,
                        err,
                        shared,
                        *[rms(r[labels == k]) for k in fields],
                        rms(r[take]),
                        *trail,
                        *U.values(),
                        error,
                    ]
                )
                if meth == "primary" and err == 0.20 and not shared:
                    for i, (a, b) in enumerate(r):
                        vec.append([model, labels[i], (H @ q.mjd.values)[i], take[i], a, b])
    d = pd.DataFrame(
        rows,
        columns=[
            "method",
            "used",
            "stack_error",
            "shared",
            *fields,
            "fit",
            "drift14",
            "drift22",
            *U,
            "sigma_a",
        ],
    )
    v = pd.DataFrame(vec, columns=["used", "year", "mjd", "in_fit", "east", "north"])
    print(
        d[(d.shared == 0) & (d.stack_error == 0.20)]
        .drop(columns=["stack_error", "shared", "r", "M0", "n", "node", "peri", "e", "q", "i"])
        .round(4)
        .to_string(index=False)
    )
    return writeorcheck(d, "fits", write), writeorcheck(v, "comparisons", write)


if __name__ == "__main__":
    run(pd.read_csv("measures.csv"), pd.read_csv("peaks.csv"), True)
