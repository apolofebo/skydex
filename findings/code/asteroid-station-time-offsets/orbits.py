"""Asteroid motion (ASSIST/REBOUND, JPL DE440 ephemeris) and predicted sky positions.

Times are TDB days from J2000, positions barycentric in au, velocities in au per day.
"""
import json
from functools import cache

import assist
import numpy as np
import rebound

from common import ARCSEC, DATA, EARTH_SPIN, AU_KM, GM_SUN, LIGHT_AU_DAY

JD_J2000 = 2451545.0
OBLIQUITY = 84381.448 / 3600 * np.pi / 180


@cache
def ephemeris():
    return assist.Ephem(str(DATA / "raw/linux_p1550p2650.440"), str(DATA / "raw/sb441-n16.bsp"))


@cache
def orbit_table():
    source = json.loads((DATA / "raw/orbits.json").read_text())
    fields = source["fields"]
    return {row[fields.index("pdes")]: dict(zip(fields, row)) for row in source["data"]}


def body(name, times):
    """Position and velocity (n, 6) of the Sun or the Earth."""
    unique, inverse = np.unique(times, return_inverse=True)
    states = np.empty((len(unique), 6))
    for i, t in enumerate(unique):
        p = ephemeris().get_particle(name, float(t))
        states[i] = p.x, p.y, p.z, p.vx, p.vy, p.vz
    return states[inverse]


def solve_kepler(ecc, anomaly):
    """Eccentric (ellipse) or hyperbolic anomaly."""
    if ecc < 1:
        x = anomaly + ecc * np.sin(anomaly)
        f, df = (lambda e: e - ecc * np.sin(e)), (lambda e: 1 - ecc * np.cos(e))
    else:
        x = np.arcsinh(anomaly / ecc)
        f, df = (lambda h: ecc * np.sinh(h) - h), (lambda h: ecc * np.cosh(h) - 1)
    for _ in range(100):
        step = (f(x) - anomaly) / df(x)
        x -= step
        if abs(step) < 1e-15:
            break
    return x


def starting_state(designation):
    """Epoch, barycentric state and non-gravitational parameters of the JPL orbit."""
    row = orbit_table()[designation]
    ecc, q, inc, node, peri, epoch, tp = (float(row[k]) for k in ("e", "q", "i", "om", "w", "epoch", "tp"))
    inc, node, peri = np.radians([inc, node, peri])
    if ecc < 0.99:
        a = q / (1 - ecc)
        n = np.sqrt(GM_SUN / a**3)
        e = solve_kepler(ecc, (n * (epoch - tp) + np.pi) % (2 * np.pi) - np.pi)
        r, root = a * (1 - ecc * np.cos(e)), np.sqrt(1 - ecc * ecc)
        x, y = a * (np.cos(e) - ecc), a * root * np.sin(e)
        vx, vy = -a * n * a / r * np.sin(e), a * n * a / r * root * np.cos(e)
    elif ecc > 1:
        a = q / (ecc - 1)
        n = np.sqrt(GM_SUN / a**3)
        h = solve_kepler(ecc, n * (epoch - tp))
        r, root = a * (ecc * np.cosh(h) - 1), np.sqrt(ecc * ecc - 1)
        x, y = a * (ecc - np.cosh(h)), a * root * np.sinh(h)
        vx, vy = -a * n * a / r * np.sinh(h), a * n * a / r * root * np.cosh(h)
    else:
        raise ValueError("nearly parabolic orbit")
    p = np.array([np.cos(peri) * np.cos(node) - np.sin(peri) * np.sin(node) * np.cos(inc),
                  np.cos(peri) * np.sin(node) + np.sin(peri) * np.cos(node) * np.cos(inc), np.sin(peri) * np.sin(inc)])
    s = np.array([-np.sin(peri) * np.cos(node) - np.cos(peri) * np.sin(node) * np.cos(inc),
                  -np.sin(peri) * np.sin(node) + np.cos(peri) * np.cos(node) * np.cos(inc), np.cos(peri) * np.sin(inc)])
    c, d = np.cos(OBLIQUITY), np.sin(OBLIQUITY)
    ecliptic = np.array([[1, 0, 0], [0, c, -d], [0, d, c]])
    t = epoch - JD_J2000
    state = np.r_[ecliptic @ (x * p + y * s), ecliptic @ (vx * p + vy * s)] + body("sun", np.array([t]))[0]
    return t, state, tuple(float(row[k] or 0) for k in ("A1", "A2", "A3"))


def simulation(t, state, nongrav, partials):
    sim = rebound.Simulation()
    sim.t = float(t)
    sim.add(x=state[0], y=state[1], z=state[2], vx=state[3], vy=state[4], vz=state[5])
    variations = []
    if partials:
        for name in ("x", "y", "z", "vx", "vy", "vz"):
            variation = sim.add_variation(testparticle=0, order=1)
            setattr(variation.particles[0], name, 1.0)
            variations.append(variation)
    extras = assist.Extras(sim, ephemeris())
    if any(nongrav):
        parameters = np.zeros(3 * (1 + len(variations)))
        parameters[:3] = nongrav
        extras.particle_params = parameters
    else:
        extras.forces = [force for force in extras.forces if force != "NON_GRAVITATIONAL"]
    sim.ri_ias15.adaptive_mode = 2
    return sim, extras, variations


def propagate(t, state, t_end, nongrav=(0, 0, 0)):
    sim, _, _ = simulation(t, state, nongrav, False)
    sim.integrate(float(t_end), exact_finish_time=1)
    p = sim.particles[0]
    return np.array([p.x, p.y, p.z, p.vx, p.vy, p.vz])


def trajectory(t0, state, nongrav, times, partials):
    """States (n, 6) at the given times and, if asked, partials of position by the state at t0 (n, 3, 6)."""
    states = np.empty((len(times), 6))
    derivatives = np.empty((len(times), 3, 6)) if partials else None
    order = np.argsort(times)
    later = [i for i in order if times[i] >= t0]
    earlier = [i for i in order[::-1] if times[i] < t0]
    for indices, direction in ((later, 1), (earlier, -1)):
        if not indices:
            continue
        sim, extras, variations = simulation(t0, state, nongrav, partials)
        sim.dt = direction * 1e-3
        for i in indices:
            extras.integrate_or_interpolate(float(times[i]))
            p = sim._particles[0]
            states[i] = p.x, p.y, p.z, p.vx, p.vy, p.vz
            for k, variation in enumerate(variations):
                d = sim._particles[variation.index]
                derivatives[i, :, k] = d.x, d.y, d.z
        extras.detach(sim)
    return states, derivatives


def observer_state(times, observer_km):
    """Barycentric position and velocity of observers given relative to the centre of the Earth."""
    earth = body("earth", times)
    spin = np.stack([-observer_km[:, 1], observer_km[:, 0], 0 * times], 1) * EARTH_SPIN
    return earth[:, :3] + observer_km / AU_KM, earth[:, 3:] + spin / AU_KM * 86400


def light_time(t0, state, nongrav, times, observer):
    states, _ = trajectory(t0, state, nongrav, times, False)
    return np.linalg.norm(states[:, :3] - observer, axis=1) / LIGHT_AU_DAY


def sky_prediction(t0, state, nongrav, times, observer, observer_velocity, delay, partials):
    """Predicted direction, its sky basis, apparent motion (arcsec/s) and partials (arcsec)."""
    emitted = times - delay
    states, derivatives = trajectory(t0, state, nongrav, emitted, partials)
    for _ in range(3):
        ray = states[:, :3] + states[:, 3:] * ((times - delay) - emitted)[:, None] - observer
        distance = np.linalg.norm(ray, axis=1)
        delay = distance / LIGHT_AU_DAY
    ray = states[:, :3] + states[:, 3:] * ((times - delay) - emitted)[:, None] - observer
    distance = np.linalg.norm(ray, axis=1)
    direction = ray / distance[:, None]
    ra, dec = np.arctan2(direction[:, 1], direction[:, 0]), np.arcsin(direction[:, 2])
    east = np.stack([-np.sin(ra), np.cos(ra), 0 * ra], 1)
    north = np.stack([-np.sin(dec) * np.cos(ra), -np.sin(dec) * np.sin(ra), np.cos(dec)], 1)
    velocity = states[:, 3:] - observer_velocity
    motion = np.stack([(velocity * east).sum(1), (velocity * north).sum(1)], 1) / distance[:, None] * ARCSEC / 86400
    slopes = None
    if partials:
        slopes = (np.stack([np.einsum("ni,nik->nk", east, derivatives), np.einsum("ni,nik->nk", north, derivatives)], 1)
                  / distance[:, None, None] * ARCSEC)
    return dict(direction=direction, east=east, north=north, motion=motion, slopes=slopes,
                distance=distance, delay=distance / LIGHT_AU_DAY)
