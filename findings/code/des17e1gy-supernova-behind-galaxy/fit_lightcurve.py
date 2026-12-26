"""Fit a normal type Ia supernova (SALT3-NIR) to the light curve of DES17E1gy at any redshift.

Prints, for each redshift: chi2, stretch, colour, how many magnitudes brighter than a normal type Ia
the supernova is, and what the VISTA J band should show when only the DES r, i, z points are fitted.
Needs: numpy, pandas, scipy, astropy, sncosmo (downloads its own model and filter files).
Usage: python3 fit_lightcurve.py [redshift ...]
"""
import sys, os, warnings
import numpy as np, pandas as pd, sncosmo
from scipy.optimize import least_squares
from astropy.cosmology import FlatLambdaCDM
warnings.filterwarnings('ignore')
HERE = os.path.dirname(os.path.abspath(__file__))
FLOOR, EBV_MW = 0.05, 0.0095                      # model error 5 percent; Milky Way dust
ALPHA, BETA, M_IA = 0.145, 3.1, -19.36            # standard type Ia brightness, H0 70, matter 0.3
j = pd.read_csv(os.path.join(HERE, 'vista_J_filter.csv'))
sncosmo.register(sncosmo.Bandpass(j.wavelength_A.values, j.transmission.values, name='vistaj'), force=True)
FILTER = dict(r='desr', i='desi', z='desz', J='vistaj')
p = pd.read_csv(os.path.join(HERE, 'lightcurve.csv'))


def fit(z, bands):
    m = sncosmo.Model('salt3-nir', effects=[sncosmo.CCM89Dust()], effect_names=['mw'], effect_frames=['obs'])
    d = {b: p[p.band == b] for b in bands}

    def flux(q, b, t):
        m.set(z=z, t0=q[0], x0=np.exp(q[1]), x1=q[2], c=q[3], mwebv=EBV_MW)
        return m.bandflux(FILTER[b], t, zp=23.9, zpsys='ab')

    def res(q, prior=True):
        r = [(g.flux.values - (y := flux(q, b, g.mjd.values))) / np.hypot(g.err.values, FLOOR * y) for b, g in d.items()]
        return np.concatenate(r + ([[q[2], q[3] / 0.1]] if prior else []))

    m.set(z=z, t0=58006, x0=1., x1=0, c=0)
    q0 = np.log(6.5 / m.bandflux('desz', 58006., zp=23.9, zpsys='ab'))
    best = min((least_squares(res, [t, q0, 0, 0], x_scale=[3, .3, .5, .05]) for t in (57999, 58006, 58012)), key=lambda s: s.cost)
    q = best.x; flux(q, 'z', 58006.)
    mB = m._source.peakmag('bessellb', 'ab') + 0.09
    expected = M_IA - ALPHA * q[2] + BETA * q[3] + FlatLambdaCDM(H0=70, Om0=.3).distmod(z).value
    return q, (res(q, False)**2).sum(), sum(map(len, d.values())), expected - mB, flux


if __name__ == '__main__':
    for z in [float(x) for x in sys.argv[1:]] or [0.45, 0.8, 1.0, 1.139, 1.25]:
        try: q, c2, n, dm, _ = fit(z, 'rizJ')
        except ValueError: q, c2, n, dm, _ = fit(z, 'izJ'); print('  (r outside the model at this redshift)')
        print('z %.3f  chi2 %.1f for %d points  peak MJD %.1f  x1 %+.2f  c %+.3f  too bright by %.2f mag = %.1f times' % (z, c2, n, q[0], q[2], q[3], dm, 10**(.4 * dm)))
    q, c2, n, dm, flux = fit(1.139, 'riz'); g = p[p.band == 'J']; y = flux(q, 'J', g.mjd.values); w = 1 / g.err.values**2
    a = (g.flux.values * y * w).sum() / (y * y * w).sum()
    print('J band, predicted from r, i, z alone at z 1.139: measured / predicted = %.2f +- %.2f' % (a, (y * y * w).sum()**-.5))
