# rotation of alm into the frame of a volume: g(n_local)=f(R n_local); test of the convention, helper functions
import numpy as np, healpy as hp

LM = 400
G = hp.Rotator(coord=["C", "G"]).mat  # equatorial vector -> galactic vector


def frame(c, psi=0.0):  # matrix whose columns are the local axes x,y,z=c seen from outside
    c = np.asarray(c, float)
    e = np.cross([0, 0, 1.0], c)
    e /= np.linalg.norm(e)
    n = np.cross(c, e)
    x = e * np.cos(psi) + n * np.sin(psi)
    y = -e * np.sin(psi) + n * np.cos(psi)
    return np.stack([x, y, c], 1)


def to_local(alm, R, lmax=LM):  # alm of f(R n)
    a = np.array(alm, dtype=np.complex128)
    hp.rotate_alm(a, lmax=lmax, matrix=R.T)
    return a


_l, _m = hp.Alm.getlm(LM)
_w = np.where(_m == 0, 1.0, 2.0)


def dot(a, b):
    return float((_w * (a.real * b.real + a.imag * b.imag)).sum())


if __name__ == "__main__":
    import time

    rng = np.random.default_rng(1)
    l = np.arange(LM + 1)
    cl = np.exp(-l * (l + 1) * np.radians(3) ** 2)
    np.random.seed(2)
    a = hp.synalm(cl, lmax=LM)
    f = hp.alm2map(a, 128, lmax=LM)
    c = rng.normal(size=3)
    c /= np.linalg.norm(c)
    R = frame(c, 0.7)
    print("det", np.linalg.det(R))
    v = np.stack(hp.pix2vec(128, np.arange(hp.nside2npix(128))), 1)
    want = hp.get_interp_val(f, *hp.vec2ang(v @ R.T))  # f(R n)
    for nm, mat in (("R.T", R.T), ("R", R)):
        b = a.copy()
        t = time.time()
        hp.rotate_alm(b, lmax=LM, matrix=mat)
        t = time.time() - t
        got = hp.alm2map(b, 128, lmax=LM)
        print(nm, "correlation %.5f" % np.corrcoef(got, want)[0, 1], "time %.3f s" % t)
