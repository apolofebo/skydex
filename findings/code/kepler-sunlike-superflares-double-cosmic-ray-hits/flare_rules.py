"""The rules a candidate must pass in the second round. Set on planted flares, on upside-down light curves and, for Kepler, on light curves run backwards."""
import numpy as np


def kepler_light_curve(x):
    """Columns come from kepler_fit.py. The final counts also ask for x.fsnr > 12."""
    s = x.r0 + x.r1
    m = x.r2.fillna(0).clip(lower=0) + x.r3.fillna(0).clip(lower=0)
    return ((x.fsnr > 8) & (x.fade > 4) & (x.drev > 9) & (x.dsym > 4) & (x.chi < 1.8 * (x.nn - 5) + 0.06 * x.fsnr**2)
            & (x.pre < np.maximum(4, 0.2 * x.fsnr)) & (x.miss < 0.2) & (x.nn >= 36) & (x.fw <= 100) & (s < 0.95 * (s + m)))


def kepler_pixels(y):
    """Extra light on the star, with the star's shape. Offsets in arcsec, from pixel_position.py."""
    return ((y.off < np.maximum(0.7, 3 * y.eoff)) & (y.eoff < 0.6) & (y.psn > 5)
            & (y.pc2 / y.np < np.maximum(4, 2 + 0.015 * y.fsnr**2)) & (y.pos < np.maximum(1.0, 3 * y.epos)))


def tess(x):
    """Columns come from tess_fit.py; clu = events on other stars of the sector within the same 40 minutes, nneg7 = dips above 7 sigma in the light curve."""
    return ((x.fsnr > 7) & (x.dsym > 4) & (x.drev > 9) & (x.chi < 1.6 + 0.05 * x.fsnr) & (x.sn2 > 5) & (x.sn2 > 0.45 * x.fsnr) & (x.run >= 3)
            & (x.miss < 0.35) & (x.fw > 1) & (x.fw <= 32) & ((abs(x.dbg) < 5 * x.ebg) | (abs(x.dbg) < 0.3 * abs(x.dsap))) & (x.clu < 5) & (x.nneg7 < 3))


def tess_on_star(x):
    """Light centred on the star, arcsec."""
    return (x.epos < 3) & ~((x.pos > 3 * x.epos) & (x.pos > 2))
