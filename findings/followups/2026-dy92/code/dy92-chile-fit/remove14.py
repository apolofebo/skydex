"""Remove a whole date both as moving exposures and from other dates' backgrounds."""

from motion import *
from stacks import maximize


def check(path=Path("cache")):
    z = dict(np.load(path / "tiles.npz"))
    out = []
    inputs = []
    masks = {}
    for day in (1, 3, 4, 5):
        use = np.array(
            [
                i
                for i, r in enumerate(x.itertuples(index=False))
                if r.band == "g" and int(r.date[-2:]) != day
            ]
        )
        vals = []
        w = []
        keep = []
        for j in use:
            if j == 4:
                continue
            idx, delta, a, ps, template, score = field(z, j, use)
            ar, _, wt = standard(*score(template(j), True), 12.0)
            vals.append(ar)
            w.append(wt)
            keep.append(j)
            inputs.append([day, j, len(idx), wt])
        val = np.average(vals, axis=0, weights=w)
        clip = np.average(np.clip(vals, -4, 4), axis=0, weights=w)
        u, v = np.meshgrid(np.arange(64, -65, -1) * step, np.arange(64, -65, -1) * step)
        ii = np.unravel_index(np.argmax(np.where(np.hypot(u, v) < 12, clip, -np.inf)), clip.shape)
        center = maximize(clip, [u[ii], v[ii]], 0.33)
        peak = maximize(val, center[:2], 0.48)
        out.append([day, *peak, *center])
        masks[f"linear{day}"] = val[48:81, 48:81].ravel()
        masks[f"clipped{day}"] = clip[48:81, 48:81].ravel()
    pd.DataFrame(out, columns="omit east north peak robust_e robust_n clip".split()).to_csv(
        "remove14.csv", index=False, float_format="%.10g"
    )
    pd.DataFrame(inputs, columns="omit idx count weight".split()).to_csv(
        "remove14_weights.csv", index=False, float_format="%.11g"
    )
    pd.DataFrame(masks).to_csv("remove14_fields.csv", index=False, float_format="%.7g")


if __name__ == "__main__":
    check()
