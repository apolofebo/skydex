"""Brightness of one sky position on cutouts of Harvard plates (DASCH), whether or not a star is seen there.

  python3 plate_photometry.py field_gaia.csv plates.csv cutout_folder RA DEC EPOCH UNIT out.csv

field_gaia.csv: Gaia stars of the field (ra, dec, pmra, pmdec, gmag, bp_rp); plates.csv: plate, date_ut.
cutout_folder holds <plate>.fits from the DASCH cutout service (0.33 degrees wide, 1.44 arcsec per pixel).

For every plate: Gaia stars give the exact position and the shape of a star image; the target, its catalogued
neighbours and a sloping sky are fitted together; 400 blank places give the noise; field stars give the scale.
Fluxes are in units of a star of B magnitude UNIT: 17 for the 45-minute plates of UY Vol, 15 for shallower
plates (B from Gaia colours). Two blank control places beside the target are measured in the same way.
"""
import csv, os, sys, warnings
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy import ndimage as nd
from scipy.spatial import cKDTree
warnings.filterwarnings("ignore")
HALF, FITR, CEN = 9, 7, 417
# UNIT: stars for the shape, stars for the scale, faintest neighbour fitted, faintest star avoided by blank places
SET = {17: ((13, 15.8), (14.5, 17.3), 17.8, 17.5), 15: ((12.5, 15.3), (12.5, 16.3), 17.3, 17.3)}


def field(path, epoch):
    r = list(csv.DictReader(open(path)))
    v = {k: np.array([float(x[k]) if x[k] else np.nan for x in r]) for k in ("ra", "dec", "pmra", "pmdec", "gmag", "bp_rp")}
    c = np.where(np.isfinite(v["bp_rp"]), v["bp_rp"], 1.0)
    b = v["gmag"] + .6874 * c + .3604 * c**2 - .06718 * c**3 + .006061 * c**4
    dt = epoch - 2016
    ra = v["ra"] + dt * np.nan_to_num(v["pmra"]) / 3.6e6 / np.cos(np.radians(v["dec"]))
    return ra, v["dec"] + dt * np.nan_to_num(v["pmdec"]) / 3.6e6, b


def load(path):
    h = fits.open(path)[0]
    d = h.data.astype(float)
    m = nd.zoom(nd.median_filter(d[::5, ::5], 11), 5, order=1)[:d.shape[0], :d.shape[1]]
    m = np.pad(m, ((0, d.shape[0] - m.shape[0]), (0, d.shape[1] - m.shape[1])), mode="edge")
    z = d - m
    return (-z if np.percentile(z, 99.9) + np.percentile(z, .1) < 0 else z), WCS(h.header)


def tie(z, w, ra, dec, b, bmax=16.0, rad=400, tol=5):
    """Linear correction from the plate solution to the Gaia frame."""
    s = nd.gaussian_filter(z, 1.5)
    sg = 1.48 * np.median(abs(s - np.median(s)))
    yy, xx = np.where((s == nd.maximum_filter(s, 7)) & (s > 5 * sg))
    k = (xx > 8) & (xx < z.shape[1] - 9) & (yy > 8) & (yy < z.shape[0] - 9)
    Y, X = np.mgrid[-3:4, -3:4]
    o = []
    for y, x in zip(yy[k], xx[k]):
        q = np.clip(s[y-3:y+4, x-3:x+4] - .4 * s[y, x], 0, None)
        o.append((x + (q * X).sum() / q.sum(), y + (q * Y).sum() / q.sum()))
    o = np.array(o)
    gx, gy = w.all_world2pix(ra, dec, 0)
    use = (b < bmax) & (np.hypot(gx - CEN, gy - CEN) < rad)
    G = np.c_[gx, gy][use]
    D, I = cKDTree(o).query(G, distance_upper_bound=tol)
    k = np.isfinite(D)
    G, M = G[k], o[I[k]]
    C, ok = np.c_[np.ones(len(G)), G - CEN], np.ones(len(G), bool)
    for _ in range(8):
        P = np.linalg.lstsq(C[ok], (M - G)[ok], rcond=None)[0]
        e = (M - G) - C @ P
        sd = np.std(e[ok], 0)
        ok = (abs(e) < 3 * sd + .05).all(1)

    def move(x, y):
        c = np.c_[np.ones(np.size(x)), np.ravel(x) - CEN, np.ravel(y) - CEN] @ P
        return np.ravel(x) + c[:, 0], np.ravel(y) + c[:, 1]
    return move, gx, gy, sd


def stamp(z, x, y, h):
    Y, X = np.mgrid[-h:h+1, -h:h+1]
    return nd.map_coordinates(z, [Y + y, X + x], order=1, mode="nearest")


def star_shape(z, tx, ty, b, gx, gy, lo, hi, rad=400):
    T, S = cKDTree(np.c_[tx, ty]), []
    for i in np.where((b > lo) & (b < hi) & (np.hypot(gx - CEN, gy - CEN) < rad))[0]:
        if [j for j in T.query_ball_point([tx[i], ty[i]], 12) if j != i and b[j] < b[i] + 2]:
            continue
        q = stamp(z, tx[i], ty[i], HALF)
        q = q - np.median(np.r_[q[0], q[-1], q[:, 0], q[:, -1]])
        c = q[HALF-2:HALF+3, HALF-2:HALF+3].sum()
        if c > 0:
            S.append(q / c)
    P = np.clip(np.median(S, 0), 0, None)
    return P / P.max()


def fit(z, x, y, P, near):
    h = FITR
    Y, X = np.mgrid[-h:h+1, -h:h+1]
    A = [nd.map_coordinates(P, [Y - dy + HALF, X - dx + HALF], order=1, mode="constant").ravel() for dx, dy in [(0, 0)] + near]
    A += [np.ones(X.size), X.ravel() / h, Y.ravel() / h]
    W = np.hypot(X, Y).ravel() <= h
    return np.linalg.lstsq(np.array(A).T[W], stamp(z, x, y, h).ravel()[W], rcond=None)[0][0]


def measure(path, F, ra0, dec0, unit=17, half=0):
    """Flux, error, controls, position rms, scale scatter, scale stars; with half > 0 also the scaled image around the target."""
    shape, scale, faint, avoid = SET[unit]
    ra, dec, b = F
    z, w = load(path)
    move, gx, gy, sd = tie(z, w, ra, dec, b)
    tx, ty = move(gx, gy)
    P = star_shape(z, tx, ty, b, gx, gy, *shape)
    T = cKDTree(np.c_[tx, ty])
    px = abs(w.proj_plane_pixel_scales()[0].value) * 3600

    def near(x, y, me=-1):
        return [(tx[j] - x, ty[j] - y) for j in T.query_ball_point([x, y], FITR + HALF * .7) if j != me and b[j] < faint]
    xt, yt = [float(v[0]) for v in move(*w.all_world2pix([ra0], [dec0], 0))]
    raw = fit(z, xt, yt, P, near(xt, yt))
    rng, R, BR, t = np.random.default_rng(5), [], cKDTree(np.c_[tx, ty][b < avoid]), 0
    while len(R) < 400 and t < 6000:
        t += 1
        x, y = CEN + rng.uniform(-330, 330, 2)
        if BR.query([x, y])[0] * px > 14:
            R.append(fit(z, x, y, P, near(x, y)))
    zero = np.median(R)
    s1 = 1.48 * np.median(abs(np.array(R) - zero))
    sel = [i for i in np.where((b > scale[0]) & (b < scale[1]) & (np.hypot(tx - CEN, ty - CEN) < 380))[0]
           if min([np.hypot(tx[j] - tx[i], ty[j] - ty[i]) for j in T.query_ball_point([tx[i], ty[i]], 20)
                   if j != i and b[j] < b[i] + 1.5] or [99]) > 9]
    A = np.array([fit(z, tx[i], ty[i], P, near(tx[i], ty[i], i)) for i in sel]) - zero
    u = A > 2 * s1
    X, Yb, v = -2.5 * np.log10(A[u]), b[sel][u], np.ones(u.sum(), bool)
    for _ in range(4):
        cf = np.polyfit(X[v], Yb[v], 1)
        e = Yb - np.polyval(cf, X)
        v = abs(e) < 2.5 * np.std(e[v]) + .02
    f17 = 10 ** (-.4 * (unit - cf[1]) / cf[0])
    ctl = [(fit(z, xt + dx, yt + dy, P, near(xt + dx, yt + dy)) - zero) / f17
           for dx, dy in ((-50 / px, -34 / px), (18 / px, -28 / px))]
    res = ((raw - zero) / f17, s1 / f17, ctl, np.hypot(*sd) * px, np.std(e[v]), int(v.sum()))
    return res + ((stamp(z, xt, yt, half) / f17,) if half else ())


if __name__ == "__main__":
    gaia, plates, folder, ra0, dec0, epoch, unit, out = sys.argv[1:9]
    F = field(gaia, float(epoch))
    with open(out, "w") as fo:
        fo.write("plate,date_ut,flux,error,control_a,control_b,position_rms_arcsec,scale_scatter_mag,scale_stars\n")
        for r in csv.DictReader(open(plates)):
            f = os.path.join(folder, r["plate"] + ".fits")
            if not os.path.exists(f):
                continue
            try:
                a, s, c, p, m, n = measure(f, F, float(ra0), float(dec0), int(unit))
                fo.write(f"{r['plate']},{r['date_ut']},{a:.3f},{s:.3f},{c[0]:.3f},{c[1]:.3f},{p:.2f},{m:.2f},{n}\n")
                fo.flush()
            except Exception as err:
                print(r["plate"], "not measurable:", repr(err)[:90], flush=True)
