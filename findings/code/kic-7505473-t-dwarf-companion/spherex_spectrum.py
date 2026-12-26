"""The spectrum of J185339.8+431012 from spherex_photometry.csv: average by wavelength, depth of the methane bands, type.
Needs numpy only.   python3 spherex_spectrum.py       writes spherex_spectrum.csv"""
import csv, os
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def table(name):
    with open(os.path.join(HERE, name)) as f:
        rows = list(csv.DictReader(l for l in f if not l.startswith("#")))
    return {k: np.array([float(r[k]) for r in rows]) for k in rows[0] if k != "image"}


d, avg = table("spherex_photometry.csv"), table("t_dwarf_averages.csv")
lam, flux, err = d["wavelength"], d["flux"], d["error"]
empty = np.array([d[f"e{i}"] for i in range(1, 9)])
empty_err = np.array([d[f"e{i}_error"] for i in range(1, 9)])
mad = lambda x: 1.4826 * np.median(abs(x - np.median(x)))

# 1. How good are the errors?  The empty places should scatter by exactly 1.
noise = mad((empty / empty_err).ravel())
err, empty_err = err * noise, empty_err * noise
print(f"{len(lam)} images, {d['mjd'].min():.0f} to {d['mjd'].max():.0f} MJD; errors raised by {noise:.2f} to match the empty places")


def mean(sel, f=flux, e=err):
    """Weighted mean without outliers, and its error."""
    f, e = f[sel], e[sel]
    ok = np.ones(len(f), bool)
    for _ in range(4):
        m = (f[ok] / e[ok] ** 2).sum() / (1 / e[ok] ** 2).sum()
        ok = abs(f - m) < 4 * e * max(1, np.sqrt(np.median(((f - m) / e) ** 2) / 0.455))
    return m, 1 / np.sqrt((1 / e[ok] ** 2).sum()), ok.sum()


# 2. The spectrum in 32 steps.  The leftover scatter between empty places is added to the errors.
edges = [0.74, 0.9, 1.0, 1.08, 1.14, 1.2, 1.24, 1.32, 1.36, 1.44, 1.5, 1.55, 1.62, 1.68, 1.8, 1.95, 2.05, 2.12, 2.2, 2.3, 2.42,
         2.7, 3.1, 3.5, 3.8, 3.95, 4.05, 4.15, 4.25, 4.4, 4.6, 4.8, 5.02]
rows = []
for a, b in zip(edges[:-1], edges[1:]):
    s = (lam >= a) & (lam < b)
    m, e, n = mean(s)
    c = np.array([mean(s, empty[i], empty_err[i])[:2] for i in range(8)])
    rows.append([lam[s].mean(), a, b, n, m, e, np.median(c[:, 0]), mad(c[:, 0]), np.median(c[:, 1])])
R = np.array(rows)
floor = np.sqrt(np.median(np.maximum(R[:, 7] ** 2 - R[:, 8] ** 2, 0)))
print(f"typical leftover from the neighbours at an empty place: {floor:.0f} micro-Jansky")
with open(os.path.join(HERE, "spherex_spectrum.csv"), "w") as f:
    f.write("# flux in micro-Jansky; error includes %.0f micro-Jansky for leftovers of the neighbours; empty = median of eight empty places\n" % floor)
    f.write("wavelength,from,to,images,flux,error,empty\n")
    for r in R:
        f.write("%.3f,%.2f,%.2f,%d,%.1f,%.1f,%.1f\n" % (*r[:5], np.hypot(r[5], floor), r[6]))
        print("%.2f to %.2f micron  %3d images  %6.1f +- %4.1f   empty places %5.1f" % (r[1], r[2], r[3], r[4], np.hypot(r[5], floor), r[6]))

places = [mean(lam > 0, empty[i], empty_err[i])[0] for i in range(8)]
print("average at each empty place:", " ".join("%.0f" % x for x in places), "micro-Jansky; the first one holds a faint infrared source (CatWISE, W2 = 15.9) 4 arcsec away")

# 3. Methane: light inside the bands against light in the windows beside them
half = d["mjd"] < np.median(d["mjd"])
for name, band, window in (("1.66-1.80", (1.66, 1.80), (1.55, 1.62)), ("2.20-2.42", (2.20, 2.42), (2.04, 2.15)), ("3.10-3.50", (3.10, 3.50), (3.85, 4.20))):
    txt = []
    for part in (np.ones(len(lam), bool), half, ~half):
        (x, ex, _), (y, ey, _) = (mean((lam >= q[0]) & (lam < q[1]) & part) for q in (band, window))
        txt.append("%.2f +- %.2f" % (x / y, np.hypot(np.hypot(ex, floor) / y, x * np.hypot(ey, floor) / y ** 2)))
    print(f"methane band {name}: share of the light in the window beside it {txt[0]}  (first half {txt[1]}, second half {txt[2]})")

# 4. Type: best match in the sequence of average spectra
types = np.array([4, 5, 5.5, 6, 6.5, 7, 7.5, 8])
S = np.array([avg["T%g" % x] for x in types])


def shape(x):
    """Average spectrum at type x: straight-line fit through the neighbouring types, channel by channel."""
    w = np.exp(-0.5 * ((types - x) / 0.6) ** 2)
    A = np.c_[np.ones(len(types)), types - x]
    return np.linalg.solve(A.T @ (A * w[:, None]), A.T @ (S * w[:, None]))[0]


fine = np.arange(4, 8.01, 0.1)
use = lam > 0.9
model = np.array([np.interp(lam[use], avg["wavelength"], shape(x)) for x in fine])


def best(f, e, M):
    out = []
    for m in M:
        a = (f * m / e**2).sum() / (m * m / e**2).sum()
        out.append((np.minimum(((f - a * m) / e) ** 2, 16).sum(), a))
    return np.array(out)


F, E = flux[use], err[use]
q = best(F, E, model)
k = q[:, 0].argmin()
rng = np.random.default_rng(1)
boot = [fine[best(F[j], E[j], model[:, j])[:, 0].argmin()] for j in (rng.integers(0, len(F), len(F)) for _ in range(200))]
print("type T%.1f +- %.1f from resampling; chi-square %.0f for %d images, worse by %.0f at T4, %.0f at T7, %.0f at T8" % (
    fine[k], np.std(boot), q[k, 0], len(F), q[0, 0] - q[k, 0], q[30, 0] - q[k, 0], q[40, 0] - q[k, 0]))
known = table("type_check.csv")
off = known["fitted"] - known["published"]
print(f"the same matching scatters by {mad(off):.1f} types around the published types of {len(off)} similarly faint known dwarfs")
m = model[k]
print("seen at %.0f sigma over the whole spectrum" % ((F * m / E**2).sum() / np.sqrt((m * m / E**2).sum())))
