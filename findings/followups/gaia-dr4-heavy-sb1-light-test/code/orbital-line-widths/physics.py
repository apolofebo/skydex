"""Recalculate every geometric diagnostic, then test the epoch predictions using external spectra."""

import numpy as np
import pandas as pd
from pathlib import Path

BASE = Path(__file__).resolve().parent


def fmass(x):
    return (
        1.036149e-7
        * x.period
        * (1 - x.eccentricity**2) ** 1.5
        * x.semi_amplitude_primary**3
    )


def ratio(x, k=0, correct=False):
    # Maximize the ratio over the whole rectangular uncertainty region, including i=90 when possible.
    sini = np.cos(
        np.deg2rad((abs(x.inclination - 90) - k * x.inclination_error).clip(lower=0))
    )
    e = x.eccentricity + k * x.eccentricity_error
    p = x.period - k * x.period_error
    K = x.semi_amplitude_primary - k * x.semi_amplitude_primary_error
    pi = x.nplx - k * x.nplxerr
    if correct:
        pi = pi - x.tentative_parallax_bias
    a = x.semi_major_axis + k * x.semi_major_axis_error
    with np.errstate(invalid="ignore", divide="ignore"):
        r = (
            (a / pi)
            * sini
            * 2
            * np.pi
            * 149597870.7
            / (86400 * p * K * np.sqrt(1 - e**2))
        )
    return r.where((e < 1) & (pi > 0) & (p > 0) & (K > 0) & r.notna(), np.inf)


def proj(x, offset=0):
    # Gaia DR4 epoch J2017.5 in MJD. offset is in cycles.
    col = lambda key: x[key].to_numpy()[:, None]
    ecc = col("eccentricity")
    M = (
        2
        * np.pi
        * ((col("mjd") - 57936.375 - col("t_periastron")) / col("period") + offset)
    )
    M = (M + np.pi) % (2 * np.pi) - np.pi
    E = np.where(M < 0, -np.pi, np.pi)
    for i in range(20):
        E -= (E - ecc * np.sin(E) - M) / (1.0 - ecc * np.cos(E))
    assert np.max(np.abs(E - ecc * np.sin(E) - M)) < 1e-8
    nu = 2 * np.arctan2(
        np.sqrt(1 + ecc) * np.sin(E / 2), np.sqrt(1 - ecc) * np.cos(E / 2)
    )
    w = np.deg2rad(col("arg_periastron"))
    return col("center_of_mass_velocity") + col("semi_amplitude_primary") * (
        np.cos(w + nu) + ecc * np.cos(w)
    )
