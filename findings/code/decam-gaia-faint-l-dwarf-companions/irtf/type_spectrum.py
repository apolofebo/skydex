"""Which known dwarfs does the infrared spectrum of J1421+0143 (NSC DR2 95282_2177) look like?

Reads the two tables beside this file and prints how well each known dwarf fits
(chi-square, lower is better). Each of the three infrared windows (J, H, K) gets its
own scale, because light lost at the edges of the slit can change the overall colour
but not the shapes inside a window. Needs only numpy.
"""
import csv
import pathlib

import numpy as np

HERE = pathlib.Path(__file__).parent
WINDOWS = ((0.95, 1.33), (1.46, 1.79), (2.03, 2.36))  # micrometres
EXTRA = 0.05  # 5% added to each error for differences among dwarfs of one type

rows = list(csv.DictReader(open(HERE / "spectrum_steps.csv")))
mid = np.array([(float(r["wavelength_from_um"]) + float(r["wavelength_to_um"])) / 2 for r in rows])
used = np.array([r["used"] == "1" for r in rows])
error = np.array([float(r["error"]) for r in rows])
dwarfs = list(csv.reader(open(HERE / "known_dwarfs.csv")))[1:]


def fit(flux, error):
    """Chi-square of the observed steps against every known dwarf."""
    out = []
    for row in dwarfs:
        model, total = np.array(row[4:], float), 0.0
        for low, high in WINDOWS:
            k = used & (mid > low) & (mid < high)
            s = np.hypot(error[k], EXTRA * abs(flux[k]))
            scale = (flux[k] * model[k] / s**2).sum() / (model[k] ** 2 / s**2).sum()
            total += (((flux[k] - scale * model[k]) / s) ** 2).sum()
        out.append(total)
    return np.array(out)


chi2 = fit(np.array([float(r["flux"]) for r in rows]), error)
types = [row[0] for row in dwarfs]
print(f"{used.sum()} steps, best match {types[chi2.argmin()]}")
for name, dwarf, value in zip(types, dwarfs, chi2):
    print(f"{name:>3}  {dwarf[2]:<28} chi-square {value:6.1f}  above best {value - chi2.min():5.1f}")
