"""Aperture photometry of J005513.18-374143.6 and its field stars in public Hubble and VST images.
    python3 measure_images.py FOLDER      writes hubble_stars.csv, vst_stars.csv, image_cutouts.csv, muse_spectrum_2023.csv

FOLDER holds, under these names:
  hst_13515_04_acs_wfc_{f606w_jcfp04,f814w_jcfp04}_drc.fits, hst_17520_37_acs_wfc_{f606w_jf9s37,f814w_jf9s37}_drc.fits   (MAST)
  vst_r_2012.fits ADP.2019-04-29T07:01:42.415   vst_g_2014.fits ADP.2019-04-26T08:20:40.603
  vst_r_2023.fits ADP.2026-04-23T07:57:33.459   vst_g_2023.fits ADP.2026-04-23T07:57:33.457   muse_2023.fits ADP.2023-08-15T06:37:21.785
The ESO files are cut-outs round the star from https://dataportal.eso.org/dataPortal/soda/sync?ID=...&CIRCLE=13.804923 -37.695447 0.02
(0.0011 for the MUSE cube). Needs numpy, scipy and astropy."""
import csv, os, sys, warnings
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates, maximum_filter
warnings.simplefilter("ignore")
F = sys.argv[1]; OUT = os.path.dirname(os.path.abspath(__file__)); RA, DE = 13.804922725, -37.695446713; CD = np.cos(np.radians(DE))
def aperture(a, x, y, r, ri, ro):
    "sky-subtracted sum within r pixels and its error; sky = median of a ring"
    n = int(ro) + 3; x0, y0 = int(x) - n, int(y) - n
    if x0 < 0 or y0 < 0 or x0 + 2 * n + 1 > a.shape[1] or y0 + 2 * n + 1 > a.shape[0]: return np.nan, np.nan
    c = a[y0:y0 + 2 * n + 1, x0:x0 + 2 * n + 1]; yy, xx = np.mgrid[:2 * n + 1, :2 * n + 1]; R = np.hypot(xx + x0 - x, yy + y0 - y); ring = c[(R > ri) & (R < ro)]
    b = np.median(ring); s = 1.48 * np.median(abs(ring - b)); w = np.clip(r - R + .5, 0, 1); return float(((c - b) * w).sum()), float(s * np.sqrt(w.sum() * (1 + w.sum() / len(ring))))
def centre(a, x, y, h, r):
    for _ in range(5):
        i, j = int(round(x)), int(round(y))
        if i - h < 0 or j - h < 0 or i + h >= a.shape[1] or j + h >= a.shape[0]: return np.nan, np.nan
        c = a[j - h:j + h + 1, i - h:i + h + 1]; yy, xx = np.mgrid[j - h:j + h + 1, i - h:i + h + 1]; w = np.clip(c - np.median(c), 0, None) * (np.hypot(xx - x, yy - y) < r)
        if w.sum() <= 0: return np.nan, np.nan
        x, y = (w * xx).sum() / w.sum(), (w * yy).sum() / w.sum()
    return x, y
def load(name, half=None):
    h = fits.open(os.path.join(F, name))
    for q in h:
        if q.data is None or q.data.ndim != 2 or q.name in ("WHT", "CTX"): continue
        w = WCS(q.header); x, y = [float(v) for v in w.wcs_world2pix(RA, DE, 0)]
        if 10 < x < q.data.shape[1] - 10 and 10 < y < q.data.shape[0] - 10: break
    if half:
        i, j = int(round(x)), int(round(y)); d = np.asarray(q.section[j - half:j + half + 1, i - half:i + half + 1] if hasattr(q, "section") else q.data[j - half:j + half + 1, i - half:i + half + 1], "f8"); return d, w, x - i + half, y - j + half, q.header, h[0].header
    return np.nan_to_num(np.asarray(q.data, "f8")), w, x, y, q.header, h[0].header
def cutout(a, w, x, y):
    g = np.linspace(-4, 4, 81); E, N = np.meshgrid(-g, g); c = np.linalg.inv(w.pixel_scale_matrix) / 3600; return map_coordinates(a - np.median(a), [c[1, 0] * E + c[1, 1] * N + y, c[0, 0] * E + c[0, 1] * N + x], order=1)
CUT = {}
# ---- Hubble: aperture radius 0.2 arcsec (4 pixels), sky ring 0.45 to 0.8 arcsec
HST = {"f606w_2014": "hst_13515_04_acs_wfc_f606w_jcfp04_drc.fits", "f814w_2014": "hst_13515_04_acs_wfc_f814w_jcfp04_drc.fits", "f606w_2025": "hst_17520_37_acs_wfc_f606w_jf9s37_drc.fits", "f814w_2025": "hst_17520_37_acs_wfc_f814w_jf9s37_drc.fits"}; I = {}
for k, f in HST.items():
    a, w, x, y, h, h0 = load(f, 300); g = lambda n: h.get(n, h0.get(n)); I[k] = (a, x, y, -2.5 * np.log10(g("PHOTFLAM")) - 5 * np.log10(g("PHOTPLAM")) - 2.408)
a, X, Y, _ = I["f606w_2014"]; pk = (maximum_filter(a, 7) == a) & (a > np.median(a) + .25); rows = []
for y, x in zip(*np.nonzero(pk)):
    e, n = -(x - X) * .05, (y - Y) * .05; r = dict(east_arcsec=round(e, 2), north_arcsec=round(n, 2)); good = True
    for k, (b, u, v, zp) in I.items():
        i, j = int(round(u - e / .05)), int(round(v + n / .05))
        if not (20 < i < 580 and 20 < j < 580): good = False; break
        s = b[j - 3:j + 4, i - 3:i + 4]; q = np.unravel_index(np.argmax(s), s.shape); c = centre(b, i - 3 + q[1], j - 3 + q[0], 5, 2.6)
        if not np.isfinite(c[0]): good = False; break
        f, er = aperture(b, *c, 4, 9, 16); f1, _ = aperture(b, *c, 2, 9, 16); f5, _ = aperture(b, *c, 10, 20, 30)
        if f <= 0 or f1 <= 0: good = False; break
        r[k] = f"{zp - 2.5 * np.log10(f):.3f}"; r[k + "_err"] = f"{1.086 * er / f:.3f}"
        if k[:5] == "f606w": r["concentration_" + k[6:]] = f"{2.5 * np.log10(f / f1):.3f}"
        if np.hypot(e, n) < .1: r[k + "_r05"] = f"{zp - 2.5 * np.log10(f5):.3f}"
    if good and float(r["f606w_2014"]) < 23: rows.append(r)
rows.sort(key=lambda r: np.hypot(r["east_arcsec"], r["north_arcsec"])); cols = list(rows[0])
with open(os.path.join(OUT, "hubble_stars.csv"), "w", newline="") as f: w = csv.DictWriter(f, cols); w.writeheader(); w.writerows(rows)
print("Hubble:", len(rows), "stars")
# ---- VST: aperture radius 1 arcsec, sky ring 2.2 to 3.5 arcsec, sources taken from the deep image of 2023
V = {k: load(f"vst_{k}.fits") for k in ("r_2012", "g_2014", "r_2023", "g_2023")}; P = {}
for k, (a, w, x, y, h, h0) in V.items(): c = centre(a, x, y, 5, 3); P[k] = (c[0] - x, c[1] - y); CUT["VST " + k] = cutout(a, w, *c)
a, w = V["r_2023"][:2]; m = np.median(a); s = 1.48 * np.median(abs(a - m)); pk = (maximum_filter(a, 9) == a) & (a > m + 15 * s); rows = []
for y, x in zip(*np.nonzero(pk)):
    if not (12 < x < a.shape[1] - 13 and 12 < y < a.shape[0] - 13): continue
    c = centre(a, x, y, 5, 3)
    if not np.isfinite(c[0]): continue
    ra, de = [float(q) for q in w.wcs_pix2world(c[0] - P["r_2023"][0], c[1] - P["r_2023"][1], 0)]; r = dict(ra_deg=f"{ra:.6f}", dec_deg=f"{de:.6f}", distance_arcsec=f"{np.hypot((ra - RA) * CD, de - DE) * 3600:.2f}")
    for k, (b, v, *_) in V.items():
        i, j = [float(q) for q in v.wcs_world2pix(ra, de, 0)]; sc = np.sqrt(abs(np.linalg.det(v.pixel_scale_matrix))) * 3600; r[k] = r[k + "_snr"] = ""
        if not (12 < i < b.shape[1] - 13 and 12 < j < b.shape[0] - 13): continue
        d = centre(b, i, j, 5, 3)
        if not np.isfinite(d[0]) or np.hypot(d[0] - i, d[1] - j) > 2.5: d = (i, j)
        f, e = aperture(b, *d, 1 / sc, 2.2 / sc, 3.5 / sc)
        if np.isfinite(f) and f > 0: r[k], r[k + "_snr"] = f"{25 - 2.5 * np.log10(f):.3f}", f"{f / e:.1f}"
    rows.append(r)
rows.sort(key=lambda r: float(r["distance_arcsec"]))
with open(os.path.join(OUT, "vst_stars.csv"), "w", newline="") as f: w = csv.DictWriter(f, list(rows[0])); w.writeheader(); w.writerows(rows)
print("VST:", len(rows), "sources")
with open(os.path.join(OUT, "image_cutouts.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["image", "row_south_to_north", "81 pixels of 0.1 arcsec, east to west, peak of the star = 1000"])
    for k, c in CUT.items():
        for j, line in enumerate(c / c[36:45, 36:45].max() * 1000): w.writerow([k, j] + [int(round(v)) for v in line])
# ---- MUSE: star within 0.6 arcsec, surroundings 1.0 to 1.6 arcsec
h = fits.open(os.path.join(F, "muse_2023.fits")); D, S, H = h["DATA"].data.astype("f8"), h["STAT"].data.astype("f8"), h["DATA"].header; la = H["CRVAL3"] + (np.arange(D.shape[0]) + 1 - H["CRPIX3"]) * H.get("CD3_3", H.get("CDELT3")); la = la * (1e10 if la[0] < 1 else 1)
im = np.nanmedian(D[(la > 5200) & (la < 6400)], 0); x, y = [float(q) for q in WCS(H).celestial.wcs_world2pix(RA, DE, 0)]; yy, xx = np.mgrid[:im.shape[0], :im.shape[1]]; j = np.unravel_index(np.nanargmax(np.where(np.hypot(xx - x, yy - y) < 5, im, np.nan)), im.shape); s = np.where(np.hypot(xx - j[1], yy - j[0]) < 4, im - np.nanmedian(im), 0); cx, cy = (s * xx).sum() / s.sum(), (s * yy).sum() / s.sum()
R = np.hypot(xx - cx, yy - cy) * .2; A = R < .6; B = (R > 1.0) & (R < 1.6); ring = np.nanmedian(D[:, B], 1) * A.sum(); star = np.nansum(D[:, A], 1) - ring; err = np.sqrt(np.nansum(S[:, A], 1) * (1 + A.sum() / B.sum())) * 1.25
with open(os.path.join(OUT, "muse_spectrum_2023.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["wavelength_air_A", "star_1e-20_erg_s_cm2_A", "error", "surroundings_same_area"]); [w.writerow([f"{p:.2f}", f"{q:.1f}", f"{r:.1f}", f"{t:.1f}"]) for p, q, r, t in zip(la, star, err, ring) if np.isfinite(q) and np.isfinite(r)]
print("MUSE: star at pixel", round(cx, 2), round(cy, 2))
