"""From the public Hubble and JWST images (MAST) to the maps, the gas path and the brightness tables of this folder.
python3 image_measurements.py FOLDER   FOLDER holds the drizzled images named below, whole or cut around the star.
Needs numpy, scipy, astropy."""
import glob, os, sys
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates, median_filter

RA, DEC = 83.617638, 22.008539                      # the star
MOTION = np.array([-0.0675, -0.0225])               # the gas, arcsec per year east and north
FILES = {"[O I] 1999": "hst_8222_03_wfpc2_pc_f631n_u5d103_drz.fits", "[S II] 1999": "hst_8222_03_wfpc2_pc_f673n_u5d103_drz.fits",
         "[S II] 1994": "hst_5206_04_wfpc2_pc_f673n_u24r04_drz.fits", "[O I] 2024": "hst_17500_02_wfc3_uvis_f631n_if8502_drc.fits"}


def load(path):
    f = fits.open(path); k = [h for h in f if h.data is not None][0]
    return np.nan_to_num(np.squeeze(k.data).astype(float)), WCS(k.header).celestial, {**f[0].header, **k.header}


def centre(d, w):
    """Pixel of the star; all maps are centred on it, because the oldest images point 0.2 arcsec off."""
    s = np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix))) * 3600; x, y = (float(v) for v in w.all_world2pix(RA, DEC, 0)); n = int(.35 / s)
    for _ in range(5):
        X, Y = np.meshgrid(np.arange(round(x) - n, round(x) + n + 1), np.arange(round(y) - n, round(y) + n + 1)); q = d[Y, X]; b = np.median(q)
        v = np.clip(q - b - .3 * (q.max() - b), 0, None); x, y = (v * X).sum() / v.sum(), (v * Y).sum() / v.sum(); n = max(3, n - 1)
    return x, y


def stamp(path, half, step):
    """The image on a grid of arcseconds east and north of the star."""
    d, w, h = load(path); g = np.arange(-half, half + step / 2, step); E, N = np.meshgrid(g, g)
    x, y = w.all_world2pix(RA + E / 3600 / np.cos(np.radians(DEC)), DEC + N / 3600, 0); a, b = w.all_world2pix(RA, DEC, 0); p, q = centre(d, w)
    return map_coordinates(d, [y + q - b, x + p - a], order=1), 2000 + (h["EXPSTART"] - 51544) / 365.25


def gas_path(path, years):
    """Brightness in an old image at the places from which the gas reaches the star in the given years, in units of the median."""
    s, t0 = stamp(path, 6., .05); s = median_filter(s, 3); p = -MOTION[None] * (years - t0)[:, None]
    q = map_coordinates(s, [(p[:, 1] + 6) / .05, (p[:, 0] + 6) / .05], order=1); return q / np.median(q)


def aperture(path, radius=.5, ring=(.7, 1.)):
    """Hubble magnitude of the star (Vega, zero point 18.692 for F550M as used in hubble_f550m.csv)."""
    d, w, h = load(path); x, y = centre(d, w); s = np.sqrt(abs(np.linalg.det(w.pixel_scale_matrix))) * 3600; Y, X = np.indices(d.shape); r = np.hypot(X - x, Y - y) * s
    f = (d - np.median(d[(r > ring[0]) & (r < ring[1])]))[r < radius].sum()
    return h["EXPSTART"], -2.5 * np.log10(f) - 2.5 * np.log10(h["PHOTFLAM"]) - 21.10 - 5 * np.log10(h["PHOTPLAM"]) + 18.692


if __name__ == "__main__":
    years = np.arange(2008, 2042.01, .25)
    for name in ("[O I] 1999", "[S II] 1999", "[S II] 1994", "[O I] 2024"):
        f = os.path.join(sys.argv[1], FILES[name]); t = years[years > 2030] if "2024" in name else years        # before 2031 the light of the star itself is in the way in the image of 2024
        if os.path.exists(f): q = gas_path(f, t); print(name, "brightest in %.1f" % t[q.argmax()], "(%.2f times the median)" % q.max())
    for f in sorted(glob.glob(os.path.join(sys.argv[1], "*_drc.fits"))):
        if os.path.basename(f)[:2] in ("jb", "jc"):
            try: print(os.path.basename(f), "MJD %.1f  %.3f" % aperture(f))
            except IndexError: print(os.path.basename(f), "star not on this image")
