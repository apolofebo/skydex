"""Brightness of J185339.8+431012 in every public SPHEREx image, 0.75 to 5 microns.

Needs numpy, astropy and a network (530 cutouts of 4 MB each from IRSA).
    python3 spherex_measure.py CUTOUT_FOLDER       writes spherex_photometry.csv next to this script

SPHEREx pixels are 6.15 arcsec wide and the dwarf sits between two stars 250 times brighter, 24 and 26 arcsec away.
So nothing is searched for: the dwarf and all catalogued neighbours are held at their known positions (Gaia DR4 and
UKIRT, moved to the date of each image) and only their brightness is fitted, together with the sky and the faint outer
glow of the bright stars. The same fit is repeated at eight empty places at the same distance from those two stars.
"""
import os
for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import csv, io, sys, urllib.parse, urllib.request, warnings
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS

HERE = os.path.dirname(os.path.abspath(__file__))
RA, DEC = 283.4157786, 43.1698126           # the dwarf, 2026.77
PM, EPOCH = (-0.035, -0.079), 2026.77       # arcsec per year
EMPTY = [(16.0, -40.2), (-5.2, -51.2), (24.1, -34.1), (-31.0, -27.6), (41.8, -23.9), (-29.5, -16.4), (32.2, 11.9), (-23.5, -7.0)]
RADIUS = 9.5                                # pixels used around the dwarf
BRIGHT = 13.8                               # J magnitude above which a star gets a glow term
BAD = sum(1 << b for b in (0, 1, 2, 6, 7, 10, 11, 14, 15, 17, 19, 26, 27))   # SPHEREx flag planes that spoil a pixel


def tap(query):
    """Ask IRSA's catalogue server; it can take a few minutes."""
    form = urllib.parse.urlencode({"QUERY": query, "FORMAT": "csv"}).encode()
    with urllib.request.urlopen("https://irsa.ipac.caltech.edu/TAP/sync", data=form, timeout=600) as r:
        return list(csv.DictReader(io.StringIO(r.read().decode())))


def image_list():
    """Paths of all SPHEREx spectral images that cover the dwarf."""
    seen = tap(f"select access_url from spherex.obscore where contains(point('ICRS',{RA},{DEC}),s_region)=1")
    ids = [r["access_url"].split("ID=")[1] for r in seen]
    out = []
    for i in range(0, len(ids), 90):
        names = ",".join(f"'{x}'" for x in ids[i:i + 90])
        rows = tap(f"select a.uri from spherex.plane p join spherex.artifact a on a.planeid=p.planeid where p.obs_publisher_did in ({names})")
        out += [r["uri"] for r in rows if r["uri"].endswith(".fits") and "level2" in r["uri"]]
    return sorted(set(out))


def fetch(job):
    uri, folder = job
    name = os.path.join(folder, os.path.basename(uri))
    if not os.path.exists(name):
        with urllib.request.urlopen(f"https://irsa.ipac.caltech.edu/{uri}?center={RA},{DEC}&size=0.05", timeout=120) as r:
            data = r.read()
        with open(name + ".part", "wb") as f:
            f.write(data)
        os.replace(name + ".part", name)
    return name


def load_neighbours():
    with open(os.path.join(HERE, "neighbours.csv")) as f:
        rows = list(csv.DictReader(l for l in f if not l.startswith("#")))
    return {k: np.array([float(r[k]) for r in rows]) for k in ("east", "north", "pmra", "pmdec", "epoch", "J", "group")}


def psf_in_pixel(table, dx, dy):
    """Share of a star's light in a pixel whose centre lies dx, dy pixels from the star (tabulated at 1/5 pixel)."""
    x, y = dx * 5 + 16, dy * 5 + 16
    inside = (x >= 0) & (x <= 32) & (y >= 0) & (y <= 32)
    x, y = np.clip(x, 0, 31.999), np.clip(y, 0, 31.999)
    i, j = x.astype(int), y.astype(int)
    u, v = x - i, y - j
    val = (1 - v) * ((1 - u) * table[j, i] + u * table[j, i + 1]) + v * ((1 - u) * table[j + 1, i] + u * table[j + 1, i + 1])
    return np.where(inside, 25 * val, 0)


def wavelength(hdu, x, y):
    """Central wavelength and width (microns) at detector pixel x, y."""
    gx, gy, val = (np.array(c, float) for c in hdu.data[0])
    val = val.reshape(len(gy), len(gx), 2)
    i = int(np.clip(np.searchsorted(gx, x) - 1, 0, len(gx) - 2))
    j = int(np.clip(np.searchsorted(gy, y) - 1, 0, len(gy) - 2))
    u, v = (x - gx[i]) / (gx[i + 1] - gx[i]), (y - gy[j]) / (gy[j + 1] - gy[j])
    return (1 - v) * ((1 - u) * val[j, i] + u * val[j, i + 1]) + v * ((1 - u) * val[j + 1, i] + u * val[j + 1, i + 1])


def measure(name):
    """Fit one cutout. Returns id, date, wavelength, width, flux and error (micro-Jansky), fit quality, then the empty places."""
    warnings.filterwarnings("ignore")
    with fits.open(name, memmap=False) as h:
        head, image, var, flag = h["IMAGE"].header, h["IMAGE"].data.astype(float), h["VARIANCE"].data.astype(float), h["FLAGS"].data
        psfs, wave = h["EPSF"].data, h["WCS-WAVE"]
        if min(image.shape) < 20:
            return None
        year = 2000 + (head["MJD-AVG"] - 51544.5) / 365.25
        wcs, cosd = WCS(head, naxis=2), np.cos(np.radians(DEC))
        n = load_neighbours()
        east = np.r_[(year - EPOCH) * PM[0], n["east"] + (year - n["epoch"]) * n["pmra"] / 1e3]
        north = np.r_[(year - EPOCH) * PM[1], n["north"] + (year - n["epoch"]) * n["pmdec"] / 1e3]
        mag, group = np.r_[17.7, n["J"]], np.r_[-1, n["group"]]
        px, py = wcs.all_world2pix(RA + east / 3600 / cosd, DEC + north / 3600, 0)
        ex, ey = wcs.all_world2pix(RA + np.array([e for e, _ in EMPTY]) / 3600 / cosd, DEC + np.array([q for _, q in EMPTY]) / 3600, 0)
        corner = wcs.all_pix2world([[14, 14], [15, 14], [14, 15]], 0)
        ax, ay = ((corner[k] - corner[0]) * [cosd, 1] * 3600 for k in (1, 2))
        to_ujy = abs(ax[0] * ay[1] - ax[1] * ay[0]) * np.radians(1 / 3600) ** 2 * 1e12      # MJy/sr to micro-Jansky per pixel
        detx, dety = px[0] + 1 - head["CRPIX1A"], py[0] + 1 - head["CRPIX2A"]
        lam, width = wavelength(wave, detx, dety)
        zone = np.argmin(((psfs["XCENTER"] - detx) / psfs["XWIDTH"]) ** 2 + ((psfs["YCENTER"] - dety) / psfs["YWIDTH"]) ** 2)
        psf = np.array(psfs["EPSF"][zone], float).reshape(33, 33)

    yy, xx = np.mgrid[:image.shape[0], :image.shape[1]]
    data, sig = image * to_ujy, np.sqrt(var) * to_ujy
    dist = np.hypot(xx - px[0], yy - py[0])
    use = ((flag & BAD) == 0) & np.isfinite(data) & np.isfinite(sig) & (sig > 0) & (dist < RADIUS)
    clean = (use & (dist < 1.6)).sum() / max((dist < 1.6).sum(), 1)
    near = [i for i in range(len(px)) if np.hypot(px[i] - px[0], py[i] - py[0]) < RADIUS + 2.5]
    bright = [i for i in near if mag[i] < BRIGHT]

    def columns(shift, extra=None):
        cols, names, lead = [], [], {}
        for i in near:
            c = psf_in_pixel(psf, xx - px[i] - shift[0], yy - py[i] - shift[1])
            if group[i] in lead:                                       # closer than 3.5 arcsec to a brighter star: fixed ratio
                k, first = lead[group[i]]
                cols[k] = cols[k] + 10 ** (-0.4 * (mag[i] - mag[first])) * c
            else:
                lead[group[i]] = (len(cols), i)
                cols.append(c); names.append(i)
        if extra is not None:
            cols.append(psf_in_pixel(psf, xx - extra[0] - shift[0], yy - extra[1] - shift[1])); names.append("extra")
        for power in (2.0, 3.0):                                       # glow beyond the 3.3 pixels the PSF table covers
            for i in bright:
                r = np.hypot(xx - px[i] - shift[0], yy - py[i] - shift[1])
                cols.append(np.where(r > 2.8, np.maximum(r, 2.8) ** -power, 0)); names.append("glow")
        cols += [np.ones_like(data), (xx - px[0]) / 10, (yy - py[0]) / 10]
        return np.array(cols), names + ["sky"] * 3

    def fit(shift, extra=None):
        cols, names = columns(shift, extra)
        ok, err = use.copy(), sig.copy()
        weight, guess = np.zeros(len(cols)), np.zeros(len(cols))       # loose prior on faint neighbours from their J magnitude
        for k, i in enumerate(names):
            if isinstance(i, int) and i > 0 and i not in bright:
                f0 = 1594e6 * 10 ** (-0.4 * mag[i])
                weight[k], guess[k] = 1 / (1.5 * f0 + 20), 0.8 * f0
        for _ in range(2):
            A = np.r_[(cols[:, ok] / err[ok]).T, np.diag(weight)[weight > 0]]
            b = np.r_[data[ok] / err[ok], (guess * weight)[weight > 0]]
            amp = np.linalg.lstsq(A, b, rcond=None)[0]
            model = np.tensordot(amp, cols, 1)
            core = sum(abs(amp[k]) * cols[k] for k, i in enumerate(names) if isinstance(i, int) and i > 0)
            err = np.hypot(sig, 0.04 * core)                           # 4% model error in the cores of the stars
            ok = use & (abs(data - model) < 6 * err)
        cov = np.linalg.pinv(A.T @ A)
        chi = (((data - model) / err)[ok] ** 2).sum() / max(ok.sum() - len(amp), 1)
        return amp, np.sqrt(np.diag(cov)), chi, names, model, ok

    shift = np.zeros(2)                                                # pointing: tied to the stars in the cutout
    for _ in range(4):
        amp, _, _, _, _, ok = fit(shift)
        base = np.tensordot(amp, columns(shift)[0], 1)
        dx, dy = ((np.tensordot(amp, columns(shift + s)[0], 1) - base) / 0.05 for s in ([0.05, 0], [0, 0.05]))
        err = np.hypot(sig, 0.02 * abs(base))
        step = np.clip(np.linalg.lstsq(np.c_[(dx / err)[ok], (dy / err)[ok]], ((data - base) / err)[ok], rcond=None)[0], -0.3, 0.3)
        shift = shift + step
        if abs(step).max() < 0.01:
            break
    if abs(shift).max() > 0.8:
        shift = np.zeros(2)
    amp, err, chi, names, _, _ = fit(shift)
    row = [os.path.basename(name).split("_spx")[0], head["DETECTOR"], round(head["MJD-AVG"], 4), round(lam, 4), round(width, 4),
           round(amp[0], 1), round(err[0], 1), round(chi, 2), round(clean, 2)]
    for x, y in zip(ex, ey):
        a, e, _, nm, _, _ = fit(shift, (x, y))
        row += [round(a[nm.index("extra")], 1), round(e[nm.index("extra")], 1)]
    return row


if __name__ == "__main__":
    folder = sys.argv[1]
    os.makedirs(folder, exist_ok=True)
    have = sorted(os.path.join(folder, f) for f in os.listdir(folder) if f.endswith(".fits"))
    if "--offline" not in sys.argv:
        with ThreadPoolExecutor(6) as pool:
            have = sorted(pool.map(fetch, [(u, folder) for u in image_list()]))
    with ProcessPoolExecutor() as pool:
        rows = [r for r in pool.map(measure, have, chunksize=4) if r]
    # keep images with a clean core and an acceptable fit
    rows = sorted((r for r in rows if r[8] > 0.99 and r[7] < 4 and r[6] < 400), key=lambda r: r[3])
    with open(os.path.join(HERE, "spherex_photometry.csv"), "w", newline="") as f:
        f.write("# J185339.8+431012 in SPHEREx DR1 and QR3 spectral images; flux in micro-Jansky, wavelength in microns; e1..e8 are the same fit at eight empty places\n")
        w = csv.writer(f)
        w.writerow("image detector mjd wavelength width flux error chi2 clean".split() + [q for i in range(1, 9) for q in (f"e{i}", f"e{i}_error")])
        w.writerows(rows)
    print(len(have), "images,", len(rows), "used")
