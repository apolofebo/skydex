"""Step 5: solve all flybys together for dated time offsets of every station.

A unit is a station, or one observing programme at a station if its offset differs from the rest.
Offsets are reported time minus true time: negative means that the reported times are too early.
"""
import argparse
import json
from multiprocessing import Pool

import numpy as np
import pandas as pd

from change_dates import split_history
from common import DATA, MIN_SPEED, folder
from joint_model import JointModel, robust_mean


def number_groups(nights, label, use, min_information):
    """Number the groups that hold at least 3 asteroids and enough information; -1 for other nights."""
    label = pd.Series(label, index=nights.index)
    size = nights[use].groupby(label[use]).agg(information=("q", "sum"), asteroids=("des", "nunique"))
    kept = sorted(size.index[(size.asteroids >= 3) & (size.information > min_information)])
    number = label.map({k: i for i, k in enumerate(kept)}).fillna(-1).astype(int).to_numpy()
    return np.where(use, number, -1), kept


def split_unit(job):
    unit, rows, t, x, variance, asteroid = job
    return unit, rows, *split_history(t, x, variance, asteroid)


def find_periods(model, unit, use, pool, rounds):
    """Alternate between solving for the offsets and cutting each unit's history into periods."""
    nights = model.nights
    by_year = pd.Series(unit) + "_" + np.floor(nights.year).astype(int).astype(str)
    group, kept = number_groups(nights, by_year.to_numpy(), use, 3.0)
    result = model.solve(group, unit)
    asteroid, mjd = pd.factorize(nights.des)[0], nights.mjd.to_numpy()
    rows_of = pd.Series(np.arange(len(nights))).groupby(unit).indices
    previous = None
    for n_round in range(rounds):
        usable = use & np.isfinite(result["measured"])
        if n_round == 0:
            usable &= group >= 0
        variance = result["measured_variance"] + result["night_scatter"] ** 2
        jobs = []
        for name, rows in rows_of.items():
            rows = rows[usable[rows]]
            if len(rows) >= 4 and len(set(asteroid[rows])) >= 3:
                jobs.append((name, rows, mjd[rows], result["measured"][rows], variance[rows], asteroid[rows]))
        jobs.sort(key=lambda job: -len(job[1]))
        label, cut_ranges = np.full(len(nights), "", dtype=object), {}
        for name, rows, order, periods, ranges in pool.map(split_unit, jobs, chunksize=1):
            for i, (a, b) in enumerate(periods):
                label[rows[order[a:b]]] = f"{name}#{i}"
            cut_ranges.update({f"{name}#{i + 1}": r for i, r in enumerate(ranges)})
        group, kept = number_groups(nights, label, use & (label != ""), 2.0)
        start = 0.4 if n_round == 0 else list(result["scatter"].values())
        result = model.solve(group, unit, scatter0=start)
        print("  round", n_round, "periods", len(kept), flush=True)
        current = tuple(np.bincount(group[group >= 0]))
        if current == previous:
            break
        previous = current
    return group, kept, result, cut_ranges


def differing_programmes(nights, unit, programme, result):
    """Observing programmes whose offset differs from that of the rest of their station."""
    left = result["measured"] - result["mean"]
    ok = result["member"] & np.isfinite(left) & (programme != "") & ~pd.Series(unit).str.contains("/").to_numpy()
    table = pd.DataFrame(dict(unit=unit, programme=programme, left=left, des=nights.des,
                              variance=result["measured_variance"] + result["night_scatter"] ** 2))
    whole = table[result["member"] & np.isfinite(left)].groupby("unit").size()
    found = set()
    for (name, code), g in table[ok].groupby(["unit", "programme"]):
        if len(g) < 8 or g.des.nunique() < 6 or len(g) == whole[name]:
            continue
        mean, error = robust_mean(g.left.to_numpy(), g.variance.to_numpy())
        if abs(mean) > max(4.5 * error, 0.25):
            found.add(f"{name}/{code}")
    return found


def assign_units(nights, split):
    unit = nights.stn.astype(str).to_numpy().astype(object)
    programme = nights.prog.fillna("").astype(str).replace("00", "").to_numpy()
    for name in split:
        station, code = name.split("/")
        unit[(unit == station) & (programme == code)] = name
    return unit, programme


def scatter_groups(group, unit):
    """Periods with at least 40 nights get their own nightly scatter."""
    size = np.bincount(group[group >= 0], minlength=group.max() + 1)
    return np.where((group >= 0) & (size[np.maximum(group, 0)] >= 40), "period" + pd.Series(group).astype(str), unit)


def summarise(nights, group, kept, result, labels, cut_ranges):
    member = nights[result["member"]]
    g = member.groupby(group[result["member"]])
    periods = pd.DataFrame(dict(period=kept, offset_s=result["offset"], error_s=result["error"]))
    periods["unit"] = periods.period.str.split("#").str[0]
    periods["station"] = periods.unit.str.split("/").str[0]
    periods["nights"], periods["asteroids"], periods["information"] = g.size(), g.des.nunique(), g.q.sum()
    periods["first_mjd"], periods["last_mjd"] = g.mjd.min(), g.mjd.max()
    periods["start"], periods["end"] = g.year.min(), g.year.max()
    periods["typical_speed"] = g.speed.median()
    periods["scatter_s"] = pd.Series(result["night_scatter"][result["member"]]).groupby(group[result["member"]]).first()
    periods["change_from_mjd"] = [cut_ranges.get(p, (np.nan, np.nan))[0] for p in kept]
    periods["change_to_mjd"] = [cut_ranges.get(p, (np.nan, np.nan))[1] for p in kept]
    return periods


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--nights", default="nights", help="folder written by reduce_flybys.py")
    parser.add_argument("--out", default="solution")
    parser.add_argument("--units-from", help="reuse the units of another solution (for the checks)")
    options = parser.parse_args()
    target = folder(options.out)
    with Pool(4) as pool:
        model = JointModel(options.nights)
        nights = model.nights
        use = (nights.speed > MIN_SPEED).to_numpy()
        print(len(model.edges) - 1, "flybys; the zero comes from", model.radar_fixed.sum(), "with radar and",
              model.very_close.sum(), "very close ones", flush=True)
        split = set()
        if options.units_from:
            split = set(json.loads((DATA / options.units_from / "split_units.json").read_text()))
        else:
            for _ in range(4):
                unit, programme = assign_units(nights, split)
                *_, result, _ = find_periods(model, unit, use, pool, rounds=2)
                new = differing_programmes(nights, unit, programme, result)
                if not new - split:
                    break
                split |= new
        unit, _ = assign_units(nights, split)
        group, kept, _, cut_ranges = find_periods(model, unit, use, pool, rounds=5)
    labels = scatter_groups(group, unit)
    result = model.solve(group, labels, scatter0=0.6)
    periods = summarise(nights, group, kept, result, labels, cut_ranges)
    periods.to_csv(target / "periods.csv", index=False)
    np.save(target / "covariance.npy", result["covariance"])
    (target / "split_units.json").write_text(json.dumps(sorted(split)))
    nights.drop(columns=["first_row"]).assign(
        unit=unit, period=group, scatter_group=labels, scatter=result["night_scatter"],
        measured=result["measured"], measured_variance=result["measured_variance"]).to_parquet(target / "nights.parquet")
    zero_error = 1 / np.sqrt(np.linalg.inv(result["covariance"]).sum())
    (target / "summary.json").write_text(json.dumps(dict(
        flybys=len(model.edges) - 1, station_nights=len(nights), radar_flybys=int(model.radar_fixed.sum()),
        very_close_flybys=int(model.very_close.sum()), zero_error_s=float(zero_error), split_units=sorted(split))))
    print(len(periods), "periods of", periods.unit.nunique(), "units; error of the zero point %.3f s" % zero_error)


if __name__ == "__main__":
    main()
