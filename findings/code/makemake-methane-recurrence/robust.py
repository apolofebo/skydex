"""Independent reductions with coarser continuum windows and pixel deletion tests."""

import numpy as np
import pandas as pd

from replay import IQ, LINES, ROOT, masks


def challenge():
    spec = pd.read_csv(ROOT / "spectra.csv")
    stamps = pd.read_csv(ROOT / "stamps.csv")
    rows = []
    for key in ["jw2", "jw3", "jw4", "jw5", "jw6"]:
        z = spec[spec.key == key]
        w = z.um.values
        # Common broad passband tests recurrence across gratings without fitting the peak.
        k = (w - 3.313) * 1000
        a = abs(k) <= 3
        b = (abs(k) > 4) & (abs(k) <= 7)
        x = z.r22.values
        base = np.polyval(np.polyfit(k[b], x[b], 1), k[a])
        box = np.mean(x[a] - base)
        row = dict(key=key, broad=box, baseline=np.mean(base))
        if key != "jw2":
            s = stamps[stamps.key == key]
            d = np.hypot(s.dx, s.dy)
            for col, F in zip(["Q", "other"], masks(w)):
                val = s.loc[d < 2.2, col].values
                row[col + "_drop_brightest_two"] = np.sort(val)[:-2].sum()
                row[col + "_no_sky"] = F @ (x + (d < 2.2).sum() * z.sky_per_pix.values)
                i = 0 if col == "Q" else 1
                row[col + "_min_without_one_channel"] = min(
                    masks(np.delete(w, j))[i] @ np.delete(x, j)
                    for j in np.where(F != 0)[0]
                )
                row[col + "_positive_pixels"] = np.sum(val > 0)
                row["N_pixels"] = len(val)
            narrow = np.abs(k) <= 1.3
            side = (np.abs(k) > 2) & (np.abs(k) < 4)
            row["Q_core_median"] = np.median(x[narrow]) - np.median(x[side])
        rows.append(row)
    return pd.DataFrame(rows)


def coarse():
    """Smooth the 2026 spectra to approximate G395M resolution and use the 2023 grid."""
    data = pd.read_csv(ROOT / "spectra.csv")
    w = data[data.key == "jw2"].um.values
    out = []
    for key in ["jw2", "jw3", "jw4", "jw5", "jw6"]:
        visit = data[data.key == key]
        for power in [1000] if key == "jw2" else [850, 1000, 1150]:
            y = visit.r22.values
            if key != "jw2":
                sigma = (
                    3.313
                    * np.sqrt(power**-2.0 - 2700.0**-2.0)
                    / (2.355 * np.median(np.diff(visit.um)))
                )
                index = np.arange(-12, 13)
                kernel = np.exp(-0.5 * (index / sigma) ** 2)
                sm = np.convolve(y, kernel / kernel.sum(), mode="same")
                y = np.interp(w, visit.um, sm)
            values = []
            for center in LINES:
                x = (w - center) * 1000
                side = (abs(x) > 3.5) & (abs(x) < 7.5)
                weight = np.exp(-0.5 * (x / 1.5) ** 2) * (abs(x) <= 3.5)
                base = np.polyval(np.polyfit(x[side], y[side], 1), x)
                values.append((y - base) @ weight / weight.sum())
            out.append(
                dict(
                    key=key,
                    resolving_power=power,
                    Q=values[IQ],
                    R=np.mean(values[:IQ]),
                    P=np.mean(values[IQ + 1 :]),
                    other=np.delete(values, IQ).mean(),
                )
            )
    return pd.DataFrame(out)


if __name__ == "__main__":
    t = challenge()
    print(t.set_index("key").T.round(3))
    path = ROOT / "robust.csv"
    if path.exists():
        pd.testing.assert_frame_equal(pd.read_csv(path), t, atol=2e-6)
    print("Approximate common resolution")
    print(coarse().round(3).to_string(index=False))
