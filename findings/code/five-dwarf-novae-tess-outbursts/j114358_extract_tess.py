#!/usr/bin/env python3
"""TESS light of Gaia DR3 5234187759307526912 from public TESScut images. Needs numpy, scipy and astropy.

Get the cutouts (21 x 21 pixels, sectors 11, 65 and 99) from https://mast.stsci.edu/tesscut/ and unpack them, then
  python3 j114358_extract_tess.py <file.fits> <sector> <output.csv>

Every image is fitted with a point source at the Gaia position, the average quiet image of the sector, small shifts and
changes of scale of that image, and a sloping background. The shifts are fitted because the pointing columns POS_CORR1/2 of
these files are zero. Writes the time (BJD - 2457000), the light of the source and the scatter of the fit."""
import csv
import sys

import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.special import erf

RA, DEC = 175.99474, -69.11696
QUIET = {11: (1600.0, 1606.0), 65: (3069.5, 3080.0), 99: (4068.5, 4072.0)}
WIDTH = {11: 0.711, 65: 0.635, 99: 0.632}        # width of the source in pixels, fitted to the extra light of the outburst


def source(shape, x, y, s):
    yy, xx = np.mgrid[:shape[0], :shape[1]]
    g = lambda u: 0.5 * (erf((u + .5) / (2 ** .5 * s)) - erf((u - .5) / (2 ** .5 * s)))
    return g(xx - x) * g(yy - y)


def main(path, sector, out):
    with fits.open(path) as h:
        d = h[1].data
        x, y = WCS(h[2].header).all_world2pix([[RA, DEC]], 0)[0]
        t, f, q = np.array(d['TIME']), np.array(d['FLUX'], dtype=float), np.array(d['QUALITY'])
    ok = np.isfinite(t) & np.isfinite(f).all((1, 2)) & (q == 0)
    t, f = t[ok], f[ok]
    a, b = QUIET[sector]
    ref = np.median(f[(t > a) & (t < b)], 0)
    gy, gx = np.gradient(ref)
    yy, xx = np.mgrid[:ref.shape[0], :ref.shape[1]]
    cx, cy = int(round(x)), int(round(y))
    box = (slice(cy - 6, cy + 7), slice(cx - 6, cx + 7))
    parts = [source(ref.shape, x, y, WIDTH[sector]), ref, gx, gy, np.gradient(gx)[1], np.gradient(gy)[0],
             np.gradient(gx)[0], np.ones_like(ref), xx - cx, yy - cy]
    A = np.array([p[box].ravel() for p in parts]).T
    Y = f[(slice(None),) + box].reshape(len(t), -1).T
    c, *_ = np.linalg.lstsq(A, Y, rcond=None)
    rms = (Y - A @ c).std(0)
    with open(out, 'w', newline='') as o:
        w = csv.writer(o, lineterminator='\n')
        w.writerow(['bjd_minus_2457000', 'flux_e_per_s', 'fit_scatter'])
        w.writerows(('%.5f' % i, '%.2f' % j, '%.2f' % k) for i, j, k in zip(t, c[0], rms))


if __name__ == '__main__':
    main(sys.argv[1], int(sys.argv[2]), sys.argv[3])
