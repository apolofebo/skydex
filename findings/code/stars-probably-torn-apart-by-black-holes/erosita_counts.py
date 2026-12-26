"""Counts of eROSITA (eRASS1 event files, public on the MPE server) at the two galaxies: 30 arcsec circle, 0.2 to 2.3 keV,
background from a ring of 90 to 300 arcsec. Usage: python3 erosita_counts.py EVENTFILE RA DEC"""
import sys
import numpy as np
from astropy.io import fits

ev = fits.open(sys.argv[1])["EVENTS"].data
ra, de = float(sys.argv[2]), float(sys.argv[3])
s = np.hypot((ev["RA"] - ra) * np.cos(np.radians(de)), ev["DEC"] - de) * 3600
e = (ev["PI"] >= 200) & (ev["PI"] < 2300)
print("counts", ((s < 30) & e).sum(), "background %.2f" % (((s > 90) & (s < 300) & e).sum() * 30 ** 2 / (300 ** 2 - 90 ** 2)))
