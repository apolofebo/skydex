#!/usr/bin/env python3
"""Measure the emission lines of every nucleus listed in nuclei.csv from public spectra.

Needs: numpy pandas scipy astropy fsspec aiohttp requests ppxf
For each spectrum: (1) read it from the DESI DR1 server (the one SDSS spectrum is
included here as a csv file), (2) fit and subtract the
starlight with pPXF, (3) fit Gaussians to Hbeta, [O III], [O I], Halpha, [N II], [S II]
sharing one velocity and width, plus broad Balmer lines where nuclei.csv says so,
(4) repeat on 100 noisy copies for the errors, (5) compare the line ratios with the
maximum-starburst curves of Kewley et al. 2001, 2006.
"margin" is the height above such a curve in dex; above zero, young stars alone cannot do it.
"dist" is the shortest distance to the curve in the diagram, with the same sign. It is the fairer number, because the
nitrogen curve falls away steeply at its end and the height above it can then be huge (corrected 2026-12-25).
"floor" is the [N II] margin if Hbeta is replaced by its largest possible value, Halpha/2.86.
Usage: python3 check_nuclei.py [output.csv] [--templates emiles|fsps|galaxev] [--mdegree 8]
The last two options change the starlight model; the entry quotes the range over all three
template sets with --mdegree 4 and 12.
"""
import argparse, os, urllib.request, warnings
from multiprocessing import Pool
import numpy as np, pandas as pd
from astropy.io import fits
from scipy.optimize import least_squares
import ppxf.ppxf_util as util, ppxf.sps_util as sps
from ppxf.ppxf import ppxf
warnings.filterwarnings("ignore")
C = 299792.458
HERE = os.path.dirname(os.path.abspath(__file__))
DESI = "https://data.desi.lbl.gov/public/dr1/spectro/redux/iron/healpix"
TEMPLATES = "https://raw.githubusercontent.com/micappe/ppxf_data/main/"
LINES = dict(Hb=4862.68, O3=5008.24, O1=6302.05, Ha=6564.61, N2=6585.27, S2a=6718.29, S2b=6732.67)
PARTNER = dict(O3=(4960.295, 2.98), N2=(6549.85, 3.05))
KEYS = list(LINES)


def read(r):
    if r.source == "SDSS":
        d = pd.read_csv(os.path.join(HERE, "sdss-%s-%s-%04d.csv" % (*r.spectrum.split("-")[:2], int(r.spectrum.split("-")[2]))))
        return d.iloc[:, 0].values, d.iloc[:, 1].values.astype(float), d.iloc[:, 2].values.astype(float)
    s, p, h = r.survey, r.program, int(r.healpix)
    url = f"{DESI}/{s}/{p}/{h // 100}/{h}/coadd-{s}-{p}-{h}.fits"
    with fits.open(url, use_fsspec=True, fsspec_kwargs=dict(block_size=2 ** 20)) as hd:
        i = int(np.flatnonzero(hd["FIBERMAP"].data["TARGETID"] == int(r.spectrum))[0])
        W, F, I = [], [], []
        for b, lo, hi in (("B", 0, 5780), ("R", 5780, 7570), ("Z", 7570, 1e5)):
            w = hd[b + "_WAVELENGTH"].data
            k = (w >= lo) & (w < hi)
            iv = np.where(hd[b + "_MASK"].section[i], 0, hd[b + "_IVAR"].section[i])
            W.append(w[k]); F.append(hd[b + "_FLUX"].section[i][k]); I.append(iv[k])
    return np.concatenate(W), np.concatenate(F).astype(float), np.concatenate(I).astype(float)


def model(p, w, broad):
    y = np.zeros_like(w)
    def g(a, l, v, s):
        c = l * (1 + v / C); q = c * s / C
        return a * np.exp(-0.5 * ((w - c) / q) ** 2) / (q * np.sqrt(2 * np.pi))
    for a, k in zip(p[2:9], KEYS):
        y += g(a, LINES[k], p[0], p[1])
        if k in PARTNER:
            y += g(a / PARTNER[k][1], PARTNER[k][0], p[0], p[1])
    if broad:
        y += g(p[11], LINES["Hb"], p[9], p[10]) + g(p[12], LINES["Ha"], p[9], p[10])
    return y


def margins(p):
    a = dict(zip(KEYS, p[2:9])); lg = np.log10; s2 = a["S2a"] + a["S2b"]
    n2, o3, s, o1 = lg(a["N2"] / a["Ha"]), lg(a["O3"] / a["Hb"]), lg(s2 / a["Ha"]), lg(a["O1"] / a["Ha"])
    kn = lambda x: 0.61 / (x - 0.47) + 1.19 if x < 0.47 else -99
    ks = 0.72 / (s - 0.32) + 1.30 if s < 0.32 else -99
    ko = 0.73 / (o1 + 0.59) + 1.33 if o1 < -0.59 else -99
    return dict(NII_Ha=n2, OIII_Hb=o3, SII_Ha=s, OI_Ha=o1, margin_NII=o3 - kn(n2), margin_SII=o3 - ks,
                margin_OI=o3 - ko, floor=lg(a["O3"] / (a["Ha"] / 2.86)) - kn(n2))


def distances(p):
    """Signed shortest distance (dex) from the measured point to the nitrogen and sulfur curves."""
    m, out = margins(p), {}
    for name, x0, curve, end in (("NII", m["NII_Ha"], lambda x: 0.61 / (x - 0.47) + 1.19, 0.47), ("SII", m["SII_Ha"], lambda x: 0.72 / (x - 0.32) + 1.30, 0.32)):
        x = np.linspace(-2.5, end - 0.05, 4000)
        d = np.hypot(x - x0, curve(x) - m["OIII_Hb"]).min()
        out["dist_" + name] = d if m["margin_" + name] > 0 else -d
    return out


def measure(r, tpl, mdeg=8):
    w, f, iv = read(r); w = w / (1 + r.z); broad = bool(r.broad)
    k = (w > 3750) & (w < 7000); w, f, iv = w[k], f[k], iv[k]
    ok = (iv > 0) & np.isfinite(f); e = np.where(ok, 1 / np.sqrt(np.where(ok, iv, 1)), 1e9); vs = 60.0
    lin = np.linspace(w[0], w[-1], len(w)); med = np.median(f[ok])
    g, lw, _ = util.log_rebin([w[0], w[-1]], np.interp(lin, w[ok], f[ok]), velscale=vs)
    v, _, _ = util.log_rebin([w[0], w[-1]], np.interp(lin, w, np.where(ok, e ** 2, 1e4 * np.median(e[ok]) ** 2)), velscale=vs)
    n = np.sqrt(v / (vs / (C * np.log(w[-1] / w[0]) / len(w)))); lam = np.exp(lw)
    S = sps.sps_lib(tpl, vs, None, lam_range=[3650, 7400]); T = S.templates.reshape(S.templates.shape[0], -1)
    m = n < 20 * np.median(n)
    for l in list(LINES.values()) + [4960.3, 6549.85, 3728.5, 3869.9, 3968.5, 4102.9, 4341.7, 4364.4, 4687, 5877.2, 5197.9, 6365.5]:
        wide = 6000 if broad and l in (LINES["Hb"], LINES["Ha"], 4341.7, 4102.9) else 700
        m &= np.abs(lam / l - 1) * C > wide
    o = lam * (1 + r.z); m &= ~((o > 7580) & (o < 7700)) & ~((o > 5570) & (o < 5585))
    pp = ppxf(T, g / med, np.maximum(n / med, 1e-3), vs, [0, 180], goodpixels=np.flatnonzero(m), moments=2,
              degree=-1, mdegree=mdeg, lam=lam / 1.000277, lam_temp=S.lam_temp, quiet=True)
    star = np.interp(w, lam, pp.bestfit * med); d0 = f - star
    win = ok & (((w > (4700 if broad else 4820)) & (w < (5080 if broad else 5050))) | ((w > 6270) & (w < 6330))
                | ((w > (6350 if broad else 6500)) & (w < (6800 if broad else 6770))))
    x0 = np.r_[0, 150, np.full(7, 2 * abs(med))]; lo = np.r_[-500, 50, np.full(7, -np.inf)]; hi = np.r_[500, 450, np.full(7, np.inf)]
    if broad:
        x0 = np.r_[x0, 0, 1500, 30 * med, 100 * med]; lo = np.r_[lo, -2500, 600, 0, 0]; hi = np.r_[hi, 2500, 6000, np.inf, np.inf]
    def solve(d, x):
        return least_squares(lambda p: (d[win] - model(p, w[win], broad)) / e[win], x, bounds=(lo, hi), x_scale=np.maximum(abs(x), 1))
    s = solve(d0, x0); chi = np.sum(s.fun ** 2) / (win.sum() - len(x0)); rng = np.random.default_rng(1); best = model(s.x, w, broad)
    P = np.array([solve(np.where(ok, best + rng.normal(size=len(w)) * e * np.sqrt(max(chi, 1)), 0), s.x).x for _ in range(100)])
    out = dict(system=r.system, nucleus=r.nucleus, spectrum=r.spectrum, z=r.z, stars_km_s=pp.sol[1], gas_km_s=s.x[1],
               chi2=chi, EW_Ha=s.x[5] / np.median(star[((w > 6500) & (w < 6530)) | ((w > 6600) & (w < 6630))]),   # starlight beside the line
               EW_O3=s.x[3] / np.median(star[(w > 5020) & (w < 5060)]))
    for j, q in enumerate(KEYS):
        out[q] = s.x[2 + j]; out["err_" + q] = P[:, 2 + j].std()
    if broad:
        out["broad_Ha"] = s.x[12]; out["err_broad_Ha"] = P[:, 12].std(); out["broad_FWHM_km_s"] = 2.3548 * s.x[10]
    both = lambda q: {**margins(q), **distances(q)}
    M = both(s.x); E = pd.DataFrame([both(np.r_[p[:2], np.maximum(p[2:9], 1e-3), p[9:]]) for p in P])
    for q in M:
        out[q] = M[q]; out["err_" + q] = 0.7413 * (E[q].quantile(0.75) - E[q].quantile(0.25))
    return out, (w, f, star, best)


def one(a):
    try:
        return measure(*a)
    except OSError as err:
        print("skipped", a[0].spectrum, err, flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("output", nargs="?", default="measured.csv")
    ap.add_argument("--templates", default="emiles", choices=["emiles", "fsps", "galaxev"])
    ap.add_argument("--mdegree", type=int, default=8)
    opt = ap.parse_args()
    name = f"spectra_{opt.templates}_9.0.npz"
    tpl = os.path.join(HERE, name)
    if not os.path.exists(tpl):
        urllib.request.urlretrieve(TEMPLATES + name, tpl)
    rows = []
    T = pd.read_csv(os.path.join(HERE, "nuclei.csv"), dtype={"spectrum": str})
    jobs = [(argparse.Namespace(**r), tpl, opt.mdegree) for r in T.to_dict("records")]
    with Pool(4) as pool:
        done = [x for x in pool.map(one, jobs, chunksize=1) if x]
    for o, arr in done:
        rows.append(o)
        if os.environ.get("SAVE_ARRAYS"):
            np.savez(os.path.join(os.environ["SAVE_ARRAYS"], f"{o['spectrum']}.npz"), w=arr[0], f=arr[1], star=arr[2], lines=arr[3])
        print(f"{o['system']:11s} {o['nucleus']:7s} [NII] {o['margin_NII']:+.2f}±{o['err_margin_NII']:.2f}  [SII] {o['margin_SII']:+.2f}±{o['err_margin_SII']:.2f}"
              f"  shortest distance {o['dist_NII']:+.2f}, {o['dist_SII']:+.2f}  [OI] {min(o['margin_OI'],9.99):+.2f}  floor {o['floor']:+.2f}  EW(Ha) {o['EW_Ha']:.1f} A  EW([OIII]) {o['EW_O3']:.1f} A", flush=True)
    pd.DataFrame(rows).round(4).to_csv(opt.output, index=False)


if __name__ == "__main__":
    main()
