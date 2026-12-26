"""Can one lens explain the light curves? Fits a point lens to nightly KMTNet and OGLE light and says how far
the best curve stays from the measurements. Every telescope has its own scale and zero level; the lensed light may be any
part of the quiet star's light, up to 1.2 times all of it.
Needs numpy and scipy. Writes ml_lens_test.json."""
import csv, json, os
import numpy as np
from scipy.optimize import least_squares
D = os.path.dirname(os.path.abspath(__file__)) + '/'

def kmt(name, fields):
    r = [x for x in csv.DictReader(open(D + name)) if x['telescope_field'] in fields]
    o = []
    for f in fields:
        t, d, e = (np.array([float(x[k]) for x in r if x['telescope_field'] == f]) for k in ('hjd_minus_2450000', 'difference_flux', 'error'))
        m = np.array([float(x['i_mag_median'] or 'nan') for x in r if x['telescope_field'] == f]); o.append((t, d, e, m))
    return o

def ogle(name, t0):
    r = [x for x in csv.DictReader(open(D + name)) if float(x['hjd_minus_2450000']) > t0]
    t, m, e = (np.array([float(x[k]) for x in r]) for k in ('hjd_minus_2450000', 'i_mag', 'error'))
    f = 10 ** (-.4 * (m - 28)); return t, f, f * e * .921, m

A = lambda u: (u * u + 2) / (u * np.sqrt(u * u + 4))
def curve(p, t): return A(np.sqrt(np.exp(2 * p[2]) + ((t - p[0]) / np.exp(p[1])) ** 2))

def linear(p, S):      # best scale (positive) and level for each telescope
    o = []
    for t, f, e, cap in S:
        a = curve(p, t); w = e ** -2.; am, fm = (w * a).sum() / w.sum(), (w * f).sum() / w.sum()
        k = min(max((w * (a - am) * (f - fm)).sum() / (w * (a - am) ** 2).sum(), 0), cap); o.append((k, fm - k * am))
    return o

def run(S, quiet, event, t0):
    T = []
    for t, f, e, m in S:  # 2 percent floor, then errors scaled so that the quiet nights scatter as they should
        q = (t > quiet[0]) & (t < quiet[1]); b = np.median(f[q]); s = max(1, 1.4826 * np.median(abs((f[q] - b) / e[q])))
        T.append((t, f, np.hypot(e * s, .02 * np.clip(f - b, 0, None)), 1.2 * 10 ** (.4 * (28 - np.nanmedian(m[q])))))
    res = lambda p: np.concatenate([(k * curve(p, t) + c - f) / e for (t, f, e, _), (k, c) in zip(T, linear(p, T))])
    best = None
    for tE in (10, 20, 40, 100, 250):
        for u in (.01, .03, .07, .15, .4):
            for d in (-6, 0, 6):
                q = least_squares(res, (t0 + d, np.log(tE), np.log(u)), bounds=([t0 - 60, 0, -8], [t0 + 60, 8, 1.6]), max_nfev=300)
                if best is None or q.cost < best.cost: best = q
    p = best.x; mis = []; chi_in = []; chi_out = []; smooth = []
    for (t, f, e, _), (k, c) in zip(T, linear(p, T)):
        q = (t > quiet[0]) & (t < quiet[1]); b = np.median(f[q]); g = f - b; m = k * curve(p, t) + c - b; w = (t > event[0]) & (t < event[1])
        chi_in += list(((f - b - m) / e)[w] ** 2); chi_out += list(((f - b - m) / e)[~w] ** 2)
        h = w & (g > .1 * np.max(g[w])); mis += list(-2.5 * np.log10(np.clip(g[h], 1, None) / np.clip(m[h], 1, None)))
        i = np.flatnonzero(h); i = i[(i > 0) & (i < len(t) - 1)]; i = i[(t[i + 1] - t[i - 1]) < 3.5]
        x = (t[i] - t[i - 1]) / (t[i + 1] - t[i - 1]); y = np.log(g[i - 1]) * (1 - x) + np.log(g[i + 1]) * x
        smooth += list(1.0857 * (np.log(g[i]) - y))
    mis, smooth = np.array(mis), np.array(smooth)
    return dict(t0=round(p[0], 2), tE_days=round(float(np.exp(p[1])), 1), u0=round(float(np.exp(p[2])), 4), nights=len(mis),
                rms_misfit_mag=round(float(np.sqrt(np.mean(mis ** 2))), 3), median_misfit_mag=round(float(np.median(abs(mis))), 3), largest_misfit_mag=round(float(np.percentile(abs(mis), 95)), 3),
                night_to_night_scatter_mag=round(float(1.4826 * np.median(abs(smooth))), 3), chi2_per_night_in_event=round(float(np.mean(chi_in)), 1), chi2_per_night_outside=round(float(np.mean(chi_out)), 1))
R = {'KMT-2017-BLG-1653, 2017': run(kmt('ml_kmt1653_kmtnet_2017.csv', ('C01', 'C42', 'S01', 'S42')), (7800, 7930), (7940, 8020), 7986),
     'CX154, 2019': run(kmt('ml_cx154_kmtnet_2019.csv', ('C14', 'S14', 'A14')) + [ogle('ml_cx154_ogle.csv', 8500)], (8500, 8670), (8685, 8780), 8743)}
json.dump(R, open(D + 'ml_lens_test.json', 'w'), indent=1); print(json.dumps(R, indent=1))
