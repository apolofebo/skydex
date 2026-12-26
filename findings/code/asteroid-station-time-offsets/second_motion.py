"""Second program, part 1: how an asteroid moves near Earth, and what telescopes and radars see of it.

The second program (second_motion.py, second_fit.py, second_solve.py) was written separately from the first one and
shares only the downloaded data with it. A mistake in either program would show as a difference between their results.

Units are km, seconds and radians. A time t counts seconds of TDB from a reference day, given as a Julian date.
An orbit has 7 parameters: position and velocity at the reference time, and the push of sunlight (A1).
"""
import math

import numba
import numpy as np
from jplephem.spk import SPK
from scipy.integrate._ivp import dop853_coefficients

from common import AU_KM, DATA, EARTH_SPIN

LIGHT = 299792.458
DAY = 86400.0
J2000 = 2451545.0
FIRST_DAY, LAST_DAY = 2448900.5, 2461900.5            # part of the ephemeris that is kept in memory
# Sun, Mercury, Venus, Mars to Pluto and the Earth-Moon barycentre; then Earth and Moon seen from that barycentre
SEGMENTS = [(0, 10), (0, 1), (0, 2), (0, 4), (0, 5), (0, 6), (0, 7), (0, 8), (0, 9), (0, 3), (3, 399), (3, 301)]
SUN, EARTH, MOON, BODIES = 0, 9, 10, 11
GM = np.array([132712440041.279419, 22031.868551, 324858.592, 42828.375816, 126712764.1, 37940584.8418,
               5794556.4, 6836527.10058, 975.5, 398600.435507, 4902.800118])            # in the order of the bodies
EARTH_J2, EARTH_EQUATOR = 1.08262539e-3, 6378.1366
STAGES = 12                                           # Runge-Kutta scheme of order 8 by Dormand and Prince
RK_A = dop853_coefficients.A[:STAGES, :STAGES].copy()
RK_B = dop853_coefficients.B[:STAGES].copy()
RK_C = dop853_coefficients.C[:STAGES].copy()
STEP = 0.12                                           # step length as a fraction of the shortest time scale
PARTIALS = 7
fast = numba.njit(cache=True, fastmath=True)
exact = numba.njit(cache=True)                        # no reordering of sums: days and seconds must stay apart


def load_planets():
    """Chebyshev series of JPL's DE440: all coefficients in one array, and start, length, place, terms, records."""
    kernel = SPK.open(str(DATA / "raw/de440s.bsp"))
    parts, table, place = [], [], 0
    for centre_and_body in SEGMENTS:
        start, length, series = kernel[centre_and_body].load_array()          # [axis, record, term]
        first = int((FIRST_DAY - start) // length)
        last = int((LAST_DAY - start) // length) + 1
        part = series[:, first:last].transpose(1, 0, 2)
        table.append((start + first * length, length, place, part.shape[2], len(part)))
        parts.append(part.ravel())
        place += part.size
    return np.concatenate(parts), np.array(table)


@exact
def segment_position(planets, segment, day, t, out):
    coefficients, table = planets
    start, length = table[segment, 0], table[segment, 1]
    place, terms, records = int(table[segment, 2]), int(table[segment, 3]), int(table[segment, 4])
    record = min(max(int((day - start + t / DAY) / length), 0), records - 1)
    x = 2 * ((day - start - record * length) + t / DAY) / length - 1
    for axis in range(3):
        a = place + (3 * record + axis) * terms
        b1 = b2 = 0.0
        for k in range(terms - 1, 0, -1):
            b1, b2 = 2 * x * b1 - b2 + coefficients[a + k], b1
        out[axis] = x * b1 - b2 + coefficients[a]


@fast
def earth_position(planets, day, t, out):
    from_barycentre = np.empty(3)
    segment_position(planets, EARTH, day, t, out)
    segment_position(planets, EARTH + 1, day, t, from_barycentre)
    out += from_barycentre


@fast
def body_positions(planets, day, t, P):
    """Positions [body, axis] of the Sun, the planets, Earth and Moon from the barycentre of the solar system."""
    for body in range(EARTH):
        segment_position(planets, body, day, t, P[body])
    earth_position(planets, day, t, P[EARTH])
    barycentre = np.empty(3)
    segment_position(planets, EARTH, day, t, barycentre)
    segment_position(planets, EARTH + 2, day, t, P[MOON])
    P[MOON] += barycentre


@fast
def acceleration(planets, day, t, r, v, push, P, a, G, sunlight):
    """Fill a (km/s^2), its gradient G by position, and the acceleration `sunlight` for A1 = 1.

    Attraction of the Sun, the planets and the Moon, relativity for the Sun, Earth's flattening, and the push
    (A1, A2, A3 for a distance of 1 au) that falls with the square of the distance to the Sun.
    """
    body_positions(planets, day, t, P)
    a[:] = 0
    G[:] = 0
    for body in range(BODIES):
        x, y, z = P[body, 0] - r[0], P[body, 1] - r[1], P[body, 2] - r[2]
        d2 = x * x + y * y + z * z
        k = GM[body] / (d2 * math.sqrt(d2))
        a[0] += k * x
        a[1] += k * y
        a[2] += k * z
        q = 3 * k / d2
        G[0, 0] += q * x * x - k
        G[1, 1] += q * y * y - k
        G[2, 2] += q * z * z - k
        G[0, 1] += q * x * y
        G[0, 2] += q * x * z
        G[1, 2] += q * y * z
    G[1, 0], G[2, 0], G[2, 1] = G[0, 1], G[0, 2], G[1, 2]

    x, y, z = r[0] - P[SUN, 0], r[1] - P[SUN, 1], r[2] - P[SUN, 2]
    d = math.sqrt(x * x + y * y + z * z)
    radial = x * v[0] + y * v[1] + z * v[2]
    k = GM[SUN] / (LIGHT**2 * d**3)
    q = 4 * GM[SUN] / d - (v[0] ** 2 + v[1] ** 2 + v[2] ** 2)
    a[0] += k * (q * x + 4 * radial * v[0])
    a[1] += k * (q * y + 4 * radial * v[1])
    a[2] += k * (q * z + 4 * radial * v[2])

    g = (AU_KM / d) ** 2
    ux, uy, uz = x / d, y / d, z / d
    sunlight[0], sunlight[1], sunlight[2] = g * ux, g * uy, g * uz
    if push[0] != 0 or push[1] != 0 or push[2] != 0:
        nx, ny, nz = y * v[2] - z * v[1], z * v[0] - x * v[2], x * v[1] - y * v[0]           # normal to the orbit
        n = math.sqrt(nx * nx + ny * ny + nz * nz)
        nx, ny, nz = nx / n, ny / n, nz / n
        a[0] += g * (push[0] * ux + push[1] * (ny * uz - nz * uy) + push[2] * nx)
        a[1] += g * (push[0] * uy + push[1] * (nz * ux - nx * uz) + push[2] * ny)
        a[2] += g * (push[0] * uz + push[1] * (nx * uy - ny * ux) + push[2] * nz)

    x, y, z = r[0] - P[EARTH, 0], r[1] - P[EARTH, 1], r[2] - P[EARTH, 2]
    d2 = x * x + y * y + z * z
    if d2 < 2e6**2:
        d = math.sqrt(d2)
        pole_x = 2004.191898 / 206264.806 * ((day - J2000) + t / DAY) / 36525                # precession
        pole_z = math.sqrt(1 - pole_x**2)
        s = (x * pole_x + z * pole_z) / d
        k = 1.5 * EARTH_J2 * GM[EARTH] * EARTH_EQUATOR**2 / (d2 * d2)
        f = 5 * s * s - 1
        a[0] += k * (f * x / d - 2 * s * pole_x)
        a[1] += k * (f * y / d)
        a[2] += k * (f * z / d - 2 * s * pole_z)


@fast
def time_scale(planets, day, t, r, v, before, after):
    """Shortest time in which the pull of a body changes: time to pass it or time to fall to it."""
    body_positions(planets, day, t - 300, before)
    body_positions(planets, day, t + 300, after)
    shortest = 1e30
    for body in range(BODIES):
        d2 = v2 = 0.0
        for k in range(3):
            d2 += (r[k] - (before[body, k] + after[body, k]) / 2) ** 2
            v2 += (v[k] - (after[body, k] - before[body, k]) / 600) ** 2
        shortest = min(shortest, math.sqrt(d2 / v2), math.sqrt(d2 * math.sqrt(d2) / GM[body]))
    return shortest


@fast
def combine(start, h, weights, slopes, count, out):
    """out = start + h * sum of weights[k] * slopes[k] over the first `count` stages."""
    for c in range(start.shape[0]):
        for part in range(2):
            for axis in range(3):
                total = 0.0
                for k in range(count):
                    total += weights[k] * slopes[k, c, part, axis]
                out[c, part, axis] = start[c, part, axis] + h * total


@fast
def slope(planets, day, t, y, push, P, G, sunlight, out):
    """Time derivative of y[column, position or velocity, axis]; column 0 is the orbit, the others are partials."""
    out[:, 0] = y[:, 1]
    acceleration(planets, day, t, y[0, 0], y[0, 1], push, P, out[0, 1], G, sunlight)
    for c in range(1, y.shape[0]):
        for k in range(3):
            out[c, 1, k] = G[k, 0] * y[c, 0, 0] + G[k, 1] * y[c, 0, 1] + G[k, 2] * y[c, 0, 2]
            if c == PARTIALS:
                out[c, 1, k] += sunlight[k]


@fast
def integrate(planets, day, t0, position, velocity, push, t1, columns, largest=60000):
    """Follow an orbit from t0 to t1. Returns the times and [node, column, position/velocity/acceleration, axis]."""
    y = np.zeros((columns, 2, 3))
    y[0, 0], y[0, 1] = position, velocity
    if columns > 1:
        for k in range(3):
            y[1 + k, 0, k] = 1
            y[4 + k, 1, k] = 1
    times, nodes = np.empty(largest), np.empty((largest, columns, 3, 3))
    P, Q, G, sunlight = np.empty((BODIES, 3)), np.empty((BODIES, 3)), np.empty((3, 3)), np.empty(3)
    slopes, middle = np.empty((STAGES, columns, 2, 3)), np.empty((columns, 2, 3))
    direction = 1.0 if t1 > t0 else -1.0
    t, count, last = t0, 0, False
    while True:
        slope(planets, day, t, y, push, P, G, sunlight, slopes[0])
        times[count] = t
        nodes[count, :, 0], nodes[count, :, 1], nodes[count, :, 2] = y[:, 0], y[:, 1], slopes[0, :, 1]
        count += 1
        if last or count == largest:
            break
        h = direction * STEP * time_scale(planets, day, t, y[0, 0], y[0, 1], P, Q)
        if (t + 1.001 * h - t1) * direction >= 0:
            h, last = t1 - t, True
        for k in range(1, STAGES):
            combine(y, h, RK_A[k], slopes, k, middle)
            slope(planets, day, t + RK_C[k] * h, middle, push, P, G, sunlight, slopes[k])
        combine(y, h, RK_B, slopes, STAGES, y)
        t = t1 if last else t + h
    return times[:count].copy(), nodes[:count].copy()


def trajectory(planets, day, t0, position, velocity, push, first, last):
    """Orbit with partials between two times that enclose t0."""
    back_t, back = integrate(planets, day, t0, position, velocity, push, min(first, t0 - 3600), 1 + PARTIALS)
    on_t, on = integrate(planets, day, t0, position, velocity, push, max(last, t0 + 3600), 1 + PARTIALS)
    return np.concatenate([back_t[::-1], on_t[1:]]), np.concatenate([back[::-1], on[1:]])


@fast
def interpolate(times, nodes, t, columns, out):
    """Position and velocity at time t, by a polynomial of degree 5 between two nodes."""
    i = min(max(np.searchsorted(times, t, side="right") - 1, 0), len(times) - 2)
    h = times[i + 1] - times[i]
    s = (t - times[i]) / h
    s2, s3, s4, s5 = s**2, s**3, s**4, s**5
    r1, v1, a1 = 10 * s3 - 15 * s4 + 6 * s5, -4 * s3 + 7 * s4 - 3 * s5, s3 / 2 - s4 + s5 / 2
    r0, v0, a0 = 1 - r1, s - 6 * s3 + 8 * s4 - 3 * s5, s2 / 2 - 1.5 * s3 + 1.5 * s4 - s5 / 2
    dr1, dv1, da1 = 30 * s2 - 60 * s3 + 30 * s4, -12 * s2 + 28 * s3 - 15 * s4, 1.5 * s2 - 4 * s3 + 2.5 * s4
    dv0, da0 = 1 - 18 * s2 + 32 * s3 - 15 * s4, s - 4.5 * s2 + 6 * s3 - 2.5 * s4
    for c in range(columns):
        for k in range(3):
            p, q = nodes[i, c, :, k], nodes[i + 1, c, :, k]
            out[c, 0, k] = r0 * p[0] + r1 * q[0] + h * (v0 * p[1] + v1 * q[1] + h * (a0 * p[2] + a1 * q[2]))
            out[c, 1, k] = dr1 * (q[0] - p[0]) / h + dv0 * p[1] + dv1 * q[1] + h * (da0 * p[2] + da1 * q[2])


@fast
def optical(times, nodes, t, observer, observer_velocity):
    """What a telescope sees at the times t: right ascension and declination, the motion on the sky, the partials of
    both coordinates by the orbit (all in radians, right ascension along the sky for motion and partials)."""
    n = len(t)
    direction, motion, partials = np.empty((n, 2)), np.empty((n, 2)), np.empty((n, 2, PARTIALS))
    out = np.empty((1 + PARTIALS, 2, 3))
    for i in range(n):
        travel = 0.0
        for _ in range(4):
            interpolate(times, nodes, t[i] - travel, 1, out)
            travel = math.sqrt(((out[0, 0] - observer[i]) ** 2).sum()) / LIGHT
        interpolate(times, nodes, t[i] - travel, 1 + PARTIALS, out)
        x, y, z = out[0, 0, 0] - observer[i, 0], out[0, 0, 1] - observer[i, 1], out[0, 0, 2] - observer[i, 2]
        d, flat = math.sqrt(x * x + y * y + z * z), math.sqrt(x * x + y * y)
        direction[i, 0], direction[i, 1] = math.atan2(y, x), math.atan2(z, flat)
        east_x, east_y = -y / flat, x / flat
        north_x, north_y, north_z = -z * x / (flat * d), -z * y / (flat * d), flat / d
        receding = ((out[0, 1] - observer_velocity[i]) * (out[0, 0] - observer[i])).sum() / d / LIGHT
        v = out[0, 1] * (1 - receding) - observer_velocity[i]
        motion[i, 0] = (east_x * v[0] + east_y * v[1]) / d
        motion[i, 1] = (north_x * v[0] + north_y * v[1] + north_z * v[2]) / d
        for c in range(PARTIALS):
            p = out[1 + c, 0]
            partials[i, 0, c] = (east_x * p[0] + east_y * p[1]) / d
            partials[i, 1, c] = (north_x * p[0] + north_y * p[1] + north_z * p[2]) / d
    return direction, motion, partials


@fast
def turned(r, pole, angle, out):
    """Turn the vector r about the pole."""
    c, s = math.cos(angle), math.sin(angle)
    along = (pole[0] * r[0] + pole[1] * r[1] + pole[2] * r[2]) * (1 - c)
    out[0] = r[0] * c + (pole[1] * r[2] - pole[2] * r[1]) * s + pole[0] * along
    out[1] = r[1] * c + (pole[2] * r[0] - pole[0] * r[2]) * s + pole[1] * along
    out[2] = r[2] * c + (pole[0] * r[1] - pole[1] * r[0]) * s + pole[2] * along


@fast
def round_trip(planets, day, times, nodes, t, t_place, receiver, transmitter, pole, partials):
    """Time (s) that an echo received at time t was under way, with the delay in the Sun's field, and its partials.

    receiver, transmitter: antenna positions from the centre of the Earth at time t_place."""
    out, earth, place, sun = np.empty((1 + PARTIALS, 2, 3)), np.empty(3), np.empty(3), np.empty(3)
    earth_position(planets, day, t, earth)
    turned(receiver, pole, EARTH_SPIN * (t - t_place), place)
    here = earth + place
    down = 0.0
    for _ in range(5):
        interpolate(times, nodes, t - down, 1, out)
        down = math.sqrt(((out[0, 0] - here) ** 2).sum()) / LIGHT
    bounce = t - down
    interpolate(times, nodes, bounce, 1 + PARTIALS, out)
    to_receiver = out[0, 0] - here
    path_down = math.sqrt((to_receiver**2).sum())
    path_up, to_transmitter = path_down, to_receiver
    for _ in range(5):
        sent = bounce - path_up / LIGHT
        earth_position(planets, day, sent, earth)
        turned(transmitter, pole, EARTH_SPIN * (sent - t_place), place)
        to_transmitter = out[0, 0] - earth - place
        path_up = math.sqrt((to_transmitter**2).sum())
    segment_position(planets, SUN, day, bounce, sun)
    ends = math.sqrt(((out[0, 0] - sun) ** 2).sum()) + math.sqrt(((here - sun) ** 2).sum())
    gravity = 2 * GM[SUN] / LIGHT**3 * (math.log((ends + path_down) / (ends - path_down))
                                        + math.log((ends + path_up) / (ends - path_up)))
    for c in range(PARTIALS):
        partials[c] = ((to_receiver * out[1 + c, 0]).sum() / path_down
                       + (to_transmitter * out[1 + c, 0]).sum() / path_up) / LIGHT
    return (path_down + path_up) / LIGHT + gravity


@fast
def radar(planets, day, times, nodes, t, receiver, transmitter, pole, is_doppler, frequency):
    """Delay (microseconds) or Doppler shift (Hz) of every echo, and the partials. frequency in MHz."""
    n, step = len(t), 15.0
    value, partials = np.empty(n), np.empty((n, PARTIALS))
    first, second = np.empty(PARTIALS), np.empty(PARTIALS)
    for i in range(n):
        if is_doppler[i]:
            later = round_trip(planets, day, times, nodes, t[i] + step, t[i], receiver[i], transmitter[i], pole[i], first)
            earlier = round_trip(planets, day, times, nodes, t[i] - step, t[i], receiver[i], transmitter[i], pole[i], second)
            factor = -frequency[i] * 1e6 / (2 * step)
            value[i], partials[i] = factor * (later - earlier), factor * (first - second)
        else:
            value[i] = 1e6 * round_trip(planets, day, times, nodes, t[i], t[i], receiver[i], transmitter[i], pole[i], first)
            partials[i] = 1e6 * first
    return value, partials


def state_from_elements(planets, elements, day):
    """Barycentric position and velocity, on the equator of J2000, at the epoch of JPL's orbital elements."""
    ecc, q = elements["e"], elements["q"] * AU_KM
    inclination, node, perihelion = np.radians([elements["i"], elements["om"], elements["w"]])
    since = (elements["epoch"] - elements["tp"]) * DAY
    a = q / abs(1 - ecc)
    mean = math.sqrt(GM[SUN] / a**3) * since
    if ecc < 1:
        mean = math.remainder(mean, 2 * math.pi)
        x = mean if ecc < 0.8 else math.copysign(math.pi, mean)
        for _ in range(60):
            x -= (x - ecc * math.sin(x) - mean) / (1 - ecc * math.cos(x))
        s, c, sign = math.sin(x), math.cos(x), 1
    else:
        x = math.asinh(mean / ecc)
        for _ in range(100):
            x -= (ecc * math.sinh(x) - x - mean) / (ecc * math.cosh(x) - 1)
        s, c, sign = math.sinh(x), math.cosh(x), -1
    root, distance = math.sqrt(abs(1 - ecc**2)), sign * a * (1 - ecc * c)
    speed = math.sqrt(GM[SUN] * a) / distance
    in_plane = np.array([[sign * a * (c - ecc), a * root * s], [-speed * s, speed * root * c]])
    cn, sn, cp, sp = math.cos(node), math.sin(node), math.cos(perihelion), math.sin(perihelion)
    ci, si = math.cos(inclination), math.sin(inclination)
    axes = np.array([[cn * cp - sn * sp * ci, sn * cp + cn * sp * ci, sp * si],
                     [-cn * sp - sn * cp * ci, -sn * sp + cn * cp * ci, cp * si]])
    tilt = math.radians(84381.448 / 3600)
    to_equator = np.array([[1, 0, 0], [0, math.cos(tilt), -math.sin(tilt)], [0, math.sin(tilt), math.cos(tilt)]])
    position, velocity = in_plane @ axes @ to_equator.T
    t = (elements["epoch"] - day) * DAY
    sun = np.empty((3, 3))
    for row, shift in zip(sun, (-300, 0, 300)):
        segment_position(planets, SUN, day, t + shift, row)
    return position + sun[1], velocity + (sun[2] - sun[0]) / 600
