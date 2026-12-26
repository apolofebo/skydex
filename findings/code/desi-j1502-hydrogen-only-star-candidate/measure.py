#!/usr/bin/env python3
"""Measure the calcium K line of every star in stars.csv from the public DESI DR1 spectra.

Fetches only the needed rows from the public S3 bucket, measures the line, turns the
strength into an upper limit on [Fe/H] with calcium_curves.csv, and compares the result
with the values in stars.csv.

Needs: numpy, pandas, scipy, astropy, fsspec, aiohttp
"""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd
from astropy.io import fits
from scipy.ndimage import gaussian_filter1d

HERE = Path(__file__).resolve().parent
BASE = "https://desidata.s3.us-west-2.amazonaws.com/dr1/spectro/redux/iron/healpix"
C_KMS = 299792.458
WAVE_B = 3600 + 0.8 * np.arange(2751)                       # DESI blue arm, vacuum
GRID = np.exp(np.arange(np.log(3820.0), np.log(5400.0), 0.8 / 4400))
CA_K = 3934.777                                             # vacuum wavelength
SIGMA_LINE = 0.95                                           # line width in Angstrom (instrument)
SIGMA_TEFF = 120.0                                          # adopted temperature error in K


def fetch(star):
    url = (f"{BASE}/{star.survey}/{star.program}/{star.healpix // 100}/{star.healpix}/"
           f"coadd-{star.survey}-{star.program}-{star.healpix}.fits")
    with fits.open(url, use_fsspec=True, lazy_load_hdus=True) as hdul:
        row = int(np.where(hdul["FIBERMAP"].data["TARGETID"] == star.desi_targetid)[0][0])
        return hdul["B_FLUX"].section[row].astype(float), hdul["B_IVAR"].section[row].astype(float)


def rest_frame(flux, ivar, rv):
    """Shift to rest and divide by a running mean. The model spectra had the same filter."""
    x = GRID * (1 + rv / C_KMS)
    flux, ivar = np.interp(x, WAVE_B, flux), np.interp(x, WAVE_B, ivar)
    good = ivar > 0
    num = gaussian_filter1d(np.where(good, flux, 0), 70, mode="nearest")
    den = gaussian_filter1d(good.astype(float), 70, mode="nearest")
    cont = np.maximum(num / np.maximum(den, 1e-3), 1e-6)
    norm, w = np.where(good, flux / cont, 1), np.where(good, ivar * cont**2, 0)
    w[norm > 1.6] = 0                                       # cosmic rays
    return norm, w


def calcium_k(norm, w):
    """Weighted fit of a line of fixed shape on a quadratic continuum, 3916 to 3950 A."""
    k = (GRID > 3916) & (GRID < 3950)
    u = GRID[k] - CA_K
    line = np.exp(-0.5 * (u / SIGMA_LINE) ** 2) / (SIGMA_LINE * np.sqrt(2 * np.pi))
    a = np.stack([np.ones_like(u), u / 15, (u / 15) ** 2, -line])
    cov = np.linalg.inv((a * w[k]) @ a.T)
    p = cov @ (a * w[k]) @ norm[k]
    return p[3] / p[0], np.sqrt(cov[3, 3]) / p[0]


def make_inverse(curves):
    """(strength, Teff, logg curve) -> [Fe/H]; -9 means weaker than every model."""
    grids = {}
    for g, c in curves.groupby("logg"):
        grids[g] = c.pivot(index="teff_K", columns="feh", values="caK_A")

    def inverse(strength, teff, g):
        t = grids[g]
        nodes, feh = t.index.values, t.columns.values
        teff = np.clip(teff, nodes[0], nodes[-1])
        j = min(int((teff - nodes[0]) // 100), len(nodes) - 2)
        f = (teff - nodes[j]) / 100
        y = t.values[j] * (1 - f) + t.values[j + 1] * f
        ok = np.isfinite(y)
        return np.interp(strength, np.maximum.accumulate(y[ok]), feh[ok], left=-9, right=-2)

    return inverse


def main():
    stars = pd.read_csv(HERE / "stars.csv")
    inverse = make_inverse(pd.read_csv(HERE / "calcium_curves.csv"))
    rng = np.random.default_rng(1)
    with ThreadPoolExecutor(8) as pool:
        spectra = list(pool.map(fetch, stars.itertuples()))
    print(f"{'star':17s}{'Ca K (A)':>16s}{'table':>8s}{'[Fe/H] < (97.5%)':>18s}{'table':>8s}")
    worst = 0
    for s, (flux, ivar) in zip(stars.itertuples(), spectra):
        ew, err = calcium_k(*rest_frame(flux, ivar, s.rv_kms))
        # noise, temperature error, and surface gravity anywhere from subgiant to dwarf
        n = 2000
        strengths = ew + rng.normal(size=n) * err
        temps = s.teff_K + rng.normal(size=n) * SIGMA_TEFF
        mix = rng.random(n)
        feh = np.array([inverse(x, t, 3.5) * (1 - m) + inverse(x, t, 4.3) * m
                        for x, t, m in zip(strengths, temps, mix)])
        limit = np.percentile(feh, 97.5)
        worst = max(worst, abs(ew - s.caK_A) / err)
        print(f"{s.star:17s}{ew:9.3f}+-{err:.3f}{s.caK_A:8.3f}{limit:18.2f}{s.feh_upper_97p5:8.2f}")
    print(f"largest difference from the table: {worst:.2f} sigma")


if __name__ == "__main__":
    main()
