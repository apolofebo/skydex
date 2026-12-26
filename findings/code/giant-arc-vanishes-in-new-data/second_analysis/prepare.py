# Measurement 2 preparation: sightline tables
import numpy as np, fitsio, time
from geom import unit, DATA, WORK
from scipy.spatial import cKDTree

t0 = time.time()
f = DATA + "desi/QSO_cat_iron_cumulative_v0.fits"
q = fitsio.read(
    f,
    columns=[
        "TARGETID",
        "SURVEY",
        "PROGRAM",
        "TILEID",
        "Z",
        "ZWARN",
        "TARGET_RA",
        "TARGET_DEC",
        "FLUX_G",
        "FLUX_R",
        "EBV",
        "TSNR2_LYA",
        "TSNR2_QSO",
        "COADD_FIBERSTATUS",
        "LASTNIGHT",
    ],
)
sv = np.char.strip(q["SURVEY"].astype(str))
pr = np.char.strip(q["PROGRAM"].astype(str))
md = (sv == "main") & (pr == "dark")
print("main/dark rows", md.sum(), time.time() - t0, flush=True)
a = fitsio.read(
    DATA + "desi/MgII-Absorbers-DR1.fits",
    columns=["TARGETID", "RA", "DEC", "Z_QSO", "EW_2796", "Z_MGII", "TSNR2_LYA", "TSNR2_QSO", "ZWARN", "LINE_SNR_MIN", "CONTINUUM_METHOD"],
)
q = q[md]
key = q["TARGETID"].astype("i8")
o = np.lexsort((q["TILEID"], key))
q = q[o]
key = key[o]
dup = (key[1:] == key[:-1]) & (q["TILEID"][1:] == q["TILEID"][:-1])
print("duplicate target+tile rows", dup.sum())
u, first, cnt = np.unique(key, return_index=True, return_counts=True)
ts = np.add.reduceat(q["TSNR2_LYA"].astype("f8"), first)
tq = np.add.reduceat(q["TSNR2_QSO"].astype("f8"), first)
print("unique main dark QSO", len(u), "multi", (cnt > 1).sum())
# redshift scatter among rows
zmin = np.minimum.reduceat(q["Z"], first)
zmax = np.maximum.reduceat(q["Z"], first)
print("QSOs with inconsistent z among tiles", ((zmax - zmin) > 0.02).sum())
# check TSNR2 sum against absorber catalogue
i = np.searchsorted(u, a["TARGETID"])
i = np.clip(i, 0, len(u) - 1)
m = u[i] == a["TARGETID"]
print("absorbers matched to main/dark QSO list", m.sum(), "of", len(a))
rat = ts[i[m]] / a["TSNR2_LYA"][m]
print("TSNR2_LYA sum/abs-cat percentiles", np.percentile(rat, [0, 1, 5, 16, 50, 84, 95, 99, 100]))
for n in (1, 2, 3, 4, 5):
    s = cnt[i[m]] == n
    print("  ntile rows", n, s.sum(), np.percentile(rat[s], [1, 5, 16, 50, 84, 95, 99]))
rq = tq[i[m]] / a["TSNR2_QSO"][m]
print("TSNR2_QSO ratio", np.percentile(rq, [1, 5, 16, 50, 84, 95, 99]))
dz = a["Z_QSO"][m] - q["Z"][first][i[m]]
print("zqso differences", np.percentile(dz, [0, 0.5, 2, 50, 98, 99.5, 100]), "frac |dz|>0.01", (np.abs(dz) > 0.01).mean())
print("unmatched", (~m).sum(), "ZWARN of matched parent", np.unique(q["ZWARN"], return_counts=True)[0][:10])
# any wide-z inconsistent
np.savez(
    WORK + "desi_qso.npz",
    tid=u,
    ra=q["TARGET_RA"][first],
    dec=q["TARGET_DEC"][first],
    z=q["Z"][first],
    zmin=zmin,
    zmax=zmax,
    fg=q["FLUX_G"][first],
    fr=q["FLUX_R"][first],
    ebv=q["EBV"][first],
    t=ts,
    tq=tq,
    nt=cnt,
    zw=q["ZWARN"][first],
)
print("desi done", time.time() - t0, flush=True)
s = fitsio.read(
    DATA + "sdss/DR16Q_v4.fits",
    columns=["RA", "DEC", "PLATE", "MJD", "FIBERID", "Z", "SN_MEDIAN_ALL", "PSFMAG", "IS_QSO_FINAL", "BAL_PROB", "NSPEC", "NSPEC_BOSS", "THING_ID"],
)
print("DR16Q", len(s), "IS_QSO_FINAL", np.unique(s["IS_QSO_FINAL"], return_counts=True))
b = fitsio.read(
    DATA + "anand/SDSS_DR16_QSO_based_MgII_Absorber_Catalog.fits",
    columns=["PLATE", "MJD", "FIBER_ID", "RA_QSO", "DEC_QSO", "Z_QSO", "Z_ABS", "REST_EW_MGII_2796", "SNR_QSO_MEDIAN", "PARENT_QSO_ID"],
)
ks = s["PLATE"].astype("i8") * 10**10 + s["MJD"].astype("i8") * 10**4 + s["FIBERID"].astype("i8")
kb = b["PLATE"].astype("i8") * 10**10 + b["MJD"].astype("i8") * 10**4 + b["FIBER_ID"].astype("i8")
print("dup keys in DR16Q", len(ks) - len(np.unique(ks)))
o = np.argsort(ks)
i = np.clip(np.searchsorted(ks[o], kb), 0, len(ks) - 1)
m = ks[o][i] == kb
print("Anand matched by plate-mjd-fiber", m.sum(), "of", len(b))
print("SN ratio DR16Q/Anand", np.percentile(s["SN_MEDIAN_ALL"][o][i[m]] / b["SNR_QSO_MEDIAN"][m], [1, 16, 50, 84, 99]))
dz = b["Z_QSO"][m] - s["Z"][o][i[m]]
print("dz", np.percentile(dz, [0, 1, 50, 99, 100]))
print("min SN with absorbers", np.percentile(s["SN_MEDIAN_ALL"][o][i[m]], [0, 1, 5, 50]), "zq range", b["Z_QSO"].min(), b["Z_QSO"].max())
np.savez(
    WORK + "sdss_qso.npz",
    ra=s["RA"],
    dec=s["DEC"],
    z=s["Z"],
    sn=s["SN_MEDIAN_ALL"],
    plate=s["PLATE"],
    mjd=s["MJD"],
    fiber=s["FIBERID"],
    mag=s["PSFMAG"],
    key=ks,
)
np.savez(WORK + "anand.npz", key=kb, zabs=b["Z_ABS"], ew=b["REST_EW_MGII_2796"], zq=b["Z_QSO"], ra=b["RA_QSO"], dec=b["DEC_QSO"])
np.savez(
    WORK + "desi_abs.npz",
    tid=a["TARGETID"],
    zabs=a["Z_MGII"],
    ew=a["EW_2796"],
    zq=a["Z_QSO"],
    ra=a["RA"],
    dec=a["DEC"],
    t=a["TSNR2_LYA"],
    tq=a["TSNR2_QSO"],
    snr=a["LINE_SNR_MIN"],
    zw=a["ZWARN"],
    med=(a["CONTINUUM_METHOD"].astype("U3") == "Med"),
)
print("done", time.time() - t0)
