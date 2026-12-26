"""Added after the look: gravity reads high at the Giant Ring. Is that matter really in the ring? Three checks.
1. Lensing adds up everything between us and the microwave background. Six maps of galaxies and quasars at different distances (four
   slices of DESI Legacy red galaxies around redshift 0.47, 0.63, 0.79 and 0.92, and Quaia quasars at redshift 1.0-1.6 and 1.6-3.0) are
   combined into the best forecast of Planck's lensing map. Their weights come from the sky more than 25 degrees away from the centre of the
   volume in question, so the forecast knows nothing of the lensing there. The filter of weigh.py then reads the forecast and what is left over.
2. Planck's temperature and polarisation give two nearly separate lensing maps. A false signal from dust or gas would differ.
3. Rings of other sizes around the same centre: does the reading peak at the size of the claim? (A chance patch that reads high at that
   size gives the same profile, so a peak there is no support for a ring.)
usage: python lensing_checks.py maps | forecast "NAME" N | channels "NAME" N | sizes 0.8 1.0 ... | join"""

import sys
import fitsio
import healpy as hp
import numpy as np
from scipy.spatial.transform import Rotation
from lib import *
from giant_ring import RINGS, Ring
from weigh import LMAX, NS, PLANCK_DIR, TO_GALACTIC, Sky, Weigher, cut_alm, galaxy_map, lens_weight, template, volumes

SLICES = ("galaxies z 0.47", "galaxies z 0.63", "galaxies z 0.79", "galaxies z 0.92", "quasars z 1.0-1.6", "quasars z 1.6-3.0")
AWAY, WINDOW = 25.0, 41  # degrees; width in multipoles over which the spectra are averaged


def maps():
    """All maps in the frame of the lensing map (Galactic), on the part of the sky that every one of them covers."""
    sky = Sky("lensing")
    th, ph = hp.vec2ang(sky.v @ TO_GALACTIC)  # directions of the pixels in the frame of the galaxy maps
    see = lambda m: hp.get_interp_val(m, th, ph)
    mask, out = sky.mask.copy(), []
    for k in (1, 2, 3, 4):
        g, m = galaxy_map(k)
        a, b = hp.ud_grade(g * m, 512), hp.ud_grade(m, 512)
        b = see(b)
        out.append(see(a) / np.maximum(b, 0.05))
        mask = mask * np.where(b > 0.5, b, 0)
    s = hp.read_map(str(DATA / "quaia/selection_function_NSIDE64_G20.5.fits")).astype(float)
    t = fitsio.read(DATA / "quaia/quaia_G20.5.fits", columns=["ra", "dec", "redshift_quaia"])
    for lo, hi in ((1.0, 1.6), (1.6, 3.0)):
        q = (t["redshift_quaia"] > lo) & (t["redshift_quaia"] < hi)
        c = np.bincount(hp.ang2pix(64, t["ra"][q], t["dec"][q], lonlat=True), minlength=len(s)).astype(float)
        ok = s > 0.3
        mean = c[ok].sum() / s[ok].sum()
        # counts on fine pixels, divided by what the selection function predicts there
        n = np.bincount(hp.ang2pix(NS, t["ra"][q], t["dec"][q], lonlat=True), minlength=hp.nside2npix(NS)).astype(float)
        e = hp.get_interp_val(s, *hp.pix2ang(NS, np.arange(hp.nside2npix(NS)))) * mean * (64 / NS) ** 2
        d = np.where(e > 0.3 * mean * (64 / NS) ** 2, n / np.maximum(e, 1e-9) - 1, 0)
        out.append(see(d))
        mask = mask * (see(ok.astype(float)) > 0.5)
    out = np.array(out)
    out -= (out * mask).sum(1)[:, None] / mask.sum()
    np.savez(WORK / "line_of_sight.npz", tracers=out.astype(np.float32), mask=mask.astype(np.float32), lensing=sky.map.astype(np.float32))
    print("sky covered by all maps:", round(mask.mean(), 3))


def forecast_maps(centre):
    """The part of the lensing map that each slice forecasts. Weights from the sky more than AWAY degrees from the centre."""
    F = np.load(WORK / "line_of_sight.npz")
    D, m, k = F["tracers"].astype(float), F["mask"].astype(float), F["lensing"].astype(float)
    v = np.stack(hp.pix2vec(NS, np.arange(hp.nside2npix(NS))), 1)
    a = m * (v @ centre < np.cos(np.radians(AWAY)))
    f = lambda x: hp.map2alm(x, lmax=LMAX, iter=1)
    X, K, l = [f(a * d) for d in D], f(a * k), 2 * np.arange(LMAX + 1) + 1
    smooth = lambda c: np.convolve(c * l, np.ones(WINDOW), "same") / np.convolve(l * (np.arange(LMAX + 1) >= 15), np.ones(WINDOW), "same")
    low = np.arange(LMAX + 1) >= 15
    C = np.array([[smooth(hp.alm2cl(x, y) * low) for y in X] for x in X])
    c = np.array([smooth(hp.alm2cl(x, K) * low) for x in X])
    kk = smooth(hp.alm2cl(K) * low)
    w = np.array([np.linalg.solve(C[:, :, i], c[:, i]) if i >= 15 else np.zeros(len(X)) for i in range(LMAX + 1)]).T
    r2 = np.array([w[:, i] @ c[:, i] / kk[i] if i >= 15 else 0 for i in range(LMAX + 1)])
    print("share of the lensing map's power that is forecast, multipoles 20, 40, 80, 150, 300:", np.round(r2[[20, 40, 80, 150, 300]], 3))
    return np.array([hp.alm2map(hp.almxfl(f(m * d), y), NS, lmax=LMAX) for d, y in zip(D, w)]), m, k


def reader(W, maps, mask):
    """Extra densities that the filter of W reads on several maps at once, for the volume turned by R."""

    def reading(R):
        ip = np.unique(np.concatenate([hp.query_disc(NS, R @ c, min(r, np.pi)) for c, r in W.discs]))
        ip = ip[mask[ip] > 0]
        th, ph = hp.vec2ang(W.sky.v[ip] @ R)
        f, t = hp.get_interp_val(W.f, th, ph), hp.get_interp_val(W.t, th, ph)
        w = f * mask[ip]
        return (maps[:, ip] @ w) / (w @ t), (w @ t) / W.all

    return reading


def turned(W, reading, mask, n, seed, need):
    """The same at n random places, more than 30 degrees from the volume's own and 37 from the plane of the Milky Way."""
    rng, home, o, t = np.random.default_rng(seed), TO_GALACTIC @ W.c, [], 0
    while len(o) < n and t < 60 * n:
        t += 1
        R = Rotation.random(random_state=rng).as_matrix()
        c = R @ W.c
        if c @ home > np.cos(np.radians(30)) or mask[hp.vec2pix(NS, *c)] == 0 or abs(c[2]) < 0.6:
            continue
        x, s = reading(R)
        if s > need:
            o.append((s, *x))
    return o


def forecast(name, n=300):
    """The volume's own place and n random places: what lensing reads, and what each slice forecasts."""
    A, claim = volumes()[name]
    sky = Sky("lensing")
    W = Weigher(template(A, lens_weight), [(A.c, A.rad + np.radians(12))], sky)
    home = TO_GALACTIC @ A.c
    P, m, k = forecast_maps(home)
    M = np.vstack([k[None], P])

    reading = reader(W, M, m)
    a, seen = reading(TO_GALACTIC)
    rows = [
        dict(volume=name, place="own", share_seen=round(seen, 3), lensing=round(a[0], 4), **{s: round(x, 4) for s, x in zip(SLICES, a[1:])})
    ]
    for x in turned(W, reading, m, int(n), 5, 0.8):
        rows.append(
            dict(
                volume=name,
                place="random",
                share_seen=round(x[0], 3),
                lensing=round(x[1], 4),
                **{q: round(y, 4) for q, y in zip(SLICES, x[2:])},
            )
        )
    (WORK / "sight").mkdir(exist_ok=True)
    write_table(WORK / "sight" / f"{name.replace(' ', '_').replace(',', '')}.csv", rows)
    report(rows)


def report(rows):
    f = lambda r: np.array([float(r["lensing"])] + [float(r[s]) for s in SLICES])
    own, o = f(rows[0]), np.array([f(r) for r in rows[1:]])
    p, q = own[1:].sum(), o[:, 1:].sum(1)
    left = o[:, 0] - q
    slope = np.polyfit(q, o[:, 0], 1)[0]
    print(
        f"{rows[0]['volume']:28s} seen {rows[0]['share_seen']}; lensing {own[0]:+.3f} +- {o[:, 0].std(ddof=1):.3f}; forecast {p:+.3f} (random places +- {q.std(ddof=1):.3f}, slope {slope:.2f}); "
        f"left over {own[0] - p:+.3f} +- {left.std(ddof=1):.3f}, {(left >= own[0] - p).mean():.1%} of {len(o)} places higher"
    )
    print("     " + "; ".join(f"{s} {x:+.3f} (+- {y:.3f})" for s, x, y in zip(SLICES, own[1:], o[:, 1:].std(0, ddof=1))), flush=True)


CHANNELS = {
    "both, 2020 maps": ("pr4/PR4_variations/PR42018like_klm_dat_MV.fits", 2048),
    "temperature, 2020 maps": ("pr4/PR4_variations/PR42018like_klm_dat_TT.fits", 2048),
    "polarisation, 2020 maps": ("pr4/PR4_variations/PR42018like_klm_dat_PP.fits", 2048),
    "temperature, 2018 maps": ("pr3/COM_Lensing_4096_R3.00/TT/dat_klm.fits", 4096),
    "polarisation, 2018 maps": ("pr3/COM_Lensing_4096_R3.00/PP/dat_klm.fits", 2048),
}


def channels(name, n=200):
    """Temperature against polarisation, both read with the filter of the combined map."""
    sky, M = Sky("lensing"), []
    for f, lmax in CHANNELS.values():
        a = hp.read_alm(str(PLANCK_DIR / f))
        M.append(hp.alm2map(sky.band(cut_alm(a, hp.Alm.getlmax(len(a)))), NS, lmax=LMAX))
    A = volumes()[name][0]
    W = Weigher(template(A, lens_weight), [(A.c, A.rad + np.radians(12))], sky)
    reading = reader(W, np.array(M), sky.mask)
    own, o = reading(TO_GALACTIC)[0], np.array(turned(W, reading, sky.mask, int(n), 8, 0.85))[:, 1:]
    rows = [
        dict(volume=name, channel=k, extra_density=round(x, 3), scatter=round(s, 3), random_places=len(o))
        for k, x, s in zip(CHANNELS, own, o.std(0, ddof=1))
    ]
    d = (o[:, 1] - o[:, 2]).std(ddof=1)
    rows.append(
        dict(
            volume=name,
            channel="temperature minus polarisation, 2020 maps",
            extra_density=round(own[1] - own[2], 3),
            scatter=round(d, 3),
            random_places=len(o),
        )
    )
    for r in rows:
        print(r, flush=True)
    (WORK / "sight").mkdir(exist_ok=True)
    write_table(WORK / "sight" / f"channels_{name.replace(' ', '_').replace(',', '')}.csv", rows)


def sizes(*scales):
    """Rings of other sizes around the same centre, all without the arc's volume, and what they would read if the ring of the
    claim were real with the extra density that is read there."""
    sky, v, arc, rows = Sky("lensing"), list(RINGS["predicted ring"]), volumes()["Giant Arc"][0], []

    def ring(s):
        u = list(v)
        u[3], u[4] = u[3] * s, u[4] * s
        A = Ring(*u, cut=arc)
        return Weigher(template(A, lens_weight), [(c, r)], sky)

    c, r = Ring(*v).c, Ring(*v).rad + np.radians(18)
    claim = ring(1.0)
    top = reader(claim, sky.map[None], sky.mask)(TO_GALACTIC)[0][0]
    ip = hp.query_disc(NS, TO_GALACTIC @ c, r)
    ip = ip[sky.mask[ip] > 0]
    true = np.zeros(hp.nside2npix(NS))
    true[ip] = hp.get_interp_val(claim.t, *hp.vec2ang(sky.v[ip] @ TO_GALACTIC))  # the lensing map of the claim itself
    for s in scales:
        W = ring(float(s))
        x = reader(W, np.array([sky.map, true]), sky.mask)(TO_GALACTIC)[0]
        rows.append(dict(size=float(s), extra_density=round(x[0], 3), error=round(W.sigma, 3), if_the_ring_were_real=round(top * x[1], 3)))
        print(rows[-1], flush=True)
    (WORK / "sight").mkdir(exist_ok=True)
    write_table(WORK / "sight" / f"sizes_{scales[0]}.csv", rows)


def join():
    rows = {"line_of_sight.csv": [], "lensing_channels.csv": [], "ring_sizes.csv": []}
    for f in sorted((WORK / "sight").glob("*.csv")):
        rows[
            (
                "lensing_channels.csv"
                if f.name.startswith("channels")
                else "ring_sizes.csv" if f.name.startswith("sizes") else "line_of_sight.csv"
            )
        ] += read_table(f)
    rows["ring_sizes.csv"].sort(key=lambda r: float(r["size"]))
    for name, r in rows.items():
        write_table(name, r)


if __name__ == "__main__":
    globals()[sys.argv[1]](*sys.argv[2:])
