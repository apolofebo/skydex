"""Is KIC 7505473 one star or two?  A test on Gaia's raw images.  Needs numpy, scipy and a network.
    python3 gaia_pair.py DOWNLOAD_FOLDER

Gaia DR4 publishes the small windows it read out around each star: 18 samples along the scan, 59 mas each. A single star
gives the same profile whatever the scan direction; a close pair is widest when Gaia scans along the line between the two.
No formula for the shape of a star is assumed: windows of four single red stars nearby, taken on the same detector and with
the same telescope, are added to a shifted and dimmed copy of themselves until width and lopsidedness match the target.
"""
import csv, io, os, sys, urllib.request, zipfile
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from scipy.optimize import minimize

TARGET = 2104992681847323264
SINGLE = [2103853312923541760, 2105662353148503808, 2106642464684676352, 2107123913338324480]
SAMPLE = 58.93                                       # mas along the scan
URL = ("https://gea.esac.esa.int/data-server/data?ID=Gaia+DR4+{}&RETRIEVAL_TYPE={}&FORMAT=csv"
       "&DATA_STRUCTURE=DATAMODEL_GAIA&RELEASE=Gaia+DR4")
csv.field_size_limit(10**9)


def get(star, kind, folder):
    name = os.path.join(folder, f"{star}_{kind}.csv")
    if not os.path.exists(name):
        with urllib.request.urlopen(URL.format(star, kind), timeout=600) as r:
            data = r.read()
        if data[:2] == b"PK":
            z = zipfile.ZipFile(io.BytesIO(data))
            data = z.read(z.namelist()[0])
        with open(name, "wb") as f:
            f.write(data)
    with open(name) as f:
        return list(csv.DictReader(f))


def numbers(text):
    return np.array([np.nan if x.strip() in ("NaN", "") else float(x == "true") if x.strip() in ("true", "false") else float(x)
                     for x in text.strip().strip("()").split(",")])


def windows(star, folder):
    """All usable windows of a star: detector strip, telescope, scan angle, transit number, 18 samples."""
    out = []
    for r in get(star, "EPOCH_IMAGE", folder):
        transit, na, nc = int(r["transit_id"]), numbers(r["n_samp_al"]).astype(int), numbers(r["n_samp_ac"]).astype(int)
        angle, flat, start = np.radians(numbers(r["scan_pos_angle"])), numbers(r["af19_samples"]), 0
        if not np.isfinite(angle).any():
            continue
        for strip in range(1, 10):
            size = na[strip] * nc[strip]
            w, start = flat[start:start + size], start + size
            if strip > 1 and nc[strip] == 1 and len(w) == 18 and np.isfinite(w).all() and w.max() > 2000 and 4 <= w.argmax() <= 13:
                a = angle[strip] if np.isfinite(angle[strip]) else np.nanmedian(angle)
                out.append((strip, (transit >> 15) & 3, a, transit, w))
    return out


def shape(w):
    """Width and lopsidedness of profiles (second and third moment under a Gaussian weight that follows the light)."""
    x = np.arange(18.0)[None]
    f = w - np.sort(w, 1)[:, :4].mean(1, keepdims=True)
    c = f.argmax(1).astype(float)
    for _ in range(25):
        g = f * np.exp(-0.5 * ((x - c[:, None]) / 2.5) ** 2)
        c = c + 1.6 * (g * (x - c[:, None])).sum(1) / g.sum(1)
    d = x - c[:, None]
    g = f * np.exp(-0.5 * (d / 2.5) ** 2)
    return (g * d**2).sum(1) / g.sum(1), (g * d**3).sum(1) / g.sum(1)


folder = sys.argv[1]
os.makedirs(folder, exist_ok=True)
with ThreadPoolExecutor(3) as pool:
    single = [w for ws in pool.map(lambda s: windows(s, folder), SINGLE) for w in ws]
    when = {int(r["transit_id"]): 2010 + np.nanmedian(numbers(r["obs_time_tcb"])) / 1e9 / 86400 / 365.25
            for r in get(TARGET, "EPOCH_ASTROMETRY", folder)}
ids = np.array(sorted(when))
library = {}
for strip, tel, _, _, w in single:
    if w.max() > 5000:
        library.setdefault((strip, tel), []).append((w - np.sort(w)[:4].mean()) / w.sum())
data = []
for strip, tel, a, transit, w in windows(TARGET, folder):
    k = ids[np.argmin(abs(ids - transit))]
    if abs(int(k) - transit) < 5e6 and (strip, tel) in library:
        data.append((strip, tel, a, when[k], w))
angle, year = np.array([d[2] for d in data]), np.array([d[3] for d in data]) - 2017.5
width, skew = shape(np.array([d[4] for d in data]))
print(f"{len(data)} windows of the star, {len(single)} of single stars")

# 1. No model at all: width against scan direction
rng = np.random.default_rng(3)
draw = np.array([np.array(library[d[:2]])[rng.integers(0, len(library[d[:2]]), 8)] for d in data])       # 8 single-star windows for each
w1, s1 = (q.reshape(-1, 8) for q in shape(draw.reshape(-1, 18)))
extra = width - np.median(w1, 1)
print("single stars, extra width: scatter %.3f samples^2" % (1.4826 * np.median(abs(w1 - np.median(w1, 1)[:, None]))))
for a, b in ((2014, 2016), (2016, 2017.5), (2017.5, 2019), (2019, 2021)):
    s = (year + 2017.5 >= a) & (year + 2017.5 < b)
    A = np.c_[np.ones(s.sum()), np.cos(2 * angle[s]), np.sin(2 * angle[s])]
    ok = np.ones(s.sum(), bool)
    for _ in range(4):
        c = np.linalg.lstsq(A[ok], extra[s][ok], rcond=None)[0]
        r = extra[s] - A @ c
        ok = abs(r) < 4 * 1.4826 * np.median(abs(r))
    print("%.1f to %.1f: extra width %.2f + %.2f cos 2(angle - %.0f degrees)   a pair needs both numbers equal" % (
        a, b, c[0], np.hypot(c[1], c[2]), np.degrees(0.5 * np.arctan2(c[2], c[1])) % 180))

# 2. Two stars: separation east and north in 2017.5, its change per year, brightness ratio
wave = np.fft.rfft(np.concatenate([draw, np.zeros_like(draw)], 2), axis=2)
freq = np.fft.rfftfreq(36)
e2, e3 = np.median(w1.std(1)), np.median(s1.std(1))


def misfit(p):
    if not 0.03 < p[4] <= 1:
        return 1e9
    d = ((p[0] + p[2] * year) * np.sin(angle) + (p[1] + p[3] * year) * np.cos(angle)) / SAMPLE
    both = np.fft.irfft(wave * (1 + p[4] * np.exp(-2j * np.pi * freq * d[:, None, None])), 36, axis=2)[:, :, :18]
    w, s = (np.median(q.reshape(-1, 8), 1) for q in shape(both.reshape(-1, 18)))
    return np.minimum(((width - w) / e2) ** 2, 25).sum() + np.minimum(((skew - s) / e3) ** 2, 25).sum()


step = np.array([25, 25, 12, 12, 0.15])
fits = [minimize(misfit, x0, method="Nelder-Mead", options=dict(initial_simplex=np.array([x0] + [x0 + np.eye(5)[i] * step for i in range(5)]),
                 maxiter=400, xatol=0.2, fatol=1)) for x0 in (np.array([-60, -30, 0, 0, 0.5]), np.array([60, 30, 0, 0, 0.5]))]
b = min(fits, key=lambda q: q.fun)
print("misfit: one star %.0f, two stars %.0f, for %d numbers" % (misfit([0, 0, 0, 0, 0.031]), b.fun, 2 * len(data)))
print("fainter star gives %.2f of the light of the brighter one; relative motion %.0f, %.0f mas/yr" % (b.x[4], b.x[2], b.x[3]))
print("(a background star would drift by +35, +78 mas/yr)")
for y in (2015, 2017.5, 2020):
    e, n = b.x[0] + b.x[2] * (y - 2017.5), b.x[1] + b.x[3] * (y - 2017.5)
    print("%.1f: %.0f mas apart, fainter star at position angle %.0f degrees" % (y, np.hypot(e, n), np.degrees(np.arctan2(e, n)) % 360))
