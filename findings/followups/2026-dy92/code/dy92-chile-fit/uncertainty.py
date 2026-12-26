"""Test alternate initial conditions and perturb the five DECam positions before refitting."""

from fitting import *
from orbit import c0, e, n, sec


def initial(Y, d1, d2):
    # A trial range at a 2014 exposure and the direct 2024 position.
    # Use only the two Chilean directions for this starting guess.
    j = np.flatnonzero(q.label.eq("c4d_140304_063112"))[0]
    k = np.flatnonzero(q.label.eq("raw240319"))[0]
    u = c0[j] + (e[j] * Y[-4, 0] + n[j] * Y[-4, 1]) / sec
    x1 = z["observer"][j] + u * d1
    x2 = z["observer"][k] + c0[k] * d2
    t1 = q.time[j] - d1 / 173.14463267
    t2 = q.time[k] - d2 / 173.14463267
    accel = -sum(z["gm"]) * x2 / np.linalg.norm(x2) ** 3
    velocity = (x2 - x1) / (t2 - t1) + 0.5 * accel * (t2 - t1)
    return np.r_[x2 - velocity * t2 + 0.5 * accel * t2 * t2, velocity - accel * t2]


def run(table, peaks, write=False):
    H, Y, l = observations(table, peaks, "primary")
    model = "2014 2017 2022 2024"
    rows = []
    nom = solve(H, Y, l, model)
    for d1 in (25.0, 30.0, 35.0, 40.0, 45.0, 50.0, 55.0, 60.0):
        for delta in (-3.0, 0.0, 3.0):
            S, U, sig, r, k, _ = solve(H, Y, l, model, seed=initial(Y, d1, d1 + delta))
            miss = rms(r[l == "2026"])
            rows.append([d1, d1 + delta, U["a"], rms(r[k]), miss, rms((r - nom[3])[l == "2026"])])
    d = pd.DataFrame(rows, columns="distance14 distance24 a fit test difference".split())
    print(d.round(6).to_string(index=False))
    writeorcheck(d, "starts", write)
    rng = np.random.default_rng(3425)
    rows = []
    for m in range(256):
        yy = Y.copy()
        yy[nom[4]] += rng.normal(0, 0.20, (5, 2))
        S, U, sig, r, k, _ = solve(H, yy, l, model)
        v = r[l == "2026"] - nom[3][l == "2026"]
        rows.append([m, U["a"], rms(r[k]), *v.mean(0), rms(v), rms(r[l == "2026"])])
    d = pd.DataFrame(rows, columns="trial a fit de dn spread rms26".split())
    print("rms of displacement", np.sqrt((d.spread**2).mean()))
    print(d[["a", "de", "dn", "spread", "rms26"]].describe().round(4))
    writeorcheck(d, "perturbations", write)


if __name__ == "__main__":
    run(pd.read_csv("measures.csv"), pd.read_csv("peaks.csv"), True)
