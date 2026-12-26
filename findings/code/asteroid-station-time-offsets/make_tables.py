"""Step 9: write the small public tables in results/ from the finished solution and the checks.

Stations appear by code only where the evidence repeats (status "off" or "good" in at least one period). Tables without
codes give classes, not exact counts, so that a station cannot be found by counting its observations.
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd

from common import DATA, PAST_YEAR, year
from joint_model import robust_mean

RESULTS = Path(__file__).resolve().parent / "results"
CHECKS = DATA / "checks"


def day(mjd):
    return (pd.Timestamp("1858-11-17") + pd.to_timedelta(np.floor(mjd), unit="D")).dt.strftime("%Y-%m-%d")


def save(table, name, digits=3):
    table = table.copy()
    for column in table.select_dtypes("float"):
        table[column] = table[column].round(digits)
    table.to_csv(RESULTS / name, index=False)
    print(name, len(table), "rows,", (RESULTS / name).stat().st_size // 1024, "KB")


def split_unit(unit):
    """'J69/01' is programme 01 at station J69."""
    parts = unit.str.split("/", expand=True).reindex(columns=[0, 1])
    return parts[0], parts[1].fillna("")


def labels(station, programme, first_night, last_night):
    """What the offset of a period belongs to, where that is not simply the station (labels.csv, written by hand)."""
    table = pd.read_csv(Path(__file__).resolve().parent / "labels.csv", dtype=str, keep_default_na=False)
    found = []
    for s, p, first, last in zip(station, programme, first_night, last_night):
        rows = table[(table.station == s) & (table.programme == p) & (table["from"] <= first)
                     & ((table.until == "") | (table.until >= last))]
        found.append(rows.applies_to.iloc[0] if len(rows) else "")
    return found


def error_class(error):
    return pd.cut(error, [0, 0.1, 0.25, np.inf], labels=["below 0.1", "0.1 to 0.25", "above 0.25"], right=False)


def history(nights, periods, named):
    """Half-year means of the single nights of each named station, for the periods in station_offsets.csv."""
    shown = periods.index[periods.unit.isin(named) & (periods.status != "weak")]
    n = nights[nights.period.isin(shown) & np.isfinite(nights.measured)]
    n = n.assign(bin=np.floor(year(n.mjd) * 2) / 2, variance=n.measured_variance + n.scatter**2, year=year(n.mjd))
    rows = []
    for (unit, _, _), g in n.groupby(["unit", "period", "bin"]):
        if g.des.nunique() < 3:
            continue
        offset, error = robust_mean(g.measured.to_numpy(), g.variance.to_numpy())
        if error < 1:
            rows.append((unit, np.average(g.year, weights=1 / g.variance), offset, error, len(g), g.des.nunique()))
    table = pd.DataFrame(rows, columns=["unit", "year", "offset_s", "error_s", "nights", "asteroids"])
    station, programme = split_unit(table.unit)
    return pd.concat([station.rename("station"), programme.rename("programme"), table.drop(columns="unit")], axis=1)


def main():
    RESULTS.mkdir(exist_ok=True)
    p = pd.read_csv(DATA / "solution/evidence.csv", dtype={"station": str, "unit": str})
    nights = pd.read_parquet(DATA / "solution/nights.parquet")
    named = set(p.unit[p.status.isin(["off", "good"])])

    # share of the nights whose reported times are whole seconds, where the digits are known
    kind = pd.read_parquet(CHECKS / "kind_of_nights.parquet")
    nights = nights.merge(kind, on=["des", "flyby", "night"], how="left")
    digits = nights[(nights.period >= 0) & nights.kind.isin(["whole", "fraction"])].groupby("period").kind
    p["whole_seconds"] = digits.apply(lambda k: (k == "whole").mean()).where(digits.size() >= 5)

    # the observing programme that sent most of the nights, since several groups can share a station code
    codes = nights[nights.period >= 0].groupby("period").prog
    p["main_programme"] = codes.apply(lambda c: c.fillna("").mode()[0])
    p["main_programme_share"] = codes.apply(lambda c: c.fillna("").value_counts(normalize=True).max())

    q = p[p.unit.isin(named) & (p.status != "weak")].sort_values(["unit", "first_mjd"])
    station, programme = split_unit(q.unit)
    save(pd.DataFrame(dict(
        station=station, programme=programme, applies_to=labels(station, programme, day(q.first_mjd), day(q.last_mjd)),
        status=q.status, first_night=day(q.first_mjd), last_night=day(q.last_mjd), offset_s=q.offset_s, error_s=q.total_error_s, asteroids=q.asteroids, nights=q.nights, nightly_scatter_s=q.scatter_s,
        half_1_s=q.offset_A, half_1_error_s=q.error_A, half_2_s=q.offset_B, half_2_error_s=q.error_B,
        second_program_s=q.second_s, second_program_error_s=q.second_error_s, past_year_s=q.past_year_s,
        past_year_error_s=q.past_year_error_s, second_program_past_year_s=q.second_past_year_s,
        second_program_past_year_error_s=q.second_past_year_error_s, still_off=q.still_off,
        change_after=day(q.change_from_mjd), change_before=day(q.change_to_mjd), whole_seconds_share=q.whole_seconds.round(2),
        main_programme=q.main_programme, main_programme_share=q.main_programme_share.round(2))), "station_offsets.csv")
    save(history(nights, p, named), "station_history.csv")
    # all periods without the station codes, to show the whole population
    save(pd.DataFrame(dict(
        status=p.status, offset_s=p.offset_s.round(2), error_s=error_class(p.total_error_s), second_program_s=p.second_s.round(2),
        second_program_error_s=error_class(p.second_error_s),
        asteroids=pd.cut(p.asteroids, [0, 8, 30, 100, 300, np.inf], right=False,
                         labels=["3 to 7", "8 to 29", "30 to 99", "100 to 299", "300 or more"]))).sample(frac=1, random_state=1),
         "all_periods.csv")

    halves = ["offset_A", "error_A", "offset_B", "error_B", "asteroids_A", "asteroids_B", "status"]
    sideways = pd.read_csv(DATA / "solution_sideways/evidence.csv")
    both = pd.concat([p[halves].assign(residuals="along the track"), sideways[halves].assign(residuals="sideways")])
    save(both[(both.asteroids_A >= 4) & (both.asteroids_B >= 4)].drop(columns=["asteroids_A", "asteroids_B"]), "halves.csv")

    def code(stations):
        return [s if s in named else "not named" for s in stations]

    whole = pd.read_csv(CHECKS / "whole_seconds_offsets.csv")
    whole = whole[whole.kind.notna() & (whole.asteroids >= 8) & (whole.error_s < 0.25)]
    save(whole.drop(columns=["unit", "asteroids"]).sort_values(["kind", "offset_s"]), "whole_seconds_offsets.csv")
    pairs = pd.read_csv(CHECKS / "whole_seconds_pairs.csv", dtype={"unit": str})
    save(pairs.assign(unit=code(pairs.unit)).rename(columns=dict(unit="station")), "whole_seconds_pairs.csv")
    for name in ("whole_seconds_scatter.csv", "whole_seconds_histogram.csv", "whole_seconds_by_year.csv"):
        save(pd.read_csv(CHECKS / name), name)
    fireballs = pd.read_csv(CHECKS / "fireballs.csv", dtype={"station": str})
    save(fireballs.assign(station=code(fireballs.station)).drop(columns=["images", "speed"]), "fireballs.csv")
    held = pd.read_parquet(CHECKS / "heldout.parquet")
    g = held[(held.des == "2025 JA") & (held.seen_error < 0.25) & held.status.isin(["off", "good", "measured"])]
    save(g.assign(station=code(g.stn))[["station", "seen", "seen_error", "predicted", "status"]].rename(
        columns=dict(seen="measured_s", seen_error="error_s", predicted="predicted_s")), "flyby_2025_JA.csv")
    save(pd.read_csv(CHECKS / "heldout.csv"), "heldout.csv")
    save(pd.read_csv(CHECKS / "planted.csv").drop(columns="station"), "planted.csv")
    campaign = pd.read_csv(CHECKS / "campaign.csv", dtype={"stn": str})
    save(campaign[campaign.stn.isin(named)], "campaign.csv")
    jpl = pd.read_csv(CHECKS / "jpl.csv", dtype={"station": str})
    save(jpl.assign(station=code(jpl.station)).drop(columns=["period", "asteroids_jpl"]), "jpl.csv")
    checked = pd.read_csv(CHECKS / "satellites.csv", dtype={"station": str})
    save(checked.assign(station=code(checked.station)).drop(columns="asteroids"), "satellites.csv")
    save(pd.read_csv(CHECKS / "notes.csv"), "notes.csv")
    save(pd.read_csv(CHECKS / "variants.csv"), "variants.csv")
    save(pd.read_csv(CHECKS / "rounding.csv"), "rounding.csv")
    save(pd.read_csv(CHECKS / "radar.csv"), "radar.csv")
    recent = nights[nights.mjd >= PAST_YEAR]
    still = p.sort_values("last_mjd").groupby("unit").still_off.last()
    share = recent.groupby(recent.unit.map(still) == "yes")["n"].sum() / recent["n"].sum()
    this_year = nights[nights.year.astype(int) == 2026]
    known = this_year[this_year.kind.isin(["whole", "fraction"])].groupby("stn").kind.agg(nights="size", whole=lambda k: (k == "whole").mean())
    whole_only = this_year.stn.isin(known.index[(known.nights >= 5) & (known.whole > 0.8)])
    (RESULTS / "summary.json").write_text(json.dumps(dict(
        json.loads((DATA / "solution/summary.json").read_text()), positions=int(nights["n"].sum()), stations=int(nights.stn.nunique()),
        periods=len(p), units=int(p.unit.nunique()), past_year_share_still_off=round(float(share[True]), 3),
        share_2026_whole_seconds_only=round(float(this_year["n"][whole_only].sum() / this_year["n"].sum()), 3)), indent=1))


if __name__ == "__main__":
    main()
