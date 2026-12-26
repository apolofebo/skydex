"""Step 3: fit an orbit to every flyby and keep, for each observation, the residual, the apparent
motion and the partials by the orbit.

A flyby is all data within 90 days of a close approach (overlapping ones are merged). Every station
night has its own time offset, with a loose 1 s prior, so that time errors do not bend the orbit.
Radar echoes enter the same fit where they exist.
"""
import json
import warnings
from functools import cache
from multiprocessing import Pool

import numpy as np
import pandas as pd
from astropy import units
from astropy_healpix import HEALPix

import orbits
import radar_model
from common import ARCSEC, AU_KM, DATA, MJD_J2000, folder

HALF_WINDOW = 90.0                       # days
NIGHT_GAP = 0.3                          # days without data that start a new station night
OFFSET_PRIOR = 1.0                       # s
CATALOGUES = ("USNOA1 USNOSA1 USNOA2 USNOSA2 UCAC1 Tyc2 GSC1.1 GSC1.2 ACT GSCACT SDSS8 USNOB1 PPM UCAC4 UCAC2 "
              "PPMXL UCAC3 NOMAD CMC14 2MASS SDSS7 CMC15 SSTRC4 URAT1 Gaia1 UCAC5").split()
NO_CORRECTION = {"Tyc2", "ACT", "Gaia1", "UCAC5"}
ORBIT_COLUMNS = [f"{axis}{k}" for k in range(6) for axis in "ad"]
KEEP = "astcat mag rmsra rmsdec rmstime unctime prectime exp trkid obsid prog notes disc subfmt".split()


@cache
def catalogue_bias():
    return np.load(DATA / "raw/debias.npy", mmap_mode="r"), HEALPix(nside=256, order="ring")


def catalogue_shift(ra, dec, mjd, catalogue):
    """Position error (arcsec) of the star catalogue used, after Eggl et al. (2020)."""
    column = np.array([CATALOGUES.index(c) if c in CATALOGUES and c not in NO_CORRECTION else -1 for c in catalogue])
    shift, known = np.zeros((len(ra), 2)), column >= 0
    if known.any():
        table, sky = catalogue_bias()
        pixel = sky.lonlat_to_healpix(ra[known] * units.deg, dec[known] * units.deg)
        bias = np.array(table[pixel, column[known]])
        years = (mjd[known] - MJD_J2000) / 365.25
        shift[known] = bias[:, :2] + years[:, None] * bias[:, 2:] / 1000
    return shift


@cache
def close_approaches():
    source = json.loads((DATA / "raw/close_approaches.json").read_text())
    dates = {}
    for row in source["data"]:
        row = dict(zip(source["fields"], row))
        dates.setdefault(row["des"], []).append((float(row["jd"]) - 2400000.5, float(row["dist"])))
    return dates


def windows(designation):
    merged = []
    for date, distance in sorted(close_approaches()[designation]):
        if merged and date - HALF_WINDOW < merged[-1][1]:
            merged[-1][1] = date + HALF_WINDOW
            merged[-1][2].append((date, distance))
        else:
            merged.append([date - HALF_WINDOW, date + HALF_WINDOW, [(date, distance)]])
    return merged


def station_nights(station, mjd):
    """Number the runs of observations by one station without a gap of more than NIGHT_GAP."""
    order = np.lexsort((mjd, station))
    new = np.r_[True, (station[order][1:] != station[order][:-1]) | (np.diff(mjd[order]) > NIGHT_GAP)]
    night = np.empty(len(order), int)
    night[order] = np.cumsum(new) - 1
    return night


def fit(times, seen, observer_km, t0, state, nongrav, night, position_sd, time_sd, echoes, iterations=6):
    """Robust Gauss-Newton fit of the orbit and one time offset per station night."""
    n, nights = len(times), night.max() + 1
    observer, observer_velocity = orbits.observer_state(times, observer_km)
    delay = orbits.light_time(t0, state, nongrav, times, observer)
    state, weight = state.copy(), np.ones(n)
    for iteration in range(iterations):
        p = orbits.sky_prediction(t0, state, nongrav, times, observer, observer_velocity, delay, True)
        delay, motion, slopes = p["delay"], p["motion"], p["slopes"]
        difference = seen - p["direction"]
        residual = np.stack([(difference * p["east"]).sum(1), (difference * p["north"]).sum(1)], 1) * ARCSEC
        speed = np.hypot(*motion.T)
        ahead = motion / speed[:, None]
        sideways = np.stack([-ahead[:, 1], ahead[:, 0]], 1)
        variance_along = position_sd**2 + (time_sd * speed) ** 2
        scale = np.sqrt((slopes**2).sum((0, 1)) / n)
        scaled = slopes / scale
        slope_a, slope_c = (np.einsum("ni,nik->nk", d, scaled) for d in (ahead, sideways))
        along, cross = (residual * ahead).sum(1), (residual * sideways).sum(1)
        if echoes:
            value, partial, is_delay = radar_model.predict(t0, state, nongrav, echoes)
            sigma = np.array([e["sigma"] for e in echoes])
            sigma = np.hypot(sigma, np.where(is_delay, 1.0, 0.3))
            radar_slope = partial / scale / sigma[:, None]
            radar_residual = (np.array([e["value"] for e in echoes]) - value) / sigma
        solution = np.zeros(6 + nights)
        for inner in range(8 if iteration == 0 else 5):
            wa, wc = np.sqrt(weight / variance_along), np.sqrt(weight) / position_sd
            design, target = np.zeros((2 * n + nights + 6, 6 + nights)), np.zeros(2 * n + nights + 6)
            design[:n, :6], target[:n] = slope_a * wa[:, None], along * wa
            design[np.arange(n), 6 + night] = -speed * wa       # reported time minus true time
            design[n:2 * n, :6], target[n:2 * n] = slope_c * wc[:, None], cross * wc
            design[2 * n:2 * n + nights, 6:] = np.eye(nights) / OFFSET_PRIOR
            design[2 * n + nights:, :6] = np.diag(1 / scale / np.array([1e-2] * 3 + [1e-3] * 3))
            normal, right = design.T @ design, design.T @ target
            if echoes:
                chi2 = (radar_residual - radar_slope @ solution[:6]) ** 2
                w = np.where(chi2 < 9, 1.0, 9 / np.maximum(chi2, 9))
                radar_normal = (radar_slope * w[:, None]).T @ radar_slope
                radar_right = (radar_slope * w[:, None]).T @ radar_residual
                normal[:6, :6] += radar_normal
                right[:6] += radar_right
            size = np.sqrt(np.diag(normal))
            normal = normal / size[:, None] / size
            try:
                solution = np.linalg.solve(normal + 1e-13 * np.eye(len(size)), right / size) / size
            except np.linalg.LinAlgError:
                solution = np.linalg.lstsq(normal, right / size, rcond=1e-13)[0] / size
            left_a = along - slope_a @ solution[:6] + speed * solution[6 + night]
            left_c = cross - slope_c @ solution[:6]
            chi2 = left_a**2 / variance_along + left_c**2 / position_sd**2
            weight = np.where(chi2 < 4, 1.0, 4 / np.maximum(chi2, 4))
            weight = np.where(chi2 > 50, 1e-6, weight)
        step = solution[:6] / scale
        state = state + step
        if iteration > 0 and np.abs(step[:3]).max() * AU_KM < 0.05:
            break
    result = dict(state=state, residual=residual - np.einsum("nik,k->ni", slopes, step), slopes=scaled, scale=scale,
                  motion=motion, distance=p["distance"], weight=weight, offset=solution[6:], radar={})
    if echoes:                              # normal equations of the radar data at the final orbit
        result["radar"] = dict(radar_normal=radar_normal.tolist(),
                               radar_right=(radar_right - radar_normal @ solution[:6]).tolist())
    return result


def fit_object(designation, table):
    """Fit all flybys of one asteroid. Returns (table, summary) pairs and a list of problems."""
    done, problems = [], []
    usable = (table.mjd > 49700) & table.ox.notna() & ~table["mode"].isin(["PHO", "MIC", "OCC"]) & (table.deprecated != "X")
    table = table[usable]
    if len(table) < 6 or designation not in orbits.orbit_table():
        return done, ["too few observations or no orbit"]
    epoch, state, nongrav = orbits.starting_state(designation)
    for first, last, approaches in windows(designation):
        d = table[(table.tdb > first) & (table.tdb < last)].sort_values("mjd")
        if len(d) < 6:
            continue
        try:
            times = d.tdb.to_numpy() - MJD_J2000
            t0 = float(np.median(times))
            start = orbits.propagate(epoch, state, t0, nongrav)
            shift = catalogue_shift(d.ra.to_numpy(), d.dec.to_numpy(), d.mjd.to_numpy(), d.astcat.to_numpy())
            dec = np.radians(d.dec.to_numpy())
            ra, dec = np.radians(d.ra.to_numpy()) - shift[:, 0] / ARCSEC / np.cos(dec), dec - shift[:, 1] / ARCSEC
            seen = np.stack([np.cos(dec) * np.cos(ra), np.cos(dec) * np.sin(ra), np.sin(dec)], 1)
            night = station_nights(d.stn.to_numpy().astype(str), d.mjd.to_numpy())
            # rounding of the reported time (in units of 1e-6 day) plus 0.1 s of jitter
            time_sd = np.hypot(d.prectime.fillna(1).to_numpy() * 0.0864 / np.sqrt(12), 0.1)
            position_sd = np.where(d.mjd > 57400, 0.35, np.where(d.mjd > 53000, 0.5, 0.7))
            r = fit(times, seen, d[["ox", "oy", "oz"]].to_numpy(), t0, start, nongrav, night, position_sd, time_sd,
                    radar_model.echoes_between(designation, first, last))
        except Exception as problem:
            problems.append(f"{approaches[0][0]:.0f} {problem!r}")
            continue
        flyby = round(approaches[0][0])
        out = pd.DataFrame(dict(des=designation, flyby=flyby, stn=d.stn.to_numpy(), mjd=d.mjd.to_numpy(), night=night,
                                res_ra=r["residual"][:, 0], res_dec=r["residual"][:, 1],
                                motion_ra=r["motion"][:, 0], motion_dec=r["motion"][:, 1],
                                distance=r["distance"], weight=r["weight"], time_sd=time_sd, position_sd=position_sd))
        for k in range(6):
            out[f"a{k}"], out[f"d{k}"] = r["slopes"][:, 0, k].astype("f4"), r["slopes"][:, 1, k].astype("f4")
        for column in KEEP:
            out[column] = d[column].to_numpy()
        done.append((out, dict(des=designation, flyby=flyby, t0=t0, nongrav=nongrav, state=r["state"].tolist(),
                               scale=r["scale"].tolist(), **r["radar"])))
    return done, problems


def fit_file(path):
    warnings.filterwarnings("ignore")
    target = folder("fits") / path.name
    if target.exists():
        return path.name, "already there"
    tables, summaries, problems = [], [], []
    for designation, table in pd.read_parquet(path).groupby("des", sort=False):
        try:
            done, trouble = fit_object(designation, table)
        except Exception as problem:
            done, trouble = [], [repr(problem)]
        tables += [d[0] for d in done]
        summaries += [d[1] for d in done]
        problems += [(designation, t) for t in trouble]
    target.with_suffix(".json").write_text(json.dumps(dict(flybys=summaries, problems=problems), default=float))
    pd.concat(tables, ignore_index=True).to_parquet(target)
    return path.name, f"{len(summaries)} flybys"


if __name__ == "__main__":
    with Pool() as pool:
        for name, text in pool.imap_unordered(fit_file, sorted((DATA / "tables").glob("c*.parquet"))):
            print(name, text, flush=True)
