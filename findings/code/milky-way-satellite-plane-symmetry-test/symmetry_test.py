"""Fair-coin test for satellite planes. Reads satellite_poles.csv (unit positions and orbital poles, Galactocentric).

For each satellite the pole and its mirror (climbing or descending) are equally likely under the null.
T: log likelihood ratio, maximised over 600 trial plane poles (all 512 states of nine satellites are listed).
U: likelihood averaged over the trial poles (50,000 random states of 25 satellites, seed 5139, 1000 trial poles).
Needs numpy. Runs in a few seconds."""
import csv, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
Z, KAPPA = np.array([0, 0, 1.0]), 10.0
ROWS = list(csv.DictReader(open(os.path.join(HERE, "satellite_poles.csv"), encoding="utf-8")))

def sphere(n):
    i = np.arange(n) + 0.5
    z, ph = 1 - 2 * i / n, np.pi * (1 + 5 ** 0.5) * i
    return np.stack([np.sqrt(1 - z * z) * np.cos(ph), np.sqrt(1 - z * z) * np.sin(ph), z], 1)

def g(c):
    return 0.5 + KAPPA * np.exp(KAPPA * (c - 1)) / (1 - np.exp(-2 * KAPPA))

def load(sample, motions):
    s = [r for r in ROWS if r["sample"] == sample and r["motions"] == motions]
    f = lambda a: np.array([[float(r[k]) for k in a] for r in s])
    return f(("x", "y", "z")), f(("pole_x", "pole_y", "pole_z"))

def pvalues(r, pole, states, trial):
    e = Z - (r @ Z)[:, None] * r
    e /= np.linalg.norm(e, axis=1, keepdims=True)
    mirror = 2 * (pole * e).sum(1, keepdims=True) * e - pole
    a, b = np.log(g(pole @ trial.T)), np.log(g(mirror @ trial.T))
    mean = np.log((np.exp(a) + np.exp(b)) / 2).sum(0)
    T, U = [], []
    for k in range(0, len(states), 5000):
        w = a.sum(0) + states[k:k + 5000] @ (b - a)
        T.append((w - mean).max(1))
        top = w.max(1)
        U.append(top + np.log(np.exp(w - top[:, None]).mean(1)))
    T, U = np.concatenate(T), np.concatenate(U)
    return [(s >= s[0] - 1e-6).mean() for s in (T, U)]

for motions in ("Bennet2024", "Gaia_Pace2022", "LeoII_Piatek2016"):
    r, p = load("classical", motions)
    states = ((np.arange(2 ** len(r))[:, None] >> np.arange(len(r))) & 1).astype(float)
    t, u = pvalues(r, p, states, sphere(600))
    print(f"nine classical, {motions}: p(T) = {t:.3f}, p(U) = {u:.3f}")
r, p = load("faint", "LVDB_v1.1.3")
states = np.vstack([np.zeros(len(r)), np.random.default_rng(5139).integers(0, 2, (50000, len(r)))])
print(f"{len(r)} fainter: p(U) = {pvalues(r, p, states, sphere(1000))[1]:.3f}")
