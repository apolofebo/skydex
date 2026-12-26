"""One cycle for all telescopes together, 2001 to 2026: same beat, same cycle, same shape; each telescope keeps its own size and timing offset. Needs numpy; about a minute.
Usage: python3 joint.py   (writes joint.csv: chi-square for each trial cycle, and curve.csv: swing of the shaped cycle against time, joint and ASAS-SN alone)"""
import csv, os, numpy as np
from measure import H, SETS, TAU, T0, year
from cycle import ready
K = 2; J = range(-K, K + 1); NZ = 2 * (2 * K + 1); S = {}
for k in ('ASAS-SN V', 'ASAS-SN g', 'ASAS-3 V', 'Gaia G'):
    t, y, c = ready(*SETS[k]); from_model = None; S[k] = (t, y, np.array([(c == x) * 1. for x in sorted(set(c))]).T)
def model(keys, P, M, noise, rounds=30):
    w = {k: np.exp(1j * TAU * (S[k][0] - T0) / P) for k in keys}; e = {k: [np.exp(1j * TAU * j * (S[k][0] - T0) / M) for j in J] for k in keys}; size = {k: 1 + 0j for k in keys}; before = np.inf
    for _ in range(rounds):
        R, Y, at = [], [], NZ; wide = NZ + sum(S[k][2].shape[1] for k in keys)
        for k in keys:
            t, y, O = S[k]; B = np.zeros((len(t), wide))
            for i in range(2 * K + 1): f = size[k] * w[k] * e[k][i]; B[:, 2 * i], B[:, 2 * i + 1] = f.real, -f.imag
            B[:, at:at + O.shape[1]] = O; at += O.shape[1]; R.append(B / noise[k]); Y.append(y / noise[k])
        X, q = np.vstack(R), np.concatenate(Y); s = np.linalg.solve(X.T @ X + 1e-9 * np.eye(wide), X.T @ q); z = s[:NZ:2] + 1j * s[1:NZ:2]; chi = ((q - X @ s) ** 2).sum()
        if before - chi < .01: break
        before = chi
        for k in keys[1:]: t, y, O = S[k]; u = w[k] * sum(z[i] * e[k][i] for i in range(2 * K + 1)); c = np.linalg.lstsq(np.column_stack([u.real, -u.imag, O]), y, rcond=None)[0]; size[k] = c[0] + 1j * c[1]
    return chi, z, size
def alone(k):
    b = min((model([k], P, M, {k: 1.})[0], P, M) for P in np.arange(5.2290, 5.2321, .0005) for M in range(1300, 1521, 20)); n = len(S[k][0]) - NZ - 2 - S[k][2].shape[1]; return (b[0] / n) ** .5
def wave(z, t, M): return 2 * abs(sum(z[i] * np.exp(1j * TAU * j * (t - T0) / M) for i, j in enumerate(J)))
if __name__ == '__main__':
    noise = {k: alone(k) for k in S}; print({k: round(float(v), 4) for k, v in noise.items()}); ROWS, CUR = [], {}
    for lab, keys in (('all', list(S)), ('ASAS-SN alone', ['ASAS-SN V', 'ASAS-SN g'])):
        R = [(*min((model(keys, P, M, noise)[0], P) for P in (5.2302, 5.2304, 5.2306, 5.2308)), M) for M in range(1360, 1501, 5)]; b = min(R); ok = [m for v, _, m in R if v < b[0] + 1]; n = sum(len(S[k][0]) for k in keys); chi, z, size = model(keys, b[1], b[2], noise)
        t = 51544.5 + np.arange(1, 32.001, .02) * 365.25; a = wave(z, t, b[2]); CUR[lab] = a; up = [year(t[i]) for i in range(1, len(t) - 1) if a[i] > a[i - 1] and a[i] > a[i + 1] and a[i] > .6 * a.max()]; lo = [year(t[i]) for i in range(1, len(t) - 1) if a[i] < a[i - 1] and a[i] < a[i + 1] and a[i] < .4 * a.max()]
        print(lab, 'chi2 %.0f for %d nights, beat %.4f, cycle %d (within 1: %d to %d)' % (b[0], n, b[1], b[2], min(ok), max(ok)), 'swing %.3f to %.3f' % (a.min(), a.max()), 'loudest', np.round(up, 1), 'quietest', np.round(lo, 1), {k: (round(abs(v), 2), round(float(np.angle(v) / TAU), 3)) for k, v in size.items()})
        ROWS += [(lab, m, f'{p:.4f}', f'{v:.1f}') for v, p, m in R]
    csv.writer(open(os.path.join(H, 'joint.csv'), 'w', newline='')).writerows([('light curves', 'cycle_d', 'beat_d', 'chi2')] + ROWS)
    csv.writer(open(os.path.join(H, 'curve.csv'), 'w', newline='')).writerows([('year', 'swing_all', 'swing_asassn_alone')] + [(f'{year(a):.2f}', f'{b:.4f}', f'{c:.4f}') for a, b, c in zip(t, CUR['all'], CUR['ASAS-SN alone'])][::3])
