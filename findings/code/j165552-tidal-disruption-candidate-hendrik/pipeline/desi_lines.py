#!/usr/bin/env python3
"""Read the DESI DR1 coadded spectrum of TARGETID 39633132239982691 (observed on the night of 2021-07-05) and fit Halpha and Hbeta.
Needs numpy, scipy, astropy, fsspec, aiohttp. Reads only the needed parts of the public file. Writes desi_lines.csv."""
import csv, os
import numpy as np
from astropy.io import fits
from scipy.optimize import curve_fit
HERE = os.path.dirname(os.path.abspath(__file__)); C = 299792.458; Z = 0.2046; TID = 39633132239982691
URL = "https://data.desi.lbl.gov/public/dr1/spectro/redux/iron/healpix/main/bright/96/9648/coadd-main-bright-9648.fits"
s = {}
with fits.open(URL, use_fsspec=True, fsspec_kwargs={"block_size": 4 << 20}) as h:
    i = int(np.where(h["FIBERMAP"].data["TARGETID"] == TID)[0][0])
    for b in "RZ": s[b] = [np.asarray(h[f"{b}_{k}"].data if k == "WAVELENGTH" else h[f"{b}_{k}"].section[i, :], float) for k in ("WAVELENGTH", "FLUX", "IVAR")]
gauss = lambda x, a, c, w: a * np.exp(-0.5 * ((x / c - 1) * C / w) ** 2)
two = lambda x, a, c, w, a2, c2, w2: gauss(x, a, c, w) + gauss(x, a2, c2, w2)
out = []
for name, l0, arm, w in (("Halpha", 6564.6, "Z", 400), ("Hbeta", 4862.7, "R", 110)):
    x, f, iv = s[arm]; q = (abs(x / (1 + Z) - l0) < w) & (iv > 0) & (x > 5800)
    x, f, e = x[q] / (1 + Z), f[q], iv[q] ** -0.5
    c = abs(x - l0) > 0.4 * w; p = np.polyfit(x[c] - l0, f[c], 1, w=1 / e[c]); y = f - np.polyval(p, x - l0)
    k = abs(x - l0) < 0.35 * w; dx = np.gradient(x)
    flux, err = (y * dx)[k].sum() * (1 + Z), np.sqrt(((e * dx)[k] ** 2).sum()) * (1 + Z)
    p1, _ = curve_fit(gauss, x, y, [5, l0, 1000], e, maxfev=20000); p2, _ = curve_fit(two, x, y, [5, l0 - 14, 500, 5, l0 + 14, 500], e, maxfev=20000)
    chi = [(((y - m) / e) ** 2).sum() for m in (gauss(x, *p1), two(x, *p2))]
    v = sorted((p2[1], p2[4])); out.append([name, round(flux, 1), round(err, 1), round(2.3548 * abs(p1[2])), round((v[0] / l0 - 1) * C), round((v[1] / l0 - 1) * C), round(chi[0], 1), round(chi[1], 1), len(x) - 3])
x, f, iv = s["R"]; x = x / (1 + Z); q = (abs(x - 5008.2) < 8) & (iv > 0); c = (abs(x - 5008.2) < 60) & (abs(x - 5008.2) > 12) & (iv > 0); dx = np.gradient(x)
out.append(["[O III] 5007", round(((f - np.median(f[c])) * dx)[q].sum() * (1 + Z), 1), round(float(np.sqrt((dx[q] ** 2 / iv[q]).sum())) * (1 + Z), 1), "", "", "", "", "", ""])
with open(os.path.join(HERE, "desi_lines.csv"), "w", newline="") as o:
    w = csv.writer(o); w.writerow("line flux_1e-17_erg_s_cm2 err fwhm_single_gauss_kms peak1_kms peak2_kms chi2_one_gauss chi2_two_gauss dof_one_gauss".split()); w.writerows(out)
