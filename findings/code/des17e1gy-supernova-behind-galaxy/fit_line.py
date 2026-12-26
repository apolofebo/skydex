"""Fit the extra emission line in the public OzDES spectrum of the front galaxy.

Compares: no line, one narrow line, the oxygen pair [O II] 3727/3730, and one line of free width.
Wavelengths are as in the public file: air, with a constant shift of +0.6 A. Needs numpy and pandas.
"""
import os
import numpy as np, pandas as pd
d = pd.read_csv(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spectrum_line_region.csv'))
d = d[(d.wavelength_A > 7943) & (d.wavelength_A < 8010)]; w, f, e = d.values.T
SIG = 5.32 / 2.3548                               # sharpness of the spectrograph, FWHM 5.32 A
gauss = lambda c, s=SIG: np.exp(-.5 * ((w - c) / s)**2)
seen = lambda rest, z: rest * (1 + z) / 1.0002755 + 0.6


def fit(*lines):
    A = np.array([np.ones_like(w), w - 7975, *lines]).T / e[:, None]
    c = np.linalg.lstsq(A, f / e, rcond=None)[0]
    return ((f / e - A @ c)**2).sum(), c, np.sqrt(np.diag(np.linalg.inv(A.T @ A)))


print('points %d' % len(w)); print('no line          chi2 %.1f' % fit()[0])
print('one narrow line  chi2 %.1f' % min(fit(gauss(c))[0] for c in np.arange(7966, 7985, .1)))
x2, z = min((fit(gauss(seen(3727.092, z)), gauss(seen(3729.875, z)))[0], z) for z in np.arange(1.136, 1.143, .00005))
_, c, s = fit(gauss(seen(3727.092, z)), gauss(seen(3729.875, z)))
print('oxygen pair      chi2 %.1f  at z %.4f, ratio 3730/3727 %.2f' % (x2, z, c[3] / c[2]))
print('one wider line   chi2 %.1f, FWHM %.1f A' % min((fit(gauss(c, s))[0], s * 2.3548) for c in np.arange(7966, 7985, .25) for s in np.arange(2, 9, .1)))
