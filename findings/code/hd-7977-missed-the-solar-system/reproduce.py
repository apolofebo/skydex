"""HD 7977: the orbit of the pair, its true motion, and how close it came to the Sun.

Reads the tables in this folder, so nothing has to be downloaded:

    python3 reproduce.py           fits the orbit, traces the flyby, prints every number (about 1 minute on 4 cores)
    python3 reproduce.py --write   also rewrites results.json, companion_track.csv and orbit_samples.csv

Needs numpy and scipy. Units: milliarcseconds (mas), au, years, solar masses, parsecs, Myr.
x is east, y is north, z is along the line of sight. The orbit is described by the position and
velocity of the companion relative to the star at the epoch T0.
"""
import csv
import json
import pathlib
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize
from scipy.special import gammainc

HERE = pathlib.Path(__file__).resolve().parent
T0 = 2017.592              # reference epoch of the orbit
PARALLAX = 13.235          # mas, only used to turn au into mas inside the orbit fit
GM_SUN = 4 * np.pi**2      # au^3 / yr^2
KMS = 4.740470463533349    # km/s per au/yr
AU_PER_PC = 206264.806
RA, DEC = 20.131651824091296, 61.88252154515668

IMAGE_ERROR_SCALE = 1.7    # bootstrap over transits gives errors 1.7 times the formal ones
LISTED_FLUX_RATIO = 0.0146
MASS_STAR = (1.02, 0.05)   # solar masses, prior: published values from spectra and models run from 0.95 to 1.08
MASS_COMPANION = (0.46, 0.05)  # prior from the companion's brightness (M_G = 9.1, an M2 dwarf)
# Tycho-2 position (mean epochs 1991.52 in RA, 1991.63 in Dec) relative to the Gaia reference position
TYCHO_YEAR = np.array([1991.52, 1991.63])
TYCHO_POSITION = np.array([21.879, -31.555])
TYCHO_ERROR = 10.0
TYCHO_LIGHT_SHARE = 0.006  # the companion's share of the light in Tycho's bluer band

# Velocity of the star along the line of sight on the scale of Gaia DR3: first year, last year, km/s, error
STAR_VELOCITIES = (
    (2014.6, 2017.1, 26.76, 0.25),   # Gaia DR3, a mean over these years
    (2018.9, 2018.9, 26.97, 0.41),   # Errmann et al. (2020), arXiv version. The journal table has 29.93, most likely a misprint
    (2022.69, 2022.69, 27.37, 0.15)) # SDSS-V APOGEE DR19: 27.49, minus 0.33 (its offset from Gaia DR3 for similar
                                     # stars), plus 0.21 (the companion's lines pull the measured velocity)
COMPANION_VELOCITY = (2022.69, -6.1, 0.7)  # companion minus star, from the companion's own light in the APOGEE spectrum (companion_spectrum.py)
VELOCITY_SCALE_ERROR = 0.3           # km/s, common to all velocities of the star
VELOCITY_GAIA_ONLY = (26.76, 0.40)   # km/s, for the test without the other velocities
# Place of the star on Harvard plates (plates.py), relative to the straight line of Gaia DR3
PLATE_YEAR = np.array([1925.8, 1925.5])
PLATE_OFFSET, PLATE_ERROR = np.array([253., 13.]), np.array([47., 56.])
GAIA_DR3 = (2016.0, 0.144, 0.010)    # epoch and motion of that line, mas/yr; it starts at the reference position


# ---------------------------------------------------------------- tables

def read_table(name):
    with open(HERE / name, newline="") as handle:
        rows = list(csv.reader(handle))
    return rows[0], np.array(rows[1:], dtype=float)


class Data:
    def __init__(self):
        head, rows = read_table("gaia_positions.csv")
        self.t = rows[:, 0] - T0
        angle = np.radians(rows[:, 1])
        self.sin, self.cos = np.sin(angle), np.cos(angle)
        self.w, self.err, self.plx_factor = rows[:, 2], rows[:, 3], rows[:, 4]
        self.pull = rows[:, 5:]                    # centroid shift in mas per unit flux ratio
        self.pull_grid = np.array([float(h.split("_")[2]) for h in head[5:]])

        head, a = read_table("image_likelihood_a.csv")
        _, b = read_table("image_likelihood_b.csv")
        self.it = a[:, 0] - T0
        angle = np.radians(a[:, 1])
        self.isin, self.icos = np.sin(angle), np.cos(angle)
        weight = a[:, 3:4] / IMAGE_ERROR_SCALE**2
        self.a, self.b = a[:, 4:] * weight, b[:, 4:] * weight
        self.grid = np.array([float(h) for h in head[4:]])


# ---------------------------------------------------------------- orbit

def propagate(state, mass, dt):
    """Kepler motion of many orbits at many times.

    state: (n, 6) in au and au/yr; mass: (n,); dt: (m,) years since T0.
    Returns positions (n, m, 3) and the line-of-sight velocity (n, m).
    """
    x0, v0 = state[:, :3], state[:, 3:]
    mu = GM_SUN * mass
    r0 = np.sqrt((x0**2).sum(1))
    a = 1 / (2 / r0 - (v0**2).sum(1) / mu)
    n = np.sqrt(mu / a**3)
    e_cos = (1 - r0 / a)[:, None]
    e_sin = ((x0 * v0).sum(1) / np.sqrt(mu * a))[:, None]
    m = n[:, None] * dt[None, :]
    turns = 2 * np.pi * np.round(m / (2 * np.pi))
    m = m - turns
    d = m.copy()                                   # change of eccentric anomaly
    for _ in range(60):
        f = d - e_cos * np.sin(d) + e_sin * (1 - np.cos(d)) - m
        step = np.clip(f / (1 - e_cos * np.cos(d) + e_sin * np.sin(d)), -1, 1)
        d -= step
        if np.abs(step).max() < 1e-11:
            break
    a, r0, n, mu = a[:, None], r0[:, None], n[:, None], mu[:, None]
    f = 1 - a / r0 * (1 - np.cos(d))
    g = (m - d + np.sin(d)) / n
    r = a * (1 - e_cos * np.cos(d) + e_sin * np.sin(d))
    fdot = -np.sqrt(mu * a) * np.sin(d) / (r * r0)
    gdot = 1 - a / r * (1 - np.cos(d))
    pos = f[:, :, None] * x0[:, None, :] + g[:, :, None] * v0[:, None, :]
    return pos, fdot * x0[:, 2:3] + gdot * v0[:, 2:3]


def elements(state, mass):
    """Semi-major axis (au), eccentricity, period (yr), inclination (deg)."""
    x, v = state[:, :3], state[:, 3:]
    mu, r = GM_SUN * mass, np.sqrt((x**2).sum(1))
    a = 1 / (2 / r - (v**2).sum(1) / mu)
    h = np.cross(x, v)
    hh = np.sqrt((h**2).sum(1))
    e = np.sqrt(np.clip(1 - hh**2 / (mu * a), 0, None))
    return a, e, 2 * np.pi * np.sqrt(a**3 / mu), np.degrees(np.arccos(h[:, 2] / hh))


def to_state(theta):
    s = theta[:, :6].copy()
    s[:, [0, 1, 3, 4]] /= PARALLAX
    return s


# ---------------------------------------------------------------- likelihood

def lookup(table, x):
    """Cubic interpolation of each row k of table at fractional column x[:, k]."""
    k = np.arange(table.shape[0])[None, :]
    i = np.clip(x.astype(int), 1, table.shape[1] - 3)
    f = x - i
    p0, p1, p2, p3 = table[k, i - 1], table[k, i], table[k, i + 1], table[k, i + 2]
    return p1 + 0.5 * f * (p2 - p0 + f * (2 * p0 - 5 * p1 + 4 * p2 - p3 + f * (3 * (p1 - p2) + p3 - p0)))


class Model:
    """theta = x, y (mas), z (au), vx, vy (mas/yr), vz (au/yr), star mass, companion mass, ln(extra noise)."""

    def __init__(self, data, images=True, tycho_error=TYCHO_ERROR, mass_prior=MASS_COMPANION, fixed_motion=None):
        self.d, self.images, self.tycho_error = data, images, tycho_error
        self.mass_prior, self.fixed_motion = mass_prior, fixed_motion

    def image_part(self, state, mass):
        """Best flux ratio and log-likelihood gain of a companion on this orbit in Gaia's images."""
        d = self.d
        pos, _ = propagate(state, mass, d.it)
        w = (pos[:, :, 0] * d.isin + pos[:, :, 1] * d.icos) * PARALLAX
        x = (w - d.grid[0]) / (d.grid[1] - d.grid[0])
        inside = (x > 1) & (x < len(d.grid) - 3)
        x = np.clip(x, 1, len(d.grid) - 3.001)
        a = np.where(inside, lookup(d.a, x), 0).sum(1)
        b = np.where(inside, lookup(d.b, x), 0).sum(1)
        return a, b

    def positions_part(self, theta, state, mass):
        """Linear least squares for offset, parallax, true motion of the pair and size of the light's pull."""
        d = self.d
        share = theta[:, 7] / mass                 # the star's share of the relative orbit
        pos, _ = propagate(state, mass, d.t)
        sep = (pos[:, :, 0] * d.sin + pos[:, :, 1] * d.cos) * PARALLAX
        x = np.clip((sep - d.pull_grid[0]) / (d.pull_grid[1] - d.pull_grid[0]), 0, len(d.pull_grid) - 1.000001)
        i, k = x.astype(int), np.arange(len(d.t))[None, :]
        pull = d.pull[k, i] * (1 - (x - i)) + d.pull[k, i + 1] * (x - i)
        n, m = sep.shape
        design = np.empty((n, m + 2, 6))
        design[:, :m, 0], design[:, :m, 1], design[:, :m, 2] = d.sin, d.cos, d.plx_factor
        design[:, :m, 3], design[:, :m, 4] = d.sin * d.t, d.cos * d.t
        design[:, :m, 5] = LISTED_FLUX_RATIO * pull
        y = np.empty((n, m + 2))
        y[:, :m] = d.w + share[:, None] * sep      # star = centre of mass - share * (companion - star)
        var = np.empty((n, m + 2))
        var[:, :m] = d.err**2 + np.exp(2 * theta[:, 8:9])
        old, _ = propagate(state, mass, TYCHO_YEAR - T0)
        design[:, m:] = 0
        for j in range(2):
            design[:, m + j, j] = 1
            design[:, m + j, 3 + j] = TYCHO_YEAR[j] - T0
            y[:, m + j] = TYCHO_POSITION[j] + (share - TYCHO_LIGHT_SHARE) * old[:, j, j] * PARALLAX
        var[:, m:] = self.tycho_error**2 if self.tycho_error else 1e12
        weighted = design / var[:, :, None]
        normal = np.einsum("nki,nkj->nij", weighted, design)
        rhs = np.einsum("nki,nk->ni", weighted, y)
        yy = (y**2 / var).sum(1)
        normal[:, 5, 5] += 1e-6
        if self.fixed_motion is not None:          # force the true motion of the pair (test only)
            for j in range(2):
                normal[:, 3 + j, 3 + j] += 1e6
                rhs[:, 3 + j] += 1e6 * self.fixed_motion[j]
                yy += 1e6 * self.fixed_motion[j]**2
        linear = np.linalg.solve(normal, rhs[:, :, None])[:, :, 0]
        chi2 = yy - (rhs * linear).sum(1)
        return linear, normal, chi2, -0.5 * np.log(var[:, :m]).sum(1)

    def allowed(self, theta):
        state, mass = to_state(theta), theta[:, 6] + theta[:, 7]
        r, v2 = np.sqrt((state[:, :3]**2).sum(1)), (state[:, 3:]**2).sum(1)
        energy = 0.5 * v2 - GM_SUN * np.maximum(mass, 1e-3) / r
        ok = (theta[:, 6] > 0.5) & (theta[:, 6] < 1.6) & (theta[:, 7] > 0.05) & (theta[:, 7] < 2.5)
        ok &= (theta[:, 8] > -5) & (theta[:, 8] < 1.5) & (np.abs(theta[:, 2]) < 300) & (energy < -1e-3)
        return ok, energy

    def log_posterior(self, theta):
        """Priors: flat in ln(a) and in eccentricity, random orientation; flat in all linear parameters."""
        out = np.full(len(theta), -np.inf)
        ok, energy = self.allowed(theta)
        if not ok.any():
            return out
        th, state = theta[ok], to_state(theta[ok])
        mass = th[:, 6] + th[:, 7]
        _, ecc, _, _ = elements(state, mass)
        lp = 1.5 * np.log(-energy[ok]) - np.log(np.maximum(ecc, 0.02))
        lp -= 0.5 * ((th[:, 6] - MASS_STAR[0]) / MASS_STAR[1])**2
        if self.mass_prior:
            lp -= 0.5 * ((th[:, 7] - self.mass_prior[0]) / self.mass_prior[1])**2
        _, normal, chi2, logdet = self.positions_part(th, state, mass)
        lp += -0.5 * chi2 + logdet - 0.5 * np.linalg.slogdet(normal)[1]
        if self.images:
            a, b = self.image_part(state, mass)
            lp += np.where(b > 0, 0.5 * b**2 / np.maximum(a, 1e-9) - 0.5 * np.log(np.maximum(a, 1e-9)), -1e9)
        out[ok] = lp
        return out

    def best_fit(self, seeds=range(8)):
        """Highest likelihood (no marginalising) and its parameters; companion mass left free."""
        scale = np.array([1, 1, 1, .4, .4, .2, .05, .05, .1])

        def cost(z, start):
            theta = (start + z * scale)[None, :]
            if not self.allowed(theta)[0][0]:
                return 1e9
            state, mass = to_state(theta), theta[:, 6] + theta[:, 7]
            _, _, chi2, logdet = self.positions_part(theta, state, mass)
            value = 0.5 * chi2[0] - logdet[0] + 0.5 * ((theta[0, 6] - MASS_STAR[0]) / MASS_STAR[1])**2
            if self.images:
                a, b = self.image_part(state, mass)
                value -= 0.5 * b[0]**2 / a[0] - 0.5 * np.log(a[0]) if b[0] > 0 else -1e9
            return value if np.isfinite(value) else 1e9

        best = (np.inf, None)
        for seed in seeds:
            rng = np.random.default_rng(seed)
            x = np.array([-199.8, -122, rng.choice([-1, 1]) * rng.uniform(1, 12), rng.uniform(-7, 3), rng.uniform(-3, 3),
                          rng.uniform(-1.2, 1.2), 1.06, rng.uniform(.3, .7), -2.])
            for _ in range(3):
                fit = minimize(cost, np.zeros(9), args=(x,), method="Nelder-Mead",
                               options=dict(maxiter=3000, maxfev=3000, xatol=1e-3, fatol=1e-3, adaptive=True))
                x = x + fit.x * scale
            if fit.fun < best[0]:
                best = (fit.fun, x)
        return best


def start_points(model, n, rng):
    points = []
    while len(points) < n:
        th = np.array([-199.6 + rng.normal(), -122 + rng.normal(), rng.choice([-1, 1]) * rng.uniform(4, 11),
                       -6.5 + .4 * rng.normal(), .7 + .5 * rng.normal(), rng.uniform(-1.2, 1.2),
                       1.06 + .03 * rng.normal(), .44 + .04 * rng.normal(), np.log(.08) + .1 * rng.normal()])
        if np.isfinite(model.log_posterior(th[None])[0]):
            points.append(th)
    return np.array(points)


def fold(theta):
    """The sky motion cannot tell an orbit from its mirror image (z, vz both reversed): keep z > 0."""
    theta[:, [2, 5]] *= np.where(theta[:, 2:3] < 0, -1, 1)
    return theta


def sample(model, walkers=128, steps=3000, burn=800, thin=20, seed=1):
    """Ensemble sampler with differential-evolution moves between two half-ensembles."""
    rng = np.random.default_rng(seed)
    x = fold(start_points(model, walkers, rng))
    lp = model.log_posterior(x)
    half, dim, keep, accepted = walkers // 2, x.shape[1], [], 0
    for step in range(steps):
        for first in (0, 1):
            mine, other = np.arange(half) + first * half, np.arange(half) + (1 - first) * half
            pairs = np.array([rng.choice(other, 2, replace=False) for _ in range(half)])
            gamma = np.where(rng.random(half) < 0.1, 1.0, 2.38 / np.sqrt(2 * dim) * (1 + 0.3 * rng.normal(size=half)))
            trial = fold(x[mine] + gamma[:, None] * (x[pairs[:, 0]] - x[pairs[:, 1]]) + 1e-5 * rng.normal(size=(half, dim)))
            lt = model.log_posterior(trial)
            ok = np.log(rng.random(half)) < lt - lp[mine]
            x[mine[ok]], lp[mine[ok]] = trial[ok], lt[ok]
            accepted += ok.sum()
        if step >= burn and (step - burn) % thin == 0:
            keep.append(x.copy())
    chain = np.array(keep)
    # Gelman-Rubin statistic between the two halves of the walkers and of the run
    parts = np.array([chain[a, b].reshape(-1, dim) for a in (slice(0, len(chain) // 2), slice(len(chain) // 2, 2 * (len(chain) // 2)))
                      for b in (slice(0, half), slice(half, walkers))])
    within = parts.var(1).mean(0)
    rhat = np.sqrt(1 + parts.mean(1).var(0, ddof=1) / within)
    theta = chain.reshape(-1, dim)
    theta[:, [2, 5]] *= rng.choice([-1, 1], len(theta))[:, None]     # both mirror images are equally likely
    state, mass = to_state(theta), theta[:, 6] + theta[:, 7]
    linear, normal, chi2, _ = model.positions_part(theta, state, mass)
    draw = np.array([rng.multivariate_normal(m, np.linalg.inv(c)) for m, c in zip(linear, normal)])
    return theta, draw, chi2, accepted / (steps * walkers), rhat


# ---------------------------------------------------------------- the way back through the Galaxy (kpc, km/s, Myr)

KPC_PER_MYR = 1.0227121650537077e-3   # kpc per Myr for 1 km/s
G = 4.300917270e-6                    # kpc (km/s)^2 / solar mass
TO_GALACTIC = np.array([[-0.0548755604162154, -0.8734370902348850, -0.4838350155487132],
                        [0.4941094278755837, -0.4448296299600112, 0.7469822444972189],
                        [-0.8676661490190047, -0.1980763734312015, 0.4559837761750669]])
SUN_VELOCITY = (11.1, 12.24, 7.25)
SUN_HEIGHT = 0.0208


def miyamoto(R, z, M, a, b):
    s = np.sqrt(z * z + b * b)
    d = (R * R + (a + s)**2)**1.5
    return -G * M * R / d, -G * M * z * (a + s) / (s * d)


def plummer(R, z, M, b):
    r3 = (R * R + z * z + b * b)**1.5
    return -G * M * R / r3, -G * M * z / r3


def spherical(R, z, circular_speed_squared):
    r2 = R * R + z * z
    return -circular_speed_squared * R / r2, -circular_speed_squared * z / r2


class Irrgang:
    """Irrgang et al. (2013), model I: the potential used by Dybczynski et al. (2024)."""
    name, R0 = "Irrgang et al. 2013", 8.40

    def force(self, R, z):
        unit = 2.325e7
        r = np.sqrt(R * R + z * z)
        x = r / 2.562
        halo = spherical(R, z, G * 1018 * unit * x**2 / (1 + x) / r)
        parts = plummer(R, z, 409.5 * unit, .23), miyamoto(R, z, 2856.3 * unit, 4.22, .292), halo
        return sum(p[0] for p in parts), sum(p[1] for p in parts)


class GarciaSanchez:
    """Garcia-Sanchez et al. (2001): the potential used by Bailer-Jones."""
    name, R0 = "Garcia-Sanchez et al. 2001", 8.20

    def force(self, R, z):
        parts = miyamoto(R, z, 7.91e10, 3.55, .25), plummer(R, z, 1.40e10, .35), plummer(R, z, 6.98e11, 24.)
        return sum(p[0] for p in parts), sum(p[1] for p in parts)


class Bovy:
    """MWPotential2014 of Bovy (2015), scaled to 233 km/s at 8.178 kpc."""
    name, R0 = "Bovy 2015", 8.178

    def __init__(self, v0=233.):
        k, R = self.R0 / 8, self.R0
        self.a, self.b, self.rs, self.rc = 3 * k, .28 * k, 16 * k, 1.9 * k
        self.disc = .60 * v0**2 / (-R * miyamoto(R, 0., 1., self.a, self.b)[0])
        self.halo = .35 * v0**2 / self.nfw(R)
        self.bulge = .05 * v0**2 / self.cutoff(R)

    def nfw(self, r):
        x = r / self.rs
        return (np.log(1 + x) - x / (1 + x)) / x

    def cutoff(self, r):
        return gammainc(.6, (r / self.rc)**2) / r

    def force(self, R, z):
        r = np.sqrt(R * R + z * z)
        disc = miyamoto(R, z, self.disc, self.a, self.b)
        rest = spherical(R, z, self.halo * self.nfw(r) + self.bulge * self.cutoff(r))
        return disc[0] + rest[0], disc[1] + rest[1]


def closest_pass(parallax, pm_east, pm_north, velocity, potential=None, ra=RA, dec=DEC, t_end=-6., n=241):
    """Distance (pc), time (Myr) and relative speed (km/s) at the closest approach. Arrays allowed."""
    plx, pe, pn, rv = np.broadcast_arrays(*[np.atleast_1d(np.asarray(q, float)) for q in (parallax, pm_east, pm_north, velocity)])
    ca, sa, cd, sd = np.cos(np.radians(ra)), np.sin(np.radians(ra)), np.cos(np.radians(dec)), np.sin(np.radians(dec))
    out, east, north = np.array([cd * ca, cd * sa, sd]), np.array([-sa, ca, 0]), np.array([-sd * ca, -sd * sa, cd])
    pos = TO_GALACTIC @ (out[:, None] / plx)
    vel = TO_GALACTIC @ (out[:, None] * rv + KMS * (east[:, None] * pe + north[:, None] * pn) / plx)
    ts = np.linspace(0, t_end, n)
    if potential is None:
        rel = pos[:, :, None] + vel[:, :, None] * KPC_PER_MYR * ts
    else:
        R0 = potential.R0
        v0 = np.sqrt(-R0 * potential.force(R0, 0.)[0])
        sun = np.array([-R0, 0, SUN_HEIGHT, SUN_VELOCITY[0], v0 + SUN_VELOCITY[1], SUN_VELOCITY[2]])
        both = np.concatenate([sun[:, None], sun[:, None] + np.concatenate([pos, vel])], 1)
        m = both.shape[1]

        def rhs(_, y):
            x, yy, z, vx, vy, vz = y.reshape(6, m)
            R = np.hypot(x, yy)
            fR, fz = potential.force(R, z)
            return np.concatenate([vx, vy, vz, fR * x / R, fR * yy / R, fz]) * KPC_PER_MYR

        track = solve_ivp(rhs, (0, t_end), both.ravel(), method="DOP853", rtol=1e-11, atol=1e-13, t_eval=ts).y.reshape(6, m, n)
        rel = track[:3, 1:] - track[:3, :1]
    k = np.arange(len(plx))
    i = np.clip((rel**2).sum(0).argmin(1), 1, n - 2)
    speed = (rel[:, k, i + 1] - rel[:, k, i - 1]) / (ts[i + 1] - ts[i - 1])
    dt = -(rel[:, k, i] * speed).sum(0) / (speed**2).sum(0)
    near = rel[:, k, i] + speed * dt
    return 1e3 * np.sqrt((near**2).sum(0)), ts[i] + dt, np.sqrt((speed**2).sum(0)) / KPC_PER_MYR


def add_velocities(theta, linear, chi2=None, star=True, companion=True, seed=7):
    """Weigh the orbits by the measured velocities. This also decides which half of the orbit is nearer to us.

    Returns the resampled orbits and the velocity of the pair's centre of mass for each (km/s)."""
    share = theta[:, 7] / (theta[:, 6] + theta[:, 7])
    line, var, total = [], [], np.zeros(len(theta))
    for first, last, value, error in STAR_VELOCITIES:
        years = np.linspace(first, last, 6 if last > first else 1)
        _, vz = propagate(to_state(theta), theta[:, 6] + theta[:, 7], years - T0)
        line.append(value + share * vz.mean(1) * KMS)      # the centre of mass, seen from the star at that time
        var.append(error**2)
    line, weight = np.array(line), 1 / np.array(var)
    centre = (weight[:, None] * line).sum(0) / weight.sum()
    if star:
        total += (weight[:, None] * (line - centre)**2).sum(0)
    if companion:
        _, vz = propagate(to_state(theta), theta[:, 6] + theta[:, 7], np.array([COMPANION_VELOCITY[0] - T0]))
        total += ((vz[:, 0] * KMS - COMPANION_VELOCITY[1]) / COMPANION_VELOCITY[2])**2
    rng = np.random.default_rng(seed)
    probability = np.exp(-.5 * (total - total.min()))
    pick = rng.choice(len(theta), len(theta), p=probability / probability.sum())
    centre = rng.normal(centre[pick], np.hypot(1 / np.sqrt(weight.sum()), VELOCITY_SCALE_ERROR))
    return theta[pick], linear[pick], centre, (None if chi2 is None else chi2[pick])


def pass_of_samples(theta, linear, potential, centre=None, n=4000, seed=4):
    """Closest pass for n samples of the orbit, with the errors of velocity and parallax.

    centre: velocity of the centre of mass for each sample. If missing, only the velocity of Gaia DR3 is used."""
    rng = np.random.default_rng(seed)
    pick = rng.integers(0, len(theta), n)
    th, lin = theta[pick], linear[pick]
    if centre is None:
        rv = rng.normal(*VELOCITY_GAIA_ONLY, n) + th[:, 7] / (th[:, 6] + th[:, 7]) * th[:, 5] * KMS
    else:
        rv = centre[pick]
    plx = lin[:, 2] + .03 + rng.normal(0, .02, n)           # parallax zero point of Gaia
    return closest_pass(plx, lin[:, 3], lin[:, 4], rv, potential) + (rv,)


# ---------------------------------------------------------------- companion positions year by year, images only

def yearly_track(data, theta):
    """Companion position in eight time bins, allowing only the orbit's speed inside a bin."""
    state, mass, flux = to_state(theta), theta[:, 6] + theta[:, 7], LISTED_FLUX_RATIO
    rows = []
    edges = [2014.8, 2015.5, 2016.2, 2016.8, 2017.5, 2018.2, 2018.8, 2019.4, 2020.1]
    for lo, hi in zip(edges[:-1], edges[1:]):
        m = (data.it + T0 >= lo) & (data.it + T0 < hi)
        weight = data.a[m].max(1)
        mean = np.average(data.it[m], weights=weight)
        path = np.median(propagate(state, mass, np.array([mean - .3, mean, mean + .3]))[0][:, :, :2], 0) * PARALLAX
        slope = (path[2] - path[0]) / .6

        def cost(q):
            pos = q + slope * (data.it[m, None] - mean)
            x = ((pos[:, 0] * data.isin[m] + pos[:, 1] * data.icos[m]) - data.grid[0]) / (data.grid[1] - data.grid[0])
            a, b = lookup(data.a[m], x[None])[0], lookup(data.b[m], x[None])[0]
            return -(flux * b - .5 * flux**2 * a).sum()

        fit = minimize(cost, path[1], method="Nelder-Mead", options=dict(xatol=1e-3, fatol=1e-5)).x
        eye, h = np.eye(2), np.zeros((2, 2))
        for i in range(2):
            for j in range(2):
                h[i, j] = (cost(fit + eye[i] + eye[j]) - cost(fit + eye[i] - eye[j]) - cost(fit - eye[i] + eye[j]) + cost(fit - eye[i] - eye[j])) / 4
        cov = np.linalg.inv(h)
        rows.append([mean + T0, fit[0], fit[1], np.sqrt(cov[0, 0]), np.sqrt(cov[1, 1]), cov[0, 1], m.sum(), path[1][0], path[1][1]])
    return np.array(rows)


def listed_motions(data, theta, linear, n=1500):
    """The motion a single-star solution should return when it only sees the visits of each Gaia release."""
    pick = np.random.default_rng(6).permutation(len(theta))[:n]
    th, lin = theta[pick], linear[pick]
    mass = th[:, 6] + th[:, 7]
    pos, _ = propagate(to_state(th), mass, data.t)
    sep = (pos[:, :, 0] * data.sin + pos[:, :, 1] * data.cos) * PARALLAX
    pull = np.array([[np.interp(s, data.pull_grid, p) for s, p in zip(row, data.pull)] for row in sep])
    light = ((lin[:, 3:4] * data.sin + lin[:, 4:5] * data.cos) * data.t - (th[:, 7] / mass)[:, None] * sep
             + LISTED_FLUX_RATIO * lin[:, 5:6] * pull)
    out = {}
    for name, end in (("DR2", 2016.39), ("DR3", 2017.41), ("DR4", 2020.06)):
        m = data.t + T0 < end
        design = np.array([data.sin, data.cos, data.plx_factor, data.sin * data.t, data.cos * data.t]).T[m]
        weight = 1 / np.sqrt(data.err[m]**2 + .07**2)
        fit = np.linalg.lstsq(design * weight[:, None], (light[:, m] * weight).T, rcond=None)[0]
        out[name] = fit[3], fit[4]
    return out


# ---------------------------------------------------------------- the same fit with one ingredient changed

VARIANTS = {
    "without the 1991 position": dict(tycho_error=None),
    "without the mass prior": dict(mass_prior=None),
    "first half of the images only": dict(half=0),
    "second half of the images only": dict(half=1),
    "image errors doubled": dict(blur=2),
    "without the images": dict(images=False),
}


def variant(label):
    options, data = dict(VARIANTS[label]), Data()
    half, blur = options.pop("half", None), options.pop("blur", 1)
    data.a, data.b = data.a / blur**2, data.b / blur**2
    if half is not None:
        m = (data.it < 0) if half == 0 else (data.it >= 0)
        data.it, data.isin, data.icos, data.a, data.b = data.it[m], data.isin[m], data.icos[m], data.a[m], data.b[m]
    theta, linear, *_ = sample(Model(data, **options), walkers=96, steps=2000, burn=600)
    theta, linear, centre, _ = add_velocities(theta, linear)
    return label, pass_of_samples(theta, linear, Bovy(), centre, n=2000)[0], theta[:, 7]


def forced(job):
    images, motion, seed = job
    return images, motion, Model(Data(), images=images, fixed_motion=motion).best_fit(seeds=[seed])[0]


# ---------------------------------------------------------------- main

def middle(values, digits=2):
    lo, mid, hi = np.percentile(values, [15.87, 50, 84.13])
    return [round(float(q), digits) for q in (mid, lo, hi)]


def show(label, triple, unit=""):
    print(f"  {label:46s} {triple[0]:>10}  [{triple[1]} to {triple[2]}] {unit}")


def main(write):
    data = Data()
    model = Model(data)
    out = {}

    print("Orbit fit: Gaia images + Gaia positions + Tycho-2 position of 1991")
    theta, linear, chi2, rate, rhat = sample(model)
    # what the orbit says about the companion's velocity before any velocity is used
    _, vz = propagate(to_state(theta), theta[:, 6] + theta[:, 7], np.array([COMPANION_VELOCITY[0] - T0]))
    out["companion minus star in 2022.69, km/s, expected from the orbit (or the reverse)"] = middle(-np.abs(vz[:, 0]) * KMS, 1)
    raw = theta, linear
    theta, linear, centre, chi2 = add_velocities(theta, linear, chi2)
    state, mass = to_state(theta), theta[:, 6] + theta[:, 7]
    a, ecc, period, inc = elements(state, mass)
    print(f"  {len(theta)} samples, acceptance {rate:.2f}, largest Gelman-Rubin statistic {rhat[[0, 1, 3, 4, 6, 7, 8]].max():.3f}")
    ia, ib = model.image_part(state, mass)
    rows = [("companion east of the star, 2017.592", theta[:, 0], 2, "mas"), ("companion north of the star", theta[:, 1], 2, "mas"),
            ("its motion east", theta[:, 3], 2, "mas/yr"), ("its motion north", theta[:, 4], 2, "mas/yr"),
            ("flux ratio in the images", ib / ia + np.random.default_rng(2).normal(size=len(ia)) / np.sqrt(ia), 5, ""), ("companion mass", theta[:, 7], 3, "Suns"),
            ("semi-major axis", a, 2, "au"), ("eccentricity", ecc, 3, ""), ("period", period, 1, "yr"),
            ("true motion of the pair, east", linear[:, 3], 2, "mas/yr"), ("true motion of the pair, north", linear[:, 4], 2, "mas/yr"),
            ("parallax", linear[:, 2], 3, "mas"), ("extra noise per transit", np.exp(theta[:, 8]), 3, "mas"),
            ("inclination", inc, 1, "deg"), ("velocity of the pair along the line of sight", centre, 2, "km/s"),
            ("chi2 of the positions, 114 transits", chi2, 0, "")]
    for label, values, digits, unit in rows:
        out[label] = middle(values, digits)
        show(label, out[label], unit)

    print("Closest pass by the Sun")
    d, t, v, rv = pass_of_samples(theta, linear, Bovy(), centre)
    out["closest pass, pc"] = middle(d)
    out["closest pass, 95% range, pc"] = [round(float(q), 2) for q in np.percentile(d, [2.5, 97.5])]
    out["closest pass, 99.9% above, pc"] = round(float(np.percentile(d, .1)), 2)
    out["closest pass, light-years"] = middle(d * 3.26156, 1)
    out["closest pass, thousand au"] = middle(d * AU_PER_PC / 1e3, 0)
    out["time, Myr"] = middle(t)
    out["share of samples within 1 pc"] = float((d < 1).mean())
    for key in ("closest pass, pc", "closest pass, light-years", "closest pass, thousand au", "time, Myr"):
        show(key, out[key])
    print(f"  95% range {out['closest pass, 95% range, pc']} pc, 99.9% above {out['closest pass, 99.9% above, pc']} pc, "
          f"share within 1 pc {out['share of samples within 1 pc']}")
    for potential in (Irrgang(), GarciaSanchez(), None):
        name = potential.name if potential else "straight lines"
        out["closest pass, " + name] = middle(pass_of_samples(theta, linear, potential, centre, n=1500)[0])
        show("same in " + name, out["closest pass, " + name], "pc")
    for label, options in (("without the companion's own velocity", dict(companion=False)), ("without the star's velocities", dict(star=False))):
        th, lin, cen, _ = add_velocities(*raw, **options)
        out["closest pass, " + label] = middle(pass_of_samples(th, lin, Bovy(), cen, n=2000)[0])
        show(label, out["closest pass, " + label], "pc")
    old_way = pass_of_samples(*raw, Bovy())[0]     # as in the first version of this entry: either half of the orbit may be nearer
    out["closest pass, with only the velocity of Gaia DR3"] = middle(old_way) + [round(float(q), 2) for q in np.percentile(old_way, [2.5, 97.5])]
    show("with only the velocity of Gaia DR3", middle(old_way), "pc")

    print("Harvard plates, not used in the fit: offset from the straight line of Gaia DR3, mas")
    relative, _ = propagate(state, mass, PLATE_YEAR - T0)
    for j, side in enumerate(("east", "north")):
        place = linear[:, j] + linear[:, 3 + j] * (PLATE_YEAR[j] - T0) - (theta[:, 7] / mass - TYCHO_LIGHT_SHARE) * relative[:, j, j] * PARALLAX
        expected = middle(place - GAIA_DR3[1 + j] * (PLATE_YEAR[j] - GAIA_DR3[0]), 0)
        out[f"plates around {PLATE_YEAR[j]:.0f}, offset {side} expected from the orbit, mas"] = expected
        print(f"  {side}, {PLATE_YEAR[j]:.1f}: measured {PLATE_OFFSET[j]:.0f} +- {PLATE_ERROR[j]:.0f}, expected {expected}")

    print("Check of the tracer on the motion of the light alone")
    old = closest_pass(13.2118, .144, .010, 29.93, Irrgang(), 20.13165220666, 61.88252164550)
    new = closest_pass(13.239, -.417, -.210, 26.76, Bovy())
    out["tracer check, Gaia DR3 motion, pc and Myr"] = [round(float(old[0][0]), 4), round(float(old[1][0]), 2)]
    out["tracer check, Gaia DR4 motion, pc and Myr"] = [round(float(new[0][0]), 3), round(float(new[1][0]), 2)]
    print(f"  Gaia DR3 motion as listed: {old[0][0]:.4f} pc, {old[1][0]:.2f} Myr (Dybczynski et al. 2024 published 0.011 pc, 2.47 Myr)")
    print(f"  Gaia DR4 motion as listed: {new[0][0]:.3f} pc, {new[1][0]:.2f} Myr (Taylor 2026 published 0.62 pc)")

    print("Motion that each Gaia release should have listed for a single star (east, north, mas/yr)")
    listed = dict(DR2="+0.56 +0.01", DR3="+0.14 +0.01", DR4="-0.42 -0.21")
    for name, (east, north) in listed_motions(data, theta, linear).items():
        out[f"{name}: expected motion of the light, east"], out[f"{name}: expected motion of the light, north"] = middle(east), middle(north)
        print(f"  {name}: {middle(east)} {middle(north)}, listed {listed[name]}")

    with ProcessPoolExecutor(4) as pool:
        print("What if the pair really moved as slowly as its light seemed to in Gaia DR3? (companion mass free)")
        slow = (.144, .010)
        fits = list(pool.map(forced, [(i, m, k) for i in (True, False) for m in (None, slow) for k in range(8)]))
        for label, images in (("with the images", True), ("without the images", False)):
            free, held = [min(f[2] for f in fits if f[0] is images and f[1] == m) for m in (None, slow)]
            out["forced close pass, rise of -2 ln L, " + label] = round(2 * (held - free), 1)
            print(f"  {label}: the fit gets worse by {2 * (held - free):.1f} in -2 ln L")
        print("Same fit with one ingredient changed")
        for label, dist, masses in pool.map(variant, VARIANTS):
            low = round(float(np.percentile(dist, 2.5)), 2)
            out["closest pass, " + label] = middle(dist) + [low]
            show("closest pass, " + label, middle(dist), f"pc, 97.5% above {low}")
            if label == "without the mass prior":
                out["companion mass from the orbit alone"] = middle(masses)
                show("companion mass from the orbit alone", middle(masses), "Suns")

    print("Where to point an adaptive-optics camera")
    for year in (2025.0, 2027.0, 2030.0):
        pos, vz = propagate(state, mass, np.array([year - T0]))
        x, y = pos[:, 0, 0] * PARALLAX, pos[:, 0, 1] * PARALLAX
        out[f"{year:.0f}: separation, mas"] = middle(np.hypot(x, y), 0)
        out[f"{year:.0f}: position angle, deg"] = middle(np.degrees(np.arctan2(x, y)) % 360, 1)
        print(f"  {year:.1f}: {out[f'{year:.0f}: separation, mas']} mas at position angle {out[f'{year:.0f}: position angle, deg']} deg")

    track = yearly_track(data, theta)
    miss = track[:, 1:3] - track[:, 7:9]
    cov = np.array([[[r[3]**2, r[5]], [r[5], r[4]**2]] for r in track])
    out["yearly positions against the orbit, chi2 for 16 numbers"] = round(float(np.einsum("ni,nij,nj->", miss, np.linalg.inv(cov), miss)), 1)
    print("Companion year by year, images only: chi2 against the orbit", out["yearly positions against the orbit, chi2 for 16 numbers"], "for 16 numbers")
    for r in track:
        print(f"  {r[0]:.2f}  east {r[1]:7.1f} +- {r[3]:.1f}  north {r[2]:7.1f} +- {r[4]:.1f}   orbit {r[7]:7.1f} {r[8]:7.1f}")

    if write:
        json.dump(out, open(HERE / "results.json", "w"), indent=1)
        with open(HERE / "companion_track.csv", "w", newline="") as handle:
            table = csv.writer(handle)
            table.writerow(["year", "east_mas", "north_mas", "east_error", "north_error", "covariance", "n_transits", "orbit_east", "orbit_north"])
            table.writerows([[f"{q:.3f}" for q in r[:6]] + [int(r[6]), f"{r[7]:.2f}", f"{r[8]:.2f}"] for r in track])
        keep = np.random.default_rng(0).permutation(len(theta))[:1500]
        with open(HERE / "orbit_samples.csv", "w", newline="") as handle:
            table = csv.writer(handle)
            table.writerow(["x_mas", "y_mas", "z_au", "vx_mas_yr", "vy_mas_yr", "vz_au_yr", "mass_star", "mass_companion", "ln_noise",
                            "offset_east", "offset_north", "parallax", "pm_east", "pm_north", "pull_scale", "a_au", "eccentricity", "period_yr"])
            table.writerows([[f"{q:.5g}" for q in np.r_[theta[i], linear[i], a[i], ecc[i], period[i]]] for i in keep])
        print("wrote results.json, companion_track.csv and orbit_samples.csv")


if __name__ == "__main__":
    main("--write" in sys.argv[1:])
