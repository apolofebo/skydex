"""One cause of early times: fractions of a second that were cut off.

Observations sent in the ADES format keep the digits of the reported time. Some stations send whole
seconds only. If the fraction is rounded, the times scatter by 0.29 s but stay right on average. If it
is cut off, they are half a second early on average, with the same scatter. This script compares nights
with and without fractions of a second, over all stations and inside the same stations.
"""
import gzip
import json
from multiprocessing import Pool

import numpy as np
import pandas as pd
from scipy.optimize import minimize_scalar

import reduce_flybys
import solve_offsets
from common import DATA, MIN_SPEED, folder
from joint_model import JointModel, Solved

OUT = folder("checks")
ADES = ["A17", "A22"]


def digits_in_file(path):
    rows = []
    for line in gzip.open(path, "rt"):
        observations = json.loads(line).get("obs")
        for o in observations if isinstance(observations, list) else []:
            digits = (o.get("obstime") or "").rsplit(":", 1)[-1].rstrip("Z").partition(".")[2]
            rows.append((o.get("obsid"), float("0." + (digits or "0"))))
    return rows


def fractions():
    """The fraction of the reported second of every observation, as it was sent."""
    path = OUT / "fractions.parquet"
    if not path.exists():
        with Pool(4) as pool:
            rows = [r for part in pool.map(digits_in_file, sorted((DATA / "observations").glob("*.jsonl.gz")), chunksize=1) for r in part]
        pd.DataFrame(rows, columns=["obsid", "fraction"]).drop_duplicates("obsid").to_parquet(path)
    return pd.read_parquet(path).set_index("obsid").fraction


def kind_of_nights():
    """'whole' if no image of a station night has a fraction of a second, 'fraction' if most of them have one.

    Only the ADES format keeps the digits. A single zero can be chance, so nights with only zeros need two
    images or more to count as whole seconds. Nights with only .0 and .5 stay out: half of an odd exposure
    added to a start in whole seconds looks like that."""
    parts = []
    for path in sorted((DATA / "fits").glob("*.parquet")):
        d = pd.read_parquet(path, columns=["des", "flyby", "night", "obsid", "subfmt", "prectime"])
        parts.append(d[d.subfmt.isin(ADES) & d.prectime.isna()])
    d = pd.concat(parts, ignore_index=True)
    d["fraction"] = fractions().reindex(d.obsid).to_numpy()
    d["zero"], d["half"] = d.fraction == 0, d.fraction.isin([0, 0.5])
    g = d.groupby(["des", "flyby", "night"]).agg(images=("zero", "size"), zeros=("zero", "mean"), halves=("half", "mean"))
    return pd.Series(np.select([(g.zeros == 1) & (g.images >= 2), (g.zeros < 0.4) & (g.halves < 1)], ["whole", "fraction"], ""), index=g.index)


def common_mean(x, error):
    """Mean of values that differ by more than their errors: returns mean, error and the true spread."""
    def deviance(log_spread):
        variance = error**2 + np.exp(2 * log_spread)
        mean = np.sum(x / variance) / np.sum(1 / variance)
        return np.sum(np.log(variance) + (x - mean) ** 2 / variance) + np.log(np.sum(1 / variance))
    spread = np.exp(minimize_scalar(deviance, bounds=(np.log(0.01), np.log(3)), method="bounded").x)
    variance = error**2 + spread**2
    return np.sum(x / variance) / np.sum(1 / variance), np.sum(1 / variance) ** -0.5, spread


def compare(model, unit, kind, use, scatter):
    """Solve once more with separate offsets for the nights with and without fractions of each unit."""
    group, kept = solve_offsets.number_groups(model.nights, (unit + "|" + kind).to_numpy(), use, 4.0)
    result = model.solve(group, unit.to_numpy(), scatter0=scatter)
    table = pd.DataFrame(dict(key=kept, offset_s=result["offset"], error_s=result["error"]))
    table[["unit", "kind"]] = table.key.str.split("|", expand=True)
    table["asteroids"] = model.nights[group >= 0].groupby(group[group >= 0]).des.nunique().to_numpy()
    place, c, pairs = {k: i for i, k in enumerate(kept)}, result["covariance"], []
    for name in table.unit.unique():
        a, b = place.get(name + "|whole"), place.get(name + "|fraction")
        if a is not None and b is not None and min(table.asteroids[a], table.asteroids[b]) >= 4:
            pairs.append((name, table.offset_s[a], table.offset_s[b], np.sqrt(c[a, a] + c[b, b] - 2 * c[a, b])))
    pairs = pd.DataFrame(pairs, columns=["unit", "whole_s", "fraction_s", "difference_error_s"])
    pairs["difference_s"] = pairs.whole_s - pairs.fraction_s
    return table, pairs[pairs.difference_error_s < 0.3]


def report(name, pairs):
    mean, error, spread = common_mean(pairs.difference_s.to_numpy(), pairs.difference_error_s.to_numpy())
    print(f"{name}: {len(pairs)} stations with both kinds of nights, whole minus fraction {mean:+.2f} +- {error:.2f} s "
          f"(station to station {spread:.2f} s), {(pairs.difference_s < 0).sum()} of them negative")


def single_images(s, kind):
    """Time error of every single image on fast flybys, against the orbit of the joint solution. Writes the
    histogram of the errors and their scatter inside one night, along the track and sideways."""
    nights = s.nights.assign(kind=kind)
    fast = nights[(nights.speed > 1.5) & (nights.n >= 3) & (nights.kind != "")]
    table, radar = reduce_flybys.load_fits()
    table = reduce_flybys.add_noise(table)
    wanted = pd.MultiIndex.from_frame(fast[["des", "flyby"]].drop_duplicates())
    table = table[pd.MultiIndex.from_frame(table[["des", "flyby"]]).isin(wanted)].reset_index(drop=True)
    known = nights.set_index(["des", "flyby", "night"])
    offset, error, parts = s.periods.offset_s.to_numpy(), s.periods.error_s.to_numpy(), []
    for job in reduce_flybys.make_jobs(table, radar):
        reduced, _, orbit = reduce_flybys.reduce_flyby(job)
        t = table.iloc[job[0]:job[0] + len(job[1])]
        k = known.loc[[(t.des.iloc[0], t.flyby.iloc[0], n) for n in table.night.to_numpy()[reduced.first_row]]]
        period = k.period.to_numpy()
        mean = np.where(period >= 0, offset[np.maximum(period, 0)], 0.0)
        variance = np.where(period >= 0, k.scatter.to_numpy()**2 + np.minimum(error[np.maximum(period, 0)], 5)**2, 1.0)
        x = reduce_flybys.orbit_correction(orbit, reduced, mean, variance)
        east = t.res_ra.to_numpy() - t[reduce_flybys.SLOPES_RA].to_numpy() @ x
        north = t.res_dec.to_numpy() - t[reduce_flybys.SLOPES_DEC].to_numpy() @ x
        motion_e, motion_n = t.motion_ra.to_numpy(), t.motion_dec.to_numpy()
        square = motion_e**2 + motion_n**2
        parts.append(t[["des", "flyby", "night", "stn"]].assign(
            speed=np.sqrt(square), offset_s=-(east * motion_e + north * motion_n) / square, sideways_s=(north * motion_e - east * motion_n) / square))
    images = pd.concat(parts, ignore_index=True).merge(
        fast[["des", "flyby", "night", "kind"]], on=["des", "flyby", "night"])                   # keeps the fast nights only

    edges = np.round(np.arange(-2.5, 1.51, 0.1), 2)
    near = images[images.speed > 2.5]                             # position errors blur the times by less than 0.1 s
    pd.DataFrame({"from_s": edges[:-1], "to_s": edges[1:], **{
        k: np.histogram(g.offset_s, edges)[0] for k, g in near.groupby("kind")}}).to_csv(OUT / "whole_seconds_histogram.csv", index=False)
    print("\nTime errors of single images above 2.5 arcsec/s")
    for k, g in near.groupby("kind"):
        print(f"  {k}: {len(g)} images of {g.stn.nunique()} stations, median {g.offset_s.median():+.2f} s, middle half from "
              f"{g.offset_s.quantile(0.25):+.2f} to {g.offset_s.quantile(0.75):+.2f} s")
    g = images.groupby(["kind", "des", "flyby", "night"])
    r = g.agg(station=("stn", "first"), speed=("speed", "median"), scatter_s=("offset_s", "std"), sideways_s=("sideways_s", "std")).reset_index()
    r["speed_band"] = pd.cut(r.speed, [1.5, 3, 100], labels=["1.5 to 3", "above 3"])
    scatter = r.groupby(["speed_band", "kind"], observed=True).agg(
        nights=("speed", "size"), stations=("station", "nunique"), scatter_s=("scatter_s", "median"), sideways_s=("sideways_s", "median"))
    scatter["excess_s"] = np.sqrt((scatter.scatter_s**2 - scatter.sideways_s**2).clip(0))
    scatter.reset_index().to_csv(OUT / "whole_seconds_scatter.csv", index=False)
    print("\nScatter of the images inside one night; whole seconds, rounded or cut off, give 0.29 s\n", scatter.round(3).to_string())


def main():
    s = Solved()
    index = pd.MultiIndex.from_frame(s.nights[["des", "flyby", "night"]])
    kind = pd.Series(kind_of_nights().reindex(index).fillna("").to_numpy())
    unit, use = s.nights.unit, (s.nights.speed > MIN_SPEED).to_numpy()
    scatter = s.nights.groupby("unit", sort=False).scatter.median().to_numpy()

    table, pairs = compare(s.model, unit, kind, use, scatter)
    table.drop(columns="key").to_csv(OUT / "whole_seconds_offsets.csv", index=False)
    pairs.to_csv(OUT / "whole_seconds_pairs.csv", index=False)
    good = table[(table.asteroids >= 8) & (table.error_s < 0.25)]
    for name, g in good.groupby("kind"):
        print(f"{name or 'digits unknown'}: {len(g)} stations, median {g.offset_s.median():+.2f} s, more than 0.25 s early {100 * (g.offset_s < -0.25).mean():.0f}%")
    report("All asteroids", pairs)
    names = pd.Series(pd.unique(s.nights.des))
    half = s.nights.des.map(dict(zip(names, pd.util.hash_pandas_object(names, index=False) % 2))).to_numpy()
    for i in (0, 1):
        report(f"Half {i + 1} of the asteroids", compare(s.model, unit, kind, use & (half == i), scatter)[1])
    sideways = JointModel("nights_sideways")
    same = pd.MultiIndex.from_frame(sideways.nights[["des", "flyby", "night"]])
    lookup = pd.DataFrame(dict(unit=unit.to_numpy(), kind=kind.to_numpy()), index=index).reindex(same)
    report("Sideways control", compare(sideways, lookup.unit.reset_index(drop=True), lookup.kind.reset_index(drop=True),
                                       (sideways.nights.speed > MIN_SPEED).to_numpy(), 0.4)[1])

    # who still sends whole seconds
    n = s.nights.assign(kind=kind, year=np.floor(s.nights.year).astype(int))
    share = n[n.kind != ""].groupby(["year", "stn"]).kind.agg(nights="size", whole=lambda k: (k == "whole").mean())
    share = share[share.nights >= 5]
    by_year = share.groupby("year").whole.agg(stations="size", whole_seconds_only=lambda w: (w > 0.8).sum()).loc[2018:]
    by_year.reset_index().to_csv(OUT / "whole_seconds_by_year.csv", index=False)
    print("\nStations with 5 nights or more, and those of them that send whole seconds only\n", by_year.T.to_string())
    pd.DataFrame(dict(des=s.nights.des, flyby=s.nights.flyby, night=s.nights.night, kind=kind)).to_parquet(OUT / "kind_of_nights.parquet")
    single_images(s, kind)


if __name__ == "__main__":
    main()
