"""Weighing the giants. Light of the cosmic microwave background (CMB) is bent by all matter on its way, dark matter
included, so a volume with extra matter leaves a patch of extra "convergence" in the Planck satellite's lensing map. The same
code counts red galaxies from the DESI Legacy imaging surveys in the same volumes: they cover the parts that DESI's spectra
have not reached, with rougher distances.
usage: python weigh.py places NAME lensing|lensing_PR3|galaxies N SEED | templates 0..5 and 7 | known_matter | together giants|giants_soft|groups|known_matter N SEED | join | look | stack 1..5

NAME is one of the keys of volumes(). The answer is always a number A: the average extra density in the volume, where 0 is the
average sky and 1 is twice the average. For the sums of many volumes (together) it is a share of what the discoverers report:
0 is nothing, 1 is all of it."""

import sys
import healpy as hp
import numpy as np
from scipy.spatial.transform import Rotation
from lib import *

NS, LMAX = 256, 400  # map pixels of 0.23 degrees
LMIN = dict(lensing=15, galaxies=8)  # the largest scales are the least reliable; chosen on random places only
TO_GALACTIC = hp.Rotator(coord=["C", "G"]).mat
PLANCK_DIR, IMAGING = DATA / "planck", DATA / "imaging"


# ---------------------------------------------------------------- what is weighed
def distance_to_cmb(H0=70.0, Om=0.27):
    a = np.linspace(1 / 1091, 1, 400001)
    r = 4.18e-5 / (H0 / 100) ** 2
    return np.trapezoid(299792.458 / H0 / np.sqrt(Om * a + (1 - Om - r) * a**4 + r), a)


LAST = distance_to_cmb()


def lens_weight(d):  # convergence per Mpc of path and per unit of extra density, in the authors' cosmology
    return 1.5 * 0.27 * (70 / 299792.458) ** 2 * d * (1 + PAPER.zof(d)) * (1 - d / LAST)


def galaxy_weight(d):  # share of the imaging galaxies per Mpc of path (third redshift bin of Zhou et al. 2023)
    T = np.loadtxt(IMAGING / "main_lrg_pz_dndz_iron_v0.4_dz_0.01.txt")
    z, n = (T[:, 0] + T[:, 1]) / 2, T[:, 5]
    n = n / np.trapezoid(n, z)
    x = PAPER.zof(d)
    return (
        np.interp(x, z, n, 0, 0)
        / np.gradient(PAPER.dc(np.linspace(0.3, 2, 1701)), 0.001)[np.clip(np.round((x - 0.3) / 0.001).astype(int), 0, 1700)]
    )


def big_ring(width=59.0):
    """Lopez, Clowes & Williger 2024: 51 clouds on an ellipse of 184 by 162 Mpc half axes. Their density (+75%) is for
    21.8 million Mpc3 around the ring, which through the slice's depth of 341 Mpc is a band 59 Mpc wide."""
    from giant_ring import Ring

    T = read_table("big_ring_members.csv")
    X = PAPER.xyz(*(np.array([float(r[k]) for r in T]) for k in ("ra", "dec", "z")))
    w = X.mean(0) / np.linalg.norm(X.mean(0))
    u = X[0] - X.mean(0)
    u -= (u @ w) * w
    u /= np.linalg.norm(u)
    A = Ring((np.stack([u, np.cross(w, u)]), (0.0, 0.0)), -20.4, 18.9, 184.0, 162.4, np.radians(51.6), width=width)
    A.c, A.dmin, A.dmax = w, PAPER.dc(ZLO), PAPER.dc(ZHI)
    A.rad = np.arcsin(300 / A.dmin)
    return A


def volumes():
    """Name: volume, and the extra density that its discoverers report for it."""
    from giant_ring import RINGS, Ring
    from older_giants import structures

    arc, Q = Shape(arc_parts()), structures()
    return {
        "Giant Arc": (arc, 1.30),
        "Big Ring": (big_ring(), 0.75),
        "Giant Ring": (Ring(*RINGS["predicted ring"]), 0.40),
        "Giant Ring, seen by eye": (Ring(*RINGS["ring seen by eye"]), 0.51),
        "Giant Ring without the arc": (Ring(*RINGS["predicted ring"], cut=arc), 0.40),
        "Huge-LQG": (Shape(Q["Huge-LQG, main part and branch"][0]), 1.12),
        "U1.28": (Shape(Q["U1.28"][0]), 0.83),
        "U1.11": (Shape(Q["U1.11"][0]), 0.55),
    }


def template(A, weight, ns=512, step=4.0):
    """Sky map of what the volume would show if its density were raised by the average density itself."""
    ip = hp.query_disc(ns, A.c, A.rad + 0.01, inclusive=True)
    U, out, d = np.stack(hp.pix2vec(ns, ip), 1), np.zeros(hp.nside2npix(ns)), np.arange(A.dmin, A.dmax + step, step)
    w = weight(d) * step
    for x, y in zip(d, w):
        if y > 0:
            out[ip] += A.inside(U * x) * y
    return out


# ---------------------------------------------------------------- the maps
def cut_alm(x, lmax):  # keep multipoles up to LMAX
    l, m = hp.Alm.getlm(LMAX)
    return x[hp.Alm.getidx(lmax, l, m)]


def galaxy_map(k=3):  # overdensity of DESI's imaging galaxies in one redshift bin, and the part of the sky it covers
    g = hp.read_map(str(IMAGING / f"main_lrg_lrg_s0{k}_del.hpx2048.fits.gz")).astype(float)
    m = hp.read_map(str(IMAGING / f"main_lrg_lrg_s0{k}_msk.hpx2048.fits.gz")).astype(float)
    m[~np.isfinite(g) | (g < -1e20)] = 0
    return np.where(m > 0, g, 0), m


class Sky:
    """A map, the part of the sky it covers, its noise and the frame it is drawn in. kind: lensing (Planck PR4),
    lensing_PR3 (the 2018 map) or galaxies."""

    def __init__(s, kind):
        s.kind, s.lmin = kind, LMIN[kind.split("_")[0]]
        s.v = np.stack(hp.pix2vec(NS, np.arange(hp.nside2npix(NS))), 1)
        if kind.startswith("lensing"):
            new = "PR3" not in kind
            d = PLANCK_DIR / ("pr4/PR4_variations" if new else "pr3/COM_Lensing_4096_R3.00")
            # Planck has already taken the mean field (the false signal of mask and noise) out of the "dat" files. Our first run
            # took it out a second time, by mistake; that was found and corrected after the look, see README.md.
            a = hp.read_alm(str(d / ("PR42018like_klm_dat_MV.fits" if new else "MV/dat_klm.fits")))
            x = s.band(cut_alm(a, 2048 if new else 4096))
            n = np.loadtxt(PLANCK_DIR / "pr3/COM_Lensing_4096_R3.00/MV/nlkk.dat")
            s.total, s.R, s.weight = n[: LMAX + 1, 2], TO_GALACTIC, lens_weight
            s.mask = hp.ud_grade(hp.read_map(str(d / "mask.fits.gz")).astype(float), NS)
            s.map = hp.alm2map(x, NS, lmax=LMAX)
        else:
            g, m = galaxy_map()
            s.mask, s.R, s.weight = hp.ud_grade(m, NS), np.eye(3), galaxy_weight
            c = hp.alm2cl(hp.map2alm(hp.ud_grade(g * m, 512), lmax=LMAX, iter=3)) / s.mask.mean()
            s.total = np.where(np.arange(LMAX + 1) < 5, c, np.convolve(np.pad(c, 5, mode="edge"), np.ones(11) / 11, "valid"))
            s.map = hp.ud_grade(g * m, NS) / np.maximum(s.mask, 0.05)  # average over the seen part of each pixel

    def band(s, x):
        f = np.zeros(LMAX + 1)
        f[s.lmin :] = 1
        return hp.almxfl(x, f)


class Weigher:
    """Best estimate of the extra density of a volume from a sky map: every multipole counts by its noise. T is the map that
    the volume would show at an extra density of 1, discs the parts of the sky (centre, radius) that are used."""

    def __init__(s, T, discs, sky):
        s.sky, s.discs, s.c = sky, discs, discs[0][0]
        x, f = hp.map2alm(T, lmax=LMAX, iter=3), np.zeros(LMAX + 1)
        f[s.sky.lmin :] = 1 / sky.total[s.sky.lmin :]
        s.f = hp.alm2map(hp.almxfl(x, f), NS, lmax=LMAX)
        s.t = hp.alm2map(sky.band(x) if sky.kind.startswith("lensing") else x, NS, lmax=LMAX)
        s.all, s.rough = (s.f * s.t).sum(), hp.ud_grade(s.f * s.t, 32)
        s.sigma = 1 / np.sqrt(((2 * np.arange(LMAX + 1) + 1) * hp.alm2cl(x) * f).sum())  # expected error, all sky seen

    def __call__(s, R=None):
        """Extra density, and the share of the volume's signal that lies on the seen sky. R turns the volume elsewhere."""
        R = s.sky.R if R is None else R
        ip = np.unique(np.concatenate([hp.query_disc(NS, R @ c, min(r, np.pi)) for c, r in s.discs]))
        ip = ip[s.sky.mask[ip] > 0]
        th, ph = hp.vec2ang(s.sky.v[ip] @ R)
        f, t = hp.get_interp_val(s.f, th, ph), hp.get_interp_val(s.t, th, ph)
        w = f * s.sky.mask[ip]
        return (w * s.sky.map[ip]).sum() / (w * t).sum(), (w * t).sum() / s.all


def single(name, sky):
    A, claim = volumes()[name]
    return Weigher(template(A, sky.weight), [(A.c, A.rad + np.radians(12))], sky), claim


def random_places(W, n, rng, need, near=30, tries=40):
    """Extra densities at n random places at least 30 degrees from the volume's own; for the lensing map more than 37
    degrees from the plane of the Milky Way, as the real ones are."""
    sky, rows, t = W.sky, [], 0
    home = sky.R @ W.c
    while len(rows) < n and t < tries * n:
        t += 1
        R = Rotation.random(random_state=rng).as_matrix()
        c = R @ W.c
        if c @ home > np.cos(np.radians(near)) or sky.mask[hp.vec2pix(NS, *c)] == 0:
            continue
        if sky.kind.startswith("lensing") and abs(c[2]) < 0.6:
            continue
        a, b = W(R)
        if b > need:
            rows.append((a, b))
    return np.array(rows)


def places(name, kind, n, seed=1):
    """Natural scatter: the volume turned to n random places of the map. Its own place is not looked at."""
    sky = Sky(kind)
    W, claim = single(name, sky)
    o = random_places(W, int(n), np.random.default_rng(int(seed)), 0.85)
    s = o[:, 0].std()
    print(
        f"{name:28s} {kind:12s} {len(o)} places, mean {o[:, 0].mean():+.3f}, scatter {s:.3f} (theory {W.sigma:.3f}), largest {o[:, 0].max():+.2f}; claimed {claim:+.2f} = {claim / s:.1f} scatters",
        flush=True,
    )
    save_part(name, kind, seed, o)


def save_part(name, kind, seed, o):
    rows = [dict(volume=name, map=kind, seed=int(seed), extra_density=round(a, 4), share_seen=round(b, 3)) for a, b in o]
    (WORK / "weigh").mkdir(exist_ok=True)
    write_table(WORK / "weigh" / f"{name.replace(' ', '_').replace(',', '')}_{kind}_{seed}.csv", rows)


def join():
    """All scatter runs in one table."""
    rows = [r for f in sorted((WORK / "weigh").glob("*.csv")) for r in read_table(f)]
    write_table("weigh_random_places.csv", rows)
    print(len(rows), "rows")


# ---------------------------------------------------------------- many volumes at once
SIX = ("Giant Arc", "Big Ring", "Giant Ring without the arc", "Huge-LQG", "U1.28", "U1.11")
SOFT = dict(zip(SIX, (1.5, 1.5, 1.5, 2.3, 2.3, 2.3)))  # softer reading: clouds and quasars gather more strongly than matter


def templates(part):
    """Lensing maps that the claims predict: six giants (part 0; part 7 in the softer reading) and the groups of the arc's
    recipe (parts 1 to 5, one per slice), each volume with the extra density that its discovery data show."""
    from other_groups import SLICES, find_groups

    part = int(part)
    if part in (0, 7):
        V = volumes()
        T = sum(V[k][1] / (SOFT[k] if part else 1) * template(V[k][0], lens_weight) for k in SIX)
        n = len(SIX)
    else:
        G, N, L, X, w, lab, big = find_groups(*SLICES[part - 1])
        T, n = 0, len(big)
        for g in big:
            A = Shape([X[lab == g]])
            k, e = A.count(G)
            T = T + (k / e - 1) * template(A, lens_weight, step=8.0)
    hp.write_map(str(WORK / f"predicted_{part}.fits"), T, overwrite=True, dtype=np.float32)
    print("part", part, n, "volumes, largest predicted convergence", round(T.max(), 4))


def known_matter():
    """The control: matter that is known to be there. DESI's imaging galaxies at redshift 0.6 to 1 mark real matter; here
    their map is turned into the lensing it should cause, for galaxies that gather 2.1 times more strongly than matter."""
    g, m = galaxy_map()
    d = np.arange(1000, 4500, 5.0)
    n, w = galaxy_weight(d), lens_weight(d)
    x = hp.map2alm(hp.ud_grade(g * m, 512), lmax=LMAX, iter=3)
    c = hp.alm2cl(x) / m.mean()
    count = 150 * 3282.8  # some 150 galaxies per square degree in this bin: their random noise carries no matter
    print("galaxy power at multipoles 30, 100, 300:", c[[30, 100, 300]], "of which noise", 1 / count)
    x = hp.almxfl(x, np.clip(1 - 1 / count / np.maximum(c, 1e-12), 0, 1) * (w * n).sum() / (n * n).sum() / 2.1)
    hp.write_map(str(WORK / "predicted_6.fits"), hp.alm2map(x, 256, lmax=LMAX), overwrite=True, dtype=np.float32)


PARTS = dict(giants=[0], groups=[1, 2, 3, 4, 5], known_matter=[6], giants_soft=[7])


def predicted(name):
    T = sum(hp.read_map(str(WORK / f"predicted_{k}.fits")).astype(float) for k in PARTS[name])
    if not name.startswith("giants"):
        return T, [(np.array([0, 0, 1.0]), np.pi)]
    V = volumes()
    return T, [(V[k][0].c, V[k][0].rad + np.radians(12)) for k in SIX]


def together(name, n, seed=1, kind="lensing", seconds=100):
    """Natural scatter of the sum: the whole pattern turned rigidly to random orientations."""
    import time

    W, start = Weigher(*predicted(name), Sky(kind)), time.time()
    rng, o, t = np.random.default_rng(int(seed)), [], 0
    share = dict(giants=0.85, giants_soft=0.85, groups=0.70, known_matter=0.60)[name]
    v, m = np.stack(hp.pix2vec(32, np.arange(hp.nside2npix(32))), 1), hp.ud_grade(W.sky.mask, 32)
    while len(o) < int(n) and time.time() - start < float(seconds):
        t += 1
        R = Rotation.random(random_state=rng).as_matrix()
        if np.degrees(Rotation.from_matrix(R.T @ W.sky.R).magnitude()) < 25:
            continue
        if (W.rough * m[hp.vec2pix(32, *(R @ v.T))]).sum() / W.rough.sum() < share:
            continue
        o.append(W(R))
    o = np.array(o)
    s = o[:, 0].std()
    print(
        f"{name:12s} {kind} {len(o)} orientations of {t}, mean {o[:, 0].mean():+.3f}, scatter {s:.3f} (theory {W.sigma:.3f}); all that is claimed would be {1 / s:.1f} scatters",
        flush=True,
    )
    save_part(name, kind, seed, o)


def stack(part, n=256, width=1037.0, turns=10):
    """For the pictures, made after the look: the lensing maps of all groups of one slice on top of each other, each group turned until its long side
    lies flat and drawn to the same scale (width in Mpc). From Planck's map, as the claims predict it, and from random places."""
    from other_groups import SLICES, find_groups

    sky, k = Sky("lensing"), np.arange(LMAX + 1)
    noise = np.loadtxt(PLANCK_DIR / "pr3/COM_Lensing_4096_R3.00/MV/nlkk.dat")[: LMAX + 1, 1]
    f = np.clip(1 - noise / sky.total, 0, 1) * np.exp(-0.5 * k * (k + 1) * np.radians(1.2) ** 2)  # Wiener filter, slightly blurred
    smooth = lambda m: hp.alm2map(hp.almxfl(sky.band(hp.map2alm(m, lmax=LMAX, iter=1)), f), NS, lmax=LMAX)
    planck = smooth(sky.map)
    y, x = (np.mgrid[0:n, 0:n] + 0.5 - n / 2) * -width / n
    G, N, L, X, w, lab, big = find_groups(*SLICES[int(part) - 1])
    places = [TO_GALACTIC] + [Rotation.random(random_state=np.random.default_rng(1000 + i)).as_matrix() for i in range(turns)]
    out, weight, claim = np.zeros((1 + turns, n, n)), np.zeros((1 + turns, n, n)), np.zeros((n, n))
    for g in big:
        A = Shape([X[lab == g]])
        found, expected = A.count(G)
        T = hp.ud_grade((found / expected - 1) * template(A, lens_weight, step=8.0), NS)
        i = np.flatnonzero(T)
        q, t = sky.v[i], T[i]
        c = (q * t[:, None]).sum(0) / np.linalg.norm((q * t[:, None]).sum(0))
        east = np.cross([0, 0, 1.0], c) / np.linalg.norm(np.cross([0, 0, 1.0], c))
        north = np.cross(c, east)
        u = np.stack([q @ east, q @ north], 1) / (q @ c)[:, None]
        a = np.linalg.eigh((u * t[:, None]).T @ u)[1][:, 1]  # the long side
        flat = a[0] * east + a[1] * north
        v = c + (x[..., None] * flat + y[..., None] * np.cross(c, flat)) / np.linalg.norm(A.pts, axis=1).mean()
        v = v.reshape(-1, 3) / np.linalg.norm(v.reshape(-1, 3), axis=1)[:, None]
        see = lambda m, R: hp.get_interp_val(m, *hp.vec2ang(v @ R.T)).reshape(n, n)
        for j, R in enumerate(places):
            m = see(sky.mask, R)
            out[j] += m * see(planck, R)
            weight[j] += m
            if j == 0:
                claim += m * see(smooth(T), np.eye(3))
    np.savez(WORK / f"stack_{part}.npz", out=out, weight=weight, claim=claim, groups=len(big))
    print("part", part, len(big), "groups")


def look():
    """The one look at the volumes themselves."""
    rows = []
    for kind, names in (("lensing", list(volumes())), ("lensing_PR3", list(volumes())), ("galaxies", list(volumes())[:5])):
        sky = Sky(kind)
        for k in names:
            W, claim = single(k, sky)
            a, b = W()
            rows.append(dict(volume=k, map=kind, claimed=claim, extra_density=round(a, 4), share_seen=round(b, 3)))
            print(rows[-1], flush=True)
        if kind != "galaxies":
            for k in ("giants", "giants_soft", "groups", "known_matter"):
                a, b = Weigher(*predicted(k), sky)()
                rows.append(dict(volume=k, map=kind, claimed=1, extra_density=round(a, 4), share_seen=round(b, 3)))
                print(rows[-1], flush=True)
    write_table("weigh_look.csv", rows)


if __name__ == "__main__":
    globals()[sys.argv[1]](*sys.argv[2:])
