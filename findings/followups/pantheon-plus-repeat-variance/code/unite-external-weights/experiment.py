from core import *

u = pd.read_csv("input/Unite_COSMO_HD_Metadata.csv", dtype={"CID": str})
hd = pd.read_csv(
    "input/Unite_COSMO_HD.txt", comment="#", sep=r"\s+", dtype={"CID": str}
)


def unite_cov():
    x = np.load("input/Unite_COSMO_covtot_inv_000.npz")
    N = int(x[x.files[0]].item())
    W = np.zeros((N, N))
    i, j = np.triu_indices(N)
    W[i, j] = x[x.files[1]]
    W[j, i] = W[i, j]
    U = la.inv(W)
    return (U + U.T) / 2


def xyz(ra, dec):
    r, b = np.deg2rad(ra), np.deg2rad(dec)
    return np.stack([np.cos(b) * np.cos(r), np.cos(b) * np.sin(r), np.sin(b)], 1)


sky = xyz(u.SN_RA, u.SN_DEC)


def events(p, t):
    pairs = cKDTree(p).query_pairs(
        2 * np.sin(np.radians(5 / 3600) / 2), output_type="ndarray"
    )
    i, j = pairs.T
    return components(pairs[abs(t[i] - t[j]) <= 5], N=len(t))


def cross():
    cand = cKDTree(sky).sparse_distance_matrix(
        cKDTree(pos), 2 * np.sin(np.radians(5 / 3600) / 2), output_type="ndarray"
    )
    i, j = cand["i"], cand["j"]
    k = (u.IDSURVEY.values[i] == d.IDSURVEY.values[j]) & (
        abs(u.PKMJD.values[i] - d.PKMJD.values[j]) <= 5
    )
    left, right = Counter(i[k]), Counter(j[k])
    return {a: b for a, b in zip(i[k], j[k]) if left[a] == 1 and right[b] == 1}


def q(C, y, gs):
    i, j = np.array([(i, g[0]) for g in gs for i in g[1:]]).T
    a = y[i] - y[j]
    V = C[np.ix_(i, i)] + C[np.ix_(j, j)] - C[np.ix_(i, j)] - C[np.ix_(j, i)]
    return (
        len(a),
        a @ la.solve(V, a, assume_a="pos"),
        np.sqrt(np.mean(a**2)),
        np.sqrt(np.mean(V.diagonal())),
    )
