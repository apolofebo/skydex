"""VLA Sky Survey, 2 to 4 GHz: brightness at the dwarf's place on each date, stack that follows it, and the test for motion.
usage: python3 measure_vla.py FOLDER_WITH_VLASS_CUTOUTS     writes vla_epochs.csv, vla_stack.csv, vla_tests.csv"""
import csv
import glob
import os
import sys
import numpy as np
from astropy.io import fits
from astropy.time import Time
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates
from scipy.optimize import minimize
from scipy.signal import fftconvolve
import track

HERE = os.path.dirname(os.path.abspath(__file__))
E = []
for f in sorted(glob.glob(os.path.join(sys.argv[1], 'VLASS*.ql.*tt0.subim.fits'))):
    h = [x for x in fits.open(f) if x.data is not None][0]
    H, z = h.header, np.squeeze(h.data).astype(float) * 1e3
    w, t = WCS(H).celestial, Time(H['DATE-OBS'])
    px, bj, bn, pa = abs(w.wcs.cdelt[1]) * 3600, H['BMAJ'] * 3600, H['BMIN'] * 3600, np.radians(H['BPA'])
    g = np.arange(-6, 7) * px
    dy, dx = np.meshgrid(g, g, indexing='ij')
    dx = -dx
    u, v = dx * np.sin(pa) + dy * np.cos(pa), dx * np.cos(pa) - dy * np.sin(pa)
    K = np.exp(-4 * np.log(2) * (u**2 / bj**2 + v**2 / bn**2))
    K[np.hypot(dx, dy) > 1.45 * bj] = 0
    A = fftconvolve(np.nan_to_num(z), K[::-1, ::-1], mode='same') / (K**2).sum()      # brightness of a point source at each pixel
    s = 1.4826 * np.median(abs(A - np.median(A)))
    E.append(dict(w=w, A=A, s=s, t=t.decimalyear, date=H['DATE-OBS'][:10], z=z, beam=(bj, bn), name=os.path.basename(f)[:9]))


def at(ep, e, n):
    x, y = ep['w'].all_world2pix(track.RA + np.asarray(e) / 3600 / track.COSD, track.DEC + np.asarray(n) / 3600, 0)
    return map_coordinates(ep['A'], [np.atleast_1d(y), np.atleast_1d(x)], order=3)


ww = np.array([1 / e['s']**2 for e in E])


def stack(tr):
    return sum(at(e, *tr(e['t'])) * k for e, k in zip(E, ww)) / ww.sum()


def fit(tr):                                    # sum of (S/N)^2 with a free, non-negative brightness on every date
    return sum(np.maximum(at(e, *tr(e['t'])) / e['s'], 0)**2 for e in E)


rows = []
for e in E:
    en = track.offset(e['t'])
    r, d = track.position(e['t'])
    g = np.arange(-2.5, 2.51, .05)
    a, b = np.meshgrid(g, g)
    m = at(e, en[0] + a.ravel(), en[1] + b.ravel())
    k = m.argmax()
    rows.append([e['name'], e['date'], round(e['t'], 3), round(r, 6), round(d, 6), round(float(at(e, *en)[0]), 3), round(e['s'], 3),
                 round(m[k], 3), round(a.ravel()[k], 2), round(b.ravel()[k], 2)])
    print(rows[-1])
with open(os.path.join(HERE, 'vla_epochs.csv'), 'w', newline='') as f:
    c = csv.writer(f)
    c.writerow('image date year dwarf_ra_deg dwarf_dec_deg flux_mJy error_mJy nearest_peak_mJy peak_minus_dwarf_east_arcsec peak_minus_dwarf_north_arcsec'.split())
    c.writerows(rows)

T = []
star = lambda t: track.offset(t)
s0, l0 = stack(star)[0], fit(star)[0]
T += [('stack_on_dwarf_track_mJy', s0), ('stack_error_mJy', ww.sum()**-.5), ('fit_dwarf_track_no_free_place', l0)]
g = np.arange(-6, 9.01, .1)
a, b = np.meshgrid(g, g)
L = fit(lambda t: (a.ravel(), b.ravel()))
T += [('fit_best_source_standing_still', L.max()), ('best_still_source_east_arcsec_from_2015_4', a.ravel()[L.argmax()]), ('best_still_source_north_arcsec_from_2015_4', b.ravel()[L.argmax()])]
best = min((minimize(lambda p: -fit(lambda t: (p[0] + p[2] * (t - 2021), p[1] + p[3] * (t - 2021)))[0], [x, y, .1, .1], method='Nelder-Mead',
                     options=dict(maxiter=2000, xatol=1e-3, fatol=1e-3)) for x in (.5, 1.5, 2.5) for y in (.5, 1.5, 2.5)), key=lambda r: r.fun)
T += [('fit_free_straight_track', -best.fun), ('free_track_motion_east_arcsec_per_yr', best.x[2]), ('free_track_motion_north_arcsec_per_yr', best.x[3])]
for k, nm in ((2, 'east'), (3, 'north')):        # 1-sigma range of the free motion
    ok = []
    for q in np.arange(-.3, .9, .01):
        fr = [i for i in range(4) if i != k]
        def f(p):
            z = np.empty(4); z[fr] = p; z[k] = q
            return -fit(lambda t: (z[0] + z[2] * (t - 2021), z[1] + z[3] * (t - 2021)))[0]
        r = minimize(f, best.x[fr], method='Nelder-Mead', options=dict(maxiter=600, xatol=1e-3, fatol=1e-3))
        if -r.fun > -best.fun - 1:
            ok.append(q)
    T += [('free_motion_%s_low' % nm, min(ok)), ('free_motion_%s_high' % nm, max(ok))]
# together with the LOFAR place (catalogue error and 0.24 arcsec survey astrometry added in quadrature)
le, ln = track.to_offset(74.7263027737949, 64.5821825543451)
sx, sy = np.hypot(.328, .24), np.hypot(.240, .24)
se, sn = track.offset(2023.2)
g1, g2 = np.arange(-3, 6, .05), np.arange(-3, 7, .05)
a, b = np.meshgrid(g1, g2)
J = fit(lambda t: (a.ravel(), b.ravel())) - ((a.ravel() - le) / sx)**2 - ((b.ravel() - ln) / sy)**2
T += [('joint_fit_dwarf_track', l0 - ((se - le) / sx)**2 - ((sn - ln) / sy)**2), ('joint_fit_best_source_standing_still', J.max()),
      ('lofar_minus_dwarf_east_arcsec', le - se), ('lofar_minus_dwarf_north_arcsec', ln - sn), ('lofar_error_east_arcsec', sx), ('lofar_error_north_arcsec', sy)]
e0, n0 = track.offset(2010.2)
T += [('lofar_distance_from_place_in_2010_arcsec', np.hypot(le - e0, ln - n0))]
# the same track laid over empty sky
rng = np.random.default_rng(3)
ee, nn = rng.uniform(-85, 85, 400000), rng.uniform(-85, 85, 400000)
k = np.hypot(ee, nn) > 8
S = stack(lambda t: (ee[k] + star(t)[0], nn[k] + star(t)[1]))
T += [('empty_tracks', int(k.sum())), ('empty_tracks_highest_mJy', S.max()), ('empty_tracks_as_high_as_dwarf', int((S >= s0).sum()))]
with open(os.path.join(HERE, 'vla_tests.csv'), 'w', newline='') as f:
    c = csv.writer(f)
    c.writerow(['quantity', 'value'])
    for n, v in T:
        c.writerow([n, v if isinstance(v, int) else round(float(v), 3)])
        print(n, v)
# image stacks for the figure: following the dwarf, 0.5 arcsec pixels
g = np.arange(-15, 15.01, .5)
b, a = np.meshgrid(g, g, indexing='ij')
def im(tr):
    N = 0
    for e, k in zip(E, ww):
        x, y = e['w'].all_world2pix(track.RA + (a + tr(e['t'])[0]) / 3600 / track.COSD, track.DEC + (b + tr(e['t'])[1]) / 3600, 0)
        N = N + k * map_coordinates(e['z'], [y, x], order=1)
    return N / ww.sum()
M = im(star)
with open(os.path.join(HERE, 'vla_stack.csv'), 'w', newline='') as f:
    c = csv.writer(f)
    c.writerow(['east_arcsec', 'north_arcsec', 'mJy_per_beam'])
    for i in range(M.shape[0]):
        for j in range(M.shape[1]):
            c.writerow([a[i, j], b[i, j], round(M[i, j], 4)])
