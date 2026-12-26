"""Sample calibrated CCD intensities in the same tangent frame for a pair of fixed-sky blinks."""

from pixels import *
from scipy.ndimage import map_coordinates, gaussian_filter
import json


def stamps():
    data = pd.read_csv("manifest.csv")
    d = data[data.group.isin(["D190603", "D190609", "D210716"])]
    y, x = np.mgrid[-27:28, -27:28]
    products = {}
    for row in d.itertuples(index=False):
        z = np.load("cache/" + row.id + ".npz")
        r = SimpleNamespace(**dict(zip(names, json.loads(str(z["row"])))))
        a = z["stamp"].astype(float)
        pp = project(r, -0.25 * np.c_[x.ravel(), y.ravel()]) + len(a) // 2
        blank = a[
            len(a) // 2 - 65 : len(a) // 2 + 66, len(a) // 2 - 65 : len(a) // 2 + 66
        ]
        sky = np.nanmedian(blank)
        sig = mad(blank)
        raw = map_coordinates((a - sky) / sig, pp.T[::-1], order=1).reshape(x.shape)
        products[row.id] = raw.ravel()
    return pd.DataFrame(products)


if __name__ == "__main__":
    stamps().to_csv("blinks.csv", index=False, float_format="%.6g")
