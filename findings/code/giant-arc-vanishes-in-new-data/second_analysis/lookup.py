# sky lookup of the entry/exit distance of the two hulls, for fast tests of rotated copies of the arc
import numpy as np
from geom import *

R0, R1, D0, D1, ST = 199.0, 227.0, 34.0, 44.5, 0.04


def build():
    hs, _ = load_arc(700)
    ra = np.arange(R0 + ST / 2, R1, ST)
    de = np.arange(D0 + ST / 2, D1, ST)
    A, B = np.meshgrid(ra, de, indexing="ij")
    u = unit(A.ravel(), B.ravel())
    out = []
    for h in hs:
        lo = np.full(len(u), np.nan)
        hi = lo.copy()
        # only directions near the hull
        v = h.verts / np.linalg.norm(h.verts, axis=1)[:, None]
        vra = np.degrees(np.arctan2(v[:, 1], v[:, 0])) % 360
        vde = np.degrees(np.arcsin(v[:, 2]))
        s = np.where((A.ravel() > vra.min() - 0.1) & (A.ravel() < vra.max() + 0.1) & (B.ravel() > vde.min() - 0.1) & (B.ravel() < vde.max() + 0.1))[0]
        for i in range(0, len(s), 20000):
            j = s[i : i + 20000]
            lo[j], hi[j] = h.chord(u[j])
        out += [lo.reshape(A.shape), hi.reshape(A.shape)]
    np.savez(WORK + "lookup.npz", lo1=out[0], hi1=out[1], lo2=out[2], hi2=out[3])
    # check volume
    cosd = np.cos(np.radians(B))
    w = np.radians(ST) ** 2 * cosd
    for a, b in ((0, 1), (2, 3)):
        print(
            "lookup volume",
            np.nansum(w * (out[b] ** 3 - out[a] ** 3) / 3),
            "hull",
            hs[a // 2].vol,
            "solid angle deg2",
            (np.isfinite(out[a]) * cosd).sum() * ST**2,
        )
    un = np.isfinite(out[0]) | np.isfinite(out[2])
    print("union solid angle", (un * cosd).sum() * ST**2)


class LK:
    def __init__(s):
        d = np.load(WORK + "lookup.npz")
        s.a = [d[k] for k in ("lo1", "hi1", "lo2", "hi2")]
        # centre direction & angular radius
        un = np.isfinite(s.a[0]) | np.isfinite(s.a[2])
        i, j = np.where(un)
        u = unit(R0 + ST * (i + 0.5), D0 + ST * (j + 0.5))
        c = u.mean(0)
        s.c = c / np.linalg.norm(c)
        s.cosr = (u @ s.c).min() - 1e-4

    def get(s, u):
        """u in arc frame -> lo1,hi1,lo2,hi2"""
        ra = np.degrees(np.arctan2(u[:, 1], u[:, 0])) % 360
        de = np.degrees(np.arcsin(np.clip(u[:, 2], -1, 1)))
        i = np.floor((ra - R0) / ST).astype(int)
        j = np.floor((de - D0) / ST).astype(int)
        n, m = s.a[0].shape
        ok = (i >= 0) & (i < n) & (j >= 0) & (j < m)
        r = []
        for a in s.a:
            x = np.full(len(u), np.nan)
            x[ok] = a[i[ok], j[ok]]
            r.append(x)
        return r


def rand_rot(c_new, c_old, psi):
    """rotation taking c_old to c_new with position-angle twist psi"""
    from scipy.spatial.transform import Rotation as Ro

    ax = np.cross(c_old, c_new)
    s = np.linalg.norm(ax)
    co = c_old @ c_new
    if s < 1e-12:
        A = Ro.identity()
    else:
        A = Ro.from_rotvec(ax / s * np.arctan2(s, co))
    return (Ro.from_rotvec(np.asarray(c_new) * psi) * A).as_matrix()


if __name__ == "__main__":
    build()
