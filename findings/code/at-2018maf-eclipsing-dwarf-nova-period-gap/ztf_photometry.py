"""ZTF brightness of the star with the light of its bright neighbour taken off (needs numpy).
usage: python3 ztf_photometry.py lc.csv ztf.csv
  lc.csv: https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves?POS=CIRCLE%20271.96430%2065.15982%200.0006&BANDNAME=g,r,i&FORMAT=csv
ZTF measures both stars together. The neighbour is constant, so for each light curve (one filter, one part of the camera) the
median flux is taken off; what is left is the change of the star. Times: Sun-centred mid-exposure plus 69 s (UTC to TDB)."""
import collections, csv, sys
import numpy as np
P, E = 0.1214548, 2799.9995
G = collections.defaultdict(list)
for r in csv.DictReader(open(sys.argv[1])):
    if int(r['catflags']) < 32768: G[r['oid']].append(r)
out = []
for v in G.values():
    f = 10 ** (-.4 * (np.array([float(r['mag']) for r in v]) - 23.9)); m = np.median(f); s = 1.4826 * np.median(abs(f - m))
    for r, x in zip(v, f):
        t = float(r['hjd']) - 2457000 + 69.2 / 86400; e = np.hypot(s, (x - m) / x * x * float(r['magerr']) / 1.0857) if x > m else s
        out.append((float(r['mjd']), t, r['filtercode'][1], float(r['mag']), float(r['magerr']), float(r['limitmag']), x - m, e, (((t - E) / P + .5) % 1 - .5) * P * 1440))
with open(sys.argv[2], 'w', newline='') as h:
    w = csv.writer(h); w.writerow(['mjd_utc', 'bjd_tdb_minus_2457000', 'band', 'mag_both_stars', 'mag_err', 'image_limit', 'change_microjy', 'err', 'minutes_from_mid_eclipse'])
    w.writerows(('%.5f' % a, '%.5f' % b, c, '%.3f' % d, '%.3f' % e, '%.1f' % f, '%.1f' % g, '%.1f' % i, '%.1f' % j) for a, b, c, d, e, f, g, i, j in sorted(out))
