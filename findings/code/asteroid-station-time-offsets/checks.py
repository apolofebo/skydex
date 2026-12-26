"""Tests of the station offsets. Usage: python checks.py NAME

variants   solve again with other data cuts and noise models
heldout    predict the time errors on flybys that were left out of the solution (five parts)
campaign   the same for the asteroids of the International Asteroid Warning Network's timing campaigns
jpl        measure the offsets again from JPL's own orbits, without any orbit fit of ours
fireballs  three asteroids that hit Earth and were timed by meteor cameras
satellites compare directly with four stations whose times were checked on navigation satellites
notes      stations that wrote the time correction they applied into their reports
radar      do the offsets improve orbits? Compare optical orbits with radar
rounding   are coarse time stamps cut off instead of rounded? That would make them early by half a step
shuffle    how often the search finds a change of offset when the nights are in random order
plant      write a list of false offsets to add with reduce_flybys.py --plant
planted    compare the solution with planted offsets ("planted") with the real one
"""
import gzip
import json
import re
import sys
import urllib.parse
import urllib.request

import erfa
import numpy as np
import pandas as pd

import change_dates
import fit_flybys
import orbits
import radar_model
import reduce_flybys
import solve_offsets
from common import ARCSEC, AU_KM, DATA, MIN_SPEED, MJD_J2000, folder, robust_sd
from joint_model import Solved, nightly_offsets, normal_equations, robust_mean
from observations import add_times_and_observer, observer_position, utc_to_tdb

OUT = folder("checks")


# ---------------------------------------------------------------- other choices of data and noise model
def variants():
    s = Solved()
    n, gaia = s.nights, s.nights.astcat.astype(str).str.contains("Gaia")
    cuts = {"fast (above 0.3 arcsec/s)": dict(use=n.speed > 0.3), "slow": dict(use=n.speed <= 0.3),
            "Gaia catalogues only": dict(use=gaia), "older catalogues only": dict(use=~gaia),
            "nearer than 0.02 au": dict(use=n.distance <= 0.02), "farther": dict(use=n.distance > 0.02),
            "nearly normal scatter": dict(freedom=30.0), "very long tails": dict(freedom=2.5)}
    p, rows = s.periods, []
    for name, options in cuts.items():
        use = options.pop("use", pd.Series(True, index=n.index)).to_numpy()
        result = s.again(use, iterations=8, **options)
        known = (s.asteroids(use).to_numpy() >= 4) & (p.status == "off") & (result["error"] < np.abs(p.offset_s) / 3)
        offset = result["offset"][known]
        rows.append(dict(variant=name, periods=int(known.sum()), same_sign=int((np.sign(offset) == np.sign(p.offset_s[known])).sum()),
                         correlation=np.corrcoef(offset, p.offset_s[known])[0, 1], median_change_s=np.median(offset - p.offset_s[known])))
    print(pd.DataFrame(rows).round(3).to_string())
    pd.DataFrame(rows).to_csv(OUT / "variants.csv", index=False)


# ---------------------------------------------------------------- flybys left out of the solution
def folds(nights, parts=5):
    """Put every asteroid into one of five parts."""
    asteroid = pd.factorize(nights.des)[0]
    return np.random.default_rng(3).integers(0, parts, asteroid.max() + 1)[asteroid]


def learn_without_each_part(s, part):
    """Offsets and errors of all periods, learned without the asteroids of each part."""
    results = [s.again(part != i, iterations=4) for i in range(part.max() + 1)]
    return np.array([r["offset"] for r in results]), np.array([r["error"] for r in results])


def usual_size(s, offset):
    """Typical time error of each station when its offset is not known: offset and scatter together."""
    known = s.group >= 0
    square = pd.Series(offset[s.group[known]] ** 2 + s.nights.scatter.to_numpy()[known] ** 2)
    return np.sqrt(square.groupby(s.nights.stn.to_numpy()[known]).mean())


def seen_by_night(model, mean, variance):
    """Offset of each night as measured on its flyby, when the other nights have this prior."""
    none = np.full(len(mean), -1)
    *_, inverse = normal_equations(model.edges, model.q, model.h, model.u, 1 / variance, none, 1)
    value, spread = nightly_offsets(model.edges, model.q, model.h, model.u, 1 / variance, mean, inverse)
    own = 1 / spread - 1 / variance
    own = np.where(own > 1e-6, own, np.nan)
    return (value / spread - mean / variance) / own, np.sqrt(1 / own)


def heldout():
    s = Solved()
    n, group, known = s.nights, s.group, s.group >= 0
    part = folds(n)
    offset, error = learn_without_each_part(s, part)
    usual = n.stn.map(usual_size(s, offset.mean(0))).fillna(1.0).to_numpy()
    # an orbit computer cannot let the whole flyby shift in time, so here the orbits are taken as they are
    s.model.fix_zero(np.full(len(s.model.edges) - 1, True))
    before, _ = seen_by_night(s.model, np.zeros(len(n)), usual**2)
    own_offset = np.where(known, offset[part, np.maximum(group, 0)], 0.0)
    own_error = np.where(known, np.minimum(error[part, np.maximum(group, 0)], 5), 0.0)
    variance = np.where(known, n.scatter**2 + own_error**2, 1.0)
    seen, seen_error = np.full(len(n), np.nan), np.full(len(n), np.nan)
    for i in range(part.max() + 1):
        mean = np.where(known, offset[i][np.maximum(group, 0)], 0.0)
        spread = np.where(known, n.scatter**2 + np.minimum(error[i][np.maximum(group, 0)], 5) ** 2, 1.0)
        a, b = seen_by_night(s.model, mean, spread)
        seen[part == i], seen_error[part == i] = a[part == i], b[part == i]
    n["before"], n["seen"], n["seen_error"], n["predicted"] = before, seen, seen_error, own_offset
    n["status"] = np.where(known, s.periods.status.to_numpy()[np.maximum(group, 0)], "none")
    n[["des", "flyby", "stn", "mjd", "speed", "distance", "before", "seen", "seen_error", "predicted", "status"]].to_parquet(OUT / "heldout.parquet")
    rows = []
    for low, high in ((0.12, 0.5), (0.5, 1), (1, 2), (2, 5), (5, 100)):
        g = n[n.status.isin(["off", "speed-dependent"]) & (n.speed > low) & (n.speed <= high) & (n.seen_error < 0.3)]
        left = g.seen - g.predicted
        rows.append(dict(speed_from=low, speed_to=high, nights=len(g), typical_before_s=robust_sd(g.before), typical_after_s=robust_sd(left),
                         median_before_s=g.before.median(), median_after_s=left.median()))
    print(pd.DataFrame(rows).round(3).to_string())
    pd.DataFrame(rows).to_csv(OUT / "heldout.csv", index=False)


def campaign():
    s = Solved()
    n, group = s.nights, s.group
    left_out = n.des.isin(["679648", "741081", "2025 FA22", "2012 TC4"]).to_numpy()   # 679648 = 2019 XS, 741081 = 2005 LW3
    offset = s.again(~left_out)["offset"]
    g = n[left_out & (group >= 0) & (n.measured_variance < 0.2**2)].copy()
    g["predicted"], g["status"] = offset[g.period], s.periods.status.to_numpy()[g.period]
    g["measured_error"] = np.sqrt(g.measured_variance)
    g = g[["des", "stn", "mjd", "speed", "measured", "measured_error", "predicted", "scatter", "status"]]
    g.to_csv(OUT / "campaign.csv", index=False)
    print(len(g), "station nights; correlation %.3f" % np.corrcoef(g.measured, g.predicted)[0, 1])
    print(g[(g.des == "679648") & g.stn.isin(["F51", "F52", "G96", "Y00", "T08", "N82"])].round(2).to_string())


# ---------------------------------------------------------------- orbits by JPL
def residuals_from(t0, state, nongrav, d):
    """Offsets of single observations (s) and sideways residuals (arcsec) from a fixed orbit."""
    times, observer_km = d.tdb.to_numpy() - MJD_J2000, d[["ox", "oy", "oz"]].to_numpy()
    shift = fit_flybys.catalogue_shift(d.ra.to_numpy(), d.dec.to_numpy(), d.mjd.to_numpy(), d.astcat.to_numpy())
    dec = np.radians(d.dec.to_numpy())
    ra, dec = np.radians(d.ra.to_numpy()) - shift[:, 0] / ARCSEC / np.cos(dec), dec - shift[:, 1] / ARCSEC
    seen = np.stack([np.cos(dec) * np.cos(ra), np.cos(dec) * np.sin(ra), np.sin(dec)], 1)
    observer, velocity = orbits.observer_state(times, observer_km)
    p = orbits.sky_prediction(t0, state, nongrav, times, observer, velocity,
                              orbits.light_time(t0, state, nongrav, times, observer), False)
    east, north = (((seen - p["direction"]) * p[k]).sum(1) * ARCSEC for k in ("east", "north"))
    speed = np.hypot(*p["motion"].T)
    c, s = (p["motion"] / speed[:, None]).T
    return -(east * c + north * s) / speed, -east * s + north * c, speed


def jpl():
    s = Solved()
    flybys = pd.read_csv(DATA / "nights/flybys.csv")
    chosen = set(map(tuple, flybys[s.model.radar_fixed | s.model.very_close][["des", "flyby"]].to_numpy()))
    names, rows = {des for des, _ in chosen}, []
    for path in sorted((DATA / "tables").glob("*.parquet")):
        for des, table in pd.read_parquet(path, filters=[("des", "in", sorted(names))]).groupby("des"):
            epoch, state, nongrav = orbits.starting_state(des)
            for first, last, approaches in fit_flybys.windows(des):
                d = table[(table.tdb > first) & (table.tdb < last) & (table.mjd > 49700) & table.ox.notna()]
                if (des, round(approaches[0][0])) not in chosen or not len(d):
                    continue
                t0 = float(d.tdb.median() - MJD_J2000)
                tau, cross, speed = residuals_from(t0, orbits.propagate(epoch, state, t0, nongrav), nongrav, d)
                rows.append(pd.DataFrame(dict(des=des, flyby=round(approaches[0][0]), stn=d.stn.to_numpy(), mjd=d.mjd.to_numpy(),
                                              tau=tau, cross=cross, speed=speed)))
    d = pd.concat(rows, ignore_index=True)
    good_orbit = d.groupby(["des", "flyby"]).cross.transform("median").abs() < 0.15
    key = ["des", "flyby", "stn"]
    nights = s.nights[s.group >= 0][key + ["mjd", "night", "period", "scatter"]].sort_values("mjd")
    d = pd.merge_asof(d[good_orbit].sort_values("mjd"), nights, on="mjd", by=key, direction="nearest", tolerance=0.3)
    d = d.dropna(subset=["period"]).groupby(key + ["night", "period"]).median(numeric_only=True).reset_index()
    d = d[(d.speed > 0.3) & (d.cross.abs() < 1)]
    rows = []
    for period, g in d.groupby("period"):
        if g.des.nunique() >= 3:
            rows.append((int(period), g.des.nunique(), *robust_mean(g.tau.to_numpy(), ((0.25 / g.speed) ** 2 + g.scatter**2).to_numpy())))
    r = pd.DataFrame(rows, columns=["period_number", "asteroids_jpl", "offset_jpl_s", "error_jpl_s"]).set_index("period_number")
    r = s.periods.join(r, how="inner")
    r = r[(r.error_jpl_s < 0.2) & (r.error_s < 0.2)]
    off = r[r.status == "off"]
    weight = 1 / (r.error_jpl_s**2 + r.total_error_s**2)
    print(len(r), "periods, correlation %.3f," % np.corrcoef(r.offset_jpl_s, r.offset_s)[0, 1], len(off), "of them off, same sign",
          int((np.sign(off.offset_jpl_s) == np.sign(off.offset_s)).sum()), "; mean difference %+.3f s"
          % np.average(r.offset_jpl_s - r.offset_s, weights=weight))
    r[["period", "station", "status", "offset_s", "total_error_s", "offset_jpl_s", "error_jpl_s", "asteroids_jpl"]].to_csv(OUT / "jpl.csv", index=False)


# ---------------------------------------------------------------- asteroids that hit Earth
# first point seen by the cameras: time (UTC), latitude, longitude, height above the ellipsoid (km), error (km)
FIREBALLS = {"2022 WJ1": ("2022-11-19T08:26:40.273", 43.005573, -81.660808, 95.455, 0.10),     # Kareta et al. 2024
             "2023 CX1": ("2023-02-13T02:59:13.230", 49.921820, -0.167130, 101.755, 0.05),     # Egal et al. 2025
             "2024 BX1": ("2024-01-21T00:32:38.480", 52.589590, 12.380090, 93.355, 0.05)}      # Spurny et al. 2024
CAMERA_TIME_ERROR = 0.05          # s


def impactor_table(designation):
    """Observations from the MPC, fetched once."""
    path = OUT / f"{designation.replace(' ', '_')}.json"
    if not path.exists():
        from download import ask_mpc
        path.write_text(json.dumps(ask_mpc("get-obs", {"desigs": [designation], "output_format": ["ADES_DF"]})[0]["ADES_DF"]))
    d = pd.DataFrame([{k.lower(): v for k, v in row.items()} for row in json.loads(path.read_text())])
    d = d[d.obstype == "optical"].copy()
    for column in ("ra", "dec", "rmsra", "rmsdec", "prectime"):
        d[column] = pd.to_numeric(d[column], errors="coerce")
    d["astcat"] = d.astcat.fillna("")
    d = add_times_and_observer(d)
    return d[d.ox.notna()].sort_values("mjd").reset_index(drop=True)


def horizons_state(designation, t):
    """JPL's orbit of the impactor, only as a starting point."""
    query = dict(format="text", COMMAND=f"'DES={designation};'", OBJ_DATA="'NO'", EPHEM_TYPE="'VECTORS'", CENTER="'500@0'",
                 TLIST=f"'{t + orbits.JD_J2000:.9f}'", VEC_TABLE="'2'", REF_PLANE="'FRAME'", OUT_UNITS="'AU-D'", CSV_FORMAT="'YES'",
                 TIME_TYPE="'TDB'")
    url = "https://ssd.jpl.nasa.gov/api/horizons.api?" + urllib.parse.urlencode(query)
    text = urllib.request.urlopen(url, timeout=90).read().decode()
    return np.array([float(x) for x in text.split("$$SOE")[1].split("$$EOE")[0].strip().split(",")[2:8]])


def pinned_offsets(designation):
    """Offset of every image of an impactor, with the orbit pinned to the fireball."""
    d = impactor_table(designation)
    when, latitude, longitude, height, error = FIREBALLS[designation]
    stamp = pd.Timestamp(when)
    mjd = np.array([(stamp - pd.Timestamp("1858-11-17")) / pd.Timedelta(days=1)])
    arrival = float(utc_to_tdb(mjd)[0] - MJD_J2000)
    x, y, z = erfa.gd2gc(1, np.radians(longitude), np.radians(latitude), height * 1000) / 1000 / 6378.137
    place = observer_position(mjd, np.array([np.arctan2(y, x)]), np.array([np.hypot(x, y)]), np.array([z]))[0]
    earth = orbits.body("earth", np.array([arrival]))[0]
    t0 = arrival - 0.3
    state = horizons_state(designation, t0)
    times, station = d.tdb.to_numpy() - MJD_J2000, pd.factorize(d.stn)[0]
    n, count = len(d), station.max() + 1
    observer, velocity = orbits.observer_state(times, d[["ox", "oy", "oz"]].to_numpy())
    delay = orbits.light_time(t0, state, (0, 0, 0), times, observer)
    shift = fit_flybys.catalogue_shift(d.ra.to_numpy(), d.dec.to_numpy(), d.mjd.to_numpy(), d.astcat.to_numpy())
    dec = np.radians(d.dec.to_numpy())
    ra, dec = np.radians(d.ra.to_numpy()) - shift[:, 0] / ARCSEC / np.cos(dec), dec - shift[:, 1] / ARCSEC
    seen = np.stack([np.cos(dec) * np.cos(ra), np.cos(dec) * np.sin(ra), np.sin(dec)], 1)
    rms = np.hypot(d.rmsra, d.rmsdec) / np.sqrt(2)
    position_sd = np.where(rms > 0, np.clip(rms, 0.25, 5), 0.4)
    time_sd = np.hypot(d.prectime.fillna(1).to_numpy() * 0.0864 / np.sqrt(12), 0.1)
    weight = np.ones(n)
    for _ in range(12):
        p = orbits.sky_prediction(t0, state, (0, 0, 0), times, observer, velocity, delay, True)
        delay, speed = p["delay"], np.hypot(*p["motion"].T)
        ahead = p["motion"] / speed[:, None]
        sideways = np.stack([-ahead[:, 1], ahead[:, 0]], 1)
        residual = np.stack([((seen - p["direction"]) * p[k]).sum(1) for k in ("east", "north")], 1) * ARCSEC
        along, cross = (residual * ahead).sum(1), (residual * sideways).sum(1)
        scale = np.sqrt((p["slopes"] ** 2).sum((0, 1)) / n)
        slope_a, slope_c = (np.einsum("ni,nik->nk", k, p["slopes"]) / scale for k in (ahead, sideways))
        sd_a, sd_c = np.hypot(position_sd, time_sd * speed), np.hypot(position_sd, 0.03 * speed)
        final, partial = orbits.trajectory(t0, state, (0, 0, 0), np.array([arrival]), True)
        flight = (final[0, 3:] - earth[3:]) * AU_KM / 86400
        path = flight / np.linalg.norm(flight)
        side = np.cross(path, [0, 0, 1.0])
        axes = np.stack([path, side / np.linalg.norm(side), np.cross(path, side / np.linalg.norm(side))])
        size = np.array([np.hypot(CAMERA_TIME_ERROR * np.linalg.norm(flight), error), error, error])
        missed = place - (final[0, :3] - earth[:3]) * AU_KM
        for _ in range(6):
            design, target = np.zeros((2 * n + count + 3, 6 + count)), np.zeros(2 * n + count + 3)
            wa, wc = np.sqrt(weight) / sd_a, np.sqrt(weight) / sd_c
            design[:n, :6], target[:n] = slope_a * wa[:, None], along * wa
            design[np.arange(n), 6 + station] = -speed * wa
            design[n:2 * n, :6], target[n:2 * n] = slope_c * wc[:, None], cross * wc
            design[2 * n:2 * n + count, 6:] = np.eye(count) / 20                  # stations are free (20 s prior)
            design[2 * n + count:, :6] = axes @ partial[0] * AU_KM / scale / size[:, None]
            target[2 * n + count:] = axes @ missed / size
            norm = np.sqrt((design**2).sum(0))
            solution = np.linalg.lstsq(design / norm, target, rcond=1e-13)[0] / norm
            left_a = along - slope_a @ solution[:6] + speed * solution[6 + station]
            left_c = cross - slope_c @ solution[:6]
            chi2 = (left_a / sd_a) ** 2 + (left_c / sd_c) ** 2
            weight = np.where(chi2 < 5, 1.0, 5 / np.maximum(chi2, 5))
            weight = np.where(chi2 > 60, 1e-6, weight)
        step = solution[:6] / scale
        state = state + step
        if np.abs(step[:3]).max() * AU_KM < 0.002:
            break
    return d.assign(speed=speed, weight=weight, offset=solution[6 + station] - left_a / speed)


def fireballs():
    periods = pd.read_csv(DATA / "solution/evidence.csv", dtype={"station": str, "unit": str})
    rows = []
    for designation in FIREBALLS:
        d = pinned_offsets(designation)
        for station, g in d[(d.weight > 0.01) & (d.speed > 1)].groupby("stn"):
            p = periods[(periods.unit == station) & (periods.first_mjd - 1 <= g.mjd.median()) & (periods.last_mjd + 1 >= g.mjd.median())]
            if len(g) < 2 or not len(p):
                continue
            w = 1 / ((0.3 / g.speed) ** 2 + 0.05**2)
            mean = np.average(g.offset, weights=w)
            scatter = np.sqrt(np.average((g.offset - mean) ** 2, weights=w) / (len(g) - 1))
            error = np.sqrt(scatter**2 + (0.25 / np.average(g.speed, weights=w)) ** 2 + 0.03**2)
            p = p.iloc[0]
            rows.append(dict(asteroid=designation, station=station, images=len(g), speed=g.speed.median(), measured_s=mean, measured_error_s=error,
                             table_s=p.offset_s, table_error_s=p.total_error_s, scatter_s=p.scatter_s, status=p.status))
    r = pd.DataFrame(rows)
    r.to_csv(OUT / "fireballs.csv", index=False)
    k = r[r.table_error_s < 0.25]
    weight = 1 / (k.measured_error_s**2 + k.table_error_s**2 + k.scatter_s**2)
    print(r.round(2).to_string())
    print(len(k), "station nights with a table error below 0.25 s: correlation %.2f, mean difference %+.2f +- %.2f s, chi2 %.1f" % (
        np.corrcoef(k.measured_s, k.table_s)[0, 1], np.average(k.measured_s - k.table_s, weights=weight), weight.sum() ** -0.5,
        (weight * (k.measured_s - k.table_s) ** 2).sum()))


# ---------------------------------------------------------------- stations with checked times
# first day (MJD) and source. J95: birtwhistle.org.uk/MethodsCheckTiming.htm, tests of 2021 to 2024 within 0.02 s; the
# others are used as calibrated stations by Farnocchia et al. 2022 and 2023
CHECKED = {"J95": 56999, "Z84": 58897, "T12": 55279, "J04": 55087}
HOURS_APART = 6


def night_offsets():
    """Time offset of every station night against the orbit of its flyby."""
    parts = []
    for path in sorted((DATA / "fits").glob("*.parquet")):
        d = pd.read_parquet(path, columns=["des", "flyby", "stn", "night", "mjd", "res_ra", "res_dec", "motion_ra", "motion_dec", "weight"])
        square = d.motion_ra**2 + d.motion_dec**2
        d = d.assign(offset=-(d.res_ra * d.motion_ra + d.res_dec * d.motion_dec) / square, speed=np.sqrt(square))
        parts.append(d[(d.weight > 0.01) & (d.speed > 0.2)].groupby(["des", "flyby", "stn", "night"], as_index=False).agg(
            mjd=("mjd", "mean"), offset=("offset", "median"), speed=("speed", "median")))
    return pd.concat(parts, ignore_index=True)


def satellites():
    """Same asteroid within a few hours: an orbit error common to both stations drops out, and no radar is involved."""
    s = Solved()
    d = night_offsets().merge(s.nights[["des", "flyby", "night", "period", "unit"]], on=["des", "flyby", "night"])
    d = d[d.period >= 0]
    first = d.unit.map(CHECKED)
    reference = d[d.mjd >= first][["des", "mjd", "offset", "speed"]]
    pairs = d[~d.unit.isin(CHECKED)].merge(reference, on="des", suffixes=("", "_checked"))
    pairs = pairs[(pairs.mjd - pairs.mjd_checked).abs() < HOURS_APART / 24]
    pairs["difference"] = pairs.offset - pairs.offset_checked
    pairs["variance"] = (0.25 / pairs.speed) ** 2 + (0.25 / pairs.speed_checked) ** 2 + 0.25**2
    rng, rows = np.random.default_rng(2), []
    for period, g in pairs.groupby("period"):
        asteroid = [np.flatnonzero(g.des == name) for name in g.des.unique()]
        if len(asteroid) < 4:
            continue
        x, variance = g.difference.to_numpy(), g.variance.to_numpy()
        mean, error = robust_mean(x, variance)
        draws = [np.concatenate([asteroid[i] for i in rng.integers(0, len(asteroid), len(asteroid))]) for _ in range(200)]
        error = max(error, np.std([robust_mean(x[i], variance[i])[0] for i in draws]))
        rows.append((s.periods.station[period], s.periods.status[period], s.periods.offset_s[period], s.periods.total_error_s[period],
                     mean, error, len(asteroid)))
    r = pd.DataFrame(rows, columns=["station", "status", "offset_s", "error_s", "direct_s", "direct_error_s", "asteroids"])
    r = r[r.direct_error_s < 0.2]
    r.to_csv(OUT / "satellites.csv", index=False)
    off, good = r[r.status == "off"], r[r.status == "good"]
    print(len(r), "periods, correlation %.3f;" % np.corrcoef(r.direct_s, r.offset_s)[0, 1], len(off), "of them off, same sign",
          int((np.sign(off.direct_s) == np.sign(off.offset_s)).sum()), "; good stations %+.3f +- %.3f s" % (
              np.average(good.direct_s, weights=good.direct_error_s**-2), (good.direct_error_s**-2).sum() ** -0.5))


def noted_corrections(path):
    """Observations whose remarks say 'dT = +0.40 s' or the like, one row per station night."""
    rows = set()
    for line in gzip.open(path, "rt"):
        item = json.loads(line)
        for o in item.get("obs") or []:
            match = re.match(r"dT = ([+-][0-9.]+) s", o.get("remarks") or "")
            if match:
                rows.add((item["des"], o["stn"], o["obstime"][:10], float(match[1])))
    return rows


def notes():
    """Are the times right after the station's own correction, and off by that amount before?"""
    s = Solved()
    rows = [r for path in sorted((DATA / "observations").glob("*.jsonl.gz")) for r in noted_corrections(path)]
    d = pd.DataFrame(rows, columns=["des", "station", "date", "applied_s"])
    d["day"] = (pd.to_datetime(d.date) - pd.Timestamp("1858-11-17")).dt.days
    n = s.nights[np.isfinite(s.nights.measured)]
    d = d.merge(n[["des", "stn", "mjd", "measured", "measured_variance"]], left_on=["des", "station"], right_on=["des", "stn"])
    d = d[(d.mjd - d.day - 0.5).abs() < 0.75]
    d["measured_error_s"] = np.sqrt(d.measured_variance)
    d = d[d.measured_error_s < 0.3].rename(columns=dict(measured="after_correction_s"))
    before = s.periods[(s.periods.status == "off")].drop_duplicates("station", keep="last").set_index("station")
    for column, name in (("offset_s", "offset_before_s"), ("total_error_s", "error_before_s")):
        d[name] = d.station.map(before[column])
    d = d[["station", "date", "applied_s", "after_correction_s", "measured_error_s", "offset_before_s", "error_before_s"]].sort_values("station")
    d.to_csv(OUT / "notes.csv", index=False)
    print(d.round(2).to_string(index=False))


# ---------------------------------------------------------------- are the orbits better?
def radar():
    s = Solved()
    n, group = s.nights, s.group
    part = folds(n)
    offset, error = learn_without_each_part(s, part)
    usual = usual_size(s, offset.mean(0))
    n["part"] = part
    chosen = {tuple(k): v for k, v in zip(pd.read_csv(DATA / "nights/flybys.csv")[["des", "flyby"]].to_numpy(), s.model.radar_fixed) if v}
    summaries = {(f["des"], f["flyby"]): f for path in sorted((DATA / "fits").glob("*.json"))
                 for f in json.loads(path.read_text())["flybys"] if (f["des"], f["flyby"]) in chosen}
    table, _ = reduce_flybys.load_fits()
    table = reduce_flybys.add_noise(table)
    table = table[pd.MultiIndex.from_frame(table[["des", "flyby"]]).isin(list(chosen))].reset_index(drop=True)
    info = n.set_index(["des", "flyby", "night"])
    rows = []
    for job in reduce_flybys.make_jobs(table, {}):
        nights, _, parts = reduce_flybys.reduce_flyby(job)
        first = nights.first_row.to_numpy()
        key = (table.des[first[0]], table.flyby[first[0]])
        known = info.loc[[(*key, k) for k in table.night.to_numpy()[first]]]
        i, period = known.part.iloc[0], known.period.to_numpy()
        has = period >= 0
        mean = np.where(has, offset[i][np.maximum(period, 0)], 0.0)
        spread = np.where(has, known.scatter.to_numpy() ** 2 + np.minimum(error[i][np.maximum(period, 0)], 5) ** 2, 1.0)
        unknown = known.stn.map(usual).fillna(1.0).to_numpy() ** 2
        fit = summaries[key]
        first_mjd, last_mjd = next(w[:2] for w in fit_flybys.windows(key[0]) if round(w[2][0][0]) == key[1])
        echoes = [e for e in radar_model.echoes_between(key[0], first_mjd, last_mjd)]
        value, slope, is_delay = radar_model.predict(fit["t0"], np.array(fit["state"]), fit["nongrav"], echoes)
        if not is_delay.any():
            continue
        miss = np.array([e["value"] for e in echoes]) - value
        row = dict(des=key[0], flyby=key[1], fastest=nights.speed.max())
        for name, m, v in (("times trusted", 0 * mean, np.full(len(mean), 1e-6)), ("unknown errors", 0 * mean, unknown), ("our offsets", mean, spread)):
            x = reduce_flybys.orbit_correction(parts, nights, m, v)
            left = (miss - slope / np.array(fit["scale"]) @ x)[is_delay] * 0.149896229       # one-way km
            row[name] = np.sqrt(np.mean(left**2))
        rows.append(row)
    r = pd.DataFrame(rows)
    r.to_csv(OUT / "radar.csv", index=False)
    for name, g in (("all", r), ("faster than 1 arcsec/s", r[r.fastest > 1])):
        a = g[["times trusted", "unknown errors", "our offsets"]]
        print(name, len(g), "flybys; median range error (km)", a.median().round(0).to_dict(), "; our offsets better than trusting the times in %.0f%%, "
              "better than unknown errors in %.0f%%" % (100 * (a.iloc[:, 2] < a.iloc[:, 0]).mean(), 100 * (a.iloc[:, 2] < a.iloc[:, 1]).mean()))


# ---------------------------------------------------------------- rounded time stamps
def rounding():
    """Compare nights with coarse (0.86 s steps) and fine time stamps inside the same period of a station."""
    s = Solved()
    kind = np.where(s.nights.prectime > 5, 0, 1)                      # prectime: step in millionths of a day
    group, kept = solve_offsets.number_groups(s.nights, np.where(s.group >= 0, 2 * s.group + kind, -1).astype(str),
                                              s.group >= 0, 8.0)
    result = s.model.solve(group, s.label, scatter0=s.scatter, iterations=6)
    place, rows = {int(k): i for i, k in enumerate(kept)}, []
    for period in range(len(s.periods)):
        a, b = place.get(2 * period), place.get(2 * period + 1)
        if a is not None and b is not None:
            c = result["covariance"]
            rows.append((period, result["offset"][a], result["offset"][b], np.sqrt(c[a, a] + c[b, b] - 2 * c[a, b])))
    r = pd.DataFrame(rows, columns=["period", "coarse_s", "fine_s", "difference_error_s"])
    r = r[r.difference_error_s < 0.2]
    r.drop(columns="period").to_csv(OUT / "rounding.csv", index=False)
    difference, weight = r.coarse_s - r.fine_s, 1 / r.difference_error_s**2
    print(len(r), "periods with both kinds of time stamps: coarse minus fine %+.3f +- %.3f s on average; cutting off would give -0.43 s" % (
        np.average(difference, weights=weight), weight.sum() ** -0.5))


# ---------------------------------------------------------------- false alarms and planted offsets
def shuffle(repeats=5):
    s = Solved()
    n, rng = s.nights, np.random.default_rng(8)
    ok = (s.group >= 0) & np.isfinite(n.measured) & (n.speed > MIN_SPEED)
    left = n[ok].assign(left=n.measured - s.periods.offset_s.to_numpy()[np.maximum(s.group, 0)], variance=n.measured_variance + n.scatter**2)
    groups = [g for _, g in left.groupby("unit") if len(g) >= 40]
    for penalty in (10.0, change_dates.PENALTY, 18.0):
        found = 0
        for g in groups:
            for _ in range(repeats):
                i = rng.permutation(len(g))
                _, periods, _ = change_dates.split_history(g.mjd.to_numpy(), g.left.to_numpy()[i], g.variance.to_numpy()[i], g.des.to_numpy()[i], penalty)
                found += len(periods) - 1
        print("penalty %.0f: %.4f false changes per station" % (penalty, found / len(groups) / repeats), len(groups), "stations")


def plant(stations_changed=90):
    """Random offsets of 0.3 to 5 s, over 30 to 80% of the nights of randomly chosen stations."""
    n, rng = Solved().nights, np.random.default_rng(11)
    n = n[n.period >= 0]
    size = n.groupby("stn").agg(asteroids=("des", "nunique"), information=("q", "sum"))
    eligible = sorted(size.index[(size.asteroids >= 25) & (size.information > 60)])
    rows = []
    for station in rng.permutation(eligible)[:stations_changed]:
        mjd = np.sort(n.mjd[n.stn == station].to_numpy())
        share = rng.uniform(0.3, 0.8)
        begin = rng.uniform(0, 1 - share)
        i, j = int(begin * len(mjd)), int((begin + share) * len(mjd)) - 1
        if rng.random() < 0.35:
            i = 0
        elif rng.random() < 0.5:
            j = len(mjd) - 1
        size_s = np.exp(rng.uniform(np.log(0.3), np.log(5))) * (-1 if rng.random() < 0.7 else 1)
        rows.append(dict(station=station, first_mjd=mjd[i] - 0.5, last_mjd=mjd[j] + 0.5, offset_s=round(size_s, 3),
                         starts_inside=i > 0, ends_inside=j < len(mjd) - 1))
    pd.DataFrame(rows).to_csv(OUT / "planted_list.csv", index=False)
    print(len(rows), "stations;", OUT / "planted_list.csv")


def planted():
    real = Solved()
    false_periods = pd.read_csv(DATA / "planted/periods.csv", dtype={"station": str, "unit": str})
    n = real.nights[["des", "flyby", "night", "stn", "mjd", "q", "period"]].merge(
        pd.read_parquet(DATA / "planted/nights.parquet", columns=["des", "flyby", "night", "period"]), on=["des", "flyby", "night"], suffixes=("", "_planted"))
    n = n[(n.period >= 0) & (n.period_planted >= 0)]
    n["change"] = false_periods.offset_s.to_numpy()[n.period_planted] - real.periods.offset_s.to_numpy()[n.period]
    rows = []
    for x in pd.read_csv(OUT / "planted_list.csv", dtype={"station": str}).itertuples():
        g = n[(n.stn == x.station) & n.mjd.between(x.first_mjd, x.last_mjd)]
        if not len(g):
            continue
        periods = false_periods[false_periods.station == x.station]
        error = false_periods.error_s[g.period_planted.mode().iloc[0]]
        rows.append(dict(station=x.station, planted_s=x.offset_s, found_s=np.average(g.change, weights=g.q), error_s=error, asteroids=g.des.nunique(),
                         start_error_days=np.abs(periods.first_mjd - x.first_mjd - 0.5).min() if x.starts_inside else np.nan,
                         end_error_days=np.abs(periods.last_mjd - x.last_mjd + 0.5).min() if x.ends_inside else np.nan))
    r = pd.DataFrame(rows)
    r.to_csv(OUT / "planted.csv", index=False)
    k = r[(r.planted_s.abs() > 5 * r.error_s) & (r.asteroids >= 5)]
    miss = (k.found_s - k.planted_s).abs()
    recovered = (miss < 3 * k.error_s) | (miss < 0.2 * k.planted_s.abs())
    dates = pd.concat([k.start_error_days, k.end_error_days]).dropna()
    print(len(r), "planted,", len(k), "of them above 5 standard errors:", int(recovered.sum()), "recovered, median miss %.3f s," % miss.median(),
          "slope %.3f," % (np.sum(k.found_s * k.planted_s / k.error_s**2) / np.sum(k.planted_s**2 / k.error_s**2)),
          "change dates wrong by %.0f days (median)" % dates.median())


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in __doc__.split():
        sys.exit(__doc__)
    globals()[sys.argv[1]]()
