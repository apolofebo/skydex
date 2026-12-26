"""The faint companion in Gaia's own images of HD 7977.

    python3 image_model.py DATA            learns the image shape, writes the three input tables of reproduce.py
    python3 image_model.py DATA --plant    plants companions into the comparison stars and recovers them

DATA is the folder filled by fetch.py. Takes a few minutes and about 6 GB of memory. Needs numpy, scipy,
numba and astropy. New tables go to DATA/out, so the published ones in this folder stay as they are.

What it does. At every visit Gaia keeps a window of 18 x 12 pixels around a bright star on eight CCD strips.
Summed across the scan, a window is a profile of 18 samples about 59 mas apart. We model it as

    window = flux * [ L(u) + f * C(u - w) ],      u = along-scan offset from the star,

where L is the star's line-spread function, C the companion's (redder) one, f the flux ratio and w the
companion's offset along the scan. Flux, position and a small blur are free in every window. L starts from the
empirical library of Marquart (2026) and gets corrections learned from single stars which Gaia saw within
2.6 degrees of HD 7977, mostly in the same scans. What the corrections miss is described by two random
terms, one per window and one shared by all windows of a visit, with covariances measured on stars that
were left out of the training. The result is, for every visit, the log-likelihood gain of a companion

    ln L = f * b(w) - f^2 * a(w) / 2.
"""
import csv
import glob
import gzip
import os
import pathlib
import pickle
import sys
from types import SimpleNamespace

import numpy as np
from astropy.io import fits
from numba import njit, prange
from scipy.interpolate import BSpline
from scipy.optimize import minimize

csv.field_size_limit(10**9)
HERE = pathlib.Path(__file__).resolve().parent
T0 = 2017.592
STAR, STAR_COLOUR = "510911618569239040", 0.7642
COMPANION_COLOUR = 2.3               # BP-RP; the images prefer this over the star's own colour
OFFSETS = np.arange(-420, 421, 4.0)  # companion offsets w along the scan, mas
FIELDS = ("x", "profile", "year", "angle", "fov", "row", "strip", "gate", "visit", "colour", "mag", "star")


# ---------------------------------------------------------------- windows

def numbers(text):
    text = text.strip().strip("()")
    return np.array([np.nan if q.strip() in ("", "NaN", "null") else float(q) for q in text.split(",")]) if text else np.array([])


def revolution(visit):
    return 204800 * ((visit >> 17) & 0x3FFFFFFFFFF) / 21600e9


def calendar_year(visit):
    return 2010.0 + (1666.4375 + (revolution(visit) - 1078.3795) / 4) / 365.25


def gate_group(gate):
    """Exposure setting of the window; the rare short settings are merged."""
    return 4 if 0 < gate <= 5 else 7 if gate in (6, 7) else int(gate)


def read_windows(path, colour, mag, star=0):
    """All usable windows of one star from a Gaia DR4 EPOCH_IMAGE table."""
    rows = {k: [] for k in FIELDS}
    with (gzip.open if str(path).endswith(".gz") else open)(path, "rt") as handle:
        for r in csv.DictReader(handle):
            visit = int(r["transit_id"])
            if revolution(visit) < 1317:                  # before the first decontamination of the mirrors
                continue
            n_al, n_ac = numbers(r["n_samp_al"]).astype(int), numbers(r["n_samp_ac"]).astype(int)
            start, size = numbers(r["sample_pos_al"]), numbers(r["sample_size_al"])
            angle, gate, samples = numbers(r["scan_pos_angle"]), numbers(r["gates"]), numbers(r["af19_samples"])
            k = 0
            for i in range(1, 10):
                n = n_al[i] * n_ac[i]
                if n <= 0:
                    continue
                window = samples[k:k + n]
                k += n
                if i < 2 or len(window) < n or n_al[i] != 18 or n_ac[i] != 12 or not np.isfinite(start[i]) or gate[i] >= 64:
                    continue
                profile = window.reshape(18, 12).sum(1)
                if not np.isfinite(profile).all() or not 3 <= profile.argmax() <= 14 or profile.max() <= 0:
                    continue
                for key, value in zip(FIELDS, (start[i] + size[i] * np.arange(18), profile, calendar_year(visit), np.radians(angle[i]),
                                               1 + ((visit >> 15) & 3), int(r["ccd_row"]), i, gate_group(int(gate[i])), visit, colour, mag, star)):
                    rows[key].append(value)
    out = SimpleNamespace(**{k: np.array(v) for k, v in rows.items()})
    out.n = len(out.x)
    return out


def take(windows, index):
    out = SimpleNamespace(**{k: getattr(windows, k)[index] for k in vars(windows) if k != "n"})
    out.n = len(out.x)
    return out


def join(parts):
    out = SimpleNamespace(**{k: np.concatenate([getattr(p, k) for p in parts]) for k in FIELDS})
    out.n = len(out.x)
    return out


def by_visit(windows):
    """Sort by visit and return the first window of every visit."""
    windows = take(windows, np.lexsort((windows.strip, windows.visit, windows.star)))
    new = (np.diff(windows.visit) != 0) | (np.diff(windows.star) != 0)
    return windows, np.r_[0, np.where(new)[0] + 1, windows.n]


# ---------------------------------------------------------------- published line-spread functions

class Library:
    """Marquart (2026): one mean profile per field of view, CCD row and strip, plus gate, time and colour terms."""

    def __init__(self, path):
        with fits.open(path) as h:
            head = h[0].header
            self.grid = h["X"].data.astype(float)
            self.g0, self.step = self.grid[0], self.grid[1] - self.grid[0]
            self.noise = head["NOISE_A"], head["NOISE_B"], head["SIGMA0"]
            self.colour_zero, self.colour_min, self.colour_max = head["COL_C0"], head["COL_MIN"] - head["COL_CLIP"], head["COL_MAX"] + head["COL_CLIP"]
            self.edges = [head[f"YEDGE{i}"] for i in range(head["NYEDGE"])]
            self.base, self.terms = {}, {}
            for r in h["BASE"].data:
                kind = str(r["KIND"]).strip()
                key = (int(r["FOV"]), int(r["ROW"]), int(r["STRIP"])) if kind == "ccd" else (int(r["STRIP"]),) if kind == "strip" else ()
                self.base[key] = r["PROFILE"].astype(float)
            for r in h["CORR"].data:
                self.terms[str(r["KIND"]).strip(), str(r["ID"]).strip()] = r["PROFILE"].astype(float)

    def profiles(self, w, colour=None):
        """One profile per window, for the star's colour or another one."""
        colours = w.colour if colour is None else np.full(w.n, colour)
        epoch, made, out = np.digitize(w.year, self.edges), {}, np.empty((w.n, len(self.grid)))
        for i in range(w.n):
            key = (int(w.fov[i]), int(w.row[i]), int(w.strip[i]), int(w.gate[i]), int(epoch[i]), float(colours[i]))
            if key not in made:
                p = self.base.get(key[:3], self.base.get((key[2],), self.base.get(())))
                p = p + self.terms.get(("gate", str(key[3])), 0) + self.terms.get(("time", str(key[4])), 0)
                shift = np.clip(key[5], self.colour_min, self.colour_max) - self.colour_zero
                made[key] = p + shift * self.terms[("colour", "D")]
            out[i] = made[key]
        return out


@njit(cache=True)
def look(table, u, g0, step):
    x = (u - g0) / step
    if x < 0 or x >= len(table) - 1:
        return 0.0
    i = int(x)
    return table[i] * (1 - (x - i)) + table[i + 1] * (x - i)


@njit(parallel=True, cache=True)
def look_all(tables, u, g0, step):
    out = np.empty(u.shape)
    for k in prange(u.shape[0]):
        for j in range(u.shape[1]):
            out[k, j] = look(tables[k], u[k, j], g0, step)
    return out


@njit(parallel=True, cache=True)
def fit_single(tables, x, profile, weight, start, g0, step, rounds, resid, flux, place):
    """Fit one star to every window: flux (linear) and position (Gauss-Newton)."""
    n, ns = profile.shape
    for k in prange(n):
        c, m, d, f = start[k], np.empty(ns), np.empty(ns), 0.0
        for it in range(rounds + 1):
            smm = smp = smd = sdd = srd = srm = 0.0
            for j in range(ns):
                m[j] = look(tables[k], x[k, j] - c, g0, step)
                smm += m[j]**2 * weight[k, j]
                smp += m[j] * profile[k, j] * weight[k, j]
            f = smp / smm
            if it == rounds:
                break
            for j in range(ns):
                d[j] = (look(tables[k], x[k, j] - c + 1, g0, step) - look(tables[k], x[k, j] - c - 1, g0, step)) / 2
                r = profile[k, j] - f * m[j]
                smd += m[j] * d[j] * weight[k, j]
                sdd += d[j]**2 * weight[k, j]
                srd += r * d[j] * weight[k, j]
                srm += r * m[j] * weight[k, j]
            c -= min(15.0, max(-15.0, (srd - srm * smd / smm) / (f * (sdd - smd**2 / smm))))
        flux[k], place[k] = f, c
        for j in range(ns):
            resid[k, j] = profile[k, j] - f * m[j]


def first_guess(x, profile):
    j, k = profile.argmax(1), np.arange(len(x))
    y = np.log(np.clip(np.array([profile[k, j - 1], profile[k, j], profile[k, j + 1]]), 1, None))
    return x[k, j] + 0.5 * (y[0] - y[2]) / (y[0] - 2 * y[1] + y[2]) * (x[k, 1] - x[k, 0])


# ---------------------------------------------------------------- learned corrections: cubic splines in u

KNOTS = np.arange(-600, 601, 40.0)
SPLINE = np.r_[KNOTS[0] - 40 * np.arange(3, 0, -1), KNOTS, KNOTS[-1] + 40 * np.arange(1, 4)]
NB = len(SPLINE) - 4
CENTRES = np.array([SPLINE[i + 1:i + 4].mean() for i in range(NB)])
# typical size of the corrections, in units of the star's flux: largest in the core
SIZE = 1e-3 * (0.35 + 6 * np.exp(-0.5 * (CENTRES / 110)**2) + 1.2 * np.exp(-0.5 * (CENTRES / 260)**2))
# scatter between windows used to weight the training
SCATTER = (np.array([-600, -420, -300, -220, -140, -100, 0, 100, 140, 220, 300, 420, 600.]),
           1e-3 * np.array([.12, .12, .2, .36, 1.1, 1.1, .8, 1.1, .95, .36, .2, .12, .12]))


def splines(u):
    u = np.clip(u, KNOTS[0], KNOTS[-1] - 1e-6)
    return BSpline.design_matrix(u.ravel(), SPLINE, 3).toarray().reshape(u.shape + (NB,))


ones = lambda w: np.ones(w.n)
COMPONENTS = [  # name, groups that share one correction, covariate, allowed size
    ("detector", lambda w: (w.fov, w.row, w.strip), ones, 1.0),
    ("gate", lambda w: (w.fov, w.strip, w.gate), ones, 0.5),
    ("colour", lambda w: (w.fov, w.strip), lambda w: (w.colour - 0.7) / 0.25, 0.5),
    ("colour squared", lambda w: (w.fov,), lambda w: ((w.colour - 0.7) / 0.25)**2 - 1, 0.3),
    ("strip and date", lambda w: (w.fov, w.strip, w.date), ones, 0.5),
    ("row and date", lambda w: (w.fov, w.row, w.date), ones, 0.5),
    ("detector and date", lambda w: (w.fov, w.row, w.strip, w.date), ones, 0.25),
]


def date_edges(years):
    """Visits less than three days apart belong to the same date."""
    s = np.unique(years)
    return np.r_[s[0] - 1e-4, [(a + b) / 2 for a, b in zip(s[:-1], s[1:]) if b - a > 3 / 365.25]]


def prepare(w, lib, chunk=8000):
    """Single-star fit with the published profile: residuals, nuisance shapes and spline values of every window."""
    out = {k: [] for k in ("u", "y", "nuisance", "basis", "photon", "flux", "place")}
    for i in range(0, w.n, chunk):
        part = take(w, slice(i, i + chunk))
        table, total = lib.profiles(part), part.profile.sum(1, keepdims=True)
        na, nb, s0 = lib.noise
        var = np.clip(part.profile, 1, None) + (na * part.profile)**2 + (nb * total)**2 + s0**2
        resid, flux, place = np.empty(part.profile.shape), np.empty(part.n), np.empty(part.n)
        fit_single(table, part.x, part.profile, 1 / var, first_guess(part.x, part.profile), lib.g0, lib.step, 8, resid, flux, place)
        u = part.x - place[:, None]
        slope = np.gradient(table, lib.step, axis=1)
        shapes = [look_all(q, u, lib.g0, lib.step) * s for q, s in ((table, 1), (slope, 1e2), (np.gradient(slope, lib.step, axis=1), 1e4))]
        for key, value in (("u", u), ("y", resid / flux[:, None]), ("nuisance", np.stack(shapes, 2)), ("basis", splines(u).astype("f4")),
                           ("photon", np.sqrt(np.clip(part.profile, 1, None) + 400 + (3e-5 * total)**2) / flux[:, None]), ("flux", flux), ("place", place)):
            out[key].append(value)
    return SimpleNamespace(**{k: np.concatenate(v) for k, v in out.items()})


@njit(parallel=True, cache=True)
def project(basis, nuisance, weight, y, gram, proj, power):
    """Remove flux, position and blur from every window; then gram = B'B, proj = B'y, power = y'y."""
    n, m, nb = basis.shape
    q = nuisance.shape[2]
    for k in prange(n):
        shapes, b, z = np.empty((m, q)), np.empty((m, nb)), np.empty(m)
        for j in range(m):
            z[j] = y[k, j] * weight[k, j]
            for i in range(q):
                shapes[j, i] = nuisance[k, j, i] * weight[k, j]
            for i in range(nb):
                b[j, i] = basis[k, j, i] * weight[k, j]
        ortho = np.ascontiguousarray(np.linalg.qr(shapes)[0])
        b = b - ortho @ (np.ascontiguousarray(ortho.T) @ b)
        z = z - ortho @ (np.ascontiguousarray(ortho.T) @ z)
        gram[k] = (b.T @ b).astype(np.float32)
        proj[k] = b.T @ z
        power[k] = z @ z


@njit(parallel=True, cache=True)
def update(gram, proj, total, z, order, start, coef, ridge, use):
    """Refit one component, group by group, with all others held fixed."""
    nb = proj.shape[1]
    for g in prange(len(start) - 1):
        left, right = ridge.copy(), np.zeros(nb)
        for k in order[start[g]:start[g + 1]]:
            if use[k]:
                for a in range(nb):
                    r = proj[k, a]
                    for b in range(nb):
                        r -= gram[k, a, b] * (total[k, b] - z[k] * coef[g, b])
                        left[a, b] += z[k]**2 * gram[k, a, b]
                    right[a] += z[k] * r
        new = np.linalg.solve(left, right)
        for k in order[start[g]:start[g + 1]]:
            for a in range(nb):
                total[k, a] += z[k] * (new[a] - coef[g, a])
        coef[g] = new


class Corrections:
    def fit(self, w, gram, proj, power, use, rounds=12):
        """Backfitting with ridge penalties; the second pass drops windows that fit badly."""
        chi2 = power
        for _ in range(2):
            good = use & (chi2 < 6 * np.median(chi2[use]))
            self.index, self.coef, setup = [], [], []
            for name, groups, covariate, size in COMPONENTS:
                keys = np.array(groups(w)).T
                unique, number = np.unique(keys, axis=0, return_inverse=True)
                number = number.ravel()
                self.index.append({tuple(u): i for i, u in enumerate(unique.tolist())})
                self.coef.append(np.zeros((len(unique), NB)))
                order = np.argsort(number, kind="stable")
                setup.append((order, np.searchsorted(number[order], np.arange(len(unique) + 1)), covariate(w).astype(float), np.diag(1 / (size * SIZE)**2)))
            total = np.zeros((w.n, NB))
            for _ in range(rounds):
                change = 0
                for coef, (order, start, z, ridge) in zip(self.coef, setup):
                    before = coef.copy()
                    update(gram, proj, total, z, order, start, coef, ridge, good)
                    change = max(change, np.abs(coef - before).max())
                if change < 2e-6:
                    break
            chi2 = power - 2 * (total * proj).sum(1) + np.einsum("ka,kab,kb->k", total, gram, total, optimize=True)
        return total, chi2

    def predict(self, w):
        total = np.zeros((w.n, NB))
        for (name, groups, covariate, size), index, coef in zip(COMPONENTS, self.index, self.coef):
            number = np.array([index.get(tuple(k), -1) for k in np.array(groups(w)).T.tolist()])
            known = number >= 0
            total[known] += (covariate(w)[:, None] * coef[number])[known]
        return total


# ---------------------------------------------------------------- what the corrections miss: random terms per window and per visit

@njit(parallel=True, cache=True)
def moments(gram, proj, start, window_inv, visit_inv, sum_window, sum_visit):
    """Expectation step: posterior second moments of the two random terms, summed over visits."""
    nb, threads = proj.shape[1], 8
    sw, sv = np.zeros((threads, nb, nb)), np.zeros((threads, nb, nb))
    for th in prange(threads):
        for t in range(th, len(start) - 1, threads):
            first, m = start[t], start[t + 1] - start[t]
            info, vec = np.zeros((nb, nb)), np.zeros(nb)
            inv, gain, mean = np.empty((m, nb, nb)), np.empty((m, nb, nb)), np.empty((m, nb))
            for i in range(m):
                g = gram[first + i].astype(np.float64)
                inv[i] = np.linalg.inv(window_inv + g)
                gain[i] = inv[i] @ g
                mean[i] = inv[i] @ proj[first + i]
                info += g - g @ gain[i]
                vec += proj[first + i] - g @ mean[i]
            post = np.linalg.inv(visit_inv + info)
            shared = post @ vec
            sv[th] += post + np.outer(shared, shared)
            for i in range(m):
                own = mean[i] - gain[i] @ shared
                sw[th] += inv[i] + gain[i] @ post @ gain[i].T + np.outer(own, own)
    sum_window[:], sum_visit[:] = sw.sum(0), sv.sum(0)


def covariances(gram, proj, start, rounds=100):
    window, visit, floor = np.diag((0.7 * SIZE)**2), np.diag((0.35 * SIZE)**2), np.diag((0.02 * SIZE)**2)
    for _ in range(rounds):
        sw, sv = np.zeros((NB, NB)), np.zeros((NB, NB))
        moments(gram, proj, start, np.linalg.inv(window + floor), np.linalg.inv(visit + floor), sw, sv)
        window, visit = (sw + sw.T) / 2 / start[-1], (sv + sv.T) / 2 / (len(start) - 1)
    return window + floor, visit + floor


@njit(parallel=True, cache=True)
def gain_tables(u, y, photon, nuisance, basis, companion, g0, step, start, window_inv, visit_inv, offsets, out_a, out_b, out_y):
    """a(w), b(w) and the chi2 without companion for every visit, with all nuisances projected or integrated out."""
    nb, nw, ns = basis.shape[2], len(offsets), u.shape[1]
    for t in prange(len(start) - 1):
        info, vec, cross = np.zeros((nb, nb)), np.zeros(nb), np.zeros((nb, nw))
        a, b, chi = np.zeros(nw), np.zeros(nw), 0.0
        for k in range(start[t], start[t + 1]):
            s = np.empty((ns, nw))
            shapes, bas, z = np.empty((ns, nuisance.shape[2])), np.empty((ns, nb)), np.empty(ns)
            for j in range(ns):
                z[j] = y[k, j] / photon[k, j]
                shapes[j] = nuisance[k, j] / photon[k, j]
                bas[j] = basis[k, j] / photon[k, j]
                for i in range(nw):
                    s[j, i] = look(companion[k], u[k, j] - offsets[i], g0, step) / photon[k, j]
            ortho = np.ascontiguousarray(np.linalg.qr(shapes)[0])
            bas, z, s = bas - ortho @ (np.ascontiguousarray(ortho.T) @ bas), z - ortho @ (np.ascontiguousarray(ortho.T) @ z), s - ortho @ (np.ascontiguousarray(ortho.T) @ s)
            g, h, c = bas.T @ bas, bas.T @ z, bas.T @ s
            inv = np.linalg.inv(window_inv + g)
            info += g - g @ (inv @ g)
            vec += h - g @ (inv @ h)
            cross += c - g @ (inv @ c)
            chi += z @ z - h @ (inv @ h)
            ic, ih = inv @ c, inv @ h
            for i in range(nw):
                a[i] += (s[:, i]**2).sum() - (c[:, i] * ic[:, i]).sum()
                b[i] += (s[:, i] * z).sum() - (c[:, i] * ih).sum()
        post = np.linalg.inv(visit_inv + info)
        pv, pc = post @ vec, post @ cross
        for i in range(nw):
            out_a[t, i] = a[i] - (cross[:, i] * pc[:, i]).sum()
            out_b[t, i] = b[i] - (cross[:, i] * pv).sum()
        out_y[t] = chi - vec @ pv


# ---------------------------------------------------------------- one star, one companion

class Trained:
    """Everything learned from the comparison stars."""

    def __init__(self, folder):
        self.lib = Library(folder / "gaia_dr4_empirical_lsf_bright.fits")
        with open(HERE / "reference_stars.csv", newline="") as handle:
            self.stars = list(csv.DictReader(handle))
        parts = []
        for i, s in enumerate(self.stars):
            cache = folder / f"windows_{s['source_id']}.pkl"
            if not cache.exists():
                pickle.dump(read_windows(folder / f"images_{s['source_id']}.csv.gz", float(s["bp_rp"]), float(s["g_mag"])), open(cache, "wb"))
            part = pickle.load(open(cache, "rb"))
            part.star = np.full(part.n, i)
            parts.append(take(part, np.isin(part.gate, (4, 7, 8, 9, 10)) & (part.profile.sum(1) > 1000)))
        w = self.windows = join(parts)
        self.edges = date_edges(w.year)
        w.date = np.digitize(w.year, self.edges)
        self.fold = np.random.default_rng(3).permutation(len(self.stars)) % 5
        print(len(self.stars), "comparison stars,", w.n, "windows", flush=True)
        d = prepare(w, self.lib)
        gram, proj, power = np.empty((w.n, NB, NB), "f4"), np.empty((w.n, NB)), np.empty(w.n)
        project(d.basis, d.nuisance, 1 / np.sqrt(d.photon**2 + np.interp(d.u, *SCATTER)**2), d.y, gram, proj, power)
        self.models, left, chi2, where = [], np.empty_like(d.y), np.empty(w.n), self.fold[w.star]
        for k in range(6):                                   # five folds, then all stars together
            model = Corrections()
            total, chi = model.fit(w, gram, proj, power, where != k)
            self.models.append(model)
            if k < 5:
                m = where == k
                left[m], chi2[m] = d.y[m] - np.einsum("kja,ka->kj", d.basis[m], total[m]), chi[m]
        print("training done", flush=True)
        # random terms: held-out residuals of stars like HD 7977 (same exposure settings, similar brightness)
        like = np.isin(w.gate, (4, 7, 8)) & (chi2 < 5 * np.median(chi2)) & (w.mag > 7.9) & (w.mag < 9.75)
        index = np.where(like)[0]
        index = index[np.lexsort((w.strip[index], w.visit[index], w.star[index]))]
        start = np.r_[0, np.where((np.diff(w.visit[index]) != 0) | (np.diff(w.star[index]) != 0))[0] + 1, len(index)]
        chosen = np.random.default_rng(5).permutation(len(start) - 1)[:1500]
        rows = np.concatenate([index[start[t]:start[t + 1]] for t in chosen])
        start = np.r_[0, np.cumsum([start[t + 1] - start[t] for t in chosen])]
        gram, proj, power = np.empty((len(rows), NB, NB), "f4"), np.empty((len(rows), NB)), np.empty(len(rows))
        project(d.basis[rows], d.nuisance[rows], 1 / d.photon[rows], left[rows], gram, proj, power)
        self.window_cov, self.visit_cov = covariances(gram, proj, start)
        print("random terms done", flush=True)


def companion_tables(w, start, trained, model, colour=COMPANION_COLOUR):
    """Log-likelihood tables of a companion for the windows of one star."""
    w.date = np.digitize(w.year, trained.edges)
    lib, d, total = trained.lib, prepare(w, trained.lib), model.predict(w)
    on_grid = total @ splines(np.clip(lib.grid, -599, 599)).T
    # The learned correction (on_grid) belongs to the bright star only: it is known up to a change of brightness and
    # blur, which the star's own fit absorbs but a companion cannot. Adding it here made the companion 15% too faint.
    companion = lib.profiles(w, colour)
    n = len(start) - 1
    a, b, chi = np.empty((n, len(OFFSETS))), np.empty((n, len(OFFSETS))), np.empty(n)
    y = d.y - np.einsum("kja,ka->kj", d.basis, total)
    # The bright star as it is in each window: with the brightness and blur that its own fit gives to the correction.
    # The pull of the companion's light on Gaia's position depends on this shape.
    star = lib.profiles(w)
    scaled = d.nuisance / d.photon[:, :, None]
    fitted = np.linalg.solve(np.einsum("kja,kjb->kab", scaled, scaled), np.einsum("kja,kj->ka", scaled, y / d.photon)[:, :, None])[:, :, 0]
    blur = np.gradient(np.gradient(star, lib.step, axis=1), lib.step, axis=1) * 1e4
    star = star * (1 + fitted[:, :1]) + on_grid + fitted[:, 2:3] * blur
    gain_tables(d.u, y, d.photon, d.nuisance, d.basis.astype(float), companion, lib.g0, lib.step, start,
                np.linalg.inv(trained.window_cov), np.linalg.inv(trained.visit_cov), OFFSETS, a, b, chi)
    first = start[:-1]
    sin = np.array([np.sin(w.angle[s:e]).mean() for s, e in zip(start[:-1], start[1:])])
    cos = np.array([np.cos(w.angle[s:e]).mean() for s, e in zip(start[:-1], start[1:])])
    return SimpleNamespace(a=a, b=b, chi=chi, year=w.year[first], visit=w.visit[first], sin=sin, cos=cos, size=np.diff(start), d=d,
                           companion=companion, star=star)


def at_offset(table, w):
    x = (np.clip(w, OFFSETS[0], OFFSETS[-1] - 1e-6) - OFFSETS[0]) / (OFFSETS[1] - OFFSETS[0])
    i, k = np.clip(x.astype(int), 1, len(OFFSETS) - 3), np.arange(len(w))
    f, (p0, p1, p2, p3) = x - i, (table[k, i + j] for j in (-1, 0, 1, 2))
    return p1 + 0.5 * f * (p2 - p0 + f * (2 * p0 - 5 * p1 + 4 * p2 - p3 + f * (3 * (p1 - p2) + p3 - p0)))


def path(q, year, sin, cos):
    """Offset along the scan of a companion with position, motion, flux ratio (and acceleration) q."""
    t = year - T0
    east, north = q[0] + q[2] * t, q[1] + q[3] * t
    if len(q) > 5:
        east, north = east + q[5] * t**2 / 2, north + q[6] * t**2 / 2
    return east * sin + north * cos


def fit_companion(tab, start, weight=1.0):
    """Best position, motion, flux ratio (and acceleration) with formal errors."""
    scale = np.array([2, 2, .5, .5, 2e-4, .2, .2])[:len(start)]
    start = np.array(start, float)

    def cost(z):
        q = start + z * scale
        w = path(q, tab.year, tab.sin, tab.cos)
        return -((q[4] * at_offset(tab.b, w) - q[4]**2 * at_offset(tab.a, w) / 2) * weight).sum()

    z = minimize(cost, np.zeros(len(start)), method="BFGS", options=dict(gtol=1e-4)).x
    z = minimize(cost, z, method="Nelder-Mead", options=dict(xatol=1e-4, fatol=1e-5, maxiter=4000)).x
    eye, h = 0.2 * np.eye(len(z)), np.empty((len(z), len(z)))
    for i in range(len(z)):
        for j in range(len(z)):
            h[i, j] = (cost(z + eye[i] + eye[j]) - cost(z + eye[i] - eye[j]) - cost(z - eye[i] + eye[j]) + cost(z - eye[i] - eye[j])) / 0.16
    return start + z * scale, np.sqrt(np.diag(np.linalg.inv(h))) * scale


def pull_table(w, start, tab, lib, grid, share=0.0146):
    """How far a companion drags the position that a single-star fit returns, per unit flux ratio (visit means)."""
    d, out = tab.d, np.empty((w.n, len(grid)))
    g0, step = lib.g0, lib.step
    clean = look_all(tab.star, d.u, g0, step)
    weight = 1 / (np.clip(d.flux[:, None] * clean, 0, None) + 100)
    for i, s in enumerate(grid):
        both = d.flux[:, None] * (clean + share * look_all(tab.companion, d.u - s, g0, step))
        resid, flux, place = np.empty(both.shape), np.empty(w.n), np.empty(w.n)
        fit_single(tab.star, w.x, both, weight, d.place.copy(), g0, step, 10, resid, flux, place)
        out[:, i] = (place - d.place) / share
    return np.array([out[s:e].mean(0) for s, e in zip(start[:-1], start[1:])]), out.mean(0)


def gaia_positions(path_):
    """Visit means of Gaia's own positions along the scan (strips AF3 to AF9 of the DR4 epoch astrometry)."""
    rows = {}
    for r in csv.DictReader(open(path_)):
        if "" in (r["obs_time_bary_corr"], r["centroid_pos_al"], r["parallax_factor_al"]):
            continue
        t, c, angle = numbers(r["obs_time_tcb"]), numbers(r["centroid_pos_al"]), numbers(r["scan_pos_angle"])
        for j in range(2, len(c)):
            if np.isfinite(c[j]):
                year = (t[j] + float(r["obs_time_bary_corr"])) / 1e9 / 86400 / 365.25 + 2010
                rows.setdefault(int(r["transit_id"]), []).append((year, c[j], np.radians(angle[j]), float(r["parallax_factor_al"])))
    out = []
    for visit in sorted(rows):
        m = np.array(rows[visit])
        if len(m) < 4:
            continue
        mid = np.median(m[:, 1])
        m = m[np.abs(m[:, 1] - mid) < 5 * max(1.4826 * np.median(np.abs(m[:, 1] - mid)), 0.05)]
        error = max(m[:, 1].std(ddof=1) / np.sqrt(len(m)), 0.03)
        out.append((visit, m[:, 0].mean(), np.degrees(m[:, 2].mean()) % 360, m[:, 1].mean(), error, m[:, 3].mean()))
    return out


# ---------------------------------------------------------------- the two jobs

def write(path_, head, rows):
    with open(path_, "w", newline="") as handle:
        table = csv.writer(handle)
        table.writerow(head)
        table.writerows(rows)


def analyse(folder, trained):
    out = folder / "out"
    out.mkdir(exist_ok=True)
    w, start = by_visit(read_windows(folder / f"images_{STAR}.csv.gz", STAR_COLOUR, 8.9))
    tab = companion_tables(w, start, trained, trained.models[5])
    q, weight = [-199.7, -122, -6.6, .7, .0124, 1.4, 1.3], np.ones(len(tab.year))
    for _ in range(4):                       # visits that fit badly even with the companion count less
        q, error = fit_companion(tab, q, weight)
        o = path(q, tab.year, tab.sin, tab.cos)
        weight = 1 / np.maximum((tab.chi - 2 * q[4] * at_offset(tab.b, o) + q[4]**2 * at_offset(tab.a, o)) / (15 * tab.size), 1)
    names = ("east, mas", "north, mas", "motion east, mas/yr", "motion north, mas/yr", "flux ratio", "acceleration east", "acceleration north")
    print("companion of HD 7977 at", T0, "(formal errors)")
    for name, value, e in zip(names, q, error):
        print(f"  {name:24s} {value:10.4f} +- {e:.4f}")
    angle = np.degrees(np.arctan2(tab.sin, tab.cos)) % 360
    for name, table in (("a", tab.a), ("b", tab.b)):
        write(out / f"image_likelihood_{name}.csv", ["year", "scan_angle_deg", "n_windows", "weight"] + [f"{int(s)}" for s in OFFSETS],
              [[f"{tab.year[i]:.6f}", f"{angle[i]:.4f}", tab.size[i], f"{weight[i]:.4f}"] + [f"{v:.5g}" for v in table[i]] for i in range(len(angle))])
    grid = np.arange(-300, 301, 20.)
    pulls, mean = pull_table(w, start, tab, trained.lib, grid)
    known = dict(zip(tab.visit.tolist(), pulls))
    write(out / "gaia_positions.csv", ["year", "scan_angle_deg", "position_along_scan_mas", "error_mas", "parallax_factor"] + [f"pull_at_{int(s)}_mas" for s in grid],
          [[f"{t:.6f}", f"{ang:.4f}", f"{pos:.4f}", f"{e:.4f}", f"{pf:.5f}"] + [f"{v:.4g}" for v in known.get(visit, mean)]
           for visit, t, ang, pos, e, pf in gaia_positions(folder / f"positions_{STAR}.csv")])
    print("tables written to", out)


def plant(folder, trained, flux_ratio=0.0146):
    """Plant three companions like HD 7977's in every comparison star, analysed with a model that never saw that star."""
    rows = []
    for i, s in enumerate(trained.stars):
        w = take(trained.windows, trained.windows.star == i)
        if w.n < 200:
            continue
        w, start = by_visit(w)
        model, rng = trained.models[trained.fold[i]], np.random.default_rng(100 + i)
        tab, clean = companion_tables(w, start, trained, model), w.profile
        o = path((-198.5, -120.2, -6.7, .9, 0), tab.year, tab.sin, tab.cos)
        empty = at_offset(tab.b, o).sum() / at_offset(tab.a, o).sum()
        for j in range(3):
            turn = 0 if j == 0 else rng.uniform(0, 2 * np.pi)
            truth = np.array([-198.5 * np.cos(turn) + 120.2 * np.sin(turn), -198.5 * np.sin(turn) - 120.2 * np.cos(turn),
                              rng.uniform(-9, 9), rng.uniform(-9, 9), flux_ratio])
            shift = path(truth, w.year, np.sin(w.angle), np.cos(w.angle))
            extra = flux_ratio * tab.d.flux[:, None] * look_all(tab.companion, tab.d.u - shift[:, None], trained.lib.g0, trained.lib.step)
            w.profile = clean + extra + rng.normal(size=extra.shape) * np.sqrt(np.clip(extra, 0, None))
            found, error = fit_companion(companion_tables(w, start, trained, model), np.r_[truth[:2] + (3, -3), 0, 0, .012])
            rows.append([s["source_id"], s["g_mag"], j + 1] + [f"{v:.4f}" for v in truth[:4]] + [f"{v:.4f}" for v in found[:4]]
                        + [f"{found[4]:.6f}"] + [f"{v:.4f}" for v in error[:4]] + [f"{empty:.6f}"])
        w.profile = clean
    (folder / "out").mkdir(exist_ok=True)
    write(folder / "out" / "planted_companions.csv",
          ["source_id", "g_mag", "trial", "true_east", "true_north", "true_motion_east", "true_motion_north", "found_east", "found_north",
           "found_motion_east", "found_motion_north", "found_flux_ratio", "error_east", "error_north", "error_motion_east", "error_motion_north",
           "flux_ratio_without_planting"], rows)
    miss = np.array([[float(r[7 + k]) - float(r[3 + k]) for k in range(4)] for r in rows])
    print(len(rows), "planted companions; found minus true (east, north, motion east, motion north)")
    print("  median ", np.round(np.median(miss, 0), 3))
    print("  scatter", np.round(1.4826 * np.median(np.abs(miss - np.median(miss, 0)), 0), 3), "formal", np.round(np.median([[float(v) for v in r[12:16]] for r in rows], 0), 3))


if __name__ == "__main__":
    data = pathlib.Path(sys.argv[1])
    learned = Trained(data)
    (plant if "--plant" in sys.argv[2:] else analyse)(data, learned)
