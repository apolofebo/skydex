#!/usr/bin/env python3
"""Rival models for the light of the star, fitted to the same spectra: carbon with a hot spot, hydrogen, blackbodies.

Needs what fit_mass.py needs: the spectra from extract_xmm.sh and model_tables.npz (python fit_mass.py tables).

    python fit_rivals.py --spectra spectra          # writes rivals_refit.csv

20 arcsec circles of the three observations of 2007 to 2013, 2.5 kpc, dust as three sheets with free strength (0.90 -0.10 +0.15).
pn from 1.2 or 0.4 keV, MOS from 0.4 keV, all to 8 keV. Errors: photon noise with a free 5% level per spectrum, or all calibration errors.
"""
import argparse
import csv
import os

import numpy as np
from scipy.optimize import least_squares
from scipy.stats import chi2

from fit_mass import CAMERAS, OBS, Likelihood, Spectrum, Tables, logg

HERE = os.path.dirname(os.path.abspath(__file__))
KM_PER_NORM = 0.25                                # blackbody radius at 2.5 kpc for norm 1


def curve(t, name, axis, value):
    """model spectrum from a one-dimensional table"""
    f, g = t.z[name], t.z[axis]
    i = int(np.clip(np.searchsorted(g, value) - 1, 0, len(g) - 2))
    w = (value - g[i]) / (g[i + 1] - g[i])
    return np.exp((1 - w) * np.log(np.maximum(f[i], 1e-30)) + w * np.log(np.maximum(f[i + 1], 1e-30)))


def models(t):
    """name: (flux of the free numbers, first guesses, lower limits, upper limits, has a distance)"""
    fixed = lambda n, T: curve(t, 'fixed_' + n, 'fixed_' + n + '_T', T)
    bb = lambda k, ln: curve(t, 'blackbody', 'blackbody_kT', k) * np.exp(ln)
    out = {}
    for a in ('carbatm', 'nsx'):
        out['carbon %s, mass and radius free' % a] = (lambda p, a=a: t.atmosphere(a, *p[:3]) * (2.5 / p[3]) ** 2,
                                                      [[2.1, 1.0, 11., 2.5], [2.3, 1.4, 10., 2.5], [2.5, 1.6, 9., 2.5]], [1.1, .6, 6., 1.5], [3.5, 2.4, 18., 4.], 3)
        out['carbon %s, 1.4 Suns 12 km, emitting area free' % a] = (lambda p, a=a: fixed(a, p[0]) * np.exp(p[1]), [[2.1, -.2]], [1.1, -4], [3.9, 3], None)
        out['hot spot on 1.4 Suns 12 km, %s' % a] = (lambda p, a=a: ((1 - p[2]) * fixed(a, p[0]) + p[2] * fixed(a, p[1])) * (2.5 / p[3]) ** 2,
                                                     [[1.7, 2.5, .3, 2.5], [2., 3., .05, 2.5], [2., 3.8, .01, 2.5]], [1.05, 1.2, 1e-4, 1.5], [2.6, 3.99, .999, 4.], 3)
    # the hydrogen table ends at 3.16 MK; the last step is continued a little beyond it
    out['hydrogen nsatmos, 1.4 Suns 12 km, emitting area free'] = (lambda p: fixed('nsatmos', p[0]) * np.exp(p[1]), [[2.6, -1.5], [3., -2.2]], [1.1, -6], [3.5, 2], None)
    out['one blackbody'] = (lambda p: bb(*p), [[.45, 3.5]], [.09, -3], [.98, 14], None)
    out['two blackbodies'] = (lambda p: bb(*p[:2]) + bb(*p[2:]), [[.5, 2.8, .3, 4.5], [.6, 1., .38, 4.], [.47, 3., .18, 7.]], [.30, -4, .085, -4], [.98, 10, .45, 17], None)
    return out


def fit(like, flux, starts, lo, hi, distance):
    """least squares with the covariance taken from the model; NH and dust strength are the last two numbers"""
    lo, hi = np.r_[lo, 1., .4], np.r_[hi, 3.8, 1.6]
    pars = lambda p: (flux(p[:-2]), p[-2], p[-1])

    def whitener(p):
        m = like.model(*pars(p))
        v = np.maximum(m, 1e-3) + like.back + like.back_var
        U = np.hstack([m[:, None] * like.B, like.BB]) / np.sqrt(v)[:, None]
        w, V = np.linalg.eigh(U.T @ U)
        keep = w > 1e-12 * w.max()
        Q = U @ V[:, keep] / np.sqrt(w[keep])
        return np.sqrt(v), Q, 1 - 1 / np.sqrt(1 + w[keep])

    def residual(p, W):
        s, Q, g = W
        r = (like.net - like.model(*pars(p))) / s
        r = r - Q @ (g * (Q.T @ r))
        prior = [(p[-1] - .9) / (.10 if p[-1] < .9 else .15)]
        if distance is not None:
            prior.append((p[distance] - 2.5) / .12)
            if distance == 3 and hi[1] == 2.4:    # free mass and radius: stay inside the table
                g_ = logg(p[1], p[2])
                prior.append(1e2 * max(0, 13.7 - g_, g_ - 14.9))
        return np.r_[r, prior]
    best = None
    for x in starts:
        p = np.r_[x, 2.2, .9]
        for _ in range(4):
            if like.cal == 'full':
                like.set_calibration(pars(p))
            W = whitener(p)
            o = least_squares(residual, p, bounds=(lo, hi), args=(W,), x_scale=np.maximum(np.abs(p) * .1, .02))
            p = o.x
        c = like.chi2(*pars(p))[0]
        if best is None or c < best[0]:
            best = c, p
    return best


if __name__ == '__main__':
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument('--spectra', default='spectra')
    o = a.parse_args()
    t = Tables()
    out = []
    for low in (1.2, .4):
        sp = [Spectrum(o.spectra, b, c, 20, low if c == 'pn' else .4, 8., t.E) for b in OBS for c in CAMERAS if (b, c) != ('0722090101', 'mos1')]
        for cal, label in (('scale', 'photon noise'), ('full', 'with calibration errors')):
            like = Likelihood(sp, t, calibration=cal, knots=Likelihood.WIDE)
            for name, (flux, starts, lo, hi, d) in models(t).items():
                c, p = fit(like, flux, starts, lo, hi, d)
                free = len(p) - 1 - (d is not None)      # dust strength and distance are held by their priors
                dof = like.n - free
                extra = ''
                if 'blackbod' in name:
                    extra = ' '.join('kT %.3f keV R %.1f km;' % (p[i], KM_PER_NORM * np.exp(p[i + 1] / 2)) for i in range(0, len(p) - 2, 2))
                elif 'area free' in name:
                    extra = 'T %.2f MK, %.0f%% of the surface at 2.5 kpc;' % (p[0], 100 * np.exp(p[1]))
                elif 'spot' in name:
                    extra = 'cool %.2f MK, hot %.2f MK on %.1f%%;' % (p[0], p[1], 100 * p[2])
                else:
                    extra = 'T %.2f MK, M %.2f Suns, R %.1f km;' % tuple(p[:3])
                extra += ' NH %.2f, dust %.2f' % (p[-2], p[-1])
                out.append([name, low, label, '%.1f' % c, dof, '%.2g' % chi2.sf(c, dof), extra])
                print('pn from %.1f keV, %-24s %-54s %7.1f / %d  p %-8.2g %s' % (low, label, name, c, dof, chi2.sf(c, dof), extra), flush=True)
    with open(os.path.join(HERE, 'rivals_refit.csv'), 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['model', 'pn_from_kev', 'errors', 'chi_square', 'dof', 'p', 'best_fit'])
        w.writerows(out)
