"""Nominal incoming asymptotic speeds. No drag correction or uncertainty model."""

import erfa
import numpy as np
from astropy.time import Time
from check import rows

D = np.pi / 180


def ecef(lat, lon, h=0, a=6378.137, b=6356.752314):
    lat = lat * D
    lon = lon * D
    N = a / np.sqrt(1 - (1 - b**2 / a**2) * np.sin(lat) ** 2)
    return np.stack(
        [
            (N + h) * np.cos(lat) * np.cos(lon),
            (N + h) * np.cos(lat) * np.sin(lon),
            (N * b**2 / a**2 + h) * np.sin(lat),
        ],
        axis=-1,
    )


def solar(x, v=None, spin=True):
    t, lat, lon, h, S, vx, vy, vz, _ = x
    T = Time(t, format="unix")
    r = ecef(lat, lon, h)
    mu = 398600.435
    V = np.array([vx, vy, vz]) if v is None else np.array(v)
    if spin:
        V = V + np.cross([0, 0, 7.292115e-5], r)
    H = np.cross(r, V)
    E = np.cross(V, H) / mu - r / np.linalg.norm(r)
    e = np.linalg.norm(E)
    if e < 1:
        return [np.nan] * 4
    b = E / e
    q = np.cross(H, b) / np.linalg.norm(H)
    vi = mu / np.linalg.norm(H) * (np.sqrt(1 - 1 / e**2) * b + (e - 1 / e) * q)
    tt = T.tt
    A = erfa.c2t06a(tt.jd1, tt.jd2, T.jd1, T.jd2, 0.0, 0.0)
    pos, vel = erfa.epv00(tt.jd1, tt.jd2)[0]
    au = 149597870.7
    Vsun = A.T @ vi + vel * au / 86400
    vesc = np.sqrt(2 * 132712440041.94 / au / np.linalg.norm(pos))
    return [np.linalg.norm(vi), np.linalg.norm(Vsun), vesc, np.linalg.norm(Vsun) - vesc]


def states():
    for row in rows("states"):
        yield [*map(float, row[:-1]), row[-1]]


if __name__ == "__main__":
    out = []
    print(
        "UTC, geocentric excess, solar speed, solar escape and excess in km/s, with and without rotation"
    )
    for x in states():
        v = solar(x)
        w = solar(x, spin=False)
        if v[-1] > 0 or w[-1] > 0:
            print(x[-1], np.round(v, 3), np.round(w, 3))
        out.append(v[-1])
    print(
        "JPL states",
        len(out),
        "Earth-unbound",
        sum(np.isfinite(out)),
        "solar-unbound",
        sum(np.array(out) > 0),
    )
