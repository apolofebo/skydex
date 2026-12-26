"""The star on the Hubble image in F547M of 24 October 1999, whose three brightest pixels are at the limit of the converter (4095 counts).
python3 hubble_1999.py FOLDER   FOLDER holds the chips as for early_hubble.py (u5d10301r in F547M; u5d10302r to u5d10304r in F631N, minutes later;
ua1a0201m and ua1a0202m of 2008) and the public file STDPSF_WFPC2_F555W.fits (STScI). Needs numpy, scipy, astropy.
On each image the star's profile is made from the comparison stars on that same image, then fitted to the pixels that are not full."""
import os, sys
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import gaussian_filter, map_coordinates, median_filter, spline_filter
from scipy.optimize import least_squares
from early_hubble import OTHERS, STAR, centre

FULL, n = 3440, 9                                   # counts above the bias level that are certainly below the limit; half width of a stamp
Y0, X0 = np.mgrid[-n:n + 1, -n:n + 1]


def model(spline, u, v): return map_coordinates(spline, [50 + 4 * (Y0 - v), 50 + 4 * (X0 - u)], order=3, prefilter=False)


def fit(q, x, y, spline, gain, error=.04):
    i, j = int(round(x)), int(round(y)); c = q[j - n:j + n + 1, i - n:i + n + 1]; r = np.hypot(X0 - x + i, Y0 - y + j); sky = c[(r > 6) & (r < 9.5)]
    b = np.median(sky); s = max(1.48 * np.median(abs(sky - b)), 1); use = (r < 3.5) & (c < FULL)
    def rest(p): m = p[0] * model(spline, p[1], p[2]); return ((c - b - m) / np.sqrt(s ** 2 + np.clip(m, 0, None) / gain + (error * m) ** 2))[use]
    f = max((c - b)[use].sum(), 50); p = least_squares(rest, [f, x - i, y - j], loss="soft_l1", f_scale=2, x_scale=[f / 20, .05, .05]).x
    return p[0], p[1], p[2], c - b, s, i, j, b


def profile(q, places, psf, gain):
    """Correct the library profile with the stars of this image, five rounds."""
    g = np.arange(0, 101, 4); V, U = np.meshgrid(g, g, indexing="ij"); vv, uu = np.mgrid[0:101, 0:101]
    for _ in range(5):
        spline = spline_filter(psf); pts = []
        for x, y in places:
            f, u, v, c, s, i, j, b = fit(q, x, y, spline, gain, .08); r = np.hypot(X0 - u, Y0 - v); k = (r < 8) & (c + b < FULL)
            pts.append(np.c_[(X0 - u)[k], (Y0 - v)[k], (c / f - model(spline, u, v))[k], (np.sqrt(s ** 2 + np.clip(c, 0, None) / gain + (.05 * c) ** 2) / f)[k]])
        a = np.vstack(pts); change = np.zeros(U.shape)
        for m in np.ndindex(U.shape):
            du, dv = (U[m] - 50) / 4, (V[m] - 50) / 4; h = .3 + .12 * np.hypot(du, dv); w = np.exp(-.5 * ((a[:, 0] - du) ** 2 + (a[:, 1] - dv) ** 2) / h ** 2); k = w > .05
            if np.hypot(du, dv) > 8 or k.sum() < 4: continue
            t = a[k, 2]; w = w[k] / a[k, 3] ** 2; z = abs(t - np.median(t)) < 6 * np.median(abs(t - np.median(t))) + 1e-9; change[m] = (t * w)[z].sum() / w[z].sum()
        psf = np.clip(psf + map_coordinates(change, [vv / 4, uu / 4], order=1), 0, None); r = np.hypot(U - 50, V - 50) / 4
        psf /= psf[2::4, 2::4][np.hypot(uu[2::4, 2::4] - 50, vv[2::4, 2::4] - 50) / 4 < 5].sum()
    return spline_filter(psf)


if __name__ == "__main__":
    library = fits.getdata(os.path.join(sys.argv[1], "STDPSF_WFPC2_F555W.fits"))[10].astype(float)
    for name in ("u5d10301r", "u5d10302r", "u5d10303r", "u5d10304r", "ua1a0201m", "ua1a0202m"):
        d = fits.open(os.path.join(sys.argv[1], name + ".fits"))[0]; h, q = d.header, np.nan_to_num(d.data.astype(float)); w = WCS(h); gain = 14.25 if h["ATODGAIN"] > 10 else 7.
        x, y = w.all_world2pix(*STAR, 0, quiet=True); g = gaussian_filter(np.minimum(median_filter(q, 3), 600), 2.5); Y, X = np.indices(g.shape)
        j, i = np.unravel_index(np.where((np.hypot(X - x, Y - y) < 30) & (X > 55) & (Y > 55), g, -1e9).argmax(), g.shape); c = centre(q, i, j); places, faint = [], []
        for ra, dec, m in OTHERS:
            u, v = w.all_world2pix(ra, dec, 0, quiet=True); p = centre(q, u + c[0] - x, v + c[1] - y, .35)
            if p and np.hypot(p[0] - u - c[0] + x, p[1] - v - c[1] + y) < 3: places.append(p); faint.append(m)
        s = profile(q, places, library / library[2::4, 2::4].sum(), gain); f = fit(q, *c, s, gain)[0]
        r = [-2.5 * np.log10(f / fit(q, *p, s, gain)[0]) + m for p, m in zip(places, faint)]
        print("%s %s %s: %.3f magnitudes against %d stars (scatter %.3f)" % (name, h["DATE-OBS"], h.get("FILT", "F547M"), np.median(r), len(r), 1.48 * np.median(np.abs(r - np.median(r)))))
