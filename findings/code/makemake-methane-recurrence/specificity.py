"""Explore other spacings and the reflected continuum required at the central group."""

import numpy as np
import pandas as pd

from replay import IQ, LINES, ROOT, masks, weights


def test():
    spec = pd.read_csv(ROOT / "spectra.csv")
    rows = []
    scales = np.arange(50, 151) / 100
    s = {}
    for key in ["jw3", "jw4", "jw5", "jw6"]:
        z = spec[spec.key == key]
        w = z.um.values
        y = z.r22.values
        C = LINES[IQ]
        d = (w - C) * 1000
        side = (abs(d) >= 2) & (abs(d) < 4)
        A, B = masks(w)
        near = np.polyval(np.polyfit(d[side], y[side], 1), d)
        core = np.exp(-0.5 * (d / 0.7) ** 2) * (abs(d) < 2)
        core /= core.sum()
        baseline = core @ near
        # Smooth solar shape only. This does not contain Fraunhofer lines.
        solar = w**-3 / np.expm1(14387.77 / (5772 * w))
        solar *= baseline / (core @ solar)
        # Spectral pattern around a fixed centre. Keep each alternative away from Q.
        t = C + (np.delete(LINES, IQ) - C)[None, :] * scales[:, None]
        H = weights(w, t.ravel()) @ y
        s[key] = H.reshape(t.shape).mean(axis=1)
        # Check the five R groups and four P groups independently.
        m = weights(w, LINES) @ y
        shifts = np.arange(-3, 4) * 0.000665
        q = weights(w, C + shifts) @ y
        others = np.stack(
            [weights(w, np.delete(LINES, IQ) + shift) @ y for shift in shifts]
        ).mean(axis=1)
        rows.append(
            dict(
                key=key,
                continuum=baseline,
                Q_over_cont=(A @ y) / baseline,
                planck_Q=A @ solar,
                planck_other=B @ solar,
                R=m[:IQ].mean(),
                P=m[IQ + 1 :].mean(),
                Q_peak_nm=1000 * shifts[q.argmax()],
                other_peak_nm=1000 * shifts[others.argmax()],
            )
        )
    table = pd.DataFrame(s)
    table.insert(0, "scale", scales)
    table["mean"] = table.iloc[:, 1:].mean(axis=1)
    return pd.DataFrame(rows), table


if __name__ == "__main__":
    t, s = test()
    print(t.set_index("key").T.round(6))
    print(s.nlargest(6, "mean").round(4))
    for f, v in [("continuum.csv", t), ("spacing.csv", s)]:
        p = ROOT / f
        if p.exists():
            pd.testing.assert_frame_equal(pd.read_csv(p), v, atol=2e-6)
