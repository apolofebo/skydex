from pixels import *
import pandas as pd


def make():
    p = pd.read_csv("frozen.csv")
    b = p[p.date < "2019"]
    d = pd.read_csv("complete.csv")
    a = d[d.date < "2019"]
    K = np.arange(-3, 3.0001, 0.05)
    st = []
    aligned = []
    from scipy.signal import fftconvolve

    for r in a.itertuples(index=False):
        z = np.load("det/" + r.file + ".npz")
        im = z["stamp"]
        t = z["tpl"]
        m = b.set_index("key").loc[r.key]
        xy = np.arange(-10, 11) * 1.8
        M = np.array(
            [[0, 0]] + [(i, j) for i in xy for j in xy if np.hypot(i, j) > 3.5]
        )
        tr = (
            K[:, None, None] * m.sx * np.array([m.ex, m.ey])[None, None, :]
            + M[None, :, :]
        )
        loc = project(r, tr.reshape(-1, 2)) + len(im) // 2
        from scipy.ndimage import map_coordinates, uniform_filter

        H = im - np.nanmedian(im)
        H = np.nan_to_num(H)
        g = fftconvolve(H, t[::-1, ::-1], mode="same") - uniform_filter(H, 21)
        s = map_coordinates(g, loc[:, ::-1].T, order=1, cval=np.nan).reshape(
            tr.shape[:2]
        )
        s = (s - np.nanmedian(s[60, 1:])) / mad(s[60, 1:])
        st.append(s)
        print(
            r.file,
            "peak",
            K[np.nanargmax(s[:, 0])].round(2),
            round(float(np.nanmax(s[:, 0])), 2),
            flush=True,
        )
    for date in a.date.unique():
        S = np.nanmedian(np.stack(st)[a.date.values == date], axis=0)
        k = np.nanargmax(S[:, 0])
        scores = np.nanmax(S, axis=0)
        print(
            "SCAN",
            date,
            round(K[k], 2),
            round(float(scores[0]), 2),
            sum(scores[1:] >= scores[0]),
            "of",
            np.isfinite(scores[1:]).sum(),
            flush=True,
        )
    pd.DataFrame(np.stack(st)[:, :, 0], index=a.file, columns=K.round(2)).to_csv(
        "scans.csv"
    )


if __name__ == "__main__":
    make()
