"""Radar delay and Doppler of an asteroid, with partials by its orbit."""
import json
from functools import cache

import erfa
import numpy as np
import pandas as pd

from common import AU_KM, DATA, EARTH_RADIUS_KM, GM_SUN, LIGHT_KM_S, MJD_J2000
from observations import observer_position, utc_to_tdb
from orbits import body, trajectory

DOPPLER_STEP = 20.0            # seconds, for the numerical derivative of the delay


@cache
def measurements():
    """All echoes referred to the centre of mass: {designation: [dict, ...]} and the antenna positions."""
    source = json.loads((DATA / "raw/radar.json").read_text())
    antennas = {}
    for code, place in source["coords"].items():
        x, y, z = erfa.gd2gc(1, np.radians(float(place["longitude"])), np.radians(float(place["latitude"])),
                             float(place["altitude"]) * 1000) / 1000 / EARTH_RADIUS_KM
        antennas[code] = np.arctan2(y, x), np.hypot(x, y), z
    echoes = {}
    for values in source["data"]:
        row = dict(zip(source["fields"], values))
        if row["bp"] != "C" or row["rcvr"] not in antennas or row["xmit"] not in antennas:
            continue
        mjd = (pd.Timestamp(row["epoch"]) - pd.Timestamp("1858-11-17")) / pd.Timedelta(days=1)
        echoes.setdefault(row["des"], []).append(
            dict(mjd=mjd, value=float(row["value"]), sigma=float(row["sigma"]), is_delay=row["units"] == "us",
                 frequency=float(row["freq"]) * 1e6, receiver=row["rcvr"], transmitter=row["xmit"]))
    return echoes, antennas


def echoes_between(designation, first_mjd, last_mjd):
    return [e for e in measurements()[0].get(designation, []) if first_mjd < e["mjd"] < last_mjd]


def antenna_position(mjd, codes):
    antennas = measurements()[1]
    longitude, rho_cos, rho_sin = np.array([antennas[c] for c in codes]).T
    return observer_position(mjd, longitude, rho_cos, rho_sin)


def round_trip(states, bounce, received, mjd, receivers, transmitters):
    """Round-trip light time (s) with the Shapiro delay, and the sum of the two unit vectors."""
    receiver = body("earth", received)[:, :3] * AU_KM + antenna_position(mjd, receivers)
    position, velocity = states[:, :3] * AU_KM, states[:, 3:] * AU_KM / 86400
    down = (received - bounce) * 86400
    for _ in range(6):
        target = position + velocity * ((received - bounce) * 86400 - down)[:, None]
        down_km = np.linalg.norm(target - receiver, axis=1)
        down = down_km / LIGHT_KM_S
    up = down.copy()
    for _ in range(4):
        sent = received - (down + up) / 86400
        transmitter = body("earth", sent)[:, :3] * AU_KM + antenna_position(mjd - (down + up) / 86400, transmitters)
        up_km = np.linalg.norm(target - transmitter, axis=1)
        up = up_km / LIGHT_KM_S
    sun = body("sun", received)[:, :3] * AU_KM
    to_sun = [np.linalg.norm(point - sun, axis=1) for point in (target, receiver, transmitter)]
    gravity = 2 * GM_SUN * AU_KM**3 / 86400**2 / LIGHT_KM_S**3
    shapiro = gravity * sum(np.log((to_sun[0] + end + leg) / (to_sun[0] + end - leg))
                            for end, leg in ((to_sun[1], down_km), (to_sun[2], up_km)))
    units = (target - receiver) / down_km[:, None] + (target - transmitter) / up_km[:, None]
    return down + up + shapiro, units


def predict(t0, state, nongrav, echoes):
    """Predicted delay (microseconds) or Doppler shift (Hz) of each echo and its partials."""
    mjd = np.array([e["mjd"] for e in echoes])
    frequency = np.array([e["frequency"] for e in echoes])
    is_delay = np.array([e["is_delay"] for e in echoes])
    receivers, transmitters = [e["receiver"] for e in echoes], [e["transmitter"] for e in echoes]
    received = utc_to_tdb(mjd) - MJD_J2000
    states, _ = trajectory(t0, state, nongrav, received, False)
    distance = np.linalg.norm(states[:, :3] - body("earth", received)[:, :3], axis=1) * AU_KM
    bounce = received - distance / LIGHT_KM_S / 86400
    shifts = [k * DOPPLER_STEP / 86400 for k in (-1, 0, 1)]
    states, slopes = trajectory(t0, state, nongrav, np.concatenate([bounce + s for s in shifts]), True)
    n = len(echoes)
    trips = [round_trip(states[k * n:(k + 1) * n], bounce + s, received + s, mjd + s, receivers, transmitters)
             for k, s in enumerate(shifts)]
    partial = [np.einsum("ni,nik->nk", trips[k][1], slopes[k * n:(k + 1) * n]) * AU_KM / LIGHT_KM_S for k in range(3)]
    rate = (trips[2][0] - trips[0][0]) / (2 * DOPPLER_STEP)
    rate_partial = (partial[2] - partial[0]) / (2 * DOPPLER_STEP)
    value = np.where(is_delay, trips[1][0] * 1e6, -frequency * rate)
    return value, np.where(is_delay[:, None], partial[1] * 1e6, -frequency[:, None] * rate_partial), is_delay
