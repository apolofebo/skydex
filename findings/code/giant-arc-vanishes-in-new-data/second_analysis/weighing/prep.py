# lensing maps, L 8..400, on nside 512, galactic, times common mask, and back to alm. "dat" is already free of the mean field; dat - mf ("dm") is kept to show the difference
import numpy as np, healpy as hp, os

P = os.environ["ARC_DATA"] + "/planck/"
O = os.environ["ARC_WORK"] + "/second_weighing/"
os.makedirs(O, exist_ok=True)
NS, LM = 512, 400
m4, m3 = (hp.read_map(P + f, dtype=np.float32) for f in ("pr4/PR4_variations/mask.fits.gz", "pr3/COM_Lensing_4096_R3.00/mask.fits.gz"))
M = hp.ud_grade(m4 * m3, NS).astype(np.float64)
np.save(O + "mask_512.npy", M)
np.save(O + "mk_mask.npy", hp.map2alm(M, lmax=LM, iter=1))
hpass = (np.arange(LM + 1) >= 8).astype(float)
V, R = P + "pr4/PR4_variations/PR42018like_klm_", P + "pr3/COM_Lensing_4096_R3.00/MV/"


def save(tag, k):
    m = hp.alm2map(hp.almxfl(k, hpass), NS, lmax=LM)
    np.save(O + f"map_{tag}.npy", m.astype(np.float32))
    np.save(O + f"mk_{tag}.npy", hp.map2alm(m * M, lmax=LM, iter=1))
    print(tag, "rms in mask %.4f" % np.sqrt((m**2 * M).sum() / M.sum()), flush=True)


for tag, d, f, lin in (
    ("pr4mv", V + "dat_MV.fits", V + "mf_MV.fits", 2048),
    ("pr4tt", V + "dat_TT.fits", None, 2048),
    ("pr4pp", V + "dat_PP.fits", None, 2048),
    ("pr3mv", R + "dat_klm.fits", R + "mf_klm.fits", 4096),
):
    a = hp.resize_alm(hp.read_alm(d), lin, lin, LM, LM)
    save(tag, a)
    if f:
        save(tag + "dm", a - hp.resize_alm(hp.read_alm(f), lin, lin, LM, LM))
