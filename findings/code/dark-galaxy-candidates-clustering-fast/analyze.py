"""Compares the clustering of dark-galaxy candidates with ordinary HI galaxies, from neighbour_counts.csv. Needs numpy."""
import csv
from pathlib import Path
import numpy as np
R = list(csv.DictReader(open(Path(__file__).parent/'neighbour_counts.csv', encoding='utf-8'))); rng = np.random.default_rng(1)
S = [f'{t}_{s}' for t in ('alfalfa', 'sdss') for s in ('2mpc_400', '4mpc_400', '4mpc_700')]
G = {k: [np.array([[float(r['seen_'+s]), float(r['expected_'+s])] for r in R if r['group'] == k]) for s in S] for k in ('candidate_fast', 'candidate_no_fast', 'galaxy_fast', 'galaxy_no_fast')}
FIELD = {k: np.array([int(float(r['ra_deg'])//30)*2 for r in R if r['group'] == k]) for k in G}
excess = lambda k, i=slice(None): np.array([a[i, 0].sum()/a[i, 1].sum()-1 for a in G[k]])
if __name__ == '__main__':
    for k in G: print(f'{k:18s} n={len(FIELD[k]):4d} excess', excess(k).round(2))
    for ref in ('galaxy_fast', 'galaxy_no_fast'):
        N = len(FIELD[ref]); e = excess(ref)
        for c in ('candidate_no_fast', 'candidate_fast'):
            n = len(FIELD[c]); b = [np.mean(excess(c, rng.integers(0, n, n))/excess(ref, rng.integers(0, N, N))) for _ in range(5000)]
            q = np.array([np.mean(excess(ref, rng.choice(N, n, False))/e) for _ in range(10000)]); m = np.mean(excess(c)/e)
            print(f'{c} / {ref}: {m:.2f} (95 % {np.percentile(b, 2.5):.2f}-{np.percentile(b, 97.5):.2f}); random groups this low: {np.mean(q <= m):.4f}')
        i, j = FIELD['candidate_no_fast'] != 12, np.where(FIELD[ref] != 12)[0]; e = excess(ref, j); m = np.mean(excess('candidate_no_fast', i)/e)
        q = np.array([np.mean(excess(ref, rng.choice(j, i.sum(), False))/e) for _ in range(10000)]); print(f'  without right ascension 12-14 h: {m:.2f}; random groups this low: {np.mean(q <= m):.3f}')
