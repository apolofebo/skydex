"""Step 4: reduce every flyby to the time offsets of its station nights.

The orbit (6 numbers) and a small position error per station night are eliminated. What is left is the
information on the offsets, diag(q) - U U^T, and the right-hand side h, so the next step can solve all
flybys together without fitting orbits again.

Options for the checks:
  --plant FILE     add known offsets (columns station, first_mjd, last_mjd, offset_s) to the data
  --sideways DIR   exchange the directions along and across the motion, after removing the offsets
                   found in DIR. A time error cannot act sideways, so nothing should be found.
"""
import argparse
import json
import os
from multiprocessing import Pool

os.environ.setdefault("OMP_NUM_THREADS", "1")

import numpy as np
import pandas as pd

from common import DATA, folder, robust_sd, year

COLUMNS = "motion_ra motion_dec res_ra res_dec sd_within sd_nightly time_sd weight night mjd distance".split()
ERAS = [2003, 2008, 2013, 2018, 2022]
FASTEST_AT_LEAST = 0.15                  # arcsec/s that a flyby must reach to be used
SLOPES_RA, SLOPES_DEC = [f"a{k}" for k in range(6)], [f"d{k}" for k in range(6)]


def position_noise(table):
    """Random (sd_within) and nightly (sd_nightly) position errors per station and era, from the cross-track
    residuals, which a time error does not touch."""
    speed = np.hypot(table.motion_ra, table.motion_dec)
    cross = (-table.res_ra * table.motion_dec + table.res_dec * table.motion_ra) / speed
    d = pd.DataFrame(dict(stn=table.stn, era=table.era, cross=cross, id=pd.factorize(
        table.des + "_" + table.flyby.astype(str) + "_" + table.night.astype(str))[0]))[table.weight > 0.05]
    by_night = d.groupby("id").cross
    d["mid"], d["n"] = by_night.transform("median"), by_night.transform("size")
    several = d[d.n >= 3]
    within = ((several.cross - several.mid) * np.sqrt(several.n / (several.n - 1))).abs()
    keys = [several.stn, several.era]
    nights = d.groupby("id").agg(stn=("stn", "first"), era=("era", "first"), mid=("mid", "first"), n=("n", "first"))
    pairs = nights.groupby(["stn", "era"])
    noise = pd.DataFrame(dict(sd_within=1.4826 * within.groupby(keys).median(), n_within=within.groupby(keys).size(),
                              sd_all=pairs.mid.apply(robust_sd), n_nights=pairs.size(), per_night=pairs.n.median()))
    noise["sd_within"] = noise.sd_within.clip(0.08, 1.5)
    noise["sd_nightly"] = np.sqrt((noise.sd_all**2 - noise.sd_within**2 / noise.per_night.clip(1)).clip(0.03**2, 1.0))
    few = (noise.n_within < 30) | noise.sd_within.isna()
    noise.loc[few, "sd_within"] = np.fmax(noise.sd_within[few].fillna(0.35), 0.25)
    noise.loc[(noise.n_nights < 10) | noise.sd_nightly.isna(), "sd_nightly"] = 0.2
    noise["sd_nightly"] = noise.sd_nightly.clip(0.05, 0.6)
    return noise.reset_index()[["stn", "era", "sd_within", "sd_nightly"]]


def scaled_cholesky(matrix):
    scale = 1 / np.sqrt(np.diag(matrix))
    return np.linalg.cholesky(matrix * scale[:, None] * scale + 1e-11 * np.eye(len(matrix))), scale


def group_median(x, group, count):
    ordered = x[np.lexsort((x, group))]
    first = np.r_[0, np.cumsum(count)[:-1]]
    return (ordered[first + (count - 1) // 2] + ordered[first + count // 2]) / 2


def reduce_flyby(job):
    """Eliminate orbit and position errors of one flyby. The columns of `values` are COLUMNS.

    Returns the station nights, the information on a time shift common to all of them, and what is
    needed to rebuild the orbit once the offsets are known (see orbit_correction).
    """
    first_row, values, slopes, radar, sideways = job
    motion_ra, motion_dec, res_ra, res_dec, sd_within, sd_nightly, time_sd, weight0, night, mjd, distance = values.T
    speed = np.hypot(motion_ra, motion_dec)
    c, s = motion_ra / speed, motion_dec / speed
    along, cross = res_ra * c + res_dec * s, -res_ra * s + res_dec * c
    slope_a = c[:, None] * slopes[:, :6] + s[:, None] * slopes[:, 6:]
    slope_c = -s[:, None] * slopes[:, :6] + c[:, None] * slopes[:, 6:]
    precision_a, precision_c = 1 / (sd_within**2 + (time_sd * speed) ** 2), 1 / sd_within**2
    if sideways:
        along, cross, slope_a, slope_c = cross, along, slope_c, slope_a
        precision_a, precision_c = precision_c, precision_a

    _, start, group, count = np.unique(night, return_index=True, return_inverse=True, return_counts=True)
    n_nights = len(count)

    def total(x):
        return np.bincount(group, x, n_nights)

    nightly = np.zeros(n_nights)
    np.maximum.at(nightly, group, sd_nightly)
    offset0, cross0 = group_median(-along / speed, group, count), group_median(cross, group, count)

    # first weights: distance from the median of the station night; single images keep the weight of the orbit fit
    chi2 = ((along + speed * offset0[group]) ** 2 * precision_a
            + (cross - np.clip(cross0, -1.5, 1.5)[group]) ** 2 * precision_c)
    weight = np.where(chi2 < 6, 1.0, 6 / np.maximum(chi2, 6))
    weight = np.where(chi2 > 60, 1e-6, weight)
    weight = np.where(count[group] == 1, np.minimum(weight, np.minimum(weight0, 1.0)), weight)
    loose = np.maximum(3.0, 1.5 * np.minimum(np.abs(offset0), 60.0))      # wide prior used only for the weights
    radar_normal, radar_right = radar or (0, 0)

    for iteration in range(6):
        wa, wc = weight * precision_a, weight * precision_c
        gain_a, gain_c = 1 / (1 / nightly**2 + total(wa)), 1 / (1 / nightly**2 + total(wc))
        sum_a = np.stack([total(wa * slope_a[:, k]) for k in range(6)], 1)
        sum_c = np.stack([total(wc * slope_c[:, k]) for k in range(6)], 1)
        sum_along, sum_cross, sum_speed = total(wa * along), total(wc * cross), total(-wa * speed)
        optical = ((slope_a * wa[:, None]).T @ slope_a + (slope_c * wc[:, None]).T @ slope_c
                   - (sum_a * gain_a[:, None]).T @ sum_a - (sum_c * gain_c[:, None]).T @ sum_c + 1e-6 * np.eye(6))
        orbit = optical + radar_normal
        right = (slope_a.T @ (wa * along) + slope_c.T @ (wc * cross)
                 - sum_a.T @ (gain_a * sum_along) - sum_c.T @ (gain_c * sum_cross) + radar_right)
        q = total(wa * speed**2) - gain_a * sum_speed**2
        offset_right = total(-wa * speed * along) - gain_a * sum_speed * sum_along
        link = (np.stack([total(-wa * speed * slope_a[:, k]) for k in range(6)])
                - sum_a.T * (gain_a * sum_speed))
        lower, scale = scaled_cholesky(orbit)
        u = np.linalg.solve(lower, link * scale[:, None]).T
        z = np.linalg.solve(lower, right * scale)
        h = offset_right - u @ z
        if iteration == 5:
            break
        diagonal = q + 1 / loose**2
        ui = u / diagonal[:, None]
        offset = h / diagonal + ui @ np.linalg.solve(np.eye(6) - u.T @ ui, ui.T @ h)
        x = np.linalg.solve(lower.T, z - u.T @ offset) * scale
        left_a, left_c = along - slope_a @ x + speed * offset[group], cross - slope_c @ x
        left_a -= (gain_a * total(wa * left_a))[group]
        left_c -= (gain_c * total(wc * left_c))[group]
        chi2 = left_a**2 * precision_a + left_c**2 * precision_c
        weight = np.where(chi2 < 6, 1.0, 6 / np.maximum(chi2, 6))
        weight = np.where(chi2 > 60, 1e-6, weight)

    orbit_lower, orbit_scale = lower, scale
    # how well this flyby alone fixes a time shift common to all stations, with and without its radar data
    common_all = common_optical = q.sum() - (u.sum(0) ** 2).sum()
    if radar:
        lower, scale = scaled_cholesky(optical)
        common_optical = q.sum() - (np.linalg.solve(lower, link * scale[:, None]).sum(1) ** 2).sum()
    nights = dict(first_row=first_row + start, mjd=total(mjd) / count, n=count, speed=total(speed) / count,
                  distance=total(distance) / count, q=q, h=h, cross=total(cross * weight) / total(weight))
    nights.update({f"u{k}": u[:, k] for k in range(6)})
    return pd.DataFrame(nights), (common_all, common_optical, bool(radar)), (orbit_lower, orbit_scale, z)


def orbit_correction(parts, nights, mean, variance):
    """Change of the orbit (in the scaled units of fit_flybys) when the offsets have this prior."""
    lower, scale, z = parts
    u, q, h = nights[[f"u{k}" for k in range(6)]].to_numpy(), nights.q.to_numpy(), nights.h.to_numpy()
    diagonal, right = q + 1 / variance, h + mean / variance
    ui = u / diagonal[:, None]
    offset = right / diagonal + ui @ np.linalg.solve(np.eye(6) - u.T @ ui, ui.T @ right)
    return np.linalg.solve(lower.T, z - u.T @ offset) * scale


def load_fits():
    files = sorted((DATA / "fits").glob("*.parquet"))
    table = pd.concat([pd.read_parquet(f) for f in files], ignore_index=True)
    radar = {(f["des"], f["flyby"]): (np.array(f["radar_normal"]), np.array(f["radar_right"]))
             for file in files for f in json.loads(file.with_suffix(".json").read_text())["flybys"] if "radar_normal" in f}
    return table, radar


def add_noise(table):
    """Attach the position errors of the station in that era."""
    table["era"] = np.digitize(year(table.mjd), ERAS)
    table = table.merge(position_noise(table), on=["stn", "era"], how="left")
    return table.fillna({"sd_within": 0.35, "sd_nightly": 0.2})


def make_jobs(table, radar, sideways=False):
    """One job per flyby for reduce_flyby; the table must be grouped by flyby."""
    values, slopes = table[COLUMNS].to_numpy(float), table[SLOPES_RA + SLOPES_DEC].to_numpy(float)
    key = pd.factorize(table.des + "|" + table.flyby.astype(str))[0]
    edges = np.flatnonzero(np.r_[True, key[1:] != key[:-1], True])
    return [(i, values[i:j], slopes[i:j], radar.get((table.des[i], table.flyby[i])), sideways)
            for i, j in zip(edges[:-1], edges[1:])]


def shift_times(table, offset):
    """Change the residuals as if the reported times were late by `offset` seconds."""
    table["res_ra"] -= table.motion_ra * offset
    table["res_dec"] -= table.motion_dec * offset


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--out", default="nights")
    parser.add_argument("--plant")
    parser.add_argument("--sideways")
    options = parser.parse_args()
    table, radar = load_fits()
    print(len(table), "observations")
    if options.plant:
        offset = np.zeros(len(table))
        for p in pd.read_csv(options.plant, dtype={"station": str}).itertuples():
            offset[((table.stn == p.station) & table.mjd.between(p.first_mjd, p.last_mjd)).to_numpy()] += p.offset_s
        shift_times(table, offset)
    if options.sideways:
        found = pd.read_parquet(DATA / options.sideways / "nights.parquet")
        periods = pd.read_csv(DATA / options.sideways / "periods.csv").offset_s.to_numpy()
        found["offset"] = np.where(found.period >= 0, periods[found.period.clip(lower=0)], 0.0)
        table = table.merge(found[["des", "flyby", "night", "offset", "scatter"]], on=["des", "flyby", "night"], how="left")
        shift_times(table, -table.offset.fillna(0))
        table["time_sd"] = np.hypot(table.time_sd, table.scatter.fillna(1.0))
    table = add_noise(table)
    table["speed"] = np.hypot(table.motion_ra, table.motion_dec)
    table = table[table.groupby(["des", "flyby"]).speed.transform("max") > FASTEST_AT_LEAST].reset_index(drop=True)

    jobs = make_jobs(table, radar, bool(options.sideways))
    with Pool() as pool:
        results = pool.map(reduce_flyby, jobs, chunksize=50)
    nights = pd.concat([r[0].assign(flyby_id=i) for i, r in enumerate(results)], ignore_index=True)
    rows = nights.first_row.to_numpy()
    for column in ("des", "flyby", "stn", "night", "astcat", "prog", "prectime"):
        nights[column] = table[column].to_numpy()[rows]
    target = folder(options.out)
    nights.to_parquet(target / "reduced.parquet")
    starts = [job[0] for job in jobs]
    pd.DataFrame([r[1] for r in results], columns=["common_all", "common_optical", "radar"]).assign(
        des=table.des.to_numpy()[starts], flyby=table.flyby.to_numpy()[starts]).to_csv(target / "flybys.csv", index=False)
    print(len(results), "flybys,", len(table), "observations,", len(nights), "station nights")


if __name__ == "__main__":
    main()
