"""AT 2022jai: WISE stacks up to 2020 against stacks up to 2024 (unWISE), same aperture on the galaxy and its neighbours.
Cutouts: http://unwise.me/cutout_fits?version=neo7&ra=141.55134&dec=4.83106&size=120&bands=12 (and version=neo11),
unpacked into the folders neo7/ and neo11/."""
import glob
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import maximum_filter

RA, DE = 141.55134, 4.83106


def flux(image, wcs, ra, de, r=1.8):
    x, y = wcs.all_world2pix(ra, de, 0)
    yy, xx = np.indices(image.shape)
    q = np.hypot(xx - x, yy - y)
    return (image[q < r] - np.median(image[(q > 5) & (q < 9)])).sum()


for band in (1, 2):
    a, c = (fits.open(glob.glob(f"{d}/*w{band}-img-m.fits")[0])[0] for d in ("neo7", "neo11"))
    wa, wc = WCS(a.header), WCS(c.header)
    peaks = np.argwhere((maximum_filter(a.data, 5) == a.data) & (a.data > 15))
    stars = []
    for y, x in peaks:
        if 6 < x < a.data.shape[1] - 7 and 6 < y < a.data.shape[0] - 7:
            ra, de = wa.all_pix2world(x, y, 0)
            stars.append((float(ra), float(de), flux(a.data, wa, ra, de), flux(c.data, wc, ra, de)))
    stars = np.array(stars)
    t = flux(a.data, wa, RA, DE), flux(c.data, wc, RA, DE)
    k = (np.hypot(stars[:, 0] - RA, stars[:, 1] - DE) * 3600 > 8) & (stars[:, 2] > 0.4 * t[0]) & (stars[:, 2] < 4 * t[0])
    r = stars[k, 3] / stars[k, 2]
    print(f"W{band}: galaxy {t[1] / t[0]:.3f}, {k.sum()} neighbours median {np.median(r):.3f} scatter {r.std():.3f}")
