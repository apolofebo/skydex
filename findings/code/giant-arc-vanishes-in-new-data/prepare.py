"""Working tables from the public catalogues: who was searched for gas clouds, how deeply, and what was found."""

import numpy as np, pandas as pd, fitsio
from scipy.spatial import cKDTree
from lib import *

ARCSEC = np.radians(1 / 3600)
native = lambda d, cols: pd.DataFrame({k: d[k].astype(d[k].dtype.newbyteorder("=")) for k in cols})


def searched_before(v):  # was this quasar searched by Zhu & Menard?
    a = [fitsio.read(DATA / f"zm/Searched_Quasars_{n}_107.fits") for n in ("SDSS_DR7", "BOSS_DR12")]
    T = cKDTree(vec(np.r_[a[0]["RA"], a[1]["RA"]], np.r_[a[0]["DEC"], a[1]["DEC"]]))
    return np.isfinite(T.query(v, distance_upper_bound=1.5 * ARCSEC)[0])


def desi():
    c = [
        "TARGETID",
        "Z",
        "TARGET_RA",
        "TARGET_DEC",
        "FLUX_G",
        "FLUX_R",
        "TSNR2_LYA",
        "MW_TRANSMISSION_G",
        "MW_TRANSMISSION_R",
        "SURVEY",
        "PROGRAM",
    ]
    q = fitsio.read(DATA / "desi/QSO_cat_iron_cumulative_v0.fits", columns=c)
    q = q[(np.char.strip(q["SURVEY"].astype(str)) == "main") & (np.char.strip(q["PROGRAM"].astype(str)) == "dark")]
    g = native(q, c[:-2]).groupby("TARGETID", sort=True)
    P = g.first().reset_index()
    P["TSNR2_LYA"], P["ZMED"] = g["TSNR2_LYA"].sum().values, g["Z"].median().values  # repeat visits add up
    for b in "GR":  # brightness before the Milky Way's dust: TSNR2 already allows for the dust
        P[f"FLUX_{b}"] /= P[f"MW_TRANSMISSION_{b}"].fillna(1).clip(0.2, 1)
    P["ZM"] = searched_before(vec(P.TARGET_RA.values, P.TARGET_DEC.values))
    P.drop(columns=["Z"]).to_pickle(WORK / "desi_quasars.pkl")
    m = fitsio.read(DATA / "desi/MgII-Absorbers-DR1.fits")
    i = np.minimum(np.searchsorted(P.TARGETID.values, m["TARGETID"]), len(P) - 1)
    M = native(m, ("TARGETID", "Z_QSO", "Z_MGII", "EW_2796"))
    M["parent"] = np.where(P.TARGETID.values[i] == m["TARGETID"], i, -1)
    M.to_pickle(WORK / "desi_clouds.pkl")
    print("DESI quasars", len(P), "searched before", P.ZM.sum(), "clouds", len(M))


def sdss():
    c = ["RA", "DEC", "Z", "SN_MEDIAN_ALL"]
    S = native(fitsio.read(DATA / "sdss/DR16Q_v4.fits", columns=c), c)
    v = vec(S.RA.values, S.DEC.values)
    a = fitsio.read(DATA / "anand/SDSS_DR16_QSO_based_MgII_Absorber_Catalog.fits")
    A = native(a, ("RA_QSO", "DEC_QSO", "Z_ABS", "REST_EW_MGII_2796"))
    d, i = cKDTree(v).query(vec(A.RA_QSO.values, A.DEC_QSO.values), distance_upper_bound=1.5 * ARCSEC)
    A["parent"] = np.where(np.isfinite(d), i, -1)
    A.to_pickle(WORK / "sdss_clouds.pkl")
    P = pd.read_pickle(WORK / "desi_quasars.pkl")
    d, i = cKDTree(vec(P.TARGET_RA.values, P.TARGET_DEC.values)).query(v, distance_upper_bound=1.5 * ARCSEC)
    S["DESI"], S["ZM"] = np.where(np.isfinite(d), i, -1), searched_before(v)
    S.to_pickle(WORK / "sdss_quasars.pkl")
    print("SDSS DR16 quasars", len(S), "searched before", S.ZM.sum(), "also in DESI", (S.DESI >= 0).sum(), "clouds", len(A))


def zhu_menard():
    """The list behind the Giant Arc: DR12 plus DR7 clouds, one entry per cloud, and the quasars searched."""
    a12, a7 = (fitsio.read(DATA / f"zm/Trimmed_{n}_107.fits") for n in ("BOSS_DR12", "SDSS_DR7"))
    v, keep = vec(a12["RA"], a12["DEC"]), np.ones(len(a12), bool)
    spec = np.stack([a12[k] for k in ("PLATE", "FIBER", "MJD")], 1)
    for i, j in cKDTree(v).query_pairs(1.5 * ARCSEC):
        if keep[i] and keep[j] and abs(a12["ZABS"][i] - a12["ZABS"][j]) < 0.002 and (spec[i] != spec[j]).any():
            keep[j if a12["SPEC_SNR_MEDIAN"][i] >= a12["SPEC_SNR_MEDIAN"][j] else i] = False
    b = a12[keep]
    q = cKDTree(vec(b["RA"], b["DEC"])).query_ball_point(vec(a7["RA"], a7["DEC"]), 1.5 * ARCSEC)
    new = np.array([not any(abs(b["ZABS"][k] - a7["ZABS"][i]) < 0.002 for k in q[i]) for i in range(len(a7))])
    names = (("ra", "RA"), ("dec", "DEC"), ("z", "ZABS"), ("ew", "REW_MGII_2796"))
    C = {k: np.r_[b[n].astype(float), a7[n][new].astype(float)] for k, n in names}
    # quasars with many visits show one cloud several times, at slightly different redshifts: keep one entry within 0.003
    u = vec(C["ra"], C["dec"])
    who = np.array([min(k) for k in cKDTree(u).query_ball_point(u, 1.5 * ARCSEC)])
    o = np.lexsort((C["z"], who))
    first = np.r_[True, (np.diff(who[o]) != 0) | (np.diff(C["z"][o]) > 0.003)]
    C = {k: x[o][first] for k, x in C.items()}
    np.savez(WORK / "zm_clouds.npz", **C)
    s7, s12 = (fitsio.read(DATA / f"zm/Searched_Quasars_{n}_107.fits") for n in ("SDSS_DR7", "BOSS_DR12"))
    ra, de, zq = (np.r_[s12[k], s7[k]] for k in ("RA", "DEC", "ZQSO"))
    v, keep = vec(ra, de), np.ones(len(ra), bool)
    keep[cKDTree(v).query_pairs(1.5 * ARCSEC, output_type="ndarray").max(1)] = False
    S = pd.read_pickle(WORK / "sdss_quasars.pkl")  # quality of the spectra from DR16Q
    d, i = cKDTree(vec(S.RA.values, S.DEC.values)).query(v[keep], distance_upper_bound=1.5 * ARCSEC)
    sn = np.where(np.isfinite(d), S.SN_MEDIAN_ALL.values[np.minimum(i, len(S) - 1)], np.nan)
    np.savez(WORK / "zm_quasars.npz", ra=ra[keep], dec=de[keep], zq=zq[keep], sn=np.nan_to_num(sn, nan=np.nanmedian(sn)))
    print("Zhu & Menard clouds", len(C["ra"]), "quasars searched", keep.sum())


def check_members():
    """The paper prints no member list. Ours was read off its sky map and matched to the catalogue; linking the
    catalogue at 95 Mpc must return the same groups of 44 and 11."""
    ra, de, z, main = arc_members()
    A = np.load(WORK / "zm_clouds.npz")
    s = (A["z"] >= ZLO) & (A["z"] <= ZHI)
    X = PAPER.xyz(A["ra"][s], A["dec"][s], A["z"][s])
    lab = fof(X, 95.0)
    d, i = cKDTree(X).query(PAPER.xyz(ra, de, z))
    for n, m in (("main", main), ("appendage", ~main)):
        u, c = np.unique(lab[i[m]], return_counts=True)
        sizes = [int((lab == k).sum()) for k in u]
        print(f"{n}: {m.sum()} members, farthest match {d[m].max():.2f} Mpc, linked groups {c.tolist()} of full size {sizes}")
    for n, P in zip(("main", "appendage"), arc_parts()):
        h = Hull(P)
        print(f"{n}: mean link {h.e.mean():.1f} Mpc, volume {h.vol:.3g} Mpc3")


if __name__ == "__main__":
    WORK.mkdir(exist_ok=True)
    desi()
    sdss()
    zhu_menard()
    check_members()
