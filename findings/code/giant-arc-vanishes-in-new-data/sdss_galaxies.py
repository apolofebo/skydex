"""Luminous red galaxies with measured distances from SDSS (eBOSS DR16), counted in the arc and both rings: an older and
thinner map than DESI's that covers the Big Ring. usage: python sdss_galaxies.py design | places NAME N SEED | join | look"""

import sys
import numpy as np
from lib import *

LOW, HIGH = 0.7178, 0.8663


def load():
    """Galaxies and random points in the form that Field expects. The published weights are multiplied, as eBOSS does."""
    import fitsio

    out, keep = [], []
    for kind in ("data", "random"):
        d = fitsio.read(DATA / f"eboss/eBOSS_LRG_clustering_{kind}-NGC-vDR16.fits")
        d = d[(d["Z"] > LOW) & (d["Z"] < HIGH)]
        if kind == "random" and len(d) > 1500000:
            d = d[np.random.default_rng(1).random(len(d)) < 1500000 / len(d)]
        t = np.zeros(len(d), dtype=[("RA", float), ("DEC", float), ("Z", float), ("WEIGHT", float), ("PHOTSYS", "S1")])
        for k in ("RA", "DEC", "Z"):
            t[k] = d[k]
        t["WEIGHT"], t["PHOTSYS"] = d["WEIGHT_SYSTOT"] * d["WEIGHT_CP"] * d["WEIGHT_NOZ"], b"N"
        out.append(t)
    return out


def regions():
    from weigh import big_ring, volumes

    return {k: v for k, v in volumes().items() if k.startswith(("Giant", "Big"))}


def design():
    """Random points only: how much of each volume has eBOSS seen, and how many galaxies does it expect there?"""
    import healpy as hp
    from giant_ring import scattered

    d, r = load()
    ns = 128
    n = np.bincount(hp.vec2pix(ns, *vec(r["RA"], r["DEC"]).T), minlength=hp.nside2npix(ns))
    typical, rows = np.median(n[n > 0]), []
    f = d["WEIGHT"].sum() / r["WEIGHT"].sum()  # the total number only
    print(
        len(d), "galaxies and", len(r), "random points in the slice,", round((n > 0).sum() * hp.nside2pixarea(ns, True)), "square degrees"
    )
    R = vec(r["RA"], r["DEC"]) * PAPER.dc(r["Z"])[:, None]
    rng = np.random.default_rng(1)
    for k, (A, claim) in regions().items():
        z = 1 - rng.random(3000000) * (1 - np.cos(A.rad))
        t, e = rng.random(3000000) * 2 * np.pi, np.sqrt(1 - z**2)
        x = np.cross([0, 0, 1.0], A.c)
        x /= np.linalg.norm(x)
        D = (A.dmin**3 + rng.random(3000000) * (A.dmax**3 - A.dmin**3)) ** (1 / 3)
        U = np.stack([e * np.cos(t), e * np.sin(t), z], 1) @ np.stack([x, np.cross(A.c, x), A.c]) * D[:, None]
        U = U[A.inside(U)]
        c = n[hp.vec2pix(ns, *(U / np.linalg.norm(U, axis=1)[:, None]).T)]
        near = R @ A.c > np.linalg.norm(R, axis=1) * np.cos(A.rad)
        e = r["WEIGHT"][near][A.inside(R[near])].sum() * f
        rows.append(dict(volume=k, share_seen=round((c > typical / 3).mean(), 3), galaxies_expected=round(e, 1), claimed=claim))
        print(rows[-1])
    write_table("sdss_design.csv", rows)


def places(name, n=100, seed=3, seconds=100):
    """Natural scatter: the volume on random places of the same map, its own place left out."""
    import time

    F, (A, claim), rng, rows = Field(*load(), LOW, HIGH), regions()[name], np.random.default_rng(int(seed)), []
    home, start = F.excess(A)[1], time.time()
    while len(rows) < int(n) and time.time() - start < seconds:
        u = F.rv[rng.integers(len(F.rv))]
        if u @ A.c > np.cos(np.radians(8)):
            continue
        x = F.excess(A, random_rot(A.c, u, rng))
        if x[1] > 0.6 * home:
            rows.append(
                dict(volume=name, found=round(x[0], 1), expected=round(x[1], 1), deg_from_home=round(np.degrees(np.arccos(u @ A.c)), 1))
            )
    e = np.array([r["found"] / r["expected"] - 1 for r in rows])
    print(
        f"{name:28s} {len(e)} places, mean {e.mean():+.3f}, scatter {e.std():.3f}, largest {e.max():+.2f}; {home:.0f} galaxies expected at home; claimed {claim:+.2f} = {claim / e.std():.1f} scatters",
        flush=True,
    )
    (WORK / "sdss").mkdir(exist_ok=True)
    write_table(WORK / "sdss" / f"{name.replace(' ', '_').replace(',', '')}_{seed}.csv", rows)


def join():
    rows = [r for f in sorted((WORK / "sdss").glob("*.csv")) for r in read_table(f)]
    write_table("sdss_random_places.csv", rows)


def look():
    """The count in the volumes themselves."""
    F, rows = Field(*load(), LOW, HIGH), []
    for k, (A, claim) in regions().items():
        w, e, n, m = F.excess(A)
        rows.append(dict(volume=k, claimed=claim, galaxies=n, weighted=round(w, 1), expected=round(e, 1), excess=round(w / e - 1, 4)))
        print(rows[-1])
    write_table("sdss_look.csv", rows)


if __name__ == "__main__":
    globals()[sys.argv[1]](*sys.argv[2:])
