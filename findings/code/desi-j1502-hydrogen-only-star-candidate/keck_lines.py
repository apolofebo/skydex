#!/usr/bin/env python3
"""Repeat the key measurements on the summed Keck spectra of the four stars.

Reads, from this folder:
  keck_j1502.csv ...   summed spectra (row i has the vacuum wavelength 3850 * exp(i * 2.6 / c),
                       corrected to the Sun's motion; c in km/s)
  keck_templates.csv   where the lines of iron and of CH (carbon) sit and how deep the model has them
  keck_profiles.csv    model shapes of the strongest calcium, magnesium and iron lines for eight abundances

Needs numpy only and runs in a few seconds.
"""
import csv
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
C_KMS = 299792.458
START, STEP = 3850.0, 2.6
HYDROGEN = [3890.151, 3971.195, 4102.891, 4341.682, 4862.683]           # vacuum, Angstrom
CALCIUM = [3934.777, 3969.591]
STARS = {                                                               # speed of the metal lines, km/s
    "j1502": ("DESI J1502+3505", -288.0),
    "j1222": ("DESI J1222+4525", -51.0),
    "j0838": ("DESI J0838+7241", -258.5),
    "j0443": ("DESI J0443-0735", 169.7),
}
ABUNDANCES = np.arange(-6.5, -2.9, 0.5)


def vacuum(air):
    s = (1e4 / air) ** 2
    return air * (1 + 0.00008336624212083 + 0.02408926869968 / (130.1065924522 - s)
                  + 0.0001599740894897 / (38.92568793293 - s))


def read_spectrum(star):
    table = np.genfromtxt(HERE / f"keck_{star}.csv", delimiter=",", skip_header=1)
    return table[:, 0] / 1000, table[:, 1] / 1000


def all_lines_at_once(flux, err, wave, pixels, depths, speed):
    """Strength of a whole set of lines, in units of the model, for lines moving at `speed`.

    The continuum is a smooth curve in each 1,500 pixel piece. The error comes from the same
    measurement at 94 wrong speeds, so it includes every imperfection of the spectrum.
    """
    good = np.isfinite(flux)
    for lam in HYDROGEN:
        good &= abs(wave - lam * (1 + speed / C_KMS)) > 8
    for lam in CALCIUM:                                                 # star and gas between the stars
        good &= abs(wave - lam * (1 + speed / C_KMS)) > 1.6
        good &= abs(wave - lam * (1 - 25 / C_KMS)) > 1.2
    model = np.zeros(len(flux))
    model[pixels] = depths
    index = np.arange(len(flux))
    pieces = []
    for a in range(0, len(flux), 1500):
        k = index[a:a + 1500][good[a:a + 1500]]
        if len(k) < 300:
            continue
        x = 2 * (k - a) / 1500 - 1
        basis = np.polynomial.legendre.legvander(x, 9)
        keep = np.ones(len(k), bool)
        for _ in range(3):                                              # smooth curve without outliers
            c = np.linalg.lstsq(basis[keep] / err[k][keep, None], (flux[k] / err[k])[keep], rcond=None)[0]
            z = (flux[k] - basis @ c) / err[k]
            keep = (z < 4) & (z > -6)
        q = np.linalg.qr(basis[keep] / err[k][keep, None])[0]
        pieces.append((k[keep], err[k][keep], q, z[keep]))

    def strength(v):
        top = bottom = 0.0
        for k, e, q, z in pieces:
            t = -np.interp(k - v / STEP, index, model) / e
            t = t - q @ (q.T @ t)
            top += t @ z
            bottom += t @ t
        return top / bottom, bottom ** -0.5

    value, error = strength(speed)
    offsets = np.r_[np.arange(-600, -40, 12.0), np.arange(40, 601, 12.0)]
    wrong = np.array([strength(speed + d) for d in offsets])
    return value, error * max(1.0, np.std(wrong[:, 0] / wrong[:, 1]))


def abundance_from_profiles(flux, err, wave, lines, speed, ignore=None):
    """Best abundance and its error from the full shape of one or more lines."""
    fine = np.arange(-6.5, -2.995, 0.01)
    sets = []
    for air, (v, depth) in lines.items():
        u = (wave / vacuum(air) - 1) * C_KMS - speed
        k = (abs(u) < v[-1]) & np.isfinite(flux)
        if ignore:
            k &= ~((u > ignore[0]) & (u < ignore[1]))
        on_pixels = np.array([np.interp(u[k], v, d) for d in depth.T]).T
        models = 1 - np.array([[np.interp(a, ABUNDANCES, row) for row in on_pixels] for a in fine])
        sets.append((u[k] / v[-1], flux[k], err[k], models, np.ones(k.sum(), bool)))
    for step in range(3):                                               # twice without other lines and hot pixels
        chi2 = np.zeros(len(fine))
        residuals = []
        for u, f, e, models, keep in sets:
            z = []
            for model in models:                                        # model times a smooth curve
                m = np.stack([model, model * u, model * u ** 2]).T / e[:, None]
                c = np.linalg.lstsq(m[keep], (f / e)[keep], rcond=None)[0]
                z.append(f / e - m @ c)
            z = np.array(z)
            chi2 += (z[:, keep] ** 2).sum(1)
            residuals.append(z)
        count = sum(keep.sum() for *_, keep in sets)
        best = chi2.argmin()
        scale = max(1.0, chi2[best] / count)
        if step < 2:
            for (*_, keep), z in zip(sets, residuals):
                keep[:] = abs(z[best]) < 4 * np.sqrt(scale)
    d = (chi2 - chi2[best]) / scale
    inside = fine[d < 1]
    return fine[best], max(0.01, (inside[-1] - inside[0]) / 2), fine[d < 7.74][-1], np.sqrt(d[0])


def main():
    templates, profiles = defaultdict(list), defaultdict(lambda: defaultdict(list))
    with open(HERE / "keck_templates.csv") as f:
        for r in csv.DictReader(f):
            templates[r["star"], r["lines"], float(r["x_over_h"])].append((int(r["pixel"]), int(r["depth_x1e5"]) / 1e5))
    with open(HERE / "keck_profiles.csv") as f:
        for r in csv.DictReader(f):
            row = list(r.values())
            profiles[r["star"], r["line"]][float(r["air_wavelength_A"])].append([float(x) for x in row[3:]])

    for star, (name, speed) in STARS.items():
        flux, err = read_spectrum(star)
        wave = START * np.exp(np.arange(len(flux)) * STEP / C_KMS)
        print(f"\n{name}, speed {speed:+.1f} km/s")
        for (s, lines, level), rows in templates.items():
            if s != star:
                continue
            pixels, depths = np.array(rows).T
            value, error = all_lines_at_once(flux, err, wave, pixels.astype(int), depths, speed)
            what = "[Fe/H]" if lines == "Fe" else "[C/H]"
            limit = level + np.log10(max(value, 0) + 3 * error)
            result = (f"{what} = {level + np.log10(value):.2f}" if value > 5 * error else f"{what} < {limit:.2f} (3 sigma)")
            print(f"  {lines:8s} strength {value:5.2f} +- {error:.2f} of the model at {level:g}: {value / error:5.1f} sigma, {result}")
        for (s, line), sets in profiles.items():
            if s != star:
                continue
            sets = {k: (np.array(v)[:, 0], np.array(v)[:, 1:]) for k, v in sets.items()}
            gas = star == "j1222" and line == "Ca II K"
            best, error, upper, sigma = abundance_from_profiles(flux, err, wave, sets, speed, ignore=(5, 75) if gas else None)
            what = f"[{line.split()[0]}/H]"
            text = f"{what} = {best:.2f} +- {error:.2f}" if sigma > 5 else f"{what} < {upper:.2f} (3 sigma)"
            note = ", if none of it is gas between the stars" if gas else ""
            print(f"  {line:8s} {sigma:5.1f} sigma, {text}{note}")


if __name__ == "__main__":
    main()
