"""Are the arc's clouds real? DESI's own spectra of the quasars behind them, read in small pieces from the public server,
and both magnesium lines fitted at the published redshift. Adds the DESI columns to tables/members.csv.
usage: python cloud_spectra.py"""
import concurrent.futures as cf, subprocess
import healpy as hp, numpy as np, pandas as pd
from astropy.io import fits
from scipy.optimize import least_squares
from lib import *

SPECTRA = "https://data.desi.lbl.gov/public/dr1/spectro/redux/iron/healpix/main/dark"
LINES, C = (2796.352, 2803.531), 299792.458


def piece(url, a, b):
    for _ in range(5):
        r = subprocess.run(["curl", "-sS", "--max-time", "60", "-r", f"{a}-{b}", url], capture_output=True)
        if r.returncode == 0 and len(r.stdout) == b - a + 1:
            return r.stdout
    raise RuntimeError(url)


def layout(url):  # name of each part of the file: its header and where its data start
    pos, out = 0, {}
    while "B_IVAR" not in out:
        buf, end = b"", []
        while not end:
            buf += piece(url, pos + len(buf), pos + len(buf) + 28799)
            end = [j for j in range(0, len(buf) - 79, 80) if buf[j : j + 80].rstrip() == b"END"]
        n = (end[0] // 2880 + 1) * 2880
        h = fits.Header.fromstring(buf[:n].decode("latin1"))
        size = abs(h["BITPIX"]) // 8 * int(np.prod([h[f"NAXIS{q + 1}"] for q in range(h["NAXIS"])])) if h["NAXIS"] else 0
        out[h.get("EXTNAME", "PRIMARY")] = (h, pos + n, size)
        pos += n + (size + 2879) // 2880 * 2880
    return out


def spectrum(target, ra, dec):  # blue arm: wavelength, flux, inverse variance
    px = hp.ang2pix(64, ra, dec, lonlat=True, nest=True)
    url = f"{SPECTRA}/{px // 100}/{px}/coadd-main-dark-{px}.fits"
    H = layout(url)
    h, o, size = H["FIBERMAP"]
    names = [fits.Column(name=h[f"TTYPE{q + 1}"], format=h[f"TFORM{q + 1}"]) for q in range(h["TFIELDS"])]
    kind = fits.BinTableHDU.from_columns(fits.ColDefs(names)).columns.dtype.newbyteorder(">")
    row = int(np.flatnonzero(np.frombuffer(piece(url, o, o + size - 1), dtype=kind)["TARGETID"] == target)[0])

    def read(name, row=None):
        h, o, size = H[name]
        t = {-32: ">f4", -64: ">f8"}[h["BITPIX"]]
        if row is not None:
            size = h["NAXIS1"] * abs(h["BITPIX"]) // 8
            o += row * size
        return np.frombuffer(piece(url, o, o + size - 1), dtype=t).astype(float)

    return read("B_WAVELENGTH"), read("B_FLUX", row), read("B_IVAR", row)


def strengths(z, w, f, iv):
    """Rest width and error of the two lines: smooth continuum, two lines of one width and one offset, stray features clipped."""
    l0 = 2799.9 * (1 + z)
    m = (np.abs(w - l0) < 130) & (iv > 0)
    x, y, s = w[m], f[m], 1 / np.sqrt(iv[m])
    core = np.any([np.abs((x / (l * (1 + z)) - 1) * C) < 500 for l in LINES], axis=0)

    def model(p):
        tau = sum(p[4 + k] * np.exp(-0.5 * ((x / (l * (1 + z) * (1 + p[6] / C)) - 1) * C / p[7]) ** 2) for k, l in enumerate(LINES))
        return np.polyval(p[:4], (x - l0) / 130) * (1 - tau)

    keep, p = np.ones(len(x), bool), np.r_[0, 0, 0, np.median(y), 0.2, 0.2, 0, 90.0]
    box = [-np.inf] * 4 + [-1, -1, -250, 55], [np.inf] * 4 + [1.2, 1.2, 250, 300]
    for _ in range(4):
        q = least_squares(lambda p: ((model(p) - y) / s)[keep], p, bounds=box)
        r = (model(q.x) - y) / s
        keep, p, used = (np.abs(r) < 4) | core, q.x, keep
    cov = np.linalg.pinv(q.jac.T @ q.jac) * max(1, (r[used] ** 2).mean())
    w = [np.sqrt(2 * np.pi) * p[7] / C * l for l in LINES]
    return [v for k in (0, 1) for v in (p[4 + k] * w[k], np.sqrt(cov[4 + k, 4 + k]) * w[k])]


def main():
    T, P = read_table("members.csv"), pd.read_pickle(WORK / "desi_quasars.pkl")
    v = vec(*(np.array([float(r[k]) for r in T]) for k in ("ra", "dec")))
    d, i = cKDTree(vec(P.TARGET_RA.values, P.TARGET_DEC.values)).query(v, distance_upper_bound=np.radians(2 / 3600))

    def one(k):
        if not np.isfinite(d[k]):
            return None
        q = P.iloc[i[k]]
        return strengths(float(T[k]["z"]), *spectrum(int(q.TARGETID), float(q.TARGET_RA), float(q.TARGET_DEC)))

    with cf.ThreadPoolExecutor(8) as ex:
        R = list(ex.map(one, range(len(T))))
    for r, e in zip(T, R):
        r["desi_spectrum"] = "yes" if e else "no"
        r["both_lines_seen"] = "" if not e else "yes" if e[0] > 3 * e[1] and e[2] > 2 * e[3] else "no"
        for n, x in zip(("ew2796_desi", "ew2796_desi_err", "ew2803_desi", "ew2803_desi_err"), e or [None] * 4):
            r[n] = "" if x is None else f"{x:.3f}"
    print(sum(r["desi_spectrum"] == "yes" for r in T), "spectra, both lines in", sum(r["both_lines_seen"] == "yes" for r in T))
    write_table("members.csv", T)


if __name__ == "__main__":
    main()
