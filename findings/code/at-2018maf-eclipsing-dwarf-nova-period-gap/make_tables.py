"""Writes the TESS tables of this folder from the light curves of tess_photometry.py (needs numpy).
usage: python3 make_tables.py LIGHTCURVE_FOLDER OUTPUT_FOLDER
Quiet days: running median of one day taken off every sector, values beyond 4 sigma clipped, folded on the reference clock."""
import csv, os, sys
import numpy as np
L, O = sys.argv[1:3]; P, E = 0.1214548, 2799.9995
SECTORS = [40, 41, 48, 49, 51, 52, 53, 55, 56, 57, 58, 75, 76, 77, 78, 79, 80, 81, 83, 84, 85]
def load(s):
    z = np.load(f'{L}/lc{s:03d}.npz'); return z['T'], z['R'], z['chi'], z['sky'], z['quiet']
def trend(T, f, win, m):
    g = np.arange(T[0], T[-1] + .05, .05); t, q = T[m], f[m]; lo = np.searchsorted(t, g - win / 2); hi = np.searchsorted(t, g + win / 2)
    v = np.array([np.median(q[a:b]) if b - a > 12 else np.nan for a, b in zip(lo, hi)]); ok = np.isfinite(v); return np.interp(T, g[ok], v[ok])
def write(name, head, rows):
    with open(f'{O}/{name}', 'w', newline='') as h: w = csv.writer(h); w.writerow(head); w.writerows(rows)
minutes = lambda T: (((T - E) / P + .5) % 1 - .5) * P * 1440
for s, a, b, on in ((85, 3611.4, 3623.0, (3613.8, 3619.6)), (48, 2617.0, 2621.72, (2620.55, 2621.72))):
    T, R, chi, sky, q = load(s); k = (chi < 1.6 * np.median(chi)) & (T > a) & (T < b); T, f = T[k], R[0][k]
    tr = trend(T, f, .4, abs(minutes(T)) > 10); z = np.median(f[T < on[0] - .3])
    write(f'tess_s{s}.csv', ['bjd_tdb_minus_2457000', 'flux_e_per_s', 'running_median_outside_eclipses', 'minutes_from_mid_eclipse', 'used_for_eclipses'],
          [('%.5f' % t, '%.2f' % (x - z), '%.2f' % (y - z), '%.1f' % m, int(on[0] < t < on[1])) for t, x, y, m in zip(T, f, tr, minutes(T))])
N = 36; Q = {}
for p in range(9):
    for s in SECTORS:
        T, R, chi, sky, q = load(s); k = (chi < 1.35 * np.median(chi)) & q & (sky < 2 * np.median(sky)); T, f = T[k], R[p][k]; j = np.r_[0, np.nonzero(np.diff(T) > .3)[0] + 1, len(T)]
        for a, b in zip(j[:-1], j[1:]):
            if b - a < 100: continue
            t = T[a:b]; x = f[a:b] - trend(t, f[a:b], 1., np.ones(b - a, bool)); g = 1.4826 * np.median(abs(x - np.median(x))); x = np.clip(x, -4 * g, 4 * g)
            i = np.floor((minutes(t) / (P * 1440) + .5) * N).astype(int) % N
            for c in range(N): m = i == c; Q.setdefault((p, s, c), []).append(((x[m] / g ** 2).sum(), m.sum() / g ** 2, t[m].sum(), m.sum()))
mean = lambda v: (lambda a: (a[0] / a[1], a[1] ** -.5, a[2] / a[3]))(np.array(v).sum(0))
cen = [((c + .5) / N - .5) * P * 1440 for c in range(N)]
write('tess_quiet_by_sector.csv', ['sector', 'mean_bjd_tdb_minus_2457000', 'image_minutes', 'minutes_from_mid_eclipse', 'change_e_per_s', 'err'],
      [(s, '%.3f' % np.mean([mean(Q[0, s, k])[2] for k in range(N)]), 10 if s < 56 else 3.33, '%.2f' % cen[c], '%.3f' % mean(Q[0, s, c])[0], '%.3f' % mean(Q[0, s, c])[1]) for s in SECTORS for c in range(N)])
fold = lambda p, c: mean([x for s in SECTORS for x in Q[p, s, c]])
rows = []
for c in range(N):
    e = [fold(p, c)[0] for p in range(1, 9)]; rows.append(('%.2f' % cen[c], '%.3f' % fold(0, c)[0], '%.3f' % fold(0, c)[1], '%.3f' % min(e), '%.3f' % max(e)))
write('tess_quiet_folded.csv', ['minutes_from_mid_eclipse', 'change_e_per_s', 'err', 'eight_empty_places_lowest', 'eight_empty_places_highest'], rows)
