"""Where the light of SN 2024pkt lies in stacked ZTF r difference images, with time.

Usage: python3 ztf_position.py FOLDER > ztf_positions.csv     (same FOLDER as ztf_photometry.py)
For each field the mean of the images from before the explosion is taken off first: the galaxy leaves
a faint pattern in them. Offsets are in arcsec east and north of the place of the supernova in the
alerts of its first weeks (349.66291, +15.95920); errors from 60 random redraws of the images.
"""
import csv, glob, os, sys, warnings
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import shift
from scipy.optimize import least_squares

RA, DEC, PEAK, H, PIX = 349.66291, 15.95920, 60511.4, 9, 1.012
warnings.filterwarnings("ignore")
Y, X = np.mgrid[-H:H + 1, -H:H + 1]


def load(f):
    h = [x for x in fits.open(f) if x.data is not None][0]
    if int(h.header["FILTERID"]) != 2 or not os.path.exists(f[:-7] + "_p.fits"):
        return None
    d = h.data.astype(float)
    d[d < -1e6] = np.nan
    d -= np.nanmedian(d)
    x, y = (float(v) for v in WCS(h.header).all_world2pix(RA, DEC, 0))
    ix, iy, k = int(round(x)), int(round(y)), H + 3
    s = d[iy - k:iy + k + 1, ix - k:ix + k + 1]
    if s.shape != (2 * k + 1,) * 2 or not np.isfinite(s).all():
        return None
    scale = 10 ** (0.4 * (23.9 - h.header["MAGZP"]))
    e = 1.4826 * np.nanmedian(abs(d)) * scale
    if e > 3.5 or h.header["SEEING"] > 3:
        return None
    p = fits.open(f[:-7] + "_p.fits")[0].data.astype(float)
    p = (p / p.sum())[12 - H:13 + H, 12 - H:13 + H]
    s = shift(s, (iy - y, ix - x), order=3)[3:-3, 3:-3] * scale
    return dict(day=h.header["OBSMJD"] - PEAK, field=int(h.header["FIELDID"]), s=s, p=p, w=1 / e**2)


def stack(v):
    w = np.array([r["w"] for r in v])
    return sum(a * r["s"] for a, r in zip(w, v)) / w.sum(), sum(a * r["p"] for a, r in zip(w, v)) / w.sum()


def place(v, zero):
    I, P = stack(v)
    m = np.hypot(X, Y) <= 5
    q = least_squares(lambda q: (q[0] * shift(P, (q[2], q[1]), order=3) + q[3] - (I - zero))[m], [50, 0, 0, 0]).x
    return np.array([q[0], -q[1] * PIX, q[2] * PIX])       # x grows to the west in ZTF images


if __name__ == "__main__":
    L = [r for r in map(load, sorted(glob.glob(os.path.join(sys.argv[1], "*_d.fits")))) if r]
    out = csv.writer(sys.stdout)
    out.writerow("field day_from day_to images flux_uJy east_arcsec error_east north_arcsec error_north".split())
    rng = np.random.default_rng(1)
    for field in (598, 1594):
        zero = stack([r for r in L if r["field"] == field and r["day"] < -30])[0]
        for a, b in ((-10, 125), (125, 215), (260, 315), (315, 450), (450, 560), (630, 690)):
            v = [r for r in L if r["field"] == field and a <= r["day"] < b]
            if len(v) < 5:
                continue
            q = place(v, zero)
            e = np.array([place([v[i] for i in rng.integers(0, len(v), len(v))], zero) for _ in range(60)]).std(0)
            out.writerow([field, a, b, len(v), f"{q[0]:.1f}", f"{q[1]:.2f}", f"{e[1]:.2f}", f"{q[2]:.2f}", f"{e[2]:.2f}"])
