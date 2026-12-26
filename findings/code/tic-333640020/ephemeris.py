#!/usr/bin/env python3
"""Predicted transits from December 2026 to November 2027 (needs astropy). Writes ephemeris.csv."""
import csv
from pathlib import Path

import astropy.units as u
import numpy as np
from astropy.coordinates import AltAz, EarthLocation, SkyCoord, get_sun
from astropy.time import Time

P, P_ERR = 15.201664, 0.000064
T0, T0_ERR = 2460048.0213, 0.0035
STAR = SkyCoord(13.171190, -2.827028, unit="deg")
GEOCENTRE = EarthLocation.from_geocentric(0, 0, 0, unit="m")
SITES = {  # longitude, latitude (deg), height (m)
    "Japan": (138.48, 35.97, 1350),
    "Eastern Australia": (149.07, -31.27, 1165),
    "India": (78.96, 32.78, 4500),
    "Israel": (34.76, 30.60, 875),
    "South Africa": (20.81, -32.38, 1800),
    "Canary Islands": (-17.89, 28.76, 2396),
    "Chile": (-70.40, -24.60, 2600),
    "Texas": (-104.02, 30.67, 2070),
    "Arizona": (-111.60, 31.96, 2096),
    "Hawaii": (-155.47, 19.83, 4200),
}

rows = []
for n in range(89, 112):
    bjd = T0 + n * P
    bary = Time(bjd, format="jd", scale="tdb")
    geo = bary
    for _ in range(3):
        geo = bary - Time(geo.jd, format="jd", scale="tdb", location=GEOCENTRE).light_travel_time(STAR)
    times = geo.utc + np.linspace(-2.2, 2.2, 45) * u.h
    full, part = [], []
    for site, (lon, lat, height) in SITES.items():
        frame = AltAz(obstime=times, location=EarthLocation(lon=lon * u.deg, lat=lat * u.deg, height=height * u.m))
        up = STAR.transform_to(frame).alt.deg > 30
        dark = get_sun(times).transform_to(frame).alt.deg < -12
        share = (up & dark).mean()
        if share == 1:
            full.append(site)
        elif share >= 0.5:
            part.append(f"{site} {100 * share:.0f}%")
    err = 1440 * np.hypot(T0_ERR, n * P_ERR)
    rows.append([n, f"{bjd:.4f}", geo.utc.iso[:16], f"{err:.1f}", "; ".join(full), "; ".join(part)])

with open(Path(__file__).with_name("ephemeris.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["epoch", "mid_transit_bjd_tdb", "mid_transit_utc_geocentre", "sigma_min", "full_transit_visible", "half_or_more_visible"])
    w.writerows(rows)
print(f"{len(rows)} transits written")
