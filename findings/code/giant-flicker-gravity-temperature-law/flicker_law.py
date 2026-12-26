"""Use the law with catalogue numbers from Gaia DR4.

flicker(...)  measured flicker of a star (mmag) from three Gaia columns
predict(...)  flicker expected from gravity and temperature
gravity(...)  the law turned round. Not a gravity meter: 68% of the giants fall within 0.16 to 0.22 dex, and only if a star is
              already known to be in the range below; temperature with metal content does better (recheck.py, part 4)
Range: log g about 0.9 to 1.95 (numax 1 to 12 uHz), 3500 to 5000 K, [Fe/H] above -1.5."""

import json
from pathlib import Path

import numpy as np

FLOOR = json.loads((Path(__file__).resolve().parent / "frozen_constants.json").read_text())["noise_floor"]
K = 0.3812  # log10 of the flicker in mmag at log g = 1.5 and 4400 K


def flicker(phot_g_mean_mag, phot_g_n_obs, phot_g_mean_flux_over_error):
    """Scatter of single measurements minus the scatter of constant stars of equal brightness (nan if not above it)."""
    scatter = 1085.736 * np.sqrt(np.asarray(phot_g_n_obs, float)) / phot_g_mean_flux_over_error
    excess = scatter**2 - np.interp(phot_g_mean_mag, FLOOR["G"], FLOOR["mmag"]) ** 2
    return np.sqrt(np.where(excess > 0, excess, np.nan))


def predict(logg, teff):
    return 10 ** (K - 0.5 * (np.asarray(logg) - 1.5) - 4 * np.log10(np.asarray(teff) / 4400))


def gravity(flicker_mmag, teff):
    return 1.5 + 2 * (K - np.log10(flicker_mmag) - 4 * np.log10(np.asarray(teff) / 4400))


if __name__ == "__main__":
    print("log g 1.5, 4400 K:", predict(1.5, 4400).round(3), "mmag; back to log g:", gravity(predict(1.5, 4400), 4400).round(3))
