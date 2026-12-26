"""From catalogue rows to the attached tables: cross-match, gravity scale, cuts, flicker columns.

Gaia rows come from the DR4 parquet files (GaiaSourceWithRv, https://cdn.gea.esac.esa.int/Gaia/gdr4/), read in full
for the columns in GAIA. Spectroscopy and seismology:
  Kepler  APOKASC-3, J/ApJS/276/69/table4 (numax error below 15%, seismic gravity)
  K2      APO-K2, J/AJ/167/50/catalog (seismic gravity, matched within 1.2 arcsec)
  DR17    III/286/catalog (S/N > 50, no STAR_BAD, velocity scatter < 1 km/s, matched within 0.8 arcsec)
  DR20    table aspcap_apogee_star on SkyServer (release = sdss5, same quality cuts, no DR17 star within 0.8 arcsec)
Known DR4 carbon stars (long-period variable catalogue) are removed. DR17 stars in the Kepler field are left out
(right ascension 278 to 303, declination 35 to 53 degrees).

kepler.csv also lists the SDSS gravities of the same stars, matched within 1.5 arcsec and put on the seismic scale with SCALE
(columns logg_dr17 and logg_dr20, S/N > 50), and the mass errors of APOKASC-3.

select(table, survey) expects one row per star with the GAIA columns plus logg, teff, feh (and numax for seismology)."""

import json
from pathlib import Path

import numpy as np
import pandas as pd

GAIA = ["source_id", "ra", "dec", "pmra", "pmdec", "ruwe", "ipd_frac_multi_peak", "bp_rp", "phot_g_mean_mag", "phot_g_n_obs", "phot_g_mean_flux_over_error"]
FROZEN = json.loads((Path(__file__).resolve().parent / "frozen_constants.json").read_text())
FLOOR = FROZEN["noise_floor"]
SCALE = {"DR17": FROZEN["round3"]["cal"]["dr17_apokasc"], "DR20": FROZEN["round3"]["cal"]["dr20"]}  # spectroscopic to seismic gravity, set on Kepler stars
WARMER = {"DR17": 0, "DR20": 104}  # kelvin added to put DR20 temperatures on the DR17 scale


def match(gaia, other, years, arcsec):
    """Nearest Gaia star at the epoch of the other catalogue (years before 2017.5)."""
    from astropy.coordinates import SkyCoord

    ra = gaia.ra - gaia.pmra.fillna(0) * years / 3.6e6 / np.cos(np.radians(gaia.dec))
    dec = gaia.dec - gaia.pmdec.fillna(0) * years / 3.6e6
    i, sep, _ = SkyCoord(other.ra.values, other.dec.values, unit="deg").match_to_catalog_sky(SkyCoord(ra.values, dec.values, unit="deg"))
    ok = sep.arcsec < arcsec
    stars = gaia.iloc[i[ok]].reset_index(drop=True)
    return pd.concat([other[ok].drop(columns=["ra", "dec"]).reset_index(drop=True), stars], axis=1).drop_duplicates("source_id")


def select(t, survey, carbon=()):
    t = t.copy()
    t["teff"] = t.teff + WARMER.get(survey, 0)
    if survey in SCALE:
        a, b, c = SCALE[survey]
        t["logg"] = 1.5 + a + b * (t.logg - 1.5) + c * t.feh
        t["numax"] = 3076 * 10 ** (t.logg - 4.438) * np.sqrt(5772 / t.teff)
    else:
        t["logg"] = np.log10(t.numax / 3076) + 0.5 * np.log10(t.teff / 5772) + 4.438
    good = (t.ruwe < 1.4) & (t.ipd_frac_multi_peak < 3) & (t.bp_rp > 0.9) & t.phot_g_mean_mag.between(8, 17)
    t = t[good & t.teff.between(3500, 5000) & t.feh.notna() & t.numax.between(0.2, 12) & ~t.source_id.isin(carbon)].copy()
    t["scatter"] = 1085.736 * np.sqrt(t.phot_g_n_obs.astype(float)) / t.phot_g_mean_flux_over_error
    t["floor"] = np.interp(t.phot_g_mean_mag, FLOOR["G"], FLOOR["mmag"])
    # keep stars whose flicker should be measurable, judged by gravity alone and never by the measured value
    if survey == "K2":
        a, b = FROZEN["round2"]["models"]["numax power law (free slope)"]
        expected = 10 ** (a - b * np.log10(t.numax))
    else:
        a, b = FROZEN["round3"]["models"]["gravity power law"]
        expected = 10 ** (a - b * (t.logg - 1.5))
    return t[expected > 0.7 * t.floor]
