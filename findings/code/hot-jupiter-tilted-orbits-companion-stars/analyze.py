"""Do hot Jupiters with a resolved companion star have tilted orbits more often?
Repeats the counts and tests of the entry from sample.csv. Needs numpy and scipy."""
import csv, math
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.stats import fisher_exact

H = Path(__file__).parent
R = [r for r in csv.DictReader(open(H/'sample.csv', encoding='utf-8')) if float(r['lambda_err_deg']) < 50]
col = lambda k: np.array([float(r[k]) for r in R])
lam, err, T, dec, d, G = map(col, ('lambda_abs_deg', 'lambda_err_deg', 'teff_k', 'dec_deg', 'distance_pc', 'g_mag'))
tilt = (lam > 10) & (lam-2*err > 0)                      # definition of arXiv:2609.19249
S = [[int(v) for v in r['companion_sep_au'].split(';') if v] for r in R]
comp = lambda a, b: np.array([any(a <= v <= b for v in s) for s in S])
near, anyc = comp(50, 2000), comp(0, 10000)
bins = np.digitize(T, [0, 5700, 6100, 6400, 6800, 1e9])


def counts(c, k): return [int((c & tilt & k).sum()), int((c & ~tilt & k).sum()), int((~c & tilt & k).sum()), int((~c & ~tilt & k).sum())]


def show(name, c, k):
    a, b, e, f = counts(c, k); lo = math.log((a+.5)*(f+.5)/(b+.5)/(e+.5)); s = math.sqrt(sum(1/(v+.5) for v in (a, b, e, f)))
    print(f'{name:28s} with companion {a}/{a+b} tilted, without {e}/{e+f}; odds ratio {math.exp(lo):.2f} ({math.exp(lo-1.96*s):.2f}-{math.exp(lo+1.96*s):.2f}), p = {fisher_exact([[a, b], [e, f]])[1]:.3f}')


def common_odds(c, k):
    o = u = 0
    for s in np.unique(bins[k]): a, b, e, f = counts(c, k & (bins == s)); n = a+b+e+f; o += a*f/n; u += b*e/n
    return o/u


def shuffle_p(c, k, n=20000, rng=np.random.default_rng(1)):
    idx = [np.where(k & (bins == s))[0] for s in np.unique(bins[k])]; have = (c & tilt & k).sum()
    m = sum(sum(tilt[rng.permutation(i)][c[i]].sum() for i in idx) >= have for _ in range(n)); return (m+1)/(n+1)


def logit(*cols):
    X = np.c_[np.ones(len(R)), near, *[(v-v.mean())/v.std() for v in cols]]; y = tilt.astype(float)
    b = minimize(lambda b: np.sum(np.logaddexp(0, X@b)-y*(X@b)), np.zeros(X.shape[1]), method='BFGS').x; p = 1/(1+np.exp(-X@b))
    e = math.sqrt(np.linalg.inv(X.T@(X*(p*(1-p))[:, None]))[1, 1]); return b[1], e


if __name__ == '__main__':
    al = np.ones(len(R), bool); north = dec > -30
    print(len(R), 'planets;', int(tilt.sum()), 'tilted;', int(near.sum()), 'with a companion at 50-2,000 au')
    show('All, 50-2,000 au', near, al); show('North of -30, 50-2,000 au', near, north); show('South of -30, 50-2,000 au', near, ~north); show('All, up to 10,000 au', anyc, al)
    w = anyc & ~near & ~comp(0, 50); print('Only wider than 2,000 au:', int((w & tilt).sum()), 'of', int(w.sum()), 'tilted; no companion at all:', int((~anyc & tilt).sum()), 'of', int((~anyc).sum()))
    for s in range(1, 6): a, b, e, f = counts(near, bins == s); print(f'  temperature group {s}: with {a}/{a+b}, without {e}/{e+f}')
    for n, k in (('all', al), ('north', north)): print(f'Same-temperature odds ratio, {n}: {common_odds(near, k):.2f}, one-sided shuffle p = {shuffle_p(near, k):.3f}')
    for n, c in (('none', ()), ('temperature', (T,)), ('temperature, distance, brightness', (T, T**2, np.log(d), G))):
        b, e = logit(*c); print(f'Regression, corrected for {n}: odds ratio {math.exp(b):.2f} ({math.exp(b-1.96*e):.2f}-{math.exp(b+1.96*e):.2f}), two-sided p = {math.erfc(abs(b/e)/math.sqrt(2)):.3f}')
