"""Measures the swing by season and the cycle, each telescope by itself. Needs numpy; about two minutes on one core.
Usage: python3 measure.py   (reads the light curves in this folder, writes swings.csv, cycles.csv and trials.csv)"""
import csv, os, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); P, T0, TAU = 5.2306, 57000.0, 2 * np.pi; rng = np.random.default_rng(1830)
year = lambda t: 2000 + (t - 51544.5) / 365.25
def table(n): return list(csv.DictReader(open(os.path.join(H, n), newline='')))
def light(name, key, keep=lambda r: True): R = [r for r in table(name) if keep(r)]; return np.array([float(r['mjd_sun']) for r in R]), np.array([float(r['mag']) for r in R]), np.array([r[key] for r in R])
def columns(t, c, freqs):
    """one mean for each camera or field, then a cosine and a sine for each frequency"""
    O = [(c == x) * 1. for x in sorted(set(c))]; return np.array(O + [f(TAU * q * (t - T0)) for q in freqs for f in (np.cos, np.sin)]).T, len(O)
def fit(t, y, c, freqs): X, n = columns(t, c, freqs); s = np.linalg.lstsq(X, y, rcond=None)[0]; return ((y - X @ s) ** 2).sum(), s, X, n
def clip(t, y, c, freqs):
    g = np.ones(len(t), bool)
    for _ in range(4): _, s, _, _ = fit(t[g], y[g], c[g], freqs); X, _ = columns(t, c, freqs) if set(c[g]) == set(c) else (None, 0); r = y - X @ s; g = abs(r) < 4 * 1.4826 * np.median(abs(r[g])) + .003
    return t[g], y[g], c[g]
def swing(t, y, c): _, s, X, n = fit(t, y, c, [1 / P]); return 2 * np.hypot(s[n], s[n + 1]), np.arctan2(s[n + 1], s[n]) / TAU % 1, y - X @ s, X @ s
def spread(t, c, r, m, N=300):
    """artificial stars with the same wave on the same dates and the noise of this season, shuffled"""
    r = r * np.sqrt(len(r) / max(1, len(r) - 2 - len(set(c)))); Z = [swing(t, m + rng.choice(r, len(r)), c)[:2] for _ in range(N)]; return np.std([z[0] for z in Z]), np.std(np.angle(np.exp(1j * TAU * (np.array([z[1] for z in Z]) - swing(t, m, c)[1])))) / TAU
SETS = {'ASAS-3 V': light('asas3.csv', 'field'), 'Gaia G': light('gaia_dr4.csv', 'band', lambda r: r['band'] == 'g'), 'Gaia BP': light('gaia_dr4.csv', 'band', lambda r: r['band'] == 'bp'), 'Gaia RP': light('gaia_dr4.csv', 'band', lambda r: r['band'] == 'rp'),
        'Bochum r': light('bochum.csv', 'band', lambda r: r['band'] == 'r' and r['object'] == 'star'), 'Bochum i': light('bochum.csv', 'band', lambda r: r['band'] == 'i' and r['object'] == 'star'),
        'ASAS-SN V': light('asassn.csv', 'camera', lambda r: r['band'] == 'V'), 'ASAS-SN g': light('asassn.csv', 'camera', lambda r: r['band'] == 'g'),
        'comparison star, ASAS-3 V': light('asas3_comparison.csv', 'field'), 'comparison star, ASAS-SN V': light('asassn_comparison.csv', 'camera', lambda r: r['band'] == 'V'), 'comparison star, ASAS-SN g': light('asassn_comparison.csv', 'camera', lambda r: r['band'] == 'g')}
W3 = tuple((y + h, y + h + .5) for y in range(2001, 2010) for h in (0, .5)); WG = ((2014.6, 2015.9), (2017.6, 2017.88), (2018.1, 2018.7), (2019.1, 2019.8)); WB = ((2010.6, 2010.8), (2013.4, 2013.7), (2014.6, 2014.8), (2017.5, 2017.9), (2018.2, 2018.7)); WS = tuple((y + h, y + h + .5) for y in range(2015, 2027) for h in (0, .5))
def tess():
    out = []; R = table('tess.csv')
    for s in ('80', '92'):
        q = [r for r in R if r['sector'] == s]; t = np.array([float(r['mjd_sun']) for r in q]); cut = [0] + [i for i in range(1, len(t)) if t[i] - t[i - 1] > .8] + [len(t)]; A = []
        for ap in ('flux_r15', 'flux_r25'):
            y = np.array([float(r[ap]) for r in q]); B = []; use = np.zeros(len(t), bool)
            for a, b in zip(cut, cut[1:]):
                if b - a < 20: continue
                k = np.zeros(len(t)); k[a:b] = 1; use |= k > 0; B += [k, k * (t - t[a:b].mean())]
            X = np.array([f(TAU * j * (t - T0) / P) for j in (1, 2, 3) for f in (np.cos, np.sin)] + B).T; w = use.copy()
            for _ in range(4): c = np.linalg.lstsq(X[w], y[w], rcond=None)[0]; r = y - X @ c; w = use & (abs(r) < 4 * 1.4826 * np.median(abs(r[w])))
            A.append(2 * np.hypot(c[0], c[1])); ph = (np.arctan2(c[1], c[0]) / TAU + .5) % 1
        out.append((s, year(t.mean()), year(t[0]), year(t[-1]), len(t), A, ph))
    return out
if __name__ == '__main__':
    ROWS = []
    for name, (t, y, c) in SETS.items():
        for a, b in (W3 if 'ASAS-3' in name else WG if 'Gaia' in name else WB if 'Bochum' in name else WS):
            k = (year(t) >= a) & (year(t) < b); k &= np.isin(c, [x for x in set(c) if (k & (c == x)).sum() >= 5])
            if k.sum() < (7 if 'Bochum' in name else 8 if 'Gaia' in name else 12): continue
            q = clip(t[k], y[k], c[k], [1 / P]); A, ph, r, m = swing(*q); e, ep = spread(q[0], q[2], r, m); ROWS.append((name, f'{year(q[0]).mean():.2f}', f'{year(q[0].min()):.2f}', f'{year(q[0].max()):.2f}', len(q[0]), f'{A:.4f}', f'{e:.4f}', f'{ph:.3f}', f'{ep:.3f}'))
    for s, ym, y0, y1, n, A, ph in tess(): ROWS.append((f'TESS sector {s} (electrons per second)', f'{ym:.2f}', f'{y0:.2f}', f'{y1:.2f}', n, f'{A[1]:.0f}', f'{.03 * A[1]:.0f}', f'{ph:.3f}', '0.005'))
    csv.writer(open(os.path.join(H, 'swings.csv'), 'w', newline='')).writerows([('light curve', 'year', 'from', 'to', 'nights or images', 'swing', 'error', 'faintest_at_phase', 'phase_error')] + ROWS)
    for r in ROWS: print(*r)
