"""Extract real Sky Survey pixels and Gaia scans used only for the animated plate."""

import numpy as np
import pandas as pd
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates


def read_pictures(sdss, narrow, output):
    z = pd.read_csv(narrow / "target_ccds.csv")
    q = z[z.epoch.isin([140, 142, 145, 151, 157, 159, 162, 163])]
    q[["epoch", "t", "theta", "ccd", "bg"] + ["p" + str(i) for i in range(12)]].to_csv(
        output / "event_scans.csv", index=False
    )
    y, x = np.mgrid[-15.0:15.0:76j, -15.0:15.0:76j]
    coords = [
        309.03411433 - x.ravel() / (3600 * np.cos(np.radians(32.72090))),
        32.7209002 + y.ravel() / 3600,
    ]
    table = {}
    for name in "gri":
        f = sdss / f"frame-{name}-004114-4-0041.fits.bz2"
        w = WCS(fits.getheader(f))
        xy = w.all_world2pix(np.array(coords).T, 0)
        table[name] = map_coordinates(fits.getdata(f), xy[:, ::-1].T, order=3)
    pd.DataFrame(table).to_csv(output / "field_pixels.csv", index=False, float_format="%.7g")
