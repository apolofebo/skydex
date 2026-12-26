#!/usr/bin/env python3
"""The same question put to XSPEC itself: its own folding, fit statistic and minimiser, no calibration errors.

Needs XSPEC with its Python module, astropy, and the spectra from extract_xmm.sh.

    python fit_xspec.py 2022    the setup of the 2022 paper: 50 arcsec circle, one dust sheet at 0.88 of the way, scattering column = absorption column
    python fit_xspec.py even    50 arcsec circle, dust spread evenly along the way
    python fit_xspec.py three   50 arcsec circle, the three dust sheets that fit the X-ray images
    add 20 as a second argument for the 20 arcsec circle

Eight spectra of 2007 to 2013, 0.4 to 8 keV, at least one count per bin, cstat with background (the W statistic), 2.5 kpc,
one star for all spectra and no free levels between them.
The mass is stepped, radius, temperature and absorption are fitted at each step; then the mass is set free.
"""
import os
import sys

import numpy as np
import xspec as X
from astropy.io import fits

MASSES = [.6, .77, 1., 1.2, 1.4, 1.6, 1.8]
# (strength relative to the absorption column, place between us = 0 and the star = 1)
DUST = {'2022': [(1., .88)],
        'even': [(.1, x) for x in np.arange(.05, .98, .1)],
        'three': [(.16, .92), (.23, .78), (.52, .30)]}
SPECTRA = [('0405680201', 'pn'), ('0694030101', 'pn'), ('0722090101', 'pn'), ('0405680201', 'mos1'), ('0405680201', 'mos2'),
           ('0694030101', 'mos1'), ('0694030101', 'mos2'), ('0722090101', 'mos2')]


def group(src, rmf, out):
    """at least 1 count and about a third of the energy resolution per bin, edges at 0.4 and 8 keV"""
    with fits.open(src) as h, fits.open(rmf) as r:
        t, e = h['SPECTRUM'], r['EBOUNDS'].data
        c, lo, hi = t.data['COUNTS'], e['E_MIN'], e['E_MAX']
        g, total, first = np.ones(len(c), int), 0, 0
        for i in range(1, len(c)):
            total += c[i - 1]
            width = (.055 + .02 * np.sqrt(max(hi[i - 1], .2))) / 3
            edge = min(abs(lo[i] - .4), abs(lo[i] - 8.)) < 1e-4
            if edge or (total >= 1 and hi[i - 1] - lo[first] >= width - 1e-9):
                total, first = 0, i
            else:
                g[i] = -1
        keep = [q for q in t.columns if q.name not in ('GROUPING', 'QUALITY')]
        new = [fits.Column(name='GROUPING', format='I', array=g), fits.Column(name='QUALITY', format='I', array=0 * g)]
        n = fits.BinTableHDU.from_columns(fits.ColDefs(keep + new), header=t.header, name='SPECTRUM')
        for k in ('GROUPING', 'QUALITY'):
            n.header.remove(k, ignore_missing=True)
        for k in ('RESPFILE', 'ANCRFILE', 'BACKFILE', 'CORRFILE'):
            n.header[k] = 'NONE'
        fits.HDUList([fits.PrimaryHDU(), n]).writeto(out, overwrite=True)


def main(mode, radius):
    dust = DUST[mode]
    X.Xset.chatter = X.Xset.logChatter = 0
    X.Xset.abund, X.Xset.xsect = 'wilm', 'vern'
    X.Fit.statMethod, X.Fit.query, X.Fit.nIterations = 'cstat', 'yes', 200
    names = [os.path.join('spectra', '%s_%s_%d' % (o, c, radius)) for o, c in SPECTRA]
    load = []
    for i, n in enumerate(names):
        g = n + '_grouped.pha'
        group(n + '_src.pha', n + '.rmf', g)
        load.append('%d:%d %s' % (i + 1, i + 1, g))
    X.AllData(' '.join(load))
    for i, n in enumerate(names):
        s = X.AllData(i + 1)
        s.response, s.response.arf, s.background = n + '.rmf', n + '.arf', n + '_bkg.pha'
        s.ignore('**-0.4 8.0-**')

    # star behind gas and dust, plus the star next to it (hot gas, kT 0.6 keV, almost all of it outside 20 arcsec)
    m = X.Model('TBabs*%s*carbatm + TBabs*apec' % '*'.join(['xscat'] * len(dust)))
    p = [getattr(m, c) for c in m.componentNames]
    gas, sheets, star, gas2, near = p[0], p[1:-3], p[-3], p[-2], p[-1]
    gas.nH = 2.15
    for s, (w, x) in zip(sheets, dust):
        s.NH.link = '%.4f*p%d' % (w, gas.nH.index)      # with decimals: XSPEC reads a bare 1 as parameter 1
        s.Xpos, s.Rext, s.DustModel = x, radius, 1        # 1 = the grain sizes of Mathis, Rumpl and Nordsieck
        for q in (s.Xpos, s.Rext, s.DustModel):
            q.frozen = True
    star.T, star.NSmass, star.NSrad, star.norm = 2.15, 1., 10.5, (10 * .399) ** 2
    star.norm.frozen = True                               # norm = (10 kpc / distance)^2
    gas2.nH, near.kT, near.Abundanc, near.Redshift, near.norm = 2.5, .6, 1, 0, 1.45e-4 * (1. if radius > 30 else .08)
    for q in (gas2.nH, near.kT, near.norm):
        q.frozen = True

    def show(label):
        print('%s, %d arcsec, %s: mass %.2f, cstat %.1f / %d, radius %.2f km, NH %.3f, T %.3f MK' % (
            mode, radius, label, star.NSmass.values[0], X.Fit.statistic, X.Fit.dof, star.NSrad.values[0], gas.nH.values[0], star.T.values[0]), flush=True)
        return X.Fit.statistic, star.NSmass.values[0], star.NSrad.values[0], gas.nH.values[0], star.T.values[0]
    found = []
    for M in MASSES:
        star.NSmass = M
        star.NSmass.frozen = True
        star.NSrad = max(10.5, 4.6 * M)
        X.Fit.perform()
        found.append(show('mass held'))
    _, star.NSmass, star.NSrad, gas.nH, star.T = min(found)
    star.NSmass.frozen = False
    X.Fit.perform()
    show('mass free')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '2022', int(sys.argv[2]) if len(sys.argv) > 2 else 50)
