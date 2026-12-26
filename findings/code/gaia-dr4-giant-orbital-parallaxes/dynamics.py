"""Geometric distance and Galactocentric speed checks."""

import pandas as pd, numpy as np
from astropy import coordinates as c, units as u


def speed(t, pi):
    sky = c.SkyCoord(
        t.ra.values * u.deg,
        t.dec.values * u.deg,
        pm_ra_cosdec=t.pmra.values * u.mas / u.yr,
        pm_dec=t.pmdec.values * u.mas / u.yr,
        distance=1 / pi.values * u.kpc,
        radial_velocity=t.center_of_mass_velocity.values * u.km / u.s,
    )
    with c.galactocentric_frame_defaults.set("v4.0"):
        q = sky.transform_to(c.Galactocentric())
    return np.linalg.norm(q.velocity.d_xyz.value, axis=0), q.velocity.d_y.value


def pilot(g):
    g = g.copy()
    g["v_raw"], g["vy"] = speed(g, g.nplx)
    g["vt"] = 4.74047 * np.hypot(g.pmra, g.pmdec) / g.nplx
    g["pilot"] = (g.v_raw > 350) | (g.vt > 400) | (g.vy < 0) | (g.nplx < 0.17)
    return g


def derive(g):
    g = pilot(g)
    g["orbital"] = (
        g.semi_major_axis
        * np.sin(np.deg2rad(g.inclination))
        * 2
        * np.pi
        * 149597870.7
        / (86400 * g.period * g.semi_amplitude_primary * np.sqrt(1 - g.eccentricity**2))
    )
    g["suggested"] = -1000 * g.tentative_parallax_bias
    g["delta"] = 1000 * (g.orbital - g.nplx)
    g["resid"] = g.delta - g.suggested
    g["sector"] = g.source_id // 2**59
    g["pixel"] = g.source_id // 2**55
    g["ecl"] = c.SkyCoord(
        g.ra.values * u.deg, g.dec.values * u.deg
    ).barycentrictrueecliptic.lat.deg
    return g


def proj(x, offset=0):
    # Gaia DR4 epoch J2017.5 in MJD. offset is in cycles.
    col = lambda key: x[key].to_numpy()[:, None]
    ecc = col("eccentricity")
    M = (
        2
        * np.pi
        * ((col("mjd") - 57936.375 - col("t_periastron")) / col("period") + offset)
    )
    M = (M + np.pi) % (2 * np.pi) - np.pi
    E = np.where(M < 0, -np.pi, np.pi)
    for i in range(20):
        E -= (E - ecc * np.sin(E) - M) / (1.0 - ecc * np.cos(E))
    assert np.max(np.abs(E - ecc * np.sin(E) - M)) < 1e-8
    nu = 2 * np.arctan2(
        np.sqrt(1 + ecc) * np.sin(E / 2), np.sqrt(1 - ecc) * np.cos(E / 2)
    )
    w = np.deg2rad(col("arg_periastron"))
    return col("center_of_mass_velocity") + col("semi_amplitude_primary") * (
        np.cos(w + nu) + ecc * np.cos(w)
    )
