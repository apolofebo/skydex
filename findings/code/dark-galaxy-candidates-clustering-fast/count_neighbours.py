"""Counts neighbours of dark-galaxy candidates and ordinary HI galaxies. This made neighbour_counts.csv.
Inputs in the working folder: a100.csv (ALFALFA alpha.100), kwon.csv (AGC number and Q class of Kwon et al. 2025),
fashi_dr2.csv (FASHI DR2), sdss.csv (ra, dec, z of SDSS DR18 galaxies with zWarning = 0, z < 0.064, dec -4 to 40)."""
import csv, sys
import numpy as np
from scipy.spatial import cKDTree
rng = np.random.default_rng(3)


def unit(ra, de): ra, de = np.radians(ra), np.radians(de); return np.c_[np.cos(de)*np.cos(ra), np.cos(de)*np.sin(ra), np.sin(de)]


def rows(f): return list(csv.DictReader(open(f, encoding='utf-8')))


A = rows('a100.csv'); g = lambda k: np.array([float(r[k] or 0) for r in A])
ra, de, cz, w50, snr = map(g, ('RAdeg_HI', 'DECdeg_HI', 'Vhelio', 'W50', 'SNR')); X = unit(ra, de)
galaxy = (g('RAdeg_OC') != 0) & (g('HIcode') == 1); optical = g('RAdeg_OC') != 0
dark = {r['agc'] for r in rows('kwon.csv') if r['Q'] == '0'}; cand = np.array([r['AGCNr'].strip() in dark for r in A])
ok = (cz > 2500) & (cz < 15500); spring = (ra > 100) & (ra < 260)
F = rows('fashi_dr2.csv'); f = np.array([(float(r['ra']), float(r['dec']), float(r['v_opt'])) for r in F])
near = cKDTree(unit(f[:, 0], f[:, 1])).query_ball_point(X, 2*np.sin(np.radians(180/3600)/2))
fast = np.array([any(abs(f[j, 2]-cz[i]) <= 100 for j in l) for i, l in enumerate(near)])      # listed by FAST: 3 arcmin, 100 km/s
allx = cKDTree(X)


def isolated(q): n = np.array(allx.query_ball_point(X[q], .1/(cz[q]/70))); n = n[(n != q) & (np.abs(cz[n]-cz[q]) < 400)]; return len(n) == 0


pool = np.array([q for q in np.where(ok & galaxy)[0] if isolated(q)])
M = np.c_[cz/800, np.log(snr)/.15, np.log(w50)/.25, spring*50.]                                 # matching space


def matched(idx, p, n):
    t = cKDTree(M[p]); out = []; used = set()
    for i in idx:
        k = 0
        for q in p[t.query(M[i], min(400, len(p)))[1]]:
            if q not in used: out.append(q); used.add(q); k += 1
            if k == n: break
    return np.array(out)


def count(x, v, T, tv, r0, r1, dv):
    n = np.zeros(len(v)); d = v/70
    for i, l in enumerate(T.query_ball_point(x, 2*np.sin(r1/d/2))):
        if l: l = np.array(l); c = np.linalg.norm(T.data[l]-x[i], axis=1)*d[i]; n[i] = ((c > r0) & (np.abs(tv[l]-v[i]) < dv)).sum()
    return n


def measure(idx, T, tv, r0, r1, dv, nz=30):
    seen = count(X[idx], cz[idx], T, tv, r0, r1, dv); exp = np.zeros(len(idx))
    for _ in range(nz):                                                                          # velocities swapped within each half of the sky
        v = cz[idx].copy()
        for s in (True, False): j = np.where(spring[idx] == s)[0]; v[j] = v[rng.permutation(j)]
        exp += count(X[idx], v, T, tv, r0, r1, dv)/nz
    return seen, exp


if __name__ == '__main__':
    A1, B1 = np.where(ok & cand & fast)[0], np.where(ok & cand & ~fast)[0]
    G = {'candidate_fast': A1, 'candidate_no_fast': B1, 'galaxy_fast': matched(B1, pool[fast[pool]], 10), 'galaxy_no_fast': matched(B1, pool[~fast[pool]], 4)}
    S = np.genfromtxt('sdss.csv', delimiter=',', skip_header=1); T = {'alfalfa': (cKDTree(X[optical]), cz[optical]), 'sdss': (cKDTree(unit(S[:, 0], S[:, 1])), S[:, 2]*299792.458)}
    scales = [(.3, 2, 400), (.5, 4, 400), (.5, 4, 700)]
    if len(sys.argv) > 1: scales = scales[:int(sys.argv[1])]
    R = {k: [measure(i, *T[t], *a) for t in T for a in scales] for k, i in G.items()}
    for k, m in R.items(): print(k, len(G[k]), [round(s.sum()/e.sum()-1, 2) for s, e in m])
