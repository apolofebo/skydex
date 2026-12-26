from spectra import *
from scipy.signal import find_peaks


def peaks(c):
    idx = find_peaks(c, prominence=0.025, height=0.10, distance=18)[0]
    idx = idx[abs(lag[idx]) < 65]
    idx = idx[np.argsort(-c[idx])]

    def peak(z):
        return lag[z] - 0.5 * (c[z + 1] - c[z - 1]) / (c[z + 1] - 2 * c[z] + c[z - 1])

    return [peak(z) for z in idx[:2]] + [np.nan] * (2 - min(2, len(idx)))


if __name__ == "__main__":
    v = pd.read_csv("visits.csv")
    a = pd.read_csv("cross.csv").to_numpy().reshape(len(v), 3, -1)
    for j, s in enumerate(v.itertuples()):
        print(
            j,
            s.name[13:-9],
            round(s.v_apogee, 2),
            np.round(peaks(a[j].mean(axis=0)), 1),
            np.round([peaks(z) for z in a[j]], 1).ravel(),
        )
