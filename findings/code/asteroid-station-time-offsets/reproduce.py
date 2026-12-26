"""Every number quoted in the entry, from the tables in results/. Runs in a second and needs no download."""
import json
from pathlib import Path

import numpy as np
import pandas as pd

RESULTS = Path(__file__).resolve().parent / "results"


def read(name):
    return pd.read_csv(RESULTS / name, dtype={"station": str, "programme": str})


def weighted(difference, error):
    weight = 1 / error**2
    return (difference * weight).sum() / weight.sum(), weight.sum() ** -0.5


def common_mean(x, error):
    """Mean of values that differ by more than their errors: returns mean, error and the true spread."""
    grid = np.exp(np.linspace(np.log(0.01), np.log(3), 2000))
    variance = error**2 + grid[:, None]**2
    mean = np.sum(x / variance, 1) / np.sum(1 / variance, 1)
    deviance = np.sum(np.log(variance) + (x - mean[:, None])**2 / variance, 1) + np.log(np.sum(1 / variance, 1))
    best = np.argmin(deviance)
    return mean[best], np.sum(1 / variance[best]) ** -0.5, grid[best]


def main():
    s = json.loads((RESULTS / "summary.json").read_text())
    print(f"Data: {s['flybys']} flybys, {s['positions']} positions, {s['station_nights']} station nights, {s['stations']} stations")
    print(f"Zero point: {s['radar_flybys']} radar flybys and {s['very_close_flybys']} very close ones, formal error {s['zero_error_s']:.3f} s")

    p, t = read("all_periods.csv"), read("station_offsets.csv")
    off = p[p.status == "off"]
    print(f"\n{len(off)} periods off at {t.station[t.status == 'off'].nunique()} stations; {(off.offset_s < 0).sum()} early, {(off.offset_s > 0).sum()} late")
    print(f"  above 1 s: {(off.offset_s.abs() > 1).sum()} periods at {t.station[(t.status == 'off') & (t.offset_s.abs() > 1)].nunique()} stations")
    print(f"  on time: {(p.status == 'good').sum()} periods; speed-dependent: {(p.status == 'speed-dependent').sum()}; not strong enough to name: "
          f"{p.status.isin(['measured', 'weak']).sum()}")
    known = p[(p.error_s != "above 0.25") & (p.asteroids != "3 to 7")]
    print(f"  all {len(known)} measured periods: median {known.offset_s.median():+.2f} s, {100 * (known.offset_s < 0).mean():.0f}% early")
    last = t.sort_values("first_night").groupby(["station", "programme"], dropna=False).last()
    print(f"  named stations by their latest period: {(last.status == 'off').sum()} off, {(last.status == 'good').sum()} on time, "
          f"{(~last.status.isin(['off', 'good'])).sum()} in between")
    print(f"  off, with data from the past year: {t.still_off.notna().sum()}; the past year alone shows it in both programs for "
          f"{(t.still_off == 'yes').sum()}, which sent {100 * s['past_year_share_still_off']:.0f}% of the year's flyby positions")
    print(f"  off by at most 0.86 s, the usual step of time stamps until about 2020: {(off.offset_s.abs() <= 0.864).sum()} of {len(off)}")
    both = known[known.second_program_error_s != "above 0.25"]
    a, b = (t[c] for c in ("error_s", "second_program_error_s"))
    use = (a < 0.25) & (b < 0.25)
    print("  second program: %d periods, correlation %.3f; named periods, second minus first %+.3f +- %.3f s" % (
        len(both), np.corrcoef(both.offset_s, both.second_program_s)[0, 1],
        *weighted((t.second_program_s - t.offset_s)[use], np.hypot(a, b)[use])))
    print("\nOffsets of well-known stations")
    show = t[t.station.isin(["G96", "703", "F51", "F52", "704", "691", "J95", "807", "G37", "T08", "W68", "I52"])]
    print(show[["station", "first_night", "last_night", "offset_s", "error_s", "asteroids", "status"]].round(2).to_string(index=False))

    w = read("whole_seconds_offsets.csv")
    print("\nTime stamps without fractions of a second")
    for kind, g in w.groupby("kind"):
        print(f"  {kind}: {len(g)} stations, median {g.offset_s.median():+.2f} s, more than 0.25 s early {100 * (g.offset_s < -0.25).mean():.0f}%")
    pairs = read("whole_seconds_pairs.csv")
    mean, error, spread = common_mean(pairs.difference_s.to_numpy(), pairs.difference_error_s.to_numpy())
    print(f"  {len(pairs)} stations with both kinds: whole minus fraction {mean:+.2f} +- {error:.2f} s, station to station {spread:.2f} s, "
          f"{(pairs.difference_s < 0).sum()} negative")
    print(read("whole_seconds_scatter.csv").round(2).to_string(index=False))
    print(read("whole_seconds_by_year.csv").T.to_string(header=False))
    print(f"  the stations with whole seconds only sent {100 * s['share_2026_whole_seconds_only']:.0f}% of the flyby positions of 2026")
    now = last[(last.status == "off") & last.whole_seconds_share.notna()]
    print(f"  {len(now)} stations off in their latest period with known digits: {(now.whole_seconds_share > 0.8).sum()} send whole seconds")

    h = read("halves.csv")
    h = h[(h.error_A < 0.15) & (h.error_B < 0.15)]
    for kind, g in h.groupby("residuals"):
        small = g[(g.offset_A.abs() < 1) & (g.offset_B.abs() < 1)]
        print(f"\nHalves, {kind}: {len(g)} periods, correlation {np.corrcoef(g.offset_A, g.offset_B)[0, 1]:.3f} "
              f"({np.corrcoef(small.offset_A, small.offset_B)[0, 1]:.3f} below 1 s)", end="")
    print("\n  periods that pass as off:", read("halves.csv").query("status == 'off'").groupby("residuals").size().to_dict())

    f = read("fireballs.csv")
    k = f[f.table_error_s < 0.25]
    mean, error = weighted(k.measured_s - k.table_s, np.sqrt(k.measured_error_s**2 + k.table_error_s**2 + k.scatter_s**2))
    print(f"\nFireballs: {len(k)} station nights, correlation {np.corrcoef(k.measured_s, k.table_s)[0, 1]:.2f}, mean difference {mean:+.2f} +- {error:.2f} s")

    q = read("planted.csv")
    q = q[(q.planted_s.abs() > 5 * q.error_s) & (q.asteroids >= 5)]
    miss = (q.found_s - q.planted_s).abs()
    print(f"Planted: {((miss < 3 * q.error_s) | (miss < 0.2 * q.planted_s.abs())).sum()} of {len(q)} recovered, slope "
          f"{(q.found_s * q.planted_s / q.error_s**2).sum() / (q.planted_s**2 / q.error_s**2).sum():.3f}")
    j = read("jpl.csv")
    print(f"JPL orbits: {len(j)} periods, correlation {np.corrcoef(j.offset_jpl_s, j.offset_s)[0, 1]:.3f}, JPL minus ours "
          "%+.2f +- %.2f s" % weighted(j.offset_jpl_s - j.offset_s, np.hypot(j.error_jpl_s, j.total_error_s)))
    c = read("satellites.csv")
    c_off, c_good = c[c.status == "off"], c[c.status == "good"]
    print(f"Four stations checked on navigation satellites: {(np.sign(c_off.direct_s) == np.sign(c_off.offset_s)).sum()} of {len(c_off)} off periods "
          "have the same sign; good stations %+.3f +- %.3f s" % weighted(c_good.direct_s, c_good.direct_error_s))
    print("Corrections that stations noted themselves\n", read("notes.csv").round(2).to_string(index=False))
    r = read("rounding.csv")
    print("Coarse minus fine time stamps: %+.3f +- %.3f s" % weighted(r.coarse_s - r.fine_s, r.difference_error_s))
    print("\nFlybys left out of the solution, stations with a known offset\n", read("heldout.csv").round(2).to_string(index=False))
    print("\nOther choices of data and noise model\n", read("variants.csv").round(3).to_string(index=False))
    o = read("radar.csv")
    o = o[o.fastest > 1]
    columns = ["times trusted", "unknown errors", "our offsets"]
    print(f"\nRange error of optical orbits against radar, {len(o)} flybys faster than 1 arcsec/s, median km:", o[columns].median().round(0).to_dict())
    y = read("flyby_2025_JA.csv")
    left = y.measured_s - y.predicted_s
    print(f"2025 JA: {len(y)} stations, typical error {1.4826 * y.measured_s.abs().median():.2f} s, corrected {1.4826 * left.abs().median():.2f} s; "
          f"within 0.25 s {(y.measured_s.abs() < 0.25).sum()} and {(left.abs() < 0.25).sum()}")


if __name__ == "__main__":
    main()
