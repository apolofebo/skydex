"""Step 2: turn the observations into tables with time scales and the observer's position."""
import gzip
import json
from functools import cache
from multiprocessing import Pool

import erfa
import numpy as np
import pandas as pd

from common import DATA, EARTH_RADIUS_KM, folder

COLUMNS = ("stn obstime ra dec astcat mode mag rmsra rmsdec rmstime unctime prectime exp trkid obsid "
           "prog notes deprecated subfmt disc").split()
NUMBERS = "ra dec mag rmsra rmsdec rmstime unctime prectime exp".split()


@cache
def earth_rotation():
    """MJD, pole x and y (arcsec) and UT1-UTC (s) from the IERS finals file."""
    rows = []
    for line in open(DATA / "raw/finals2000A.all"):
        try:
            rows.append([float(line[a:b]) for a, b in ((7, 15), (18, 27), (37, 46), (58, 68))])
        except ValueError:                                     # predictions end here
            pass
    return np.array(rows).T


@cache
def stations():
    return json.loads((DATA / "raw/stations.json").read_text())


def tai_minus_utc(mjd):
    y, m, d, _ = erfa.jd2cal(2400000.5, np.floor(mjd))
    return erfa.dat(y, m, d, 0.0)


def utc_to_tdb(mjd):
    tt = mjd + (tai_minus_utc(mjd) + 32.184) / 86400
    return tt + erfa.dtdb(2400000.5, tt, 0.0, 0.0, 0.0, 0.0) / 86400


def observer_position(mjd, longitude, rho_cos, rho_sin):
    """Position of an observer relative to the centre of the Earth (km, celestial frame).

    mjd: UTC; longitude in radians; rho_cos, rho_sin: MPC parallax constants in Earth radii.
    """
    leap = tai_minus_utc(mjd)
    day, pole_x, pole_y, dut1 = earth_rotation()
    ut1_tai = np.interp(mjd, day, dut1 - tai_minus_utc(day))   # continuous across leap seconds
    pole_x, pole_y = np.interp(mjd, day, pole_x), np.interp(mjd, day, pole_y)
    tt = mjd + (leap + 32.184) / 86400
    ut1 = mjd + (ut1_tai + leap) / 86400
    # precession and nutation, interpolated on a grid of quarter days
    grid = np.floor(tt * 4) / 4
    unique, inverse = np.unique(grid, return_inverse=True)
    part = ((tt - grid) * 4)[:, None, None]
    frame = (erfa.pnm06a(2400000.5, unique)[inverse] * (1 - part)
             + erfa.pnm06a(2400000.5, unique + 0.25)[inverse] * part)
    spin = erfa.gst06(2400000.5, ut1, 2400000.5, tt, frame)
    arcsec = np.pi / 648000
    pole = erfa.pom00(pole_x * arcsec, pole_y * arcsec, erfa.sp00(2400000.5, tt))
    ground = np.stack([rho_cos * np.cos(longitude), rho_cos * np.sin(longitude), rho_sin], 1) * EARTH_RADIUS_KM
    r = np.einsum("nji,nj->ni", pole, ground)
    c, s = np.cos(spin), np.sin(spin)
    r = np.stack([c * r[:, 0] - s * r[:, 1], s * r[:, 0] + c * r[:, 1], r[:, 2]], 1)
    return np.einsum("nji,nj->ni", frame, r)


def add_times_and_observer(table):
    """Add mjd (UTC), tdb and the observer's position ox, oy, oz (km) to a table of observations."""
    time = pd.to_datetime(table.obstime.str.rstrip("Z"), format="ISO8601", errors="coerce")
    table, time = table[time.notna()].copy(), time[time.notna()]
    day = time.dt.normalize()
    table["mjd"] = ((day - pd.Timestamp("1858-11-17")).dt.days
                    + ((time - day) / pd.Timedelta(seconds=1)) / 86400).astype(float)

    def constant(code, key):
        value = stations().get(code, {}).get(key)
        return float(value) if value not in (None, "") else np.nan

    longitude = np.radians(np.array([constant(c, "longitude") for c in table.stn]))
    rho_cos = np.array([constant(c, "rhocosphi") for c in table.stn])
    rho_sin = np.array([constant(c, "rhosinphi") for c in table.stn])
    mjd = table.mjd.to_numpy()
    known = np.isfinite(longitude) & np.isfinite(rho_cos) & (mjd > 41684)
    position = np.full((len(table), 3), np.nan)
    if known.any():
        position[known] = observer_position(mjd[known], longitude[known], rho_cos[known], rho_sin[known])
    table["ox"], table["oy"], table["oz"] = position.T
    table["tdb"] = utc_to_tdb(mjd)
    return table


def convert(path):
    rows = []
    for line in gzip.open(path, "rt"):
        record = json.loads(line)
        for o in record.get("obs", ()):
            if o.get("Obstype") == "optical" and "ra" in o and "dec" in o:
                rows.append([record["des"]] + [o.get(c) for c in COLUMNS])
    table = pd.DataFrame(rows, columns=["des"] + COLUMNS)
    for column in NUMBERS:
        table[column] = pd.to_numeric(table[column], errors="coerce")
    for column in set(COLUMNS) - set(NUMBERS):
        table[column] = table[column].fillna("").astype(str)
    add_times_and_observer(table).to_parquet(folder("tables") / f"{path.name[:5]}.parquet")
    return path.name, len(rows)


if __name__ == "__main__":
    folder("tables")
    with Pool() as pool:
        for name, count in pool.imap_unordered(convert, sorted((DATA / "observations").glob("*.jsonl.gz"))):
            print(name, count, flush=True)
