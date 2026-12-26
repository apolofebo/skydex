"""Apply the full centroid and aperture test to the same sky displacements as the 2019 check."""

from pixels import *

r = pd.read_csv("complete.csv").query("date=='2019-06-02'").iloc[0]
z = pd.read_csv("translated.csv").set_index("file").loc[r.file].values
S = np.arange(-10, 11) * 1.8
off = np.array([[0.0, 0.0]] + [(a, b) for a in S for b in S if np.hypot(a, b) > 3.5])
result = []
for (x, y), score in zip(off, z):
    if score > 3:
        e, n, s, raw, w, g, m, *_ = evalstamp(r, (x, y), "det")
        dist = np.hypot(e - x, n - y)
        result.append(
            [
                x,
                y,
                score,
                s,
                dist,
                w,
                m,
                bool(s > 4.5 and 0.65 <= w <= 1.4 and m < 1.15 and dist < 0.6),
            ]
        )
d = pd.DataFrame(
    result, columns=["x", "y", "score", "sn", "offset", "width", "mis", "use"]
)
d.to_csv("june2019_null.csv", index=False)
print(
    "2019",
    len(d),
    "over 3, passing controls",
    d.use.iloc[1:].sum(),
    "as strong",
    sum(d.use.iloc[1:] & (d.score.iloc[1:] >= d.score.iloc[0])),
    "of",
    sum(np.isfinite(z[1:])),
)
