#!/usr/bin/env python3
"""Recomputes the quoted numbers for AT 2020acpv from the tables in this folder. Standard library only, a few seconds.
The trend is a polynomial here (a spline in measure.py), so the two are partly independent."""
import csv, math, sys
from pathlib import Path

H = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(H/'light_curve.csv'))); t = [float(r['t_btjd']) for r in rows]; y = [float(r['flux_e_per_s']) for r in rows]
bad = []


def check(name, got, want, tol):
    ok = abs(got-want) <= tol; bad.extend([] if ok else [name]); print(f"{'ok  ' if ok else 'FAIL'} {name}: {got:.4g} (quoted {want:g}, allowed +-{tol:g})")


def solve(X, v):
    """least squares by normal equations"""
    m = len(X); A = [[sum(p*q for p, q in zip(X[i], X[j])) if j >= i else 0 for j in range(m)] + [sum(p*q for p, q in zip(X[i], v))] for i in range(m)]
    for i in range(m):
        for j in range(i): A[i][j] = A[j][i]
    for i in range(m):
        p = max(range(i, m), key=lambda k: abs(A[k][i])); A[i], A[p] = A[p], A[i]
        for k in range(i+1, m):
            u = A[k][i]/A[i][i]; A[k] = [a-u*b for a, b in zip(A[k], A[i])]
    c = [0]*m
    for i in range(m-1, -1, -1): c[i] = (A[i][m]-sum(A[i][j]*c[j] for j in range(i+1, m)))/A[i][i]
    return c


def poly(tt, a, b, deg):
    out = []
    for d in range(deg+1):
        col = []
        for x in tt:
            u = 2*(x-a)/(b-a)-1; p0, p1 = 1.0, u
            for n in range(1, d): p0, p1 = p1, ((2*n+1)*u*p1-n*p0)/(n+1)
            col.append(1.0 if d == 0 else p1)
        out.append(col)
    return out


def waves(tt, P, K): return [[g(2*math.pi*j*(x-2190.5)/P) for x in tt] for j in range(1, K+1) for g in (math.cos, math.sin)]
def model(X, c): return [sum(a*col[i] for a, col in zip(c, X)) for i in range(len(X[0]))]
def rss(X, v): return sum((a-b)**2 for a, b in zip(v, model(X, solve(X, v))))
def cut(a, b): k = [i for i, x in enumerate(t) if a <= x < b]; return [t[i] for i in k], [y[i] for i in k]


def bottom(ps, f):
    """lowest point of f, refined with a parabola"""
    v = [f(p) for p in ps]; i = min(max(v.index(min(v)), 1), len(v)-2); a, b, c = v[i-1:i+2]; return ps[i]+(ps[1]-ps[0])*.5*(a-c)/(a-2*b+c), min(v)


def pulse(tt, v, P, a, b, deg):
    """trend x (1 + three waves); returns wave coefficients and leftover"""
    S = poly(tt, a, b, deg); tr = model(S, solve(S, v))
    for _ in range(2):
        X = S+[[w*u for w, u in zip(col, tr)] for col in waves(tt, P, 3)]; c = solve(X, v); tr = [max(z, .5) for z in model(S, c[:len(S)])]
    return c[len(S):], rss(X, v)


mag = lambda f: 20.44-2.5*math.log10(f)
print('1. Main period, BTJD 2189.8 to 2194.5'); tt, v = cut(2189.8, 2194.5)
P, _ = bottom([81.50+.05*i for i in range(6)], lambda p: pulse(tt, v, p/1440, 2189.8, 2194.5, 9)[1]); check('main period (minutes)', P, 81.63, .015)
check('difference from the orbital period of WZ Sge, 0.056687846 d (seconds)', (P-0.056687846*1440)*60, 0, 1.2)
print('2. Height of the pulse, BTJD 2190.2 to 2191.4'); tt, v = cut(2190.2, 2191.4); c, _ = pulse(tt, v, P/1440, 2190.2, 2191.4, 5)
def height(c):
    m = [1+sum(a*w[0] for a, w in zip(c, waves([2190.5+i/1000*P/1440], P/1440, 3))) for i in range(1000)]; return 2.5*math.log10(max(m)/min(m))
check('peak to trough (magnitudes)', height(c), .77, .03)
s = [math.pi*j*594/60/P for j in (1, 1, 2, 2, 3, 3)]; check('without the blur of 10-minute exposures', height([a*x/math.sin(x) for a, x in zip(c, s)]), .83, .03)
print('3. Second period, BTJD 2196.4 to 2199.5'); tt, v = cut(2196.4, 2199.5); S = poly(tt, 2196.4, 2199.5, 6)
P2, r2 = bottom([82.8+.15*i for i in range(10)], lambda p: rss(S+waves(tt, P/1440, 2)+waves(tt, p/1440, 2), v)); check('second period (minutes)', P2, 83.5, .1)
_, r1 = bottom([82.5+.15*i for i in range(12)], lambda p: rss(S+waves(tt, p/1440, 2), v)); check('two periods better than one (chi square)', (r1-r2)/(r2/(len(tt)-16)), 123, 12)
check('longer by (percent)', 100*(P2/P-1), 2.3, .1)
print('4. Mass ratio (arXiv:2201.02945, table 1 and equation 20)'); e = 1-P/P2
q = {.020: .0522, .021: .0550, .022: .0578, .023: .0607, .024: .0636, .036: .0998, .037: .1029, .038: .1061, .039: .1094, .040: .1126, .041: .1159}
def ratio(x): lo = max(k for k in q if k <= x); hi = min(k for k in q if k > x); return q[lo]+(q[hi]-q[lo])*(x-lo)/(hi-lo)
check('if stage A', ratio(e), .06, .004); check('if stage B', ratio(.0140+1.11*e), .11, .005)
print('5. Outburst'); two = [(x, sum(u[1])/len(u[1])) for x in [2189.4+i/12 for i in range(130)] if len((u := cut(x-1/24, x+1/24))[0]) >= 8]
top = max(two, key=lambda u: u[1]); check('peak, 2-hour mean (magnitude)', mag(top[1]), 16.35, .1); check('time of the peak (BTJD)', top[0], 2190.5, .2)
lo = next(x for x, f in two if f > .05*top[1]); hi = next(x for x, f in two if f > .9*top[1]); check('rise from 5 to 90 percent (days)', hi-lo, .8, .15)
late = [(float(r['t_mid_btjd']), (float(r['flux_line_e_per_s'])+float(r['flux_curve_e_per_s']))/2) for r in csv.DictReader(open(H/'late_outburst.csv'))]
on = [f for x, f in late if x < 2206]; off = [f for x, f in late if 2209 < x < 2214]; on, off = sum(on)/len(on), sum(off)/len(off)
check('magnitude from 18 to 22 December', mag(on), 19.4, .2); check('light from 25 December on (electrons/s)', off, 0, .3)
check('length, from the start of the rise until half of the late light is gone (days)', next(x for x, f in late if x > 2204 and f < on/2)-2189.6, 18, 1)
end = cut(2199.7, 2200.3)[1]; check('magnitude at the end of the sector', mag(sum(end)/len(end)), 18.8, .3)
m = cut(2197.699-1/24, 2197.699+1/24)[1]; check('TESS at the time of the MASTER image (magnitude)', mag(sum(m)/len(m)), 18.1, .1)
s = cut(2195.5, 2197.0)[1]; check('level when the second wave appears (magnitudes above the quiet g = 22.45)', 22.45-mag(sum(s)/len(s)), 4.2, .2)
print('6. Where, and what else'); pix = [r for r in csv.DictReader(open(H/'pulse_image.csv')) if math.hypot(float(r['dx_pixel']), float(r['dy_pixel'])) < 1.9]
w = [float(r['pulse_strength']) for r in pix]; cx, cy = (sum(a*float(r[k]) for a, r in zip(w, pix))/sum(w) for k in ('dx_pixel', 'dy_pixel')); check('centre of the pulse, pixels from the star', math.hypot(cx, cy), .17, .15)
con = list(csv.DictReader(open(H/'controls.csv'))); check('half swing at the star (e/s)', float(con[0]['half_swing_e_per_s']), 4.4, .1); check('largest half swing at ten empty places (e/s)', max(float(r['half_swing_e_per_s']) for r in con[1:]), .3, .05)
oth = list(csv.DictReader(open(H/'other_sectors.csv'))); check('other sectors', len({r['sector'] for r in oth}), 7, 0); check('brightest half-day in them (magnitude, including drift)', mag(max(float(r['flux_change_e_per_s']) for r in oth)), 17.9, .1)
check('distance if as luminous as WZ Sge when the second wave appears (light-years)', 3.2616*10**((18.25-9.9)/5)*45.1, 6900, 500); check('distance if as luminous as WZ Sge in quiet (light-years)', 3.2616*10**((22.45-15.3)/5)*45.1, 4000, 300)
print('ALL OK' if not bad else 'FAILED: '+', '.join(bad)); sys.exit(bool(bad))
