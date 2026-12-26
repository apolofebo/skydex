from stat1 import *

targets = pd.read_csv("prisms.csv")


def frames():
    rows = []
    for target, g in targets.groupby("target"):
        if not (2000 < g.center.min() < 60000):
            continue
        z = np.array([np.loadtxt("pixels/" + k + ".csv", delimiter=",") for k in g.id])
        z -= np.median(z[:, R > 23], axis=1)[:, None, None]
        # Treat discordant positive spikes as cosmic rays in each exposure.
        keep = abs(z[0] - z[1]) <= np.maximum(
            8 * np.sqrt(2 * 50 + np.maximum(0, z.sum(0))),
            0.20 * np.maximum(0, z.mean(0)),
        )
        v = np.where(keep, z.mean(0), z.min(0))
        valid = v < np.max(v[R < 2]) * 1.3
        v = np.where(valid, v, 0)
        x, y, s, f = center(v)
        c = map_coordinates(v, [Y + 32 + y, X + 32 + x], order=3)
        flux = c[(abs(Y) <= 2) & (X >= -3) & (X <= 9)].sum()
        rows.append((target, list(g.id), x, y, flux, c / flux, z / flux, keep))
    return rows


def offset(r, sep, pa):
    t = np.radians(pa)
    return np.linalg.solve(matrix(r), [sep * np.sin(t), sep * np.cos(t)])
