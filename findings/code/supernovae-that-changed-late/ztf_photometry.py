"""Light left at SN 2024pkt in public ZTF difference images (IRSA), one line per image.

Usage: python3 ztf_photometry.py FOLDER > ztf_images.csv
FOLDER holds, for each exposure, the difference image cut to 0.05 degree (..._d.fits, from
scimrefdiffimg.fits.fz) and its PSF (..._p.fits, from diffimgpsf.fits), both from
https://irsa.ipac.caltech.edu/ibe/data/ztf/products/sci/ .
The flux is a PSF fit at the fixed place of the supernova; the error is the scatter of the same
measurement at 60 empty places of the image. Fluxes are in microjansky (AB zero point 23.9).
"""
import csv, glob, os, sys, warnings
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import shift

RA, DEC = 349.66291, 15.95920          # median of the ZTF alerts of the first 120 days
warnings.filterwarnings("ignore")


def psf_flux(d, p, x, y):
    ix, iy, h = int(round(x)), int(round(y)), 5
    if min(ix, iy) < h or ix >= d.shape[1] - h or iy >= d.shape[0] - h:
        return np.nan
    s = d[iy - h:iy + h + 1, ix - h:ix + h + 1]
    q = shift(p, (y - iy, x - ix), order=3)
    c = p.shape[0] // 2
    q = q[c - h:c + h + 1, c - h:c + h + 1]
    if not np.isfinite(s).all():
        return np.nan
    return (s * q).sum() / (q * q).sum()


def main(folder):
    out = csv.writer(sys.stdout)
    out.writerow("mjd filter field flux_uJy error_uJy limit_5sigma_mag seeing_pix".split())
    rows = []
    for f in sorted(glob.glob(os.path.join(folder, "*_d.fits"))):
        g = f[:-7] + "_p.fits"
        if not os.path.exists(g):
            continue
        hd = [h for h in fits.open(f) if h.data is not None][0]
        H, d = hd.header, hd.data.astype(float)
        d[d < -1e6] = np.nan
        p = fits.open(g)[0].data.astype(float)
        p /= p.sum()
        x, y = (float(v) for v in WCS(H).all_world2pix(RA, DEC, 0))
        d -= np.nanmedian(d)
        scale = 10 ** (0.4 * (23.9 - H["MAGZP"]))
        rng, v = np.random.default_rng(1), []
        for _ in range(2000):
            a, b = rng.uniform(8, d.shape[1] - 8), rng.uniform(8, d.shape[0] - 8)
            if np.hypot(a - x, b - y) > 25:
                v.append(psf_flux(d, p, a, b))
            if len(v) == 60:
                break
        v = np.array(v)
        e = 1.4826 * np.nanmedian(abs(v - np.nanmedian(v))) * scale
        s = psf_flux(d, p, x, y) * scale
        mjd = H["OBSMJD"] if "OBSMJD" in H else H["OBSJD"] - 2400000.5
        rows.append([round(mjd, 4), {1: "g", 2: "r"}[int(H["FILTERID"])], int(H["FIELDID"]), round(s, 2),
                     round(e, 2), round(23.9 - 2.5 * np.log10(5 * e), 2), round(H.get("SEEING", np.nan), 2)])
    for r in sorted(rows):
        out.writerow(r)


if __name__ == "__main__":
    main(sys.argv[1])
