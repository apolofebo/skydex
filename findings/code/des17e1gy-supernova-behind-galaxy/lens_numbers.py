"""Simple lens numbers: a round isothermal galaxy at z 0.4496, a supernova at z 1.139 seen 1.45 arcsec from its centre."""
import numpy as np
from astropy.cosmology import FlatLambdaCDM
c = FlatLambdaCDM(H0=70, Om0=.3); D_s = c.angular_diameter_distance(1.139).value; D_ls = c.angular_diameter_distance(.4496, 1.139).value
ring = lambda sigma: 4 * np.pi * (sigma / 299792.458)**2 * D_ls / D_s * 206264.8
for sigma in (145, 185, 225, 250, 300):
    b = ring(sigma); print('%d km/s: Einstein radius %.2f arcsec, magnification at 1.45 arcsec %.2f, second image: %s' % (sigma, b, 1 / (1 - b / 1.45), 'yes' if 1.45 < 2 * b else 'no'))
s = np.random.default_rng(1).normal(185, 40, 200000); s = s[(s > 60) & (ring(s) < 1.4)]; m = 1 / (1 - ring(s) / 1.45)
print('185 +- 40 km/s: median %.2f, 68%% %.2f to %.2f, 95%% %.2f to %.2f' % tuple(np.percentile(m, [50, 16, 84, 2.5, 97.5])))
