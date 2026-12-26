"""Rebuilds the numbers quoted in the UX Scl entry from the CSV files beside it."""
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).parent
UX = 2320769193094622464


def spread(x):
    return 1.48 * np.median(np.abs(x - np.median(x)))


g = pd.read_csv(HERE / "gaia.csv")
s = g[g.source_id == UX].sort_values("g_obs_time")
mag = -2.5 * np.log10(s.g_flux.to_numpy())
fade = mag - mag.min()
t = s.g_obs_time.to_numpy()
visit = np.r_[0, np.cumsum(np.diff(t) > 2)]
print(f"Gaia: {len(s)} transits in {visit.max() + 1} visits, deepest {fade.max():.2f} mag "
      f"({100 * (1 - 10 ** (-0.4 * fade.max())):.0f}% of the light)")
print(f"  visits with a transit fainter than 0.5 mag: {len(set(visit[fade > 0.5]))}")
ok = s.bp_flux.gt(0) & s.rp_flux.gt(0)
bp, rp = (-2.5 * np.log10(s[c][ok].to_numpy()) for c in ("bp_flux", "rp_flux"))
w, v = np.linalg.eigh(np.cov(rp, bp))
print(f"  BP fade / RP fade = {v[1, 1] / v[0, 1]:.2f}")
amp = [np.ptp(np.percentile(-2.5 * np.log10(q.g_flux), [5, 95])) for i, q in g.groupby("source_id") if i != UX]
print(f"  {len(amp)} comparison stars: 5-95% range {np.median(amp):.3f} mag median, {max(amp):.3f} largest")

w = pd.read_csv(HERE / "wise.csv")
x = w.W1mag - w.W3mag
o = w.Source != UX
print(f"WISE W1-W3: UX Scl {x[~o].iloc[0]:.2f}, {o.sum()} members {x[o].median():.2f} +- {spread(x[o]):.2f}, largest {x[o].max():.2f}")

p = pd.read_csv(HERE / "spitzer.csv")
r = p.f80_ujy / p.f45_ujy
o = p.Source != UX
print(f"Spitzer 8.0/4.5: UX Scl {r[~o].iloc[0]:.3f}, {o.sum()} members {r[o].median():.3f} +- {spread(r[o]):.3f}, largest {r[o].max():.3f}")

q = pd.read_csv(HERE / "galah.csv")
u = q[q.GaiaEDR3 == UX]
n = q[(q.GaiaEDR3 != UX) & q.Teff.between(5300, 5800) & q["[Li/Fe]"].notna()].drop_duplicates("GaiaEDR3")
print(f"GALAH: UX Scl Teff {u.Teff.min():.0f}-{u.Teff.max():.0f} K, RV {u.RVgalah.min():.1f}-{u.RVgalah.max():.1f} km/s, "
      f"[Li/Fe] {u['[Li/Fe]'].max():.2f}; {len(n)} members at 5300-5800 K reach {n['[Li/Fe]'].max():.2f}")
