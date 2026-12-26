"""Offline analysis from the aperture spectra and derived spatial maps."""

from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent
LINES = pd.read_csv(ROOT / "groups.csv").micron.values
IQ = np.argmin(abs(LINES - 3.313))


def weights(w, centers, width=0.7):
    # Radius in nm. Both the constant and linear terms vanish on the actual grid.
    x = (w[None, :] - np.atleast_1d(centers)[:, None]) * 1000
    core = np.exp(-0.5 * (x / width) ** 2) * (abs(x) < 2)
    core /= core.sum(axis=1, keepdims=True)
    b = (abs(x) >= 2) & (abs(x) < 4)
    z = x - (b * x).sum(axis=1, keepdims=True) / b.sum(axis=1, keepdims=True)
    side = b * (
        1 / b.sum(axis=1, keepdims=True)
        + z
        * (z * core).sum(axis=1, keepdims=True)
        / (z * z * b).sum(axis=1, keepdims=True)
    )
    return core - side


def masks(w, width=0.7):
    W = weights(w, LINES, width)
    return W[IQ], np.delete(W, IQ, axis=0).mean(axis=0)


def analyze():
    visits = pd.read_csv(ROOT / "visits.csv").set_index("key")
    spec = pd.read_csv(ROOT / "spectra.csv")
    offset = pd.read_csv(ROOT / "offsets.csv")
    stamps = pd.read_csv(ROOT / "stamps.csv")
    results = []
    shifts = []
    tests = []
    lines = []
    for key in visits.index[1:5]:
        z = spec[spec.key == key]
        bk = spec[spec.key == visits.bkg[key]]
        off = offset[offset.key == key]
        assert np.max(z.r22_bad) == 0
        assert np.allclose(z.um, bk.um)
        w = z.um.values
        q, o = masks(w)
        W = weights(w, LINES)
        v = W @ z.r22.values
        lines.append(dict(key=key, **{f"{c:.5f}": val for c, val in zip(LINES, v)}))
        # Controls at shifted wavelengths. Keep all other methane lines in the spectra.
        # For off-Q stacks omit any group that would intersect the Q feature.
        delta = np.arange(-108, 109) * 0.000665
        sh = weights(w, LINES[IQ] + delta) @ z.r22.values
        other = np.delete(LINES, IQ)[:, None] + delta
        f = (weights(w, other.ravel()) @ z.r22.values).reshape(other.shape)
        f[abs(other - LINES[IQ]) < 0.006] = np.nan
        mean = np.nanmean(f, axis=0)
        shifts.append(pd.DataFrame(dict(key=key, nm=delta * 1000, Q=sh, other=mean)))
        for radius in ["r15", "r22", "r30"]:
            for width in [0.5, 0.7, 1.0]:
                for tag, F in zip(["Q", "other"], masks(w, width)):
                    tests.append(
                        dict(
                            key=key,
                            radius=radius,
                            width=width,
                            feature=tag,
                            excess=F @ z[radius].values,
                        )
                    )
        for tag, F, ctrl in [("Q", q, sh), ("other", o, mean)]:
            target = F @ z.r22.values
            comparison = ctrl[abs(delta) >= 0.006]
            offset_scores = F @ off.iloc[:, 2:].values
            st = stamps[stamps.key == key]
            x, y, score = st.dx, st.dy, st[tag]
            dist = np.hypot(x, y)
            np.testing.assert_allclose(score[dist < 2.2].sum(), target, atol=2e-6)
            results.append(
                dict(
                    key=key,
                    feature=tag,
                    excess=target,
                    ctrl_rms=np.std(comparison),
                    above=np.sum(comparison >= target),
                    controls=len(comparison),
                    blank=F @ bk.r22.values,
                    offset_max=offset_scores.max(),
                    core=F @ z.core.values,
                    moon=F @ z.moon.values,
                    outer=score[(dist >= 2.2) & (dist < 4)].sum(),
                )
            )
    sh = pd.concat(shifts)
    for t in ["Q", "other"]:
        c = sh.groupby("nm")[t].mean()
        sub = c[abs(c.index) >= 6]
        print(
            t,
            "mean, off-line rms, shifted maximum, adjacent values",
            c.loc[0],
            sub.std(),
            sub.max(),
            c[abs(c.index) < 2.7].round(3).tolist(),
        )
    return pd.DataFrame(results), sh, pd.DataFrame(tests), pd.DataFrame(lines)


if __name__ == "__main__":
    results = analyze()
    for table, name in zip(results, ["scores", "shifts", "sensitivity", "lines"]):
        file = ROOT / (name + ".csv")
        if file.exists():
            pd.testing.assert_frame_equal(
                pd.read_csv(file), table.reset_index(drop=True), atol=2e-6
            )
    print(results[0].round(3).to_string(index=False))
    print(results[-1].round(3).to_string(index=False))
    print("Sensitivity grid minimum by visit")
    print(results[2].groupby(["key", "feature"]).excess.min().unstack().round(3))
    print("Controls at least as high as the three-visit mean after each deletion")
    for omitted in results[1].key.unique():
        avg = results[1][results[1].key != omitted].groupby("nm")[["Q", "other"]].mean()
        print(omitted, (avg[abs(avg.index) >= 6] >= avg.loc[0]).sum().to_dict())
