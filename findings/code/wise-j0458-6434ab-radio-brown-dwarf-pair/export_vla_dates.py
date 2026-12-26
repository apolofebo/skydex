"""Cut 24 arcsec squares of the four VLA images, all on the same patch of sky, for the figure.
usage: python3 export_vla_dates.py FOLDER_WITH_VLASS_CUTOUTS     writes vla_dates.csv"""
import csv
import glob
import os
import sys
import numpy as np
from astropy.io import fits
from astropy.wcs import WCS
from scipy.ndimage import map_coordinates
import track

g = np.arange(-12, 12.01, .75)
n, e = np.meshgrid(g, g, indexing='ij')
e0, n0 = track.offset(2021.7)
A = []
for f in sorted(glob.glob(os.path.join(sys.argv[1], 'VLASS*.ql.*tt0.subim.fits'))):
    h = [x for x in fits.open(f) if x.data is not None][0]
    x, y = WCS(h.header).celestial.all_world2pix(track.RA + (e + e0) / 3600 / track.COSD, track.DEC + (n + n0) / 3600, 0)
    A.append(map_coordinates(np.squeeze(h.data).astype(float) * 1e3, [y, x], order=1))
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'vla_dates.csv'), 'w', newline='') as f:
    c = csv.writer(f)
    c.writerow('east_arcsec north_arcsec mJy_2017 mJy_2020 mJy_2023 mJy_2025'.split())
    for i in range(n.shape[0]):
        for j in range(n.shape[1]):
            c.writerow([e[i, j], n[i, j], *[round(a[i, j], 4) for a in A]])
