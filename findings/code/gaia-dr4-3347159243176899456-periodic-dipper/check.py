"""Rebuilds the numbers quoted for Gaia DR4 3347159243176899456 from the CSV files beside this script."""
import os
import numpy as np
import pandas as pd
from astropy.timeseries import LombScargle as LS

H = os.path.dirname(os.path.abspath(__file__)) + "/"
SID = 3347159243176899456


def norm(d):
    d = d.copy()
    d["m"] = d.mag - d.groupby("oid").mag.transform("median")
    d["night"] = np.floor(d.hjd - 0.5)
    return d


def peak(t, m, lo, hi, n=40000):
    f = np.linspace(1 / hi, 1 / lo, n)
    p = LS(t, m).power(f)
    return 1 / f[p.argmax()], p.max()


z, k = norm(pd.read_csv(H + "ztf.csv")), norm(pd.read_csv(H + "ztf_control.csv"))
for b in ("zg", "zr"):
    a = z[z.filtercode == b]
    n = a.groupby("night").m.median()
    print(b, "nights", len(n), "| >0.5 mag below median:", (n > 0.5).sum(),
          "| period %.4f d, power %.2f" % peak(a.hjd, a.m, 1.5, 1.7),
          "| 2.667 d power %.2f" % peak(a.hjd, a.m, 2.6, 2.72)[1])
    for sid, c in k[k.filtercode == b].groupby("source_id"):
        nc = c.groupby("night").m.median().abs()
        print("   control", sid, "nights", len(nc), "largest nightly change %.2f mag" % nc.max())

r = z[z.filtercode == "zr"]
P0 = 1.5928
print("ZTF r phase of deepest fading per season (cycle fraction):")
T = r.hjd.values - 2457000
for s in range(8):
    i = np.floor((T - 1270) / 365.25) == s
    A = np.c_[np.ones(i.sum()), np.sin(2 * np.pi * T[i] / P0), np.cos(2 * np.pi * T[i] / P0)]
    c = np.linalg.lstsq(A, r.m.values[i], rcond=None)[0]
    print("  ", 2018 + s, i.sum(), "%.2f" % ((np.arctan2(c[1], c[2]) / 2 / np.pi) % 1))

g = pd.read_csv(H + "gaia.csv")
s = g[g.source_id == SID].sort_values("g_obs_time").copy()
s["d"] = 2.5 * np.log10(np.percentile(s.g_flux, 80) / s.g_flux)
s["ev"] = (s.g_obs_time.diff() > 3).cumsum()
print("Gaia transits", len(s), "| deepest fade %.2f mag" % s.d.max(),
      "| separate visits >0.5 mag:", (s.groupby("ev").d.max() > 0.5).sum(),
      ">1 mag:", (s.groupby("ev").d.max() > 1).sum())
print("  period %.4f d, power %.2f" % peak(s.g_obs_time, s.d, 1.5, 1.7),
      "| 2.667 d power %.2f" % peak(s.g_obs_time, s.d, 2.6, 2.72)[1])
o = g[g.source_id != SID].copy()
o["d"] = -2.5 * np.log10(o.g_flux / o.groupby("source_id").g_flux.transform("median"))
mad = o.groupby("source_id").d.apply(lambda x: 1.4826 * np.median(np.abs(x)))
print("  control stars", len(mad), "median scatter %.3f mag" % mad.median())

for q, x in pd.read_csv(H + "tess.csv").groupby("sector"):
    print("TESS sector", q, "period %.3f d, power %.2f" % peak(x.btjd, x.flux_e_s, 1.0, 5.0))

a = z[z.filtercode == "zg"][["hjd", "m"]].sort_values("hjd")
b = r[["hjd", "m"]].sort_values("hjd")
j = pd.merge_asof(a, b, on="hjd", direction="nearest", tolerance=0.05, suffixes=("g", "r")).dropna()
j["mg"] -= j.mg.quantile(0.2)
j["mr"] -= j.mr.quantile(0.2)
j = j[(j.mr > 0.5) & (j.mg > 0)]
print("fade ratio g/r: %.2f from %d same-night pairs" % ((j.mg / j.mr).median(), len(j)))

n = pd.read_csv(H + "neighbors.csv")
q = n[n.separation_pc < 10]
print("within 10 pc: %d stars share the motion within 1 km/s, %.1f expected by chance"
      % ((q.velocity_offset_km_s < 1).sum(), (q.velocity_offset_km_s > 4).sum() / 84))
u = n[(n.velocity_offset_km_s < 1) & ~(n.ruwe > 1.4)].pleiades_offset
u = u[u.abs() < 1.5]
print("cool co-moving stars: %d, median offset from the Pleiades sequence %+.2f mag" % (len(u), u.median()))

l = pd.read_csv(H + "lamost_lines.csv")
for name, x in l.groupby("sample"):
    print("%-14s n=%d lithium index %.2f (%.2f to %.2f)  Na I 8190 %.2f  Halpha %.2f" % (
        name, len(x), x.lithium_index_A.median(), x.lithium_index_A.min(), x.lithium_index_A.max(),
        x.na8190_A.median(), x.halpha_A.median()))
