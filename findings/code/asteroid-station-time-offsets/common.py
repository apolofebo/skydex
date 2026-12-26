"""Constants, dates and folders shared by all steps."""
import os
import pathlib

import numpy as np

AU_KM = 149597870.7
LIGHT_KM_S = 299792.458
LIGHT_AU_DAY = LIGHT_KM_S * 86400 / AU_KM
GM_SUN = 1.32712440041279419e11 / AU_KM**3 * 86400**2      # au^3 / day^2
ARCSEC = 206264.80624709636                                # arcseconds per radian
EARTH_RADIUS_KM = 6378.137
EARTH_SPIN = 7.292115e-5                                   # rad / s
MJD_J2000 = 51544.5
PAST_YEAR = 61034                                          # MJD of 25 December 2025, one year before the download
MIN_SPEED = 0.12                                           # arcsec/s; slower station nights carry no weight

DATA = pathlib.Path(os.environ.get("STATION_CLOCK_DATA", "station_clock_data"))


def folder(name):
    path = DATA / name
    path.mkdir(parents=True, exist_ok=True)
    return path


def year(mjd):
    """Decimal year of a Modified Julian Date."""
    return (np.asarray(mjd) - MJD_J2000) / 365.25 + 2000


def robust_sd(x):
    """Standard deviation estimated from the median absolute value."""
    return 1.4826 * np.median(np.abs(x))
