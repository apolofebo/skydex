"""Look for separate reports on the proposed paths in the MPC Isolated Tracklet File."""

from dynamics import *
import geom as g
import gzip
from datetime import date

D = pd.read_csv("catalog.csv")
T = np.arange(56610.0, 61401.0, 1.0)
ob = g.eph[0, 3].compute(T + 2400000.5).T / g.au
paths = []
for r in D.itertuples():
    u = calc(np.array([r.x, r.y, r.z, r.vx, r.vy, r.vz]), T, ob)
    paths.append(np.array(ang(u)).T)
paths = np.array(paths)
rows = []
with gzip.open("itf.gz", "rb") as fh:
    for i, l in enumerate(fh):
        if (
            l[32:34] not in {b"12", b"13", b"14", b"19", b"20", b"21", b"22", b"23"}
            or l[15:19] < b"2013"
            or l[44:45] not in {b"+", b"-"}
        ):
            continue
        try:
            ra = 15 * (int(l[32:34]) + int(l[35:37]) / 60 + float(l[38:44]) / 3600)
            dec = (int(l[45:47]) + int(l[48:50]) / 60 + float(l[51:56]) / 3600) * (
                -1 if l[44:45] == b"-" else 1
            )
            if not -26 < dec < 22:
                continue
            t = (
                (date(int(l[15:19]), int(l[20:22]), 1) - date(1858, 11, 17)).days
                + float(l[23:32])
                - 1
            )
            j = round(t - T[0])
            if not 0 <= j < len(T):
                continue
            if any(abs(a - ra) < 0.04 and abs(b - dec) < 0.04 for a, b in paths[:, j]):
                rows.append(
                    [
                        i + 1,
                        l[5:12].decode().strip(),
                        l[77:80].decode().strip(),
                        t,
                        ra,
                        dec,
                    ]
                )
        except (ValueError, UnicodeError):
            continue
d = pd.DataFrame(rows, columns="line tag site t ra dec".split())
print(i + 1, "lines", len(d), "near")
t, ob, v, ok = g.sky(d.t.values, d.site)
for r in D.itertuples():
    u = calc(np.array([r.x, r.y, r.z, r.vx, r.vy, r.vz]), t, ob)
    dist = norm(u - axes(d.ra.values, d.dec.values)[0]) * sec
    print(r.name, "within 10 arcsec", sum(dist < 10), "closest")
    print(
        d.assign(distance=dist, known_site=ok)
        .nsmallest(3, "distance")
        .to_string(index=False)
    )
