# imaging red galaxies, third bin: find the frame, put on nside 512, alm in galactic frame
import os
import numpy as np, healpy as hp
from rot import *

O = os.environ["ARC_WORK"] + "/second_weighing/"
D = os.environ["ARC_DATA"] + "/imaging/main_lrg_lrg_s03_"
m = hp.read_map(D + "msk.hpx2048.fits.gz", dtype=np.float32)
d = hp.read_map(D + "del.hpx2048.fits.gz", dtype=np.float32)
print(
    "mask values",
    np.unique(m)[:5],
    "fsky %.4f" % m.mean(),
    "delta mean in mask %.4f rms %.3f min %.2f" % (d[m > 0].mean(), d[m > 0].std(), d[m > 0].min()),
)
v = np.stack(hp.pix2vec(256, np.arange(hp.nside2npix(256))))
mm = hp.ud_grade(m, 256)
for nm, V in (("if equatorial", (v, G @ v)), ("if galactic", (G.T @ v, v))):  # (equatorial vectors, galactic vectors)
    dec = np.degrees(np.arcsin(V[0][2]))
    b = np.degrees(np.arcsin(V[1][2]))
    ra = np.degrees(np.arctan2(V[0][1], V[0][0])) % 360
    print(
        nm,
        "covered share: |b|<10 %.3f, b>60 %.3f, Dec>80 %.3f, Dec<-70 %.3f, Dec 0..30 & b>40 %.3f"
        % tuple(mm[k].mean() for k in (abs(b) < 10, b > 60, dec > 80, dec < -70, (dec > 0) & (dec < 30) & (b > 40))),
    )
M = hp.ud_grade(m, 512).astype(float)
X = hp.ud_grade((d * m).astype(np.float32), 512).astype(float)
am, ax = hp.map2alm(M, lmax=LM, iter=1), hp.map2alm(X, lmax=LM, iter=1)
np.save(O + "g_mask_eq.npy", M.astype(np.float32))
np.save(O + "g_map_eq.npy", X.astype(np.float32))
# f_gal(n_gal)=f_eq(G^T n_gal): rotate with R=G^T
for nm, R in (("E", G.T), ("G", np.eye(3))):
    np.save(O + f"mk_gal_{nm}.npy", to_local(ax, R))
    np.save(O + f"mk_gmask_{nm}.npy", to_local(am, R))
