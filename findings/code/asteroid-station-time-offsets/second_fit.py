"""Second program, part 2: fit an orbit to every flyby and keep the normal equations of every station night.

A flyby is all data within 60 days of a close approach. The fit runs twice: the first pass measures how much the
positions of each station scatter inside a night, the second one uses that scatter as weights.
"""
import gzip
import json
import math
import pickle
import sys
import warnings
from functools import cache
from multiprocessing import Pool

import erfa
import numba
import numpy as np
import pandas as pd
from astropy import units
from astropy_healpix import HEALPix

import second_motion as motion
from common import ARCSEC, AU_KM, DATA, EARTH_RADIUS_KM, EARTH_SPIN, folder, robust_sd
from second_motion import DAY, LIGHT, PARTIALS

HALF_WINDOW = 60.0                       # days
OFFSET_PRIOR = 1.0                       # s, expected size of the time offset of a night
NIGHT_SHIFT = 0.15                       # arcsec, expected position error common to a night
FIRST_GUESS = 0.4                        # arcsec, scatter of the positions in the first pass
MAX_ROUNDS = 30
SETTLED = 0.002                          # arcsec, a smaller change of the orbit ends the fit
A1_UNIT = 1e-12 * AU_KM / DAY**2         # 1e-12 au/day^2
UNIT = np.array([1, 1, 1, 1e-6, 1e-6, 1e-6, A1_UNIT])          # units of the 7 orbit parameters (km, km/s)
CATALOGUES = ("USNOA1 USNOSA1 USNOA2 USNOSA2 UCAC1 Tyc2 GSC1.1 GSC1.2 ACT GSCACT SDSS8 USNOB1 PPM UCAC4 UCAC2 "
              "PPMXL UCAC3 NOMAD CMC14 2MASS SDSS7 CMC15 SSTRC4 URAT1 Gaia1 UCAC5").split()
NIGHT = PARTIALS                         # place of the time offset (or shift) of a night among the unknowns
RIGHT = PARTIALS + 1                     # place of the measured value


def read_json(name):
    return json.loads((DATA / "raw" / name).read_text())


@cache
def planets():
    return motion.load_planets()


@cache
def orbit_table():
    source = read_json("orbits.json")
    fields = "epoch e q i om w tp H A1 A2 A3".split()
    place = [source["fields"].index(f) for f in ["pdes"] + fields]
    return {row[place[0]]: {f: row[k] and float(row[k]) for f, k in zip(fields, place[1:])} for row in source["data"]}


@cache
def close_approaches():
    dates = {}
    for row in read_json("close_approaches.json")["data"]:
        if float(row[4]) < 0.1:
            dates.setdefault(row[0], []).append((float(row[2]), float(row[4])))
    return dates


@cache
def places():
    """Longitude (degrees) and position fixed to the ground (km) of every telescope."""
    found = {}
    for code, s in read_json("stations.json").items():
        if s["observations_type"] == "optical" and s["rhocosphi"] and float(s["rhocosphi"]):
            angle, flat = math.radians(float(s["longitude"])), float(s["rhocosphi"]) * EARTH_RADIUS_KM
            found[code] = (float(s["longitude"]), (flat * math.cos(angle), flat * math.sin(angle),
                                                   float(s["rhosinphi"]) * EARTH_RADIUS_KM))
    return found


@cache
def radar_data():
    """Echoes referred to the centre of mass by asteroid, and the antenna positions fixed to the ground (km)."""
    source, echoes, antennas = read_json("radar.json"), {}, {}
    for code, a in source["coords"].items():
        antennas[code] = erfa.gd2gc(1, math.radians(float(a["longitude"])), math.radians(float(a["latitude"])),
                                    float(a["altitude"]) * 1000) / 1000
    for row in source["data"]:
        echo = dict(zip(source["fields"], row))
        if echo["bp"] == "C":
            echoes.setdefault(echo["des"], []).append(echo)
    return echoes, antennas


@cache
def split_programmes():
    """Observing programmes that the first program treats as stations of their own, as 'station/programme'."""
    return set(json.loads((DATA / "solution/split_units.json").read_text()))


@cache
def earth_rotation():
    """MJD, UT1-TAI (s) and the position of the pole (radians) from the IERS file."""
    rows = []
    for line in open(DATA / "raw/finals2000A.all"):
        try:
            rows.append([float(line[a:b]) for a, b in ((7, 15), (58, 68), (18, 27), (37, 46))])
        except ValueError:                                     # predictions end here
            pass
    mjd, dut1, x, y = np.array(rows).T
    return mjd, dut1 - leap_seconds(mjd), x / ARCSEC, y / ARCSEC


def leap_seconds(mjd):
    """TAI minus UTC (s)."""
    table = erfa.leap_seconds.get()
    start = np.array([np.datetime64(f"{y}-{m:02d}-01") for y, m, _ in table]).astype(int) + 40587
    return table["tai_utc"][np.searchsorted(start, mjd, side="right") - 1]


def read_times(text):
    """Whole days (MJD) and seconds of the day (UTC)."""
    t = np.array([s.rstrip("Z").replace(" ", "T") for s in text], dtype="datetime64[us]")
    day = t.astype("datetime64[D]")
    return day.astype(int) + 40587, (t - day).astype(int) * 1e-6


def to_tdb(mjd, seconds, day):
    """Seconds of TDB after the reference day."""
    tt = seconds + leap_seconds(mjd) + 32.184
    angle = 6.240076 + 0.01720197 * (mjd - 51544.5 + tt / DAY)
    return (mjd + 2400000.5 - day) * DAY + tt + 0.001657 * np.sin(angle + 0.01671 * np.sin(angle))


def turning_places(mjd, seconds, ground):
    """Position (km), velocity (km/s) and pole of rotation in the celestial frame for places fixed to the ground."""
    leap, when = leap_seconds(mjd), mjd + seconds / DAY
    days, ut1_tai, pole_x, pole_y = earth_rotation()
    ut1 = seconds + leap + np.interp(when, days, ut1_tai)
    px, py = np.interp(when, days, pole_x), np.interp(when, days, pole_y)
    frame = erfa.pnm00b(2400000.5 + mjd, (seconds + leap + 32.184) / DAY)
    angle = erfa.gst00b(2400000.5 + mjd, ut1 / DAY)
    x, y, z = np.asarray(ground).T
    x, y, z = x - px * z, y + py * z, z + px * x - py * y
    x, y = np.cos(angle) * x - np.sin(angle) * y, np.sin(angle) * x + np.cos(angle) * y
    position = np.einsum("nji,nj->ni", frame, np.stack([x, y, z], 1))
    velocity = np.einsum("nji,nj->ni", frame, np.stack([-EARTH_SPIN * y, EARTH_SPIN * x, 0 * x], 1))
    return position, velocity, frame[:, 2].copy()


def catalogue_shift(ra, dec, years, catalogue):
    """Position error (arcsec) of the star catalogue used, after Eggl et al. (2020)."""
    names = [{"GSC": "GSC1.1"}.get(c, c) for c in catalogue]
    column = np.array([CATALOGUES.index(c) if c in CATALOGUES else -1 for c in names])
    shift, known = np.zeros((len(ra), 2)), column >= 0
    if known.any():
        table, sky = np.load(DATA / "raw/debias.npy", mmap_mode="r"), HEALPix(nside=256, order="ring")
        bias = np.array(table[sky.lonlat_to_healpix(ra[known] * units.rad, dec[known] * units.rad), column[known]])
        shift[known] = bias[:, :2] + years[known, None] * bias[:, 2:] / 1000
    return shift


def five_years(mjd):
    return ((2000 + (np.asarray(mjd) - 51544.5) / 365.25) // 5 * 5).astype(int)


def usable_observations(record):
    seen, kept = set(), []
    for o in record.get("obs", ()):
        if o.get("deprecated") or o.get("Obstype") != "optical" or o.get("stn") not in places():
            continue
        key = o["stn"], o["obstime"], o.get("ra"), o.get("dec")
        if o.get("ra") and o.get("dec") and key not in seen:
            seen.add(key)
            kept.append(o)
    return kept


@numba.njit(cache=True)
def add_products(night, rows, weight, out):
    """Add the weighted products of the rows [orbit partials, night effect, residual] of every image to its night."""
    for i in range(len(night)):
        for a in range(rows.shape[1]):
            x = weight[i] * rows[i, a]
            for b in range(rows.shape[1]):
                out[night[i], a, b] += x * rows[i, b]


def without_nights(products, prior):
    """Sum of the nights after the effect of every night (variance `prior`) is eliminated: normal matrix, right side."""
    keep = np.r_[np.arange(PARTIALS), RIGHT]
    column = products[:, keep, NIGHT]
    total = products[:, keep][:, :, keep].sum(0) - (column.T / (products[:, NIGHT, NIGHT] + 1 / prior)) @ column
    return total[:PARTIALS, :PARTIALS], total[:PARTIALS, PARTIALS]


def prepare(observations, mjd, seconds, day, noise):
    """Positions, times, places and errors of the images of one flyby."""
    station = np.array([o["stn"] for o in observations])
    unit = [f"{o['stn']}/{o.get('prog')}" for o in observations]
    unit = np.array([u if u in split_programmes() else u.split("/")[0] for u in unit])
    ra, dec = (np.radians([float(o[k]) for o in observations]) for k in ("ra", "dec"))
    years = (mjd - 51544.5 + seconds / DAY) / 365.25
    shift = catalogue_shift(ra % (2 * np.pi), dec, years, [o.get("astcat") for o in observations]) / ARCSEC
    ra, dec = ra - shift[:, 0] / np.cos(dec), dec - shift[:, 1]
    longitude, ground = zip(*(places()[s] for s in station))
    position, velocity, _ = turning_places(mjd, seconds, ground)
    t = to_tdb(mjd, seconds, day)
    earth = np.empty((3, len(t), 3))
    for row, step in zip(earth, (-100, 0, 100)):
        for i in range(len(t)):
            motion.earth_position(planets(), day, t[i] + step, row[i])
    # rounding of the reported time, and what the first pass says about each station
    rounding = np.array([float(o.get("prectime") or 0) for o in observations]) * 0.0864 / math.sqrt(12)
    known = [noise.get(f"{s} {y}", {}) for s, y in zip(station, five_years(mjd))]
    general = noise.get("general", dict(position=FIRST_GUESS, time=0.0))
    position_sd = np.array([k.get("position", noise.get(s, general)["position"]) for k, s in zip(known, station)])
    time_sd = np.hypot(rounding, [k.get("time", general["time"]) for k in known])
    local = (np.array(longitude) + 180) % 360 - 180
    noon = np.floor(mjd + seconds / DAY + local / 360 - 0.5).astype(int)              # a night runs from noon to noon
    nights = pd.MultiIndex.from_arrays([unit, noon])
    night, names = pd.factorize(nights)
    return dict(ra=ra, dec=dec, t=t, observer=earth[1] + position, observer_velocity=(earth[2] - earth[0]) / 200 + velocity,
                position_sd=position_sd, time_sd=time_sd, night=night, unit=np.array([n[0] for n in names]),
                station=station, mjd=mjd + seconds / DAY)


def prepare_radar(echoes, day):
    antennas = radar_data()[1]
    mjd, seconds = read_times([e["epoch"] for e in echoes])
    receiver, _, pole = turning_places(mjd, seconds, [antennas[e["rcvr"]] for e in echoes])
    transmitter, _, _ = turning_places(mjd, seconds, [antennas[e["xmit"]] for e in echoes])
    is_doppler = np.array([e["units"] == "Hz" for e in echoes])
    sigma = np.maximum([float(e["sigma"]) for e in echoes], np.where(is_doppler, 0.02, 0.1))
    return dict(t=to_tdb(mjd, seconds, day), receiver=receiver, transmitter=transmitter, pole=pole, is_doppler=is_doppler,
                frequency=np.array([float(e["freq"]) for e in echoes]), value=np.array([float(e["value"]) for e in echoes]),
                sigma=sigma)


def fit_flyby(designation, data, echoes, day):
    """Robust fit of one orbit, with a time offset and a position shift for every station night."""
    elements = orbit_table()[designation]
    night, t = data["night"], data["t"]
    count = np.bincount(night)
    push = np.array([elements[k] or 0 for k in ("A1", "A2", "A3")]) * AU_KM / DAY**2
    t0 = float(np.median(t))
    every_t = np.r_[t, echoes["t"]] if echoes else t
    start, velocity = motion.state_from_elements(planets(), elements, day)
    _, nodes = motion.integrate(planets(), day, (elements["epoch"] - day) * DAY, start, velocity, push, t0, 1)
    position, velocity = nodes[-1, 0, 0].copy(), nodes[-1, 0, 1].copy()
    first_position = position.copy()
    # sunlight may push a small body: prior for A1 from its size (albedo 0.15, density 2 g/cm^3)
    radius = 1329 / math.sqrt(0.15) * 10 ** (-(elements["H"] or 22) / 5) * 500
    a1_prior = max(85 / radius, 1e-4) * (0.1 if elements["A1"] is not None else 1)
    a1_change = 0.0
    weight = np.ones(len(t))
    long_tail_a, long_tail_c = np.ones(len(count)), np.ones(len(count))
    if echoes:
        radar_weight = np.ones(len(echoes["t"]))
    settled = False

    for iteration in range(MAX_ROUNDS):
        times, nodes = motion.trajectory(planets(), day, t0, position, velocity, push, every_t.min() - 7200, every_t.max() + 7200)
        direction, move, slopes = motion.optical(times, nodes, t, data["observer"], data["observer_velocity"])
        east = ((data["ra"] - direction[:, 0] + np.pi) % (2 * np.pi) - np.pi) * np.cos(data["dec"]) * ARCSEC
        north = (data["dec"] - direction[:, 1]) * ARCSEC
        speed = np.hypot(*move.T) * ARCSEC
        c, s = move.T * ARCSEC / speed
        slopes = slopes * UNIT * ARCSEC
        along, across = east * c + north * s, north * c - east * s
        slope_a, slope_c = slopes[:, 0] * c[:, None] + slopes[:, 1] * s[:, None], slopes[:, 1] * c[:, None] - slopes[:, 0] * s[:, None]

        # a poor first orbit: start with larger errors
        misfit = np.median(np.hypot(along, across) / data["position_sd"])
        loose = max(1.0, misfit / 3) if iteration < 12 else 1.0
        variance_a = (data["position_sd"] ** 2 + (speed * data["time_sd"]) ** 2) * loose**2
        variance_c = (data["position_sd"] * loose) ** 2
        night_speed = np.sqrt(np.bincount(night, speed**2) / count)
        plain_a = (OFFSET_PRIOR**2 + (NIGHT_SHIFT / np.maximum(night_speed, 1e-4)) ** 2) * loose**2
        plain_c = (NIGHT_SHIFT * loose) ** 2
        products_a, products_c = np.zeros((2, len(count), RIGHT + 1, RIGHT + 1))
        add_products(night, np.column_stack([slope_a, -speed, along]), weight / variance_a, products_a)
        add_products(night, np.column_stack([slope_c, np.ones(len(t)), across]), weight / variance_c, products_c)
        normal, right = without_nights(products_a, plain_a * long_tail_a)
        normal_c, right_c = without_nights(products_c, plain_c * long_tail_c)
        normal, right = normal + normal_c, right + right_c
        if echoes:
            value, radar_slopes = motion.radar(planets(), day, times, nodes, echoes["t"], echoes["receiver"], echoes["transmitter"],
                                               echoes["pole"], echoes["is_doppler"], echoes["frequency"])
            radar_slopes = radar_slopes * UNIT
            radar_left = echoes["value"] - value
            radar_sd = echoes["sigma"] * (max(1.0, np.median(np.abs(radar_left / echoes["sigma"])) / 2) if iteration < 12 else 1.0)
            w = radar_weight / radar_sd**2
            normal, right = normal + (radar_slopes.T * w) @ radar_slopes, right + radar_slopes.T @ (w * radar_left)
        normal[6, 6] += 1 / a1_prior**2
        right[6] -= a1_change / a1_prior**2
        normal[np.arange(6), np.arange(6)] += 1e-14
        size = 1 / np.sqrt(np.diag(normal))
        step = size * np.linalg.solve(normal * size[:, None] * size, size * right)
        change = np.sqrt(np.median((slopes @ step) ** 2, axis=0)).max()
        position, velocity = position + step[:3], velocity + step[3:6] * 1e-6
        push = push + np.array([step[6] * A1_UNIT, 0, 0])
        a1_change += step[6]
        if not np.isfinite(change) or np.linalg.norm(position - first_position) > 3e7:
            raise ArithmeticError("the orbit diverged")

        # offset and shift of every night, and robust weights
        left_a, left_c = along - slope_a @ step, across - slope_c @ step
        wa, wc = weight / variance_a, weight / variance_c
        information, value_a = np.bincount(night, wa * speed**2), -np.bincount(night, wa * speed * left_a)
        information_c, value_c = np.bincount(night, wc), np.bincount(night, wc * left_c)
        # images are compared with the plain mean of their night, or the offsets would shrink by a few per cent
        chi_a = (left_a + speed * (value_a / np.maximum(information, 1e-30))[night]) ** 2 / variance_a
        chi_c = (left_c - (value_c / information_c)[night]) ** 2 / variance_c
        if iteration > 1:
            weight = 6 / (4 + chi_a + chi_c)
            offset = value_a / (information + 1 / (plain_a * long_tail_a))
            shift = value_c / (information_c + 1 / (plain_c * long_tail_c))
            long_tail_a = np.maximum((3 + offset**2 / plain_a) / 4, 0.75)
            long_tail_c = np.maximum((3 + shift**2 / plain_c) / 4, 0.75)
            if echoes:
                radar_weight = 5 / (4 + ((radar_left - radar_slopes @ step) / radar_sd) ** 2)
        if iteration >= 6 and change < SETTLED and loose == 1:
            settled = True
            break
    if not settled and change > 0.03:
        raise ArithmeticError("the fit did not settle")
    if night_speed.max() < 0.03:                               # too slow to say anything about time
        return None
    result = dict(des=designation, unit=data["unit"], mjd=np.bincount(night, data["mjd"]) / count, images=count, speed=night_speed,
                  products_a=products_a, products_c=products_c, a1_prior=a1_prior, a1_change=a1_change - step[6],
                  residuals=pd.DataFrame(dict(
                      station=data["station"], mjd=data["mjd"], images=count[night], speed=speed, time_sd=data["time_sd"],
                      along=np.sqrt(chi_a * variance_a), across=np.sqrt(chi_c * variance_c))))
    if echoes:
        result["radar"] = dict(slopes=radar_slopes, left=radar_left, sigma=echoes["sigma"])
    return result


def fit_object(record, noise):
    designation, observations = record["des"], usable_observations(record)
    done, problems = [], []
    if len(observations) < 6 or designation not in orbit_table():
        return done, problems
    approaches = np.array(sorted(close_approaches()[designation]))[:, 0]

    def nearest(jd):
        distance = np.abs(jd[:, None] - approaches)
        return np.where(distance.min(1) < HALF_WINDOW, distance.argmin(1), -1)

    mjd, seconds = read_times([o["obstime"] for o in observations])
    belongs = nearest(mjd + seconds / DAY + 2400000.5)
    echoes = radar_data()[0].get(designation, [])
    radar_mjd, radar_seconds = read_times([e["epoch"] for e in echoes])
    echo_belongs = nearest(radar_mjd + radar_seconds / DAY + 2400000.5) if echoes else np.empty(0, int)
    for i, date in enumerate(approaches):
        rows = np.flatnonzero(belongs == i)
        if len(rows) < 6:
            continue
        day = math.floor(date) + 0.5
        try:
            data = prepare([observations[k] for k in rows], mjd[rows], seconds[rows], day, noise)
            used = [echoes[k] for k in np.flatnonzero(echo_belongs == i)]
            result = fit_flyby(designation, data, prepare_radar(used, day) if used else None, day)
        except (ArithmeticError, np.linalg.LinAlgError) as problem:
            problems.append(f"{designation} {date:.1f} {problem}")
            continue
        if result:
            done.append(result)
    return done, problems


def fit_file(job):
    path, target, noise = job
    warnings.filterwarnings("ignore")
    done, problems = [], []
    for line in gzip.open(path, "rt"):
        more, trouble = fit_object(json.loads(line), noise)
        done += more
        problems += trouble
    (target / path.name.replace(".jsonl.gz", ".pickle")).write_bytes(pickle.dumps(done))
    return path.name, len(done), problems


def run_pass(name, noise):
    target = folder(name)
    jobs = [(path, target, noise) for path in sorted((DATA / "observations").glob("*.jsonl.gz"))]
    with Pool() as pool:
        for file, count, problems in pool.imap_unordered(fit_file, jobs):
            print(name, file, count, "flybys", *problems, sep="  ", flush=True)


def extra_scatter(x, variance, largest):
    """Extra standard deviation q for which x has a robust scatter of 1 in units of sqrt(variance + q^2)."""
    low, high = 0.0, largest
    if robust_sd(x / np.sqrt(variance)) <= 1:
        return 0.0
    for _ in range(20):
        middle = (low + high) / 2
        low, high = (middle, high) if robust_sd(x / np.sqrt(variance + middle**2)) > 1 else (low, middle)
    return (low + high) / 2


def measure_noise(name):
    """Position scatter (arcsec) and time jitter (s) of the images of one night, by station and five years."""
    tables = [flyby["residuals"] for path in sorted((DATA / name).glob("*.pickle")) for flyby in pickle.loads(path.read_bytes())]
    r = pd.concat(tables)
    r = r[r.images >= 3]
    free = np.sqrt(r.images / (r.images - 1))                  # the mean of the night was taken from the same images
    r = r.assign(along=r.along * free, across=r.across * free, years=five_years(r.mjd))
    noise = {}
    for station, g in r.groupby("station"):
        if len(g) >= 12:
            noise[station] = dict(position=max(0.06, robust_sd(g.across)))
        for years, part in g.groupby("years"):
            entry = {}
            if len(part) >= 25:
                entry["position"] = max(0.06, robust_sd(part.across))
            fast = part[part.speed > 0.3]
            if len(fast) >= 20:
                position = entry.get("position", noise.get(station, dict(position=0.5))["position"])
                variance = (position / fast.speed) ** 2 + fast.time_sd**2
                entry["time"] = extra_scatter((fast.along / fast.speed).to_numpy(), variance.to_numpy(), 10.0)
            if entry:
                noise[f"{station} {years}"] = entry
    noise["general"] = dict(position=FIRST_GUESS, time=float(np.median([n["time"] for n in noise.values() if "time" in n])))
    return noise


if __name__ == "__main__":
    run_pass("second_first_pass", {})
    scatter = measure_noise("second_first_pass")
    (DATA / "second_noise.json").write_text(json.dumps(scatter))
    run_pass("second_fits", scatter)
