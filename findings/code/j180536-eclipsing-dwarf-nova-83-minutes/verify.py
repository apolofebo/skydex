"""Recomputes the quoted numbers from the tables here. Standard library only, about 20 seconds.  python3 verify.py"""
import csv, math, os, statistics as st
H = os.path.dirname(os.path.abspath(__file__)); rd = lambda n: list(csv.DictReader(open(os.path.join(H, n))))
bad = []
def check(name, value, lo, hi, unit=''):
    ok = lo <= value <= hi; print(f"{'ok  ' if ok else 'FAIL'} {name}: {value:.4g} {unit} (expected {lo:g} to {hi:g})"); bad.append(name) if not ok else None
P, E0, IMG = 83.344, 3355.0350, 200.002 / 60          # minutes; BJD(TDB) - 2457000; minutes per TESS image
L = [(float(r['bjd_tdb_minus_2457000']), float(r['flux_e_per_s'])) for r in rd('tess_s75.csv')]
mad = lambda v: 1.4826 * st.median(abs(x - st.median(v)) for x in v)
def flat(a, b):
    """a stretch of the light curve minus its running median (half a day), outliers clipped"""
    q = [(t, f) for t, f in L if a <= t < b]; out = []; g = {}
    n = int((b - a) / .05) + 2
    for i in range(n):
        c = a + .05 * i; z = [f for t, f in q if abs(t - c) < .25]; g[i] = st.median(z) if len(z) > 20 else None
    last = next(x for x in g.values() if x is not None)
    for i in range(n):
        last = g[i] = last if g[i] is None else g[i]
    for t, f in q:
        x = (t - a) / .05; i = int(x); out.append((t, f - (g[i] + (x - i) * (g[i + 1] - g[i]))))
    s = mad([f for _, f in out]); return [(t, max(-4 * s, min(4 * s, f))) for t, f in out], s
phase = lambda t, p, e: ((t - e) * 1440 / p + .5) % 1 - .5
def dip(q, p, e, half=3.75, sel=None):
    i = [f for t, f in q if abs(phase(t, p, e)) * p < half and (sel is None or round((t - e) * 1440 / p) % 2 == sel)]
    o = [f for t, f in q if abs(phase(t, p, e)) * p > 8.3 and (sel is None or round((t - e) * 1440 / p) % 2 == sel)]
    return st.fmean(o) - st.fmean(i), math.sqrt(1 / len(i) + 1 / len(o))
LC = [(float(r['bjd_tdb_minus_2457000']), float(r['flux_e_per_s'])) for r in rd('tess_3h.csv')]
tp, fp = max(LC, key=lambda r: r[1]); mag = 20.44 - 2.5 * math.log10(fp)
check('peak, TESS magnitude', mag, 16.8, 17.0); check('peak, day of February 2024 (UT)', tp - 3341.5 + 1, 4.6, 5.0)
quiet = 23.15 - .35; check('amplitude in the TESS band', quiet - mag, 5.6, 6.3, 'mag'); check('times brighter', 10 ** (.4 * (quiet - mag)), 180, 320)
tail, s = flat(3360.3, 3367.5); e1 = E0 + 96 * P / 1440
d, k = dip(tail, P, e1); check('late dip on the clock', d, 1.3, 2.1, 'e-/s'); check('  in sigma', d / (s * k), 7, 11)
ev, od = dip(tail, P, e1, sel=0)[0], dip(tail, P, e1, sel=1)[0]; check('  every second dip, difference', abs(ev - od), 0, .7, 'e-/s')
light = [f for t, f in L if t > 3360.3 and abs(phase(t, P, e1)) * P > 7]; check('light outside the dips', st.fmean(light), 1.9, 2.4, 'e-/s (zero level good to about 1)')
check('share taken away if the zero level is 1 e-/s off (dip 2.1 e-/s after removing the 200-s blur)', 2.1 / (st.fmean(light) + 1), .5, 1)
pre, s0 = flat(3339.7, 3344.0); d0, k0 = dip(pre, P, E0); check('same dip before the outburst, in sigma', d0 / (s0 * k0), -2, 2)
best = max(((dip(tail, p / 100, e1 + j * 1.5 / 1440)[0] / (s * dip(tail, p / 100, e1 + j * 1.5 / 1440)[1])), p / 100) for p in range(8000, 8701, 5) for j in range(-3, 4))
check('best period in the last week alone, 80 to 87 min', best[1], 83.2, 83.45, 'min')
check('period in TESS images', P / IMG, 25.0, 25.01); check('error reaches a quarter cycle after', P / 4 / .007 * P / 1440, 165, 180, 'days')
C = rd('control_places.csv')[1:]; check('comparison places', len(C), 34, 34); check('  largest dip there, 20 to 26 Feb', max(abs(float(r['dip_20_to_26_feb'])) for r in C), 0, .6, 'e-/s')
N = {}
for r in rd('atlas.csv'): N.setdefault((int(float(r['mjd_mid_utc'])), r['filter']), []).append((float(r['flux_microjy']), float(r['err'])))
def night(n, f): v = N[(n, f)]; w = [1 / e ** 2 for _, e in v]; return sum(a * b for (a, _), b in zip(v, w)) / sum(w), sum(w) ** -.5
a, e = night(60355, 'c'); check('ATLAS 15 Feb, magnitude c', 23.9 - 2.5 * math.log10(a), 19.2, 19.4); check('  S/N', a / e, 8, 12)
a, e = night(60359, 'c'); check('ATLAS 19 Feb, magnitude c', 23.9 - 2.5 * math.log10(a), 20.4, 20.7); check('  S/N', a / e, 3, 5)
a, e = night(60363, 'o'); check('ATLAS 23 Feb, magnitude o', 23.9 - 2.5 * math.log10(a), 19.3, 19.7); check('  S/N', a / e, 3, 5)
a, e = night(60371, 'o'); check('ATLAS 2 Mar, S/N', a / e, -2, 2)
M = [(float(r['mjd_mid_utc']), float(r['flux_microjy']), float(r['err'])) for r in rd('atlas_nights.csv')]; feb = lambda m: 60350 < m < 60365
other = [q for q in M if not feb(q[0])]; check('ATLAS nights outside February 2024', len(other), 823, 823)
check('  strongest signal there', max(a / e for _, a, e in other), 0, 4, 'sigma'); check('  strongest in February 2024', max(a / e for m, a, e in M if feb(m)), 5, 8, 'sigma')
model = [st.fmean([f for t, f in LC if abs(t - 3343.5 - k / 2) < .5] or [1.5]) * 17.6 for k in range(48)]   # outburst in microjansky, half-day steps from 3 February
hit = sum(any(0 < m - d < 23.4 and model[int(2 * (m - d))] > 5 * e for m, _, e in other) for d in range(57754, 61340)); check('  repeats of this outburst that would have been caught', 100 * hit / (61340 - 57754), 68, 76, '%')
Ps = 84.95; check('second rhythm longer than the orbit by', 100 * (Ps / P - 1), 1.7, 2.1, '%'); check('humps faster than the orbit by', 100 * (1 - 83.27 / P), .06, .12, '%')
es = 1 - P / Ps; q1 = -.0016 + 2.6 * es + 3.33 * es ** 2 + 79 * es ** 3; x = .016 + .94 * (Ps / P - 1); q2 = -.0016 + 2.6 * x + 3.33 * x ** 2 + 79 * x ** 3
check('companion / white dwarf mass, growing stage (arXiv:1307.5588, eq. 5)', q1, .045, .055); check('  later stage (eq. 9 and 5)', q2, .085, .10)
for M in (5.3, 6.7): print(f'     distance if the peak has absolute magnitude {M}: {10 ** ((mag - M - .08) / 5 + 1) / 1000:.1f} kpc')
print('ALL OK' if not bad else 'FAILED: ' + ', '.join(bad)); raise SystemExit(bool(bad))
