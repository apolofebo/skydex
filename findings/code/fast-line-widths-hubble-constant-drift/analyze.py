"""Redshift trend of FASHI DR2 line widths and its effect on Tully-Fisher distances. Needs only numpy."""
import csv, os
import numpy as np
D = os.path.dirname(os.path.abspath(__file__)); C = 299792.458; rng = np.random.default_rng(1)
def load(f):
    R = list(csv.DictReader(open(os.path.join(D, f)))); return {k: np.array([float(r[k]) for r in R]) for k in R[0]}
def line(x, y):                       # straight line with outliers beyond 2.5 sigma removed repeatedly
    m = np.ones(len(x), bool)
    for _ in range(12):
        b = np.polyfit(x[m], y[m], 1); e = y-np.polyval(b, x); m = abs(e) < 2.5*1.4826*np.median(abs(e[m]))
    return b[0]
def slope(name, z, r):
    x = np.log10(1+z); B = [line(x[i], r[i]) for i in (rng.integers(0, len(x), len(x)) for _ in range(200))]
    print(f"{name:52s} n={len(x):5d}  exponent of (1+z): {line(x, r):+.2f} +/- {np.std(B):.2f}")
def med(x): return np.median(x), np.std([np.median(rng.choice(x, len(x))) for _ in range(400)])
a = load('alfalfa_pairs.csv'); za = a['cz']/C; ra = np.log10(a['w50_fashi']/a['w50_alfalfa'])
t = load('cosmicflows4_pairs.csv'); v = t['cz']; z = v/C; W = t['wmx_cf4']; F = t['w50_fashi']; h = load('adhi_pairs.csv')
print('Expected exponent: -2 (radio against optical convention)')
slope('FASHI / ALFALFA', za, ra); slope('FASHI / ALFALFA, both signal-to-noise > 20', *[q[(a['snr_fashi'] > 20) & (a['snr_alfalfa'] > 20)] for q in (za, ra)])
far = v > 3000; r = np.log10((F-6)/W)
slope('FASHI / Cosmicflows-4, cz > 3000', z[far], r[far]); q = far & (t['dec'] > 37); slope('  north of ALFALFA (declination > 37 deg)', z[q], r[q])
slope('(ALFALFA - 6 km/s) / All Digital HI  [control]', h['cz']/C, np.log10((h['w50_alfalfa']-6)/h['wmx_adhi']))
n = a['w50_fashi'] < a['w50_alfalfa']; k = a['w50_fashi']*(1+za)**2 < a['w50_alfalfa']; print(f'FASHI narrower than ALFALFA: {n.mean():.0%} as published, {k.mean():.0%} after multiplying by (1+z)^2')
print('\nMedian change of the Tully-Fisher Hubble constant if FASHI widths replace the Cosmicflows-4 widths (i band, slope -8.32)')
for name, w in (('as published', F), ('times (1+z)^2', F*(1+z)**2)):
    d = 0.2*8.32*np.log10(W/(w-6)); out = []; M = {}
    for lo, hi in ((3000, 6000), (6000, 9000), (9000, 12000), (12000, 20000)):
        m, s = M[lo] = med(d[(v >= lo) & (v < hi)]); out.append(f'{lo}-{hi}: {100*(10**m-1):+.1f} +/- {230*s:.1f} %')
    print(f'  {name:14s}', '; '.join(out)); print(f'  {"":14s} rise from first to last bin: {100*(10**(M[12000][0]-M[3000][0])-1):+.1f} +/- {230*np.hypot(M[12000][1], M[3000][1]):.1f} %')
