"""Recompute fitted directions, fit locally, or leave out each added date.

Run with a local DE440s file. This performs no network calls. It tests the
proposed branch of each orbit, without searching for new associations.
B. Tossell (Parallax), 2026. MIT.
"""
import argparse
import csv
import hashlib
import json
from pathlib import Path

import numpy as np
from astropy.coordinates import EarthLocation
from astropy.time import Time
from astropy.utils import data, iers
from jplephem.spk import SPK
from scipy.integrate import solve_ivp
from scipy.interpolate import CubicSpline
from scipy.spatial.transform import Rotation

data.conf.allow_internet = False
iers.conf.auto_download = False
iers.conf.auto_max_age = None
HERE = Path(__file__).resolve().parent
KERNEL = "c1c7feeab882263fc493a9d5a5b2ddd71b54826cdf65d8d17a76126b260a49f2"
AU = 149597870.7
LIGHT = 299792.458 * 86400 / AU
AS = 180 * 3600 / np.pi
# DE440 GMs in km^3/s^2, converted to AU^3/day^2. Earth and Moon separate.
BODIES = [10, 1, 2, 399, 301, 4, 5, 6, 7, 8, 9]
GM = np.array([132712440041.27942, 22031.8685514, 324858.592,
               398600.43550702266, 4902.80011845755, 42828.3758157561,
               126712764.1, 37940584.8418, 5794556.4, 6836527.10058, 975.5])
GM *= 86400**2 / AU**3


def ecliptic(y):
    """Heliocentric osculating ellipse, J2000 ecliptic, AU and degrees."""
    r, v = Rotation.from_euler("x", -84381.448 / AS).apply(y.reshape(2, 3))
    radius = np.linalg.norm(r)
    pole = np.cross(r, v)
    pole /= np.linalg.norm(pole)
    node = np.cross([0., 0., 1.], pole)
    node /= np.linalg.norm(node)
    evec = np.cross(v, np.cross(r, v)) / GM[0] - r / radius
    a = 1 / (2 / radius - v @ v / GM[0])
    e = np.linalg.norm(evec)
    anomaly = np.arctan2(r @ v / np.sqrt(a * GM[0]), 1 - radius / a)
    angles = np.rad2deg([np.arccos(pole[2]), np.arctan2(node[1], node[0]),
                         np.arctan2(evec @ np.cross(pole, node), evec @ node),
                         anomaly - e * np.sin(anomaly)]) % 360.
    return dict(zip(["a_au", "e", "i_deg", "node_deg", "peri_deg", "M_deg"],
                    map(float, [a, e, *angles])))


class Arc:
    def __init__(self, kernel, record, rows):
        jd = record["epoch_jd_tdb"]
        self.start = np.array(record["heliocentric"], float)
        self.sun = np.concatenate(kernel[0, 10].compute_and_differentiate(jd)) / AU
        u = Time([r["utc"][:-1] for r in rows], format="isot", scale="utc")
        self.times = u.tdb.mjd - (jd - 2400000.5)
        self.weight = 1 / np.array([float(r["fit_scale_as"]) for r in rows])
        self.date = np.array([r["utc"][:10] for r in rows])
        self.added = np.array([r["source"] in ("ITF", "Parallax") for r in rows])
        codes = np.array([r["station"] for r in rows])
        self.site = (kernel[0, 3].compute(u.tdb.jd1, u.tdb.jd2) +
                     kernel[3, 399].compute(u.tdb.jd1, u.tdb.jd2)).T / AU
        for code in np.unique(codes):
            lon, rc, rs = record["stations"][code]
            lon = np.deg2rad(lon)
            xyz = np.array([rc * np.cos(lon), rc * np.sin(lon), rs]) * 6378.137
            loc = EarthLocation.from_geocentric(*xyz, unit="km")
            use = codes == code
            self.site[use] += loc.get_gcrs_posvel(u[use])[0].xyz.to_value("au").T
        ra, dec = np.deg2rad([[float(r[k]) for r in rows] for k in ("ra_deg", "dec_deg")])
        east = np.stack([-np.sin(ra), np.cos(ra), np.zeros_like(ra)], axis=1)
        self.center = np.stack([np.cos(ra)*np.cos(dec), np.sin(ra)*np.cos(dec),
                                np.sin(dec)], axis=1)
        self.basis = np.stack([east, np.cross(self.center, east)], axis=1)
        t = np.arange(min(0., self.times.min()) - 3, max(0., self.times.max()) + 3, .25)
        emb = kernel[0, 3].compute(jd, t)
        bodies = [kernel[0, k].compute(jd, t) if k < 100
                  else emb + kernel[3, k].compute(jd, t) for k in BODIES]
        self.planets = CubicSpline(t, np.stack(bodies, axis=1).transpose(2, 1, 0) / AU,
                                   extrapolate=False)

    def forces(self, t, y):
        delta = self.planets(t) - y[:3]
        r2 = np.einsum("ij,ij->i", delta, delta)
        strength = GM / (r2 * np.sqrt(r2))
        r = -delta[0]
        v = y[3:6] - self.planets(t, 1)[0]
        # Leading solar relativistic acceleration. The linearized step below
        # uses just Newtonian partials. Each step re-integrates the full model.
        corr = ((4 * GM[0] / np.sqrt(r2[0]) - v @ v) * r + 4 * (v @ r) * v)
        acceleration = strength @ delta + strength[0] * corr / LIGHT**2
        jac = delta.T @ ((3 * strength / r2)[:, None] * delta)
        jac.flat[::4] -= strength.sum()
        dy = np.empty(42)
        dy[:3] = y[3:6]
        dy[3:6] = acceleration
        dy[6:24] = y[24:]
        dy[24:] = (jac @ y[6:24].reshape(3, 6)).ravel()
        return dy

    def evaluate(self, x):
        initial = np.concatenate([x + self.sun, np.eye(6).ravel()])
        state = np.empty((len(self.times), 42))
        # Emission may cross the reference epoch. Integrate in both
        # directions and choose the branch separately at every iteration.
        paths = {}
        for sign, horizon in [(-1, min(self.times.min(), 0.) - .5),
                              (1, max(self.times.max(), 0.) + .5)]:
            arc = solve_ivp(self.forces, (0., horizon), initial, method="DOP853",
                            dense_output=True, rtol=2e-12, atol=1e-14)
            if not arc.success:
                raise ArithmeticError(arc.message)
            paths[sign] = arc.sol
        emitted = self.times.copy()
        for _ in range(6):
            for sign, path in paths.items():
                take = emitted <= 0 if sign < 0 else emitted > 0
                if take.any():
                    state[take] = path(emitted[take]).T
            distance = np.linalg.norm(state[:, :3] - self.site, axis=1)
            if np.any(distance / LIGHT >= .5):
                raise ArithmeticError("outside light-time margin")
            next_time = self.times - distance / LIGHT
            if np.max(abs(next_time - emitted)) < 2e-11:
                break
            emitted = next_time
        else:
            raise ArithmeticError("light time")
        ray = state[:, :3] - self.site
        length = np.linalg.norm(ray, axis=1)
        direction = ray / length[:, None]
        if np.min(np.sum(direction * self.center, axis=1)) < .999:
            raise ArithmeticError("outside the local branch")
        speed = state[:, 3:6]
        phi = state[:, 6:24].reshape(-1, 3, 6)
        delay = np.einsum("ni,nij->nj", direction, phi)
        delay /= (LIGHT + np.sum(direction * speed, axis=1))[:, None]
        deriv = phi - speed[:, :, None] * delay[:, None, :]
        tangent = self.basis @ direction[:, :, None]
        projection = self.basis - tangent * direction[:, None, :]
        return -AS * tangent[:, :, 0], (AS / length)[:, None, None] * (projection @ deriv)

    def fit(self, start, use):
        x = start.copy()
        for _ in range(16):
            residual, jac = self.evaluate(x)
            b = (residual[use] * self.weight[use, None]).ravel()
            a = (jac[use] * self.weight[use, None, None]).reshape(-1, 6)
            scale = np.linalg.norm(a, axis=0)
            dx, _, rank, _ = np.linalg.lstsq(a / scale, b, rcond=None)
            if rank != 6:
                raise ArithmeticError("rank deficient")
            step = dx / scale
            if np.max(np.abs(a @ step) / np.repeat(self.weight[use], 2)) < .00015:
                return x, residual
            x += step
        raise ArithmeticError("differential correction did not converge")


def calculate(kernel, record, rows, refit, omit):
    arc = Arc(kernel, record, rows)
    x = arc.start
    if refit or omit:
        x, oc = arc.fit(x, np.ones(len(rows), bool))
    else:
        oc = arc.evaluate(x)[0]
    result = dict(heliocentric=x.tolist(), elements=ecliptic(x),
                  axis_rms=float(np.sqrt(np.mean(oc**2))),
                  worst=float(np.linalg.norm(oc, axis=1).max()),
                  oc_arcsec=oc.tolist(), date_out={})
    if omit:
        for d in sorted(set(arc.date[arc.added])):
            held = arc.date == d
            _, residual = arc.fit(x, ~held)
            result["date_out"][str(d)] = float(np.linalg.norm(residual[held], axis=1).max())
    return result


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("kernel", type=Path)
    p.add_argument("--refit", action="store_true")
    p.add_argument("--omit-dates", action="store_true")
    args = p.parse_args()
    if hashlib.sha256(args.kernel.read_bytes()).hexdigest() != KERNEL:
        raise ValueError("Use the specified DE440s kernel")
    with (HERE / "positions.csv").open(newline="") as stream:
        rows = list(csv.DictReader(stream))
    book = json.loads((HERE / "orbits.json").read_text())
    with SPK.open(str(args.kernel)) as kernel:
        for name, record in book.items():
            subset = [r for r in rows if r["object"] == name]
            test = calculate(kernel, record, subset, args.refit, args.omit_dates)
            saved = np.array([[r["east_as"], r["north_as"]] for r in subset], float)
            error = np.max(abs(saved - test["oc_arcsec"]))
            print(name, "per-axis RMS %.5f, max radial %.5f, max component delta %.5f arcsec" %
                  (test["axis_rms"], test["worst"], error))
            if error > .02:
                raise ArithmeticError("check kernel, Earth orientation data and fit")
            if args.omit_dates:
                print("  max radial error by omitted UTC date (arcsec)", test["date_out"])
                if max(abs(v - record["date_out"][k]) for k, v in test["date_out"].items()) > .1:
                    raise ArithmeticError("date-out check failed")


if __name__ == "__main__":
    main()
