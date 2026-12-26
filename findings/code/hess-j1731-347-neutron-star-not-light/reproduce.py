#!/usr/bin/env python3
"""Recomputes the numbers of this entry from the small tables beside it.

  a  the glow test: how much light the dust in front of the star spreads around it, seen and predicted
  b  the masses, from thinned samples of the fits
  c  the pn and MOS cameras against five other X-ray cameras near 1 keV

Needs numpy and scipy, runs in under a minute, prints everything and writes results.json.
"""
import csv
import json
import os
from collections import OrderedDict

import numpy as np
from scipy.special import gamma, j1, kv

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = {}


def rows(name):
    with open(os.path.join(HERE, name), newline='') as f:
        return list(csv.DictReader(f))


# ---------------------------------------------------------------- a: scattering by dust
# A grain of radius a scatters like a small sphere (Rayleigh-Gans). Grain sizes follow a^-3.5 from 0.005 to 0.25 um
# (Mathis, Rumpl and Nordsieck 1977). The Fourier transform of the pattern of one sphere is known in closed form,
# so light scattered once, twice or more often comes out of one exponential.
ARCSEC = np.pi / 180 / 3600


def sphere(z):
    """Fourier transform of the scattering pattern of a sphere, z = shift / radius; 1 at 0, zero beyond 2."""
    z = np.clip(z, 1e-9, 2)
    r = np.sqrt(np.maximum(1 - z * z / 4, 0))
    s = r * (1 + z * z / 8) + z * z / 2 * (1 - z * z / 16) * np.log(z / (2 + np.sqrt(np.maximum(4 - z * z, 0))))
    return np.where(z >= 2, 0, s)


_a = np.geomspace(0.005, 0.25, 400)
_w = _a ** 0.5 * _a                         # scattering power per size: a^4 times a^-3.5, in steps of ln a
_shift = np.r_[0, np.geomspace(1e-5, 2, 4000)]
_mean = np.array([1.] + [(_w * sphere(s / _a)).sum() / _w.sum() for s in _shift[1:]])


def pattern(k, kev, x):
    """Transform of the light scattered once by dust at x (0 = us, 1 = the star); k in 1/arcsec."""
    wavelength = 1.239842e-3 / kev          # um
    return np.interp((1 - x) * k / ARCSEC * wavelength / (2 * np.pi), _shift, _mean, right=0.)


def grain_strength(kev):
    """Optical depth of the same grains at NH = 2.1e22 from the Rayleigh-Gans formula itself."""
    th = np.geomspace(0.05, 3e4, 3000) * ARCSEC
    k = 2 * np.pi * kev / 1.239842e-3
    a = np.geomspace(0.005, 0.25, 80)
    u = k * a[None] * th[:, None]
    phi = np.where(u < 1e-2, 1 - u * u / 10, 3 * (np.sin(u) - u * np.cos(u)) / np.maximum(u, 1e-9) ** 3)
    s = 0
    for norm, rho in ((10 ** -25.11, 3.3), (10 ** -25.16, 2.26)):    # silicate, graphite (Draine and Lee 1984)
        f = 2.8179e-13 * rho * 0.5 * 6.02214e23 * 4 / 3 * np.pi * (a * 1e-4) ** 3
        y = norm * (a * 1e-4) ** -3.5 * (f * phi) ** 2 * a * 1e-4
        s = s + np.sum((y[:, 1:] + y[:, :-1]) / 2 * np.diff(np.log(a)), axis=1)
    y = s * th
    return 2 * np.pi * np.sum((y[1:] + y[:-1]) / 2 * np.diff(th)) * 2.1e22


_t = rows('tables/scattering_strength.csv')
_te = np.array([float(r['kev']) for r in _t])
_tt = np.array([float(r['optical_depth_for_NH_2.1e22']) for r in _t])


def strength(kev):
    return np.interp(kev, _te, _tt)


EVEN = [((i + .5) / 40, 1 / 40) for i in range(40)]
LAYOUTS = OrderedDict([('2022 sheet', [(.88, 1.)]), ('evenly spread', EVEN),
                       ('three sheets', [(.92, .16), (.78, .23), (.30, .52)])])


class Rings:
    """Light inside circles of given radii, for a point source seen through dust and a slightly blurred telescope."""

    def __init__(self, radii, blur=0.9, slope=3.0, dk=2e-3, kmax=8.):
        self.k = (np.arange(int(kmax / dk)) + .5) * dk
        r = np.asarray(radii, float)
        self.J = r[:, None] * j1(r[:, None] * self.k[None]) * dk
        n, u = slope - 1, self.k * blur
        self.blur = 2 / gamma(n) * (u / 2) ** n * kv(n, u)

    def inside(self, kev, layout, scale=1., tau=strength):
        """(all light, unscattered light) inside each radius; the star sends 1."""
        t = tau(kev) * scale
        e = sum(w * (1 - pattern(self.k, kev, x)) for x, w in layout) if layout else 0 * self.k
        direct = np.exp(-t * sum(w for _, w in layout))
        return self.J @ (np.exp(-t * e) * self.blur), direct * (self.J @ self.blur), direct


class Image:
    """One Chandra image: photons per ring and energy band."""

    def __init__(self, obsid):
        q = [r for r in rows('tables/chandra_rings.csv') if r['obsid'] == obsid]
        g = lambda n: np.array([float(r[n]) for r in q]).reshape(6, -1)
        self.photons, self.kev = g('photons'), g('mean_kev')[:, 0]
        self.area, self.ring = g('effective_area_arcsec2'), g('ring_area_arcsec2')[0]
        self.mirror = g('share_of_mirror_image')
        self.edges = np.r_[g('r_in_arcsec')[0], g('r_out_arcsec')[0, -1]]
        # inside 4 arcsec two photons often arrive in one frame and count as one or none
        p = [float(r['recorded_over_true_inside_4_arcsec']) for r in rows('tables/chandra_pileup.csv') if r['obsid'] == obsid]
        self.cover = self.area / self.ring
        self.cover[:, 0] = p
        self.rings = Rings(self.edges)

    def light(self, layout, scale=1., tau=strength):
        """Share of the star's light in each ring and band."""
        out = []
        for i, e in enumerate(self.kev):
            total, direct, d = self.rings.inside(e, layout, scale, tau)
            total[0] = direct[0] = 0
            out.append(np.maximum(np.diff(total - direct), 0) + d * self.mirror[i])
        return np.array(out)

    def fit(self, light, last=18):
        """Star level and flat background per band by Poisson likelihood; returns -2 ln L and the backgrounds."""
        c, bg = 0, 0
        for i in range(6):
            M = np.array([light[i] * self.cover[i], self.area[i]]).T[:last]
            n = self.photons[i][:last]
            v = np.maximum(n, 1.)
            for _ in range(12):
                p = np.linalg.solve(M.T @ (M / v[:, None]), M.T @ (n / v))
                v = np.maximum(M @ p, 1e-3)
            c += 2 * np.sum(v - n + np.where(n > 0, n * np.log(np.maximum(n, 1e-9) / v), 0))
            bg += p[1]
        return c, bg

    def predict(self, light):
        """Photons per ring if the star has the brightness recorded inside 4 arcsec."""
        level = self.photons[:, 0] / (light[:, 0] * self.cover[:, 0])
        return (level[:, None] * light * self.cover).sum(0)


def glow():
    print('a. THE GLOW TEST\n')
    img = [Image('9139'), Image('22423')]
    e = img[0].edges
    use = (e[:-1] >= 11) & (e[1:] <= 56)
    scale = 2.25 / 2.1                       # NH = 2.25e22, as in the 2022 paper
    seen = sum(d.photons.sum(0) for d in img)
    area = sum(d.area.mean(0) for d in img) / 2
    back = sum(d.fit(d.light(EVEN, scale), last=21)[1] for d in img)
    pred = {n: sum(d.predict(d.light(l, scale)) for d in img) for n, l in LAYOUTS.items()}
    pred['no dust'] = sum(d.predict(d.light([])) for d in img)
    own = {n: sum(d.predict(d.light(LAYOUTS[n], scale, grain_strength)) for d in img)[use].sum() for n in ('2022 sheet', 'evenly spread')}
    net = seen - back * area
    print('Photons of 1.0 to 2.6 keV in both Chandra images (2008 and 2021), background %.4f per square arcsec taken off' % back)
    print('%14s %8s' % ('ring, arcsec', 'seen') + ''.join('%15s' % n for n in pred))
    for i in np.where(use)[0]:
        print('%6.0f to %4.0f %8.0f' % (e[i], e[i + 1], net[i]) + ''.join('%15.0f' % p[i] for p in pred.values()))
    s, err = net[use].sum(), np.sqrt(seen[use].sum())
    print('%14s %8.0f' % ('11 to 56', s) + ''.join('%15.0f' % p[use].sum() for p in pred.values()))
    print('counting error of the sum: %.0f' % err)
    print('with the strength of the grain formula too: 2022 sheet %.0f, evenly spread %.0f' % (own['2022 sheet'], own['evenly spread']))
    OUT['glow'] = dict(seen=round(s), error=round(err), background_per_arcsec2=round(back, 4),
                       predicted={n: round(p[use].sum()) for n, p in pred.items()},
                       predicted_with_formula_strength={n: round(v) for n, v in own.items()})
    print('\nBest strength (1 = the column of the X-ray absorption, NH 2.1e22) from these two images, rings out to 210 arcsec:')
    grid = np.arange(.1, 1.81, .02)
    OUT['strength'] = {}
    for n, l in LAYOUTS.items():
        c = np.array([sum(d.fit(d.light(l, g))[0] for d in img) for g in grid])
        i = int(np.argmin(c))
        one = c[np.argmin(abs(grid - 1))]
        ok = grid[c < c[i] + 1]
        print('  %-14s best %.2f (%.2f to %.2f), -2 ln L %.0f; at strength 1: %.0f' % (n, grid[i], ok[0], ok[-1], c[i], one))
        OUT['strength'][n] = dict(best=round(float(grid[i]), 2), fit=round(c[i], 1), fit_at_1=round(one, 1))

    print('\nXMM-Newton: light inside 50 over light inside 20 arcsec, 1.0 where the dust spreads nothing')
    q = rows('tables/xmm_ring_ratio.csv')
    circ = Rings([20, 50], blur=.5)
    f = lambda n, i: float(q[i][n])
    print('  camera  keV          seen            2022 sheet  even   |  own formula: 2022 sheet  even  three sheets')
    chi, mine = {}, {}
    for i, r in enumerate(q):
        kev = np.sqrt(f('kev_from', i) * f('kev_to', i))
        v, s = f('light_50_over_20_arcsec', i), f('error', i)
        o = []
        if kev < 3:
            for n, l in LAYOUTS.items():
                t = circ.inside(kev, l)[0]
                d = circ.J @ circ.blur
                o.append(t[1] / t[0] / (d[1] / d[0]))
        for n, p in (('2022 sheet', f('xscat_2022_sheet', i)), ('evenly spread', f('xscat_even', i))):
            chi.setdefault((r['camera'], n), []).append(((v - p) / s) ** 2)
        if o:
            print('  %-6s %.2f-%.2f  %.3f +- %.3f    %.3f       %.3f  |  %22.3f %6.3f %8.3f' % (r['camera'], f('kev_from', i), f('kev_to', i), v, s, f('xscat_2022_sheet', i), f('xscat_even', i), *o))
    OUT['xmm_rings'] = {}
    for (c, n), v in chi.items():
        print('  %-4s chi-square of 9 bands, photon noise only, %-14s %7.0f' % (c, n, sum(v)))
        OUT['xmm_rings'][c + ', ' + n] = round(sum(v), 1)


# ---------------------------------------------------------------- b: masses
FILES = OrderedDict([('four_steps', 'The four steps (50 arcsec circle, 2.5 kpc)'),
                     ('second_analysis', 'A second analysis that fixed its method before fitting a mass'),
                     ('distances_carbatm', 'Mass against distance, carbatm (20 arcsec, image dust, pn above 1.2 keV)'),
                     ('distances_nsx', 'Mass against distance, nsx (the same)'),
                     ('set_C', 'Plan set C, the 2014 observation alone (20 arcsec, image dust)'),
                     ('set_D', 'Plan set D, everything together (20 arcsec, image dust)'),
                     ('plan_as_written', 'The plan exactly as written (50 arcsec, 2022 dust, all light)')])


def masses():
    print('\n\nb. THE MASSES (Suns; radius in km), from thinned samples\n')
    full = {(r['samples_file'], r['case']): r for r in rows('tables/masses.csv')}
    OUT['masses'], worst = {}, 0
    for name, title in FILES.items():
        print(title)
        s = OrderedDict()
        for r in rows('samples/%s.csv' % name):
            s.setdefault(r['case'], []).append((float(r['mass_suns']), float(r['radius_km'])))
        o = OUT['masses'][name] = {}
        for c, v in s.items():
            m, r = np.array(v).T
            q, k = np.percentile(m, [2.5, 16, 50, 84, 97.5]), np.percentile(r, [16, 50, 84])
            p = np.mean(m < 1), np.mean(m < 1.17)
            print('  %-32s %.2f  68%% %.2f to %.2f  95%% %.2f to %.2f  P(<1.0) %.2f  P(<1.17) %.2f  radius %4.1f (%.1f to %.1f)' % (c, q[2], q[1], q[3], q[0], q[4], *p, k[1], k[0], k[2]))
            o[c] = dict(median=round(q[2], 3), range68=[round(q[1], 3), round(q[3], 3)], range95=[round(q[0], 3), round(q[4], 3)],
                        p_below_1=round(p[0], 3), p_below_1_17=round(p[1], 3), radius=[round(x, 2) for x in k])
            worst = max(worst, abs(q[2] - float(full[name, c]['mass_median'])))
        print()
    print('Largest difference between a median here and in the full chain: %.3f Suns' % worst)


# ---------------------------------------------------------------- c: other telescopes
def telescopes():
    print('\n\nc. OTHER TELESCOPES AT 0.9 TO 1.1 keV\n')
    print('Counts over what a smooth model fitted to the MOS cameras predicts (scaled at 1.5 to 4 keV)')
    band = {r['telescope']: r for r in rows('tables/telescope_bands.csv')}
    mos, pn = [(float(band[n]['ratio_0.9-1.1_keV']), float(band[n]['error_0.9-1.1_keV'])) for n in ('XMM MOS', 'XMM pn')]
    print('  XMM MOS %.2f +- %.2f, XMM pn %.2f +- %.2f' % (*mos, *pn))
    ratio, shift = np.linspace(0, 3, 1501), np.linspace(-4, 4, 161)
    calib = 0.10                              # one calibration error of 10% per telescope

    def like(r, c):
        n, b, p = float(r['counts']), float(r['background']), float(r['predicted_if_MOS_model_is_right'])
        mu = np.maximum(ratio[:, None] * p * np.maximum(1 + c * shift[None], .05) + b, 1e-3)
        return n * np.log(mu) - mu

    def summary(l):
        p = np.exp(l - l.max())
        c = np.cumsum(p) / p.sum()
        return np.interp([.16, .5, .84], c, ratio)

    def versus(l, t):
        w = np.exp(-.5 * ((ratio - t[0]) / t[1]) ** 2)
        return np.log((np.exp(l - l.max()) * w).sum() / w.sum())

    group, total, OUT['telescopes'] = OrderedDict(), 0, {}
    for r in rows('tables/telescopes_0.9-1.1_keV.csv'):
        group[r['telescope']] = group.get(r['telescope'], 0) + like(r, calib)
        q = summary(like(r, 0)[:, 80])
        print('  %-16s %4.0f counts, %5.1f background, %5.1f expected: %.2f +%.2f -%.2f (counting only)' % (r['observation'], float(r['counts']), float(r['background']), float(r['predicted_if_MOS_model_is_right']), q[1], q[2] - q[1], q[1] - q[0]))
    for n, l in list(group.items()) + [('all together', None)]:
        if l is not None:
            m = l.max()
            l = np.log(np.exp(l - m - .5 * shift[None] ** 2).sum(1))
            total = total + l
        else:
            l = total
        q, d = summary(l), versus(l, mos) - versus(l, pn)
        print('  %-13s %.2f +%.2f -%.2f with 10%% calibration error; ln likelihood MOS over pn %.1f' % (n, q[1], q[2] - q[1], q[1] - q[0], d))
        OUT['telescopes'][n] = dict(ratio=round(q[1], 3), plus=round(q[2] - q[1], 3), minus=round(q[1] - q[0], 3), ln_mos_over_pn=round(d, 2))
    print('  all other telescopes, band by band (counting errors only):')
    for b in ('0.8-0.95', '0.95-1.1', '1.1-1.2', '1.2-1.35', '1.35-1.5', '1.5-2', '2-4'):
        t = [(float(band[n]['ratio_%s_keV' % b]), float(band[n]['error_%s_keV' % b])) for n in ('XMM MOS', 'XMM pn', 'all telescopes')]
        print('    %-9s keV  MOS %.2f +- %.2f   pn %.2f +- %.2f   others %.2f +- %.2f' % (b, *t[0], *t[1], *t[2]))


if __name__ == '__main__':
    glow()
    masses()
    telescopes()
    with open(os.path.join(HERE, 'results.json'), 'w') as f:
        json.dump(OUT, f, indent=1, default=float)
        f.write('\n')
