"""Superhump periods with errors, from the shipped TESS tables (needs numpy, scipy). Usage: python3 dn_period_search.py
A cubic spline with a knot every half day is fitted together with a wave of one or two harmonics whose height follows the light; errors from 150 sets with the residuals exchanged in blocks of one cycle."""
import csv, os
import numpy as np
from scipy.interpolate import BSpline
D = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(11)
def tess(n, sec): r = [x for x in csv.DictReader(open(os.path.join(D, n))) if int(x['sector']) == sec]; return np.array([float(x['btjd']) for x in r]), np.array([float(x['flux_e_s']) for x in r])
def spline(t, step): n = max(2, int(round((t[-1] - t[0]) / step))); k = np.r_[[t[0]] * 3, np.linspace(t[0], t[-1], n + 1), [t[-1] + 1e-9] * 3]; return BSpline.design_matrix(np.clip(t, t[0], t[-1]), k, 3).toarray()
def wave(t, L, P, nh): return np.column_stack([L * g(2 * np.pi * k * t * 24 / P) for k in range(1, nh + 1) for g in (np.cos, np.sin)])
def scan(t, y, Ps, B, nh):
    L = B @ np.linalg.lstsq(B, y, rcond=None)[0]; Q, _ = np.linalg.qr(B); z = y - Q @ (Q.T @ y); o = []
    for P in Ps: W = wave(t, L, P, nh); W = W - Q @ (Q.T @ W); r = z - W @ np.linalg.lstsq(W, z, rcond=None)[0]; o.append(r @ r)
    return np.array(o), z @ z
def period(name, sec, a, b, lo, hi, nh):
    t, y = tess(name, sec); m = (t > a) & (t < b); t, y = t[m], y[m]; B = spline(t, .5)
    for _ in range(3): r = y - B @ np.linalg.lstsq(B, y, rcond=None)[0]; k = abs(r) < 5 * 1.4826 * np.median(abs(r)); t, y, B = t[k], y[k], B[k]
    Ps = 1 / np.linspace(1 / hi, 1 / lo, 600); X, c0 = scan(t, y, Ps, B, nh); P = Ps[X.argmin()]; F = np.linspace(P * .997, P * 1.003, 121); P = F[scan(t, y, F, B, nh)[0].argmin()]
    H = np.column_stack([B, wave(t, B @ np.linalg.lstsq(B, y, rcond=None)[0], P, nh)]); c = np.linalg.lstsq(H, y, rcond=None)[0]; M = H @ c; r = y - M; q = np.floor((t - t[0]) / (P / 24)).astype(int); u = np.unique(q); s = []
    for _ in range(150):
        R = np.empty(len(t))
        for v in u: i = np.where(q == v)[0]; R[i] = np.resize(r[q == rng.choice(u)], len(i)) * rng.choice([-1, 1])
        G = np.linspace(P * .985, P * 1.015, 151); s.append(G[scan(t, M + R, G, B, nh)[0].argmin()])
    p = np.linspace(0, 1, 200); w = sum(c[-2 * nh + 2 * k] * np.cos(2 * np.pi * (k + 1) * p) + c[-2 * nh + 2 * k + 1] * np.sin(2 * np.pi * (k + 1) * p) for k in range(nh))
    print(f'{name[8:-4]}, sector {sec}, BTJD {a} to {b}: {P:.4f} +- {np.std(s):.4f} h, gain in chi2 {(c0 - r @ r) / (r @ r / len(t)):.0f}, full height {2.5 * np.log10((1 + w.max()) / (1 + w.min())):.2f} mag')
if __name__ == '__main__':
    for v in (('dn_tess_j023100.csv', 94, 3862.4, 3864.6, 2.1, 2.7, 2), ('dn_tess_j023100.csv', 94, 3864.6, 3867.9, 2.1, 2.7, 2), ('dn_tess_j054712.csv', 6, 1473.2, 1474.2, 1.55, 1.75, 1), ('dn_tess_j054712.csv', 6, 1473.6, 1477.0, 1.55, 1.75, 1), ('dn_tess_j054712.csv', 6, 1478.0, 1482.7, 1.55, 1.75, 1),
              ('dn_tess_j063440.csv', 87, 3678.3, 3680.6, 1.65, 1.85, 2), ('dn_tess_j063440.csv', 87, 3680.6, 3687.2, 1.65, 1.85, 2)): period(*v)
